"""Check the published website: every page in the live sitemap loads in a browser without errors,
every image and link resolves, the 404 page works, the security headers are set, and files that
must not be published (sources, docs, tools) are not served.

    .venv-tools\\Scripts\\python tools\\check_live.py https://qash-compass.pages.dev
"""

import os
import re
import sys
import urllib.error
import urllib.request
from urllib.parse import urljoin, urlparse

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://qash-compass.pages.dev').rstrip('/')
UA = {'User-Agent': 'Mozilla/5.0 (site check)'}
results = []


def check(name, ok, detail=''):
    results.append(ok)
    print(('PASS ' if ok else 'FAIL ') + name + (f'  [{detail}]' if detail and not ok else ''))


def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, dict(r.headers), r.read()
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read()


def main():
    status, headers, body = fetch(BASE + '/sitemap.xml')
    pages = [urlparse(u).path for u in re.findall(r'<loc>([^<]+)</loc>', body.decode())]
    check(f'sitemap.xml lists {len(pages)} pages on {BASE}', status == 200 and len(pages) >= 20
          and all(u.startswith(BASE) for u in re.findall(r'<loc>([^<]+)</loc>', body.decode())))
    status, headers, body = fetch(BASE + '/robots.txt')
    check('robots.txt allows indexing and names the sitemap', status == 200 and b'Allow: /' in body and b'sitemap.xml' in body)
    status, headers, _ = fetch(BASE + '/')
    h = {k.lower(): v for k, v in headers.items()}
    check('security headers: Content-Security-Policy, nosniff, frame protection, referrer policy',
          "default-src 'self'" in h.get('content-security-policy', '') and h.get('x-content-type-options') == 'nosniff'
          and h.get('x-frame-options') == 'DENY' and 'strict-origin' in h.get('referrer-policy', ''), str(h)[:300])
    for secret in ('/site.json', '/build.py', '/README.md', '/docs/OPEN_ITEMS.md', '/content/privacy.md',
                   '/tools/check_site.py', '/templates/layout.html', '/.git/config', '/static/css/site.css'):
        st, _, b = fetch(BASE + secret)
        check(f'not published: {secret}', st == 404 or b'Page not found' in b, f'status {st}')
    st, _, b = fetch(BASE + '/no-such-page/')
    check('unknown address: 404 with the site\'s own 404 page', st == 404 and b'Page not found' in b, f'status {st}')
    from playwright.sync_api import sync_playwright

    links, images = set(), set()
    with sync_playwright() as p:
        browser = p.chromium.launch(channel=os.environ.get('QASH_CHECK_CHANNEL', 'msedge'))
        page = browser.new_page(viewport={'width': 1366, 'height': 900})
        errors = []
        page.on('console', lambda m: errors.append(m.text) if m.type == 'error' else None)
        page.on('pageerror', lambda e: errors.append(str(e)))
        for path in pages:
            errors.clear()
            r = page.goto(BASE + path, wait_until='load')
            broken = page.evaluate("[...document.images].filter(i => i.getAttribute('src') && i.loading !== 'lazy' && !(i.complete && i.naturalWidth)).map(i => i.src)")
            title = page.title()
            check(f'{path}: 200, title, images, no console or CSP errors', r.status == 200 and title and not broken and not errors,
                  f'{r.status} {title!r} {broken} {errors}')
            for href in page.evaluate("[...document.querySelectorAll('a[href]')].map(a => a.getAttribute('href'))"):
                if href.startswith('/'):
                    links.add(href.split('#')[0])
            for src in page.evaluate("[...document.querySelectorAll('img[src],[data-full]')].map(e => e.getAttribute('src') || e.getAttribute('data-full'))"):
                images.add(urljoin(path, src))
        page.goto(BASE + '/guide/')
        page.fill('#guide-search', 'restore backup')
        page.wait_for_selector('#guide-results li a', timeout=15000)
        check('guide search works on the live site', page.locator('#guide-results li a').count() > 0)
        page.goto(BASE + '/screenshots/')
        page.locator('[data-full]').first.click()
        loaded = False
        for _ in range(60):  # The site's CSP forbids eval, so poll instead of wait_for_function.
            loaded = page.evaluate("() => { const i = document.querySelector('#lightbox img'); return i.complete && i.naturalWidth > 0; }")
            if loaded:
                break
            page.wait_for_timeout(250)
        check('enlarged picture opens on the live site and the full-size picture loads', page.locator('#lightbox').is_visible() and loaded)
        r = page.goto(BASE + '/privacy/')
        text = page.inner_text('main')
        check('privacy page at /privacy/: opens without sign-in, effective date, contact',
              r.status == 200 and 'Effective 22 November 2026' in text and 'vantagedatamedia@gmail.com' in text)
        browser.close()
    bad = [l for l in sorted(links) if fetch(BASE + l)[0] != 200]
    check(f'all {len(links)} internal links answer 200', not bad, ', '.join(bad))
    bad = [i for i in sorted(images) if fetch(BASE + i)[0] != 200]
    check(f'all {len(images)} images and full-size pictures answer 200', not bad, ', '.join(bad))
    print(f'\n{sum(results)}/{len(results)} live checks passed')
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
