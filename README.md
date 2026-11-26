# Qash Compass website

The public website for Qash Compass: home, features, screenshots, user guide, help, what's new and
the privacy policy. A small static site: Markdown pages and one settings file, turned into plain
HTML by `build.py` (Python 3.9+, standard library only). No Node, no framework, no tracking.

This repository holds **only the website**. It must never contain app source code, books,
backups, receipts, pairing secrets, signing material, credentials or internal reports.

## Layout

| Path | What it is |
|---|---|
| `site.json` | **Release versions, availability, links, publisher and privacy dates.** Change this first at every release. |
| `content/*.md` | Pages: `index` (home), `features`, `screenshots`, `help`, `whats-new`, `privacy`, `404`. |
| `content/guide/*.md` | One user guide per app section. The header's `group` and `order` place it in the guide menu. |
| `templates/layout.html` | The page frame: header, menu, footer, enlarged-picture view. |
| `static/` | Copied as is: `css/site.css`, `js/site.js`, `img/`, `favicon.ico`, `_headers` (Cloudflare headers). |
| `build.py` | Builds `dist/` (the only folder that is deployed), the sitemap, robots.txt and the search index. |
| `tools/prepare_images.py` | Makes the web images from the original captures (needs Pillow; run locally). |
| `tools/check_site.py` | Browser checks of the built site (needs Playwright in `.venv-tools`; uses the installed Edge). |
| `tools/check_live.py` | Checks the published site (pages, links, images, 404, headers, nothing private served). |
| `docs/OPEN_ITEMS.md` | Facts still needed from the owner. |

## Preview locally

```
py -3 build.py --serve
```

Then open http://localhost:8080/. Unknown addresses show the 404 page, as on Cloudflare.

## Check before publishing

```
py -3.13 -m venv .venv-tools
.venv-tools\Scripts\pip install playwright==1.49.1
.venv-tools\Scripts\python tools\check_site.py --shots %TEMP%\site-shots
```

It uses the installed Edge. If Edge will not start headless, set `QASH_CHECK_CHANNEL=chrome` to use
the installed Google Chrome instead.

It checks every page (status, title, description, one heading, images, console errors), every
internal link, image and anchor, the 404 page, no horizontal scrolling at seven screen sizes from
260 to 1366 px and at 200 % text, the phone menu, keyboard use and focus, the enlarged-picture view,
the guide search, reduced motion, that the privacy page needs no sign-in, that releases and previews
are labelled, and that no private path, email, key, book or backup is in `dist/`.

## Cloudflare Pages settings (Git integration)

| Setting | Value |
|---|---|
| Project name | `qash-compass` (gives `https://qash-compass.pages.dev`; if taken, use the name Cloudflare offers and update `site.base_url` in `site.json`) |
| Production branch | `main` |
| Framework preset | None |
| Build command | `python3 build.py` |
| Build output directory | `dist` |
| Root directory | (empty) |
| Environment variables | none needed (the build uses the Python in Cloudflare's build image; tested with 3.11 and 3.13) |

Live site: https://qash-compass.pages.dev/ (project `qash-compass`, connected 22 Nov 2026). Every push to `main` publishes the site; afterwards run `.venv-tools\Scripts\python tools\check_live.py https://qash-compass.pages.dev`. Pushes to other branches create **preview deployments with
public URLs**: a preview URL or a noindex setting is **not** access protection. Keep drafts that are
not ready for the public out of this repository, or protect previews with Cloudflare Access.

## Updating with a new app release

1. **Release status** (`site.json`): `windows.version`, `status`, `store_web_url` (the Store listing,
   https://apps.microsoft.com/detail/9PB5BHDLNRMC); `android.version`, `label`, `status`, `short`, and
   `join_url` (a closed-testing link meant for the public; leave it empty otherwise, and no button is
   shown). Never put Google Play review instructions or a reviewer pass on this site.
   When Android is released, add its Google Play link, change the labels, and remove the closed-testing
   wording from the guides, features and what's new.
2. **Guides** (`content/guide/*.md`): each has the same sections. Use the app's exact screen
   names and button labels, and keep Windows and Android steps separate.
3. **Screenshots:** capture the app with invented sample data (never real records), put the
   originals in `..\Store_Assets\...\original-captures`, add the folder to `SETS` in
   `tools/prepare_images.py`, run it, then add the pictures with captions and alt text to
   `content/screenshots.md`. Label each set with its version and how it was captured.
4. **Privacy policy** (`content/privacy.md`): update it **before** a release that changes how
   information is handled; then change `privacy.effective_date` and `last_updated` in `site.json`.
   The policy was written from the code and release configuration; it has not had legal review.
5. Bump `site.asset_version` when `site.css` or `site.js` change (cache busting).
6. Build, run the checks, commit, push to `main`.
