# Launch wording (not published; use only when each release is actually live)

The site's availability text comes from `site.json`. Until a release is public, keep the current
"preview" and "in testing" wording. When it is live, change only what is true on that day.

## When Windows 3.4.1 is public in the Microsoft Store

`site.json` → `windows`:

```json
"public_version": "3.4.1",
"public_status": "Available in the Microsoft Store"
```

Do not empty `preview_version`, `preview_status` or `preview_short` while pages still use them
(`index.md`, `features.md`, `help.md`, `privacy.md`, the guides): first remove or reword those
preview sentences, then the fields. Then (README "Updating with a new app release"): move the 3.4.1 and 3.4.0 notes in
`content/whats-new.md` from "Preview announcements" to "Released", remove the Preview badges from
the guides and features that are now public, and retitle the screenshot sets.

Announcement (What's new, Released):

> **Windows 3.4.1** is available in the Microsoft Store. It works with Qash Compass for Android
> through Wi-Fi sync on your own network, adds more wallet kinds and your own custom kinds, and makes
> the loan form say Lender or Borrower and Money received in or paid from as you choose. The
> Microsoft Store updates Qash Compass for you and keeps your records.

## When Android 1.1.1 is on Google Play (production, not a test track)

Only after the production release is live and you have opened its Play listing yourself:

```json
"android": {
  "version": "1.1.1",
  "status": "Available on Google Play.",
  "play_url": "https://play.google.com/store/apps/details?id=com.vantagedatamedia.qashcompass",
  "short": "available on Google Play"
}
```

`play_url` is not used by any page yet (checked 23 Nov): filling it in adds no button by itself.
Add the link where Android is described (`content/index.md` card, `content/help.md` "Is there an
Android app?"), for example `[Get it on Google Play]({{ android.play_url }})`, and remove "There is
no download link yet". Check the URL opens the listing (signed out too) before publishing the site. If you link a
**testing** track instead (closed testing opt-in page), label it on the page as
"Testing version (Google Play closed test): join as a tester", never as "Download".

Announcement:

> **Qash Compass for Android 1.1.1** is on Google Play. Scan receipts, keep your wallets and loans,
> and sync with Qash Compass for Windows on your own Wi-Fi.

Do not add review scores, download counts or "best" claims.
