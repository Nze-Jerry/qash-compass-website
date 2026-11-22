# Open items for the owner (not published)

Facts the website needs that could not be verified from the projects. Nothing here was invented on
the site; where a fact is missing, the site says less instead.

1. **Microsoft Store web listing URL** (Partner Center → the product → Product identity → "URL for
   Windows 10/11", like `https://apps.microsoft.com/detail/9XXXXXXXXXXX`). Until then the download
   button uses `ms-windows-store://pdp/?PFN=VantageDataMedia.QashCompass_b71eyvwx2aw9p` (verified
   from the installed Store package), which opens the Store app on Windows only.
2. **Paid access availability.** The Annual and Lifetime add-ons were unsubmitted at last report.
   The site does not state prices or promise that buying works today. Check before advertising.
3. **Publisher details for the privacy policy.** Only "Vantage Data Media" and
   vantagedatamedia@gmail.com are verified. A legal name, postal address, country of
   establishment and governing law are not on the site; some laws require them.
4. **Privacy policy effective date** is set to the first publication date (22 November 2026 in
   `site.json`). Confirm, and have the policy reviewed by someone qualified; it is a code-based
   description, not legal advice.
5. **Google Play Data safety** answer for local Wi-Fi sync (whether Google counts it as
   "collected") is still open; the website does not claim either way.
6. ~~Cloudflare project name and URL~~: done, https://qash-compass.pages.dev (matches `site.base_url`).
7. **Android screenshots** are from the 1.1.0 (102) test build on an emulator. Replace them with
   captures of the released app when Android is published.
8. App issues seen while capturing (not changed in the apps): Android Budgets shows an empty box for
   the rollover mark; Android Paid access shows "Purchases are not set up…" twice when no licence
   key is set; Android Settings shows "Receipt scan diagnostics (testing)".
