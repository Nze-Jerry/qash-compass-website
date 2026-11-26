"""Check the built website (dist/) in a real browser: every page, every link and image, layouts at
several screen sizes and at larger text, keyboard use, the enlarged-picture view, the guide search,
the 404 page, and that no private file or secret is in the output.

    py -3.13 -m venv .venv-tools && .venv-tools\\Scripts\\pip install playwright==1.49.1
    .venv-tools\\Scripts\\python tools\\check_site.py [--shots FOLDER]

Uses the Microsoft Edge already installed (Playwright channel "msedge"); downloads no browser.
Prints PASS/FAIL lines and writes report JSON to tools/check-report.json. Exit code 1 on any FAIL.
"""

import json
import os
import re
import sys
import threading
import time
import urllib.request
from pathlib import Path
from urllib.parse import urljoin, urlparse

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / 'dist'
sys.path.insert(0, str(ROOT))
import build  # noqa: E402

PORT = 8765
BASE = f'http://127.0.0.1:{PORT}'
SIZES = {'desktop 1366x900': (1366, 900), 'laptop 1280x720': (1280, 720), 'phone 390x844': (390, 844),
         'small phone 360x740': (360, 740), 'Z Flip cover 260x512': (260, 512), 'Fold inner 884x1050': (884, 1050),
         'Fold outer 412x915': (412, 915)}
results = []


def check(name, ok, detail=''):
    results.append({'ok': bool(ok), 'check': name, 'detail': detail})
    print(('PASS ' if ok else 'FAIL ') + name + (f'  [{detail}]' if detail and not ok else ''))


def serve():
    import functools
    import http.server

    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def send_error(self, code, message=None, explain=None):
            if code == 404:
                body = (DIST / '404.html').read_bytes()
                self.send_response(404)
                self.send_header('Content-Type', 'text/html; charset=utf-8')
                self.end_headers()
                self.wfile.write(body)
                return
            super().send_error(code, message, explain)

    server = http.server.ThreadingHTTPServer(('127.0.0.1', PORT), functools.partial(Quiet, directory=str(DIST)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


def private_scan():
    """Nothing private in the deployment output."""
    patterns = {
        'a Windows path of the project': re.compile(r'[A-Z]:\\\\?(QASH|Users)', re.I),
        'project folder names': re.compile(r'QASH COMPASS[\\/]|Receipt_Test|Test transfer files|Backups[\\/]|Play_Store[\\/]'),
        'an email other than the support address': re.compile(r'[\w.+-]+@(?!vantagedatamedia@)[\w-]+\.[\w.]+'),
        'key or secret material': re.compile(r'BEGIN [A-Z ]*PRIVATE KEY|keystore|\.p12\b|password\s*[:=]\s*\S|api[_-]?key|token\s*[:=]', re.I),
        'links to database or backup files': re.compile(r'(href|src)="[^"]*\.(db|sqlite3?|qcbackup|qctransfer)"'),
    }
    allowed_files = {'.html', '.css', '.js', '.json', '.xml', '.txt', '.webp', '.png', '.ico', ''}
    bad_files = [str(p.relative_to(DIST)) for p in DIST.rglob('*') if p.is_file() and p.suffix.lower() not in allowed_files]
    check('only web files in the output (html, css, js, json, xml, txt, images)', not bad_files, ', '.join(bad_files))
    for name, rx in patterns.items():
        hits = []
        for p in DIST.rglob('*'):
            if p.is_file() and p.suffix in ('.html', '.css', '.js', '.json', '.xml', '.txt', ''):
                text = p.read_text(encoding='utf-8', errors='replace')
                for m in rx.finditer(text):
                    snippet = m.group(0)
                    if name.startswith('an email') and 'vantagedatamedia@gmail.com' in text[max(0, m.start() - 5):m.end() + 5]:
                        continue
                    hits.append(f'{p.relative_to(DIST)}: {snippet}')
        check(f'no {name} in the output', not hits, '; '.join(hits[:5]))


def main(shots=None):
    build.build()
    private_scan()
    server = serve()
    from playwright.sync_api import sync_playwright

    pages = sorted(u for u in re.findall(r'<loc>([^<]+)</loc>', (DIST / 'sitemap.xml').read_text())
                   ) and [urlparse(u).path for u in re.findall(r'<loc>([^<]+)</loc>', (DIST / 'sitemap.xml').read_text())]
    report = {'pages': {}}
    with sync_playwright() as p:
        browser = p.chromium.launch(channel=os.environ.get('QASH_CHECK_CHANNEL', 'msedge'), headless=True)
        ctx = browser.new_context(viewport={'width': 1366, 'height': 900})
        page = ctx.new_page()
        errors = []
        page.on('console', lambda m: errors.append(m.text) if m.type == 'error' else None)
        page.on('pageerror', lambda e: errors.append(str(e)))
        links, images = set(), set()
        for path in pages:
            errors.clear()
            response = page.goto(BASE + path, wait_until='load')
            title = page.title()
            desc = page.locator('meta[name=description]').get_attribute('content') or ''
            h1 = page.locator('h1').count()
            broken = page.evaluate("[...document.images].filter(i => i.getAttribute('src') && i.loading !== 'lazy' && !(i.complete && i.naturalWidth)).map(i => i.src)")
            timing = page.evaluate("""() => { const n = performance.getEntriesByType('navigation')[0];
                const res = performance.getEntriesByType('resource');
                return {dcl: Math.round(n.domContentLoadedEventEnd), load: Math.round(n.loadEventEnd),
                        html: n.transferSize || n.encodedBodySize, requests: res.length + 1,
                        bytes: res.reduce((s, r) => s + (r.encodedBodySize || 0), n.encodedBodySize || 0)}; }""")
            report['pages'][path] = {'title': title, 'timing': timing}
            ok = response.status == 200 and title and len(desc) > 40 and h1 == 1 and not broken and not errors
            check(f'{path}: loads directly, title, description, one h1, images, no console errors', ok,
                  f'status {response.status} title {title!r} desc {len(desc)} h1 {h1} broken {broken} errors {errors}')
            for href in page.evaluate("[...document.querySelectorAll('a[href]')].map(a => a.getAttribute('href'))"):
                if href.startswith(('http://', 'https://', 'mailto:', 'ms-windows-store:')):
                    links.add(href)
                elif not href.startswith('#'):
                    links.add(urljoin(path, href))
            for src in page.evaluate("[...document.querySelectorAll('img[src],[data-full]')].map(e => e.getAttribute('src') || e.getAttribute('data-full'))"):
                images.add(urljoin(path, src))
        # Internal links and every image (incl. lazy and full-size) exist.
        missing = []
        for href in sorted(l for l in links if l.startswith('/')):
            target = href.split('#')[0]
            try:
                urllib.request.urlopen(BASE + target)
            except Exception as e:
                missing.append(f'{href} ({e})')
        check(f'all {len([l for l in links if l.startswith("/")])} internal links resolve', not missing, '; '.join(missing))
        bad_images = []
        for src in sorted(images):
            try:
                urllib.request.urlopen(BASE + src)
            except Exception as e:
                bad_images.append(f'{src} ({e})')
        check(f'all {len(images)} images and full-size pictures exist', not bad_images, '; '.join(bad_images))
        external = sorted(l for l in links if not l.startswith('/'))
        report['external_links'] = external
        # Anchors used on pages exist.
        anchors_bad = []
        for path in pages:
            page.goto(BASE + path)
            for href in page.evaluate("[...document.querySelectorAll('a[href*=\"#\"]')].map(a => a.getAttribute('href'))"):
                url, _, frag = href.partition('#')
                target = urljoin(path, url) if url else path
                if frag and target in pages:
                    page2 = ctx.new_page()
                    page2.goto(BASE + target)
                    if not page2.locator(f'[id="{frag}"]').count():
                        anchors_bad.append(f'{path} -> {href}')
                    page2.close()
        check('every in-page and cross-page anchor exists', not anchors_bad, '; '.join(sorted(set(anchors_bad))[:8]))
        # 404 and direct nested loading without the trailing slash.
        r = page.goto(BASE + '/no-such-page/')
        check('an unknown address shows the 404 page with status 404', r.status == 404 and 'Page not found' in page.content())
        # Layout at each size: no horizontal scrolling.
        overflow = []
        for label, (w, h) in SIZES.items():
            page.set_viewport_size({'width': w, 'height': h})
            for path in pages:
                page.goto(BASE + path)
                extra = page.evaluate('document.documentElement.scrollWidth - document.documentElement.clientWidth')
                if extra > 1:
                    overflow.append(f'{label} {path} +{extra}px')
        check('no horizontal scrolling on any page at 7 screen sizes (260 to 1366 px wide)', not overflow, '; '.join(overflow[:10]))
        # Larger text: 200 % root font size at phone width.
        page.set_viewport_size({'width': 390, 'height': 844})
        big = []
        for path in pages:
            page.goto(BASE + path)
            page.add_style_tag(content='html { font-size: 200% !important; }')
            extra = page.evaluate('document.documentElement.scrollWidth - document.documentElement.clientWidth')
            if extra > 1:
                big.append(f'{path} +{extra}px')
        check('text at 200 % on a phone-width screen: no horizontal scrolling', not big, '; '.join(big[:10]))
        # Phone menu.
        page.goto(BASE + '/')
        toggle = page.locator('.menu-toggle')
        hidden_before = not page.locator('#site-nav').is_visible()
        toggle.click()
        check('phone menu opens with the Menu button (aria-expanded true) and shows the links',
              hidden_before and toggle.get_attribute('aria-expanded') == 'true' and page.locator('#site-nav a', has_text='Privacy').is_visible())
        # Keyboard: skip link first, visible focus.
        page.set_viewport_size({'width': 1366, 'height': 900})
        page.goto(BASE + '/features/')
        page.keyboard.press('Tab')
        first = page.evaluate('document.activeElement.textContent.trim()')
        outline = page.evaluate('getComputedStyle(document.activeElement).outlineStyle')
        check('the first Tab reaches "Skip to content", with a visible focus outline', first == 'Skip to content' and outline != 'none', f'{first} {outline}')
        page.keyboard.press('Enter')
        check('"Skip to content" moves focus to the main content', page.evaluate("document.activeElement.id") == 'main')
        # Enlarged picture: keyboard open, arrows, Escape, focus back.
        page.goto(BASE + '/screenshots/')
        first_shot = page.locator('[data-full]').first
        first_shot.focus()
        page.keyboard.press('Enter')
        page.wait_for_timeout(300)
        opened = page.locator('#lightbox').is_visible()
        src1 = page.locator('#lightbox img').get_attribute('src')
        focus_in = page.evaluate("document.activeElement.className")
        page.keyboard.press('ArrowRight')
        src2 = page.locator('#lightbox img').get_attribute('src')
        page.wait_for_function("document.querySelector('#lightbox img').complete")
        natural = page.evaluate("document.querySelector('#lightbox img').naturalWidth")
        page.keyboard.press('Escape')
        closed = not page.locator('#lightbox').is_visible()
        back = page.evaluate("document.activeElement.getAttribute('data-full')")
        check('picture view: opens with Enter, focus moves into it, arrow shows the next, full size loads, Escape closes, focus returns',
              opened and 'lightbox-close' in focus_in and src1 != src2 and natural >= 1300 and closed and back == first_shot.get_attribute('data-full'),
              f'{opened} {focus_in} {src1} {src2} {natural} {closed} {back}')
        # Guide search.
        page.goto(BASE + '/guide/')
        page.fill('#guide-search', 'restore backup')
        page.wait_for_selector('#guide-results li a')
        hits = page.locator('#guide-results li a').all_inner_texts()
        check('guide search finds sections for "restore backup"', any('Backups' in h for h in hits), str(hits[:5]))
        page.fill('#guide-search', 'zzqqxx')
        page.wait_for_timeout(200)
        check('guide search says when nothing matches', 'No guide section matches' in page.inner_text('#guide-results'))
        first_hit = None
        page.fill('#guide-search', 'credit card')
        page.wait_for_selector('#guide-results li a')
        first_hit = page.locator('#guide-results li a').first
        first_hit.click()
        page.wait_for_load_state('load')
        check('a search result opens its guide', '/guide/' in page.url and page.locator('h1').count() == 1, page.url)
        # Reduced motion respected (no smooth scroll).
        ctx2 = browser.new_context(reduced_motion='reduce')
        p2 = ctx2.new_page()
        p2.goto(BASE + '/')
        check('reduced motion: smooth scrolling is off', p2.evaluate("getComputedStyle(document.documentElement).scrollBehavior") == 'auto')
        ctx2.close()
        # Privacy page: direct, no sign-in, effective date, contact.
        r = page.goto(BASE + '/privacy/')
        text = page.inner_text('main')
        check('privacy page loads directly at /privacy/ with no sign-in, effective date and contact',
              r.status == 200 and 'Effective' in text and 'vantagedatamedia@gmail.com' in text and not page.locator('input[type=password]').count())
        # Windows is labelled available with its Store listing; Android is labelled closed testing.
        page.goto(BASE + '/')
        home = page.inner_text('main')
        site = json.loads((Path(__file__).resolve().parent.parent / 'site.json').read_text(encoding='utf-8'))
        win, android = site['windows']['version'], site['android']
        check(f'home page labels Windows {win} available and "{android["label"]}" ({android["version"]})',
              f'Windows {win}' in home and 'Available' in home and android['label'] in home
              and android['version'] in home and 'Preview' not in home)
        store = site['windows']['store_web_url']
        check('home page links the Microsoft Store listing', bool(store) and page.locator(f'a[href="{store}"]').count() > 0)
        # Nothing for Google's reviewers, and no closed-testing button without a link meant for visitors.
        built = ' '.join(p.read_text(encoding='utf-8', errors='replace') for p in (Path(__file__).resolve().parent.parent / 'dist').rglob('*.html'))
        check('no page mentions the reviewer pass or review instructions',
              not re.search(r'reviewer pass|QCR1-|Enter reviewer pass|Google Play review', built, re.I))
        page.goto(BASE + '/features/')
        features = page.inner_text('main')
        check('home and features show Annual access and Lifetime access for Windows',
              all(w in text for text in (home, features) for w in ('Annual access', 'Lifetime access')))
        check('no page advertises Duo', not re.search(r'\bDuo\b', built))
        check('no page lists an exact price', not re.search(r'(US\$|\$|USD ?)\s?(19\.99|44\.99|59\.99)', built))
        check('a "Join closed testing" button appears only when android.join_url is set',
              ('Join closed testing' in built) == bool(android.get('join_url')))
        # Screenshots for the report.
        if shots:
            out = Path(shots)
            out.mkdir(parents=True, exist_ok=True)
            for label, (w, h), path in (('desktop-home', (1366, 900), '/'), ('desktop-guide', (1366, 900), '/guide/wifi-sync/'),
                                        ('desktop-screenshots', (1366, 900), '/screenshots/'), ('mobile-home', (390, 844), '/'),
                                        ('mobile-guide', (390, 844), '/guide/records/'), ('mobile-privacy', (390, 844), '/privacy/'),
                                        ('fold-inner-features', (884, 1050), '/features/')):
                page.set_viewport_size({'width': w, 'height': h})
                page.goto(BASE + path)
                page.screenshot(path=str(out / f'{label}.png'), full_page=False)
            page.set_viewport_size({'width': 1366, 'height': 900})
            page.goto(BASE + '/screenshots/')
            page.locator('[data-full]').nth(10).click()
            page.wait_for_function("document.querySelector('#lightbox img').complete")
            page.screenshot(path=str(out / 'desktop-enlarged-picture.png'))
        browser.close()
    server.shutdown()
    report['checks'] = results
    (ROOT / 'tools' / 'check-report.json').write_text(json.dumps(report, indent=1), encoding='utf-8')
    failed = [r for r in results if not r['ok']]
    print(f'\n{len(results) - len(failed)}/{len(results)} checks passed')
    return 1 if failed else 0


if __name__ == '__main__':
    shots = sys.argv[sys.argv.index('--shots') + 1] if '--shots' in sys.argv else None
    sys.exit(main(shots))
