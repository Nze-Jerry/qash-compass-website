# Open items for the owner (not published)

Facts the website needs that could not be verified from the projects. Nothing here was invented on
the site; where a fact is missing, the site says less instead. Updated 25 November 2026.

1. ~~Microsoft Store web listing URL~~: done, https://apps.microsoft.com/detail/9PB5BHDLNRMC
   (product 9PB5BHDLNRMC, publisher Vantage Data Media, package family
   `VantageDataMedia.QashCompass_b71eyvwx2aw9p`; Microsoft's public catalogue lists package 3.4.1.0,
   last updated 25 Nov 2026 15:59 UTC).
2. ~~Windows add-ons~~: **confirmed 26 Nov 2026.** Annual access and Lifetime access are both live for
   Windows 3.4.1: the owner's Paid access screen shows "Annual access $19.99 per year" and "Lifetime access
   $44.99 once", both purchase buttons, and "Checked with the Microsoft Store just now". (Microsoft's
   public add-on list shows only the lifetime add-on; subscriptions are not listed there.) The site names
   both plans and lists no prices: the app shows each visitor's local price. **Duo stays pending** and is
   not mentioned on the site (the checker fails if "Duo" or an exact price appears).
   Separate Partner Center task (not done here): the lifetime add-on's public title is
   "qashcompasswindowslifetime" and its description says "Pro access"; "Lifetime access" would match.
3. **Microsoft Store listing privacy URL** https://nze-jerry.github.io/qash-compass-privacy/ works (HTTP
   200) but **does not agree** with this site's policy or the current apps. It is dated 16 Nov 2026 and
   says there is no sync between devices, that the Android app has no internet permission and asks for no
   camera permission, and names "Settings & backup" on Windows. Windows 3.4.1 and Android 1.1.2 have Wi-Fi
   sync and transfer files, Android has the internet and camera permissions, and Windows 3.4.1 uses
   Settings and Backup & transfer. That page is a separate GitHub Pages site and was not changed. Update it
   to match https://qash-compass.pages.dev/privacy/ (or replace it with a link there) as soon as possible.
4. **Publisher details for the privacy policy.** Only "Vantage Data Media" and
   vantagedatamedia@gmail.com are verified. A legal name, postal address, country of
   establishment and governing law are not on the site; some laws require them.
5. **Privacy policy effective date** is the first publication date (22 November 2026 in `site.json`);
   "last updated" is 25 November 2026 (version wording only; no change in how data is handled). Have the
   policy reviewed by someone qualified; it is a code-based description, not legal advice.
6. **Google Play Data safety** answer for local Wi-Fi sync (whether Google counts it as
   "collected") is still open; the website does not claim either way.
7. **Android closed testing link.** No link meant for website visitors exists (closed-test links work only
   for invited testers), so the site shows no "Join closed testing" button. If you open a test to the
   public, put its link in `android.join_url` and add the button.
8. **Android prices** (Google Play: US$19.99/year, US$44.99 lifetime, as set by the owner) are not on the
   site while Android is in closed testing.
9. **Screenshots** are from the release code running on a computer, not from Store- or Play-installed
   copies (see `..\Store_Assets\Windows\3.4.1\Website-screens\NOTES.md` and
   `..\Store_Assets\Android\1.1.2\Website-screens\NOTES.md`).
10. App issues seen while capturing (not changed in the apps): Android shows some info and mark glyphs as
    boxes or plain circles on some fonts; Android "Set up your balances" shows an empty box before
    "Cash Wallet" on a Galaxy Z Flip5.
