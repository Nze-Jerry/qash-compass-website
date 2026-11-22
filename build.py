"""Build the Qash Compass website into dist/ (Python 3.9+, standard library only).

    python build.py            build dist/
    python build.py --serve    build, then serve dist/ on http://localhost:8080 for a local preview

Content lives in content/ as Markdown pages with a small header:

    ---
    title: Records
    description: One sentence for search results and link previews.
    nav: guide            (which top menu item to mark: home, features, screenshots, guide, help, whats-new, privacy)
    order: 20             (guide pages: position in the guide menu)
    group: Money          (guide pages: heading in the guide menu)
    ---

Anywhere in a page, {{ path.to.value }} is replaced from site.json (release versions, status
words, links). Lines starting with "<" are passed through as HTML. See README.md.
"""

import html
import json
import re
import shutil
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONTENT, STATIC, OUT = ROOT / 'content', ROOT / 'static', ROOT / 'dist'
SITE = json.loads((ROOT / 'site.json').read_text(encoding='utf-8'))
# The Store button: the web listing when it is known, else the Store app's own link (Windows only).
SITE['windows']['store_href'] = SITE['windows']['store_web_url'] or SITE['windows']['store_app_link']
LAYOUT = (ROOT / 'templates' / 'layout.html').read_text(encoding='utf-8')


# Values from site.json: {{ windows.public.version }}.


def lookup(path):
    value = SITE
    for part in path.split('.'):
        value = value[part]
    return str(value)


def fill(text):
    return re.sub(r'\{\{\s*([a-z0-9_.]+)\s*\}\}', lambda m: lookup(m.group(1)), text)


# A small Markdown subset: headings, paragraphs, lists, tables, quotes, links, images, emphasis.


def slug(text):
    text = re.sub(r'<[^>]+>', '', text).lower()
    return re.sub(r'[^a-z0-9]+', '-', text).strip('-')


def inline(text):
    parts = re.split(r'(`[^`]+`)', text)
    out = []
    for part in parts:
        if part.startswith('`') and part.endswith('`') and len(part) > 1:
            out.append('<code>' + html.escape(part[1:-1]) + '</code>')
            continue
        # Authored content: inline HTML (badges, <br>) is kept; a bare & becomes &amp;.
        part = re.sub(r'&(?![a-zA-Z]+;|#\d+;)', '&amp;', part)
        part = re.sub(r'!\[([^\]]*)\]\(([^)\s]+)\)',
                      lambda m: f'<img src="{m.group(2)}" alt="{html.escape(m.group(1))}" loading="lazy">', part)

        def link(m):
            label, href = m.group(1), m.group(2)
            external = href.startswith(('http://', 'https://', 'ms-windows-store:'))
            extra = ' rel="noopener" target="_blank"' if href.startswith(('http://', 'https://')) else ''
            return f'<a href="{href}"{extra}>{label}</a>'

        part = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', link, part)
        part = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', part)
        part = re.sub(r'(?<![\w*])\*([^*\n]+)\*(?!\w)', r'<em>\1</em>', part)
        out.append(part)
    return ''.join(out)


BLOCK_HTML = re.compile(r'</?(div|section|aside|figure|p|h[1-6]|ul|ol|li|table|nav|details|summary|form|label|input|'
                        r'img|button|!--)[\s>/]', re.I)


def markdown(text, toc=None):
    lines = text.split('\n')
    out, i = [], 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            i += 1
            continue
        if BLOCK_HTML.match(stripped):
            block = []
            while i < len(lines) and lines[i].strip():
                block.append(lines[i])
                i += 1
            out.append('\n'.join(block))
            continue
        m = re.match(r'(#{1,4})\s+(.*?)(?:\s+\{#([a-z0-9-]+)\})?$', stripped)
        if m:
            level, title = len(m.group(1)), m.group(2)
            anchor = m.group(3) or slug(title)
            if toc is not None and level == 2:
                toc.append((anchor, re.sub(r'<[^>]+>', '', inline(title))))
            out.append(f'<h{level} id="{anchor}">{inline(title)}</h{level}>')
            i += 1
            continue
        if stripped.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                rows.append([c.strip() for c in lines[i].strip().strip('|').split('|')])
                i += 1
            head, body = rows[0], [r for r in rows[1:] if not re.match(r'^:?-{2,}:?$', r[0])]
            cells = ''.join(f'<th scope="col">{inline(c)}</th>' for c in head)
            rows_html = ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in body)
            out.append(f'<div class="table"><table><thead><tr>{cells}</tr></thead><tbody>{rows_html}</tbody></table></div>')
            continue
        if stripped.startswith('> '):
            block = []
            while i < len(lines) and lines[i].strip().startswith('>'):
                block.append(lines[i].strip()[1:].strip())
                i += 1
            kind = 'note'
            if block and re.match(r'\*\*(Preview|Limitation|Careful|Tip)[^*]*\*\*', block[0]):
                kind = block[0][2:].split('*')[0].split()[0].lower().rstrip(':')
            out.append(f'<aside class="callout callout-{kind}">{markdown(chr(10).join(block))}</aside>')
            continue
        lm = re.match(r'(\d+\.|[-*])\s+(.*)', stripped)
        if lm:
            ordered = lm.group(1)[0].isdigit()
            items = []
            while i < len(lines):
                cur = lines[i].strip()
                m2 = re.match(r'(\d+\.|[-*])\s+(.*)', cur)
                if m2 and (m2.group(1)[0].isdigit()) == ordered:
                    items.append(m2.group(2))
                elif cur and items and lines[i].startswith('   '):
                    items[-1] += ' ' + cur
                else:
                    break
                i += 1
            tag = 'ol' if ordered else 'ul'
            out.append(f'<{tag}>' + ''.join(f'<li>{inline(x)}</li>' for x in items) + f'</{tag}>')
            continue
        para = []
        while i < len(lines) and lines[i].strip() and not re.match(
                r'(#{1,4}\s|\||> |(\d+\.|[-*])\s)', lines[i].strip()) and not BLOCK_HTML.match(lines[i].strip()):
            para.append(lines[i].strip())
            i += 1
        out.append('<p>' + inline(' '.join(para)) + '</p>')
    return '\n'.join(out)


# Pages.


def read_page(path):
    text = fill(path.read_text(encoding='utf-8'))
    meta = {}
    if text.startswith('---'):
        head, text = text[3:].split('\n---', 1)
        for line in head.strip().splitlines():
            key, _, value = line.partition(':')
            meta[key.strip()] = value.strip()
    return meta, text.strip('\n')


def url_of(path):
    rel = path.relative_to(CONTENT).with_suffix('')
    if rel.name == 'index':
        rel = rel.parent
    if str(rel) == '404':
        return '/404.html'
    return '/' + '/'.join(rel.parts) + ('/' if rel.parts else '')


def out_file(url):
    if url.endswith('.html'):
        return OUT / url.lstrip('/')
    return OUT / url.lstrip('/') / 'index.html'


NAV = [('/', 'Home', 'home'), ('/features/', 'Features', 'features'), ('/screenshots/', 'Screenshots', 'screenshots'),
       ('/guide/', 'User guide', 'guide'), ('/help/', 'Help', 'help'), ('/whats-new/', "What's new", 'whats-new'),
       ('/privacy/', 'Privacy', 'privacy')]


def guide_menu(pages, current):
    groups = {}
    for url, meta, _ in pages:
        if url.startswith('/guide/') and url != '/guide/':
            groups.setdefault(meta.get('group', 'Guides'), []).append((int(meta.get('order', 99)), url, meta['title']))
    order = ['Start here', 'Money', 'Planning', 'Documents', 'Backup and sync', 'Settings and access']
    html_parts = ['<nav id="guide-menu" class="guide-menu" aria-label="User guide"><p class="guide-menu-title"><a href="/guide/">User guide</a></p>']
    for name in sorted(groups, key=lambda g: order.index(g) if g in order else 99):
        html_parts.append(f'<p class="guide-group">{html.escape(name)}</p><ul>')
        for _, url, title in sorted(groups[name]):
            here = ' aria-current="page"' if url == current else ''
            html_parts.append(f'<li><a href="{url}"{here}>{html.escape(title)}</a></li>')
        html_parts.append('</ul>')
    html_parts.append('</nav>')
    return ''.join(html_parts)


def render(url, meta, body_md, pages):
    toc = []
    body = markdown(body_md, toc)
    is_guide = url.startswith('/guide/') and url != '/guide/'
    if is_guide and len(toc) > 2:
        items = ''.join(f'<li><a href="#{a}">{t}</a></li>' for a, t in toc)
        nav_toc = f'<nav class="toc" aria-label="On this page"><p>On this page</p><ol>{items}</ol></nav>'
        cut = body.find('</h1>')
        body = body[:cut + 5] + '\n' + nav_toc + body[cut + 5:] if cut >= 0 else nav_toc + body
    if is_guide:
        body = '<p class="guide-jump"><a href="#guide-menu">All guides ↓</a></p>\n' + body
    if is_guide or url == '/guide/':
        body = f'<div class="guide-layout">{guide_menu(pages, url)}<div class="guide-body">{body}</div></div>'
    nav_key = meta.get('nav', '')
    current = ' aria-current="page"'
    nav = ''.join(f'<li><a href="{u}"{current if k == nav_key else ""}>{t}</a></li>' for u, t, k in NAV)
    title = meta['title'] + ('' if url == '/' else ' · Qash Compass')
    if url == '/':
        title = meta['title']
    canonical = SITE['site']['base_url'].rstrip('/') + (url if not url.endswith('404.html') else '/')
    page = LAYOUT
    replacements = {
        '%TITLE%': html.escape(title), '%DESCRIPTION%': html.escape(meta.get('description', '')),
        '%CANONICAL%': canonical, '%NAV%': nav, '%BODY%': body, '%BODYCLASS%': meta.get('class', ''),
        '%ROBOTS%': 'noindex' if url.endswith('404.html') else 'index,follow',
        '%YEAR%': str(date.today().year), '%VERSION%': SITE['site']['asset_version'],
    }
    for key, value in replacements.items():
        page = page.replace(key, value)
    return fill(page)


def search_index(pages):
    """Guide search: title, headings and the first words of every section, for site.js."""
    entries = []
    for url, meta, text in pages:
        if not url.startswith('/guide/'):
            continue
        sections = re.split(r'\n(?=## )', '\n' + text)
        for section in sections:
            heading = re.match(r'\s*## (.*)', section)
            anchor = ''
            if heading:
                h = re.sub(r'\s*\{#[a-z0-9-]+\}$', '', heading.group(1))
                m = re.search(r'\{#([a-z0-9-]+)\}', heading.group(1))
                anchor = '#' + (m.group(1) if m else slug(h))
            plain = re.sub(r'<[^>]+>|[*`>#|\[\]]|\(/[^)]*\)|!\([^)]*\)', ' ', section)
            plain = ' '.join(plain.split())
            entries.append({'u': url + anchor, 't': meta['title'] + (' · ' + h if heading else ''),
                            'x': plain[:600]})
    return entries


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(STATIC, OUT)
    pages = []
    for path in sorted(CONTENT.rglob('*.md')):
        meta, text = read_page(path)
        pages.append((url_of(path), meta, text))
    for url, meta, text in pages:
        target = out_file(url)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(render(url, meta, text, pages), encoding='utf-8')
    (OUT / 'search-index.json').write_text(json.dumps(search_index(pages), separators=(',', ':')), encoding='utf-8')
    base = SITE['site']['base_url'].rstrip('/')
    today = date.today().isoformat()
    urls = ''.join(f'<url><loc>{base}{u}</loc><lastmod>{today}</lastmod></url>'
                   for u, m, _ in pages if not u.endswith('.html'))
    (OUT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/'
                                     f'schemas/sitemap/0.9">{urls}</urlset>\n', encoding='utf-8')
    robots = ('User-agent: *\nDisallow: /\n' if SITE['site'].get('block_indexing')
              else f'User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n')
    (OUT / 'robots.txt').write_text(robots, encoding='utf-8')
    print(f'Built {len(pages)} pages into {OUT}')


def serve(port=8080):
    import functools
    import http.server

    class Handler(http.server.SimpleHTTPRequestHandler):
        def send_error(self, code, message=None, explain=None):  # Like Cloudflare Pages: 404.html.
            if code == 404 and (OUT / '404.html').exists():
                body = (OUT / '404.html').read_bytes()
                self.send_response(404)
                self.send_header('Content-Type', 'text/html; charset=utf-8')
                self.send_header('Content-Length', str(len(body)))
                self.end_headers()
                self.wfile.write(body)
                return
            super().send_error(code, message, explain)

    handler = functools.partial(Handler, directory=str(OUT))
    print(f'Preview: http://localhost:{port}/  (Ctrl+C to stop)')
    http.server.ThreadingHTTPServer(('127.0.0.1', port), handler).serve_forever()


if __name__ == '__main__':
    build()
    if '--serve' in sys.argv:
        serve()
