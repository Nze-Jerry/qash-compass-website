---
title: Privacy policy
description: How Qash Compass for Windows and Android handles your information: records stored on your device, optional local sync, what each Android permission is used for, store purchases, and this website.
nav: privacy
---
# Privacy policy

<p class="small">Effective {{ privacy.effective_date }} · Last updated {{ privacy.last_updated }} · Applies to Qash Compass for Windows, Qash Compass for Android and this website.</p>

Qash Compass is a personal money book made by {{ publisher.name }} ("we", "us"). This policy explains what happens to your information when you use the Qash Compass apps and this website.

**Versions.** This policy covers Windows {{ windows.version }}, available in the Microsoft Store, and Android {{ android.version }}, {{ android.short }}. Windows comes in two editions: the **Microsoft Store edition**, with a free evaluation and paid access, and an earlier **installer edition**, provided directly, with no purchases or licence checks.

<div class="ledger">
<p><strong>In short</strong></p>
<ul>
<li>Your records and receipts are stored on your own device. The apps do not upload them to us or to anyone else.</li>
<li>There is no Qash Compass account, no advertising, and no analytics or tracking software in the apps or on this website.</li>
<li>Files leave your device when you choose: a backup, a report or a transfer file saved where you decide.</li>
<li>Optional sync between your own phone and computer happens directly on your local Wi-Fi or by a transfer file you move yourself. It never goes through the internet or through us.</li>
<li>Having a permission is not the same as sending data. The Android app holds the internet permission only because Android requires it for any connection, including local Wi-Fi sync; it never connects to the internet itself. The camera is used only when you scan a pairing code or take a receipt photo, and pictures are read on the phone.</li>
<li>Buying and checking paid access goes through the Microsoft Store or Google Play and needs the internet. We never see your payment card details.</li>
</ul>
</div>

## 1. App data stored on your device {#on-device}

Everything you enter is stored on the device where you enter it: income, expenses, wallets (and the wallet kinds you name yourself), cards, loans, payments, bills, budgets, goals, notes, categories, settings and receipt details.

- **Windows, Microsoft Store edition:** in the data folder `%USERPROFILE%\QashCompass`. **Installer edition:** `%LOCALAPPDATA%\QashCompass`. The folder holds your database, stored receipt files, safety copies made before updates, the licence folder (evaluation and purchase status) and an error log. It is protected by your Windows user account; the app does not encrypt the database, so protect your Windows account with a password.
- **Android:** in the app's private storage, which other apps cannot read. Android's automatic cloud backup is turned off for the app. An optional PIN lock hides the app's screens; it does not encrypt the database. The PIN is stored only as a salted hash and is not included in backups.
- **Offline use.** Recording, editing, reports, budgets, planning and receipt reading work without an internet connection. Buying and restoring paid access need one (section 6).

## 2. Receipt processing and camera permissions {#receipts}

- **Windows:** you choose image or PDF files on your computer. The app stores a copy and does not change your file. Receipt text is read on your computer by the text recognition built into Windows; the app does not upload the file.
- **Android:** to scan a receipt you choose **Take photo** (your camera app takes the picture) or **Choose photo** (Android's file chooser); the app receives only that image and does not ask for photo-library or storage permissions. The text is read on the phone by Google ML Kit text recognition, which is built into the app; its usage-statistics uploader is switched off in the app. If you choose to keep the photo, a copy is stored in the app's private storage.
- **Camera permission (Android):** asked the first time you open the QR code scanner to pair with a computer, or the first time you choose **Take photo** for a receipt (Android requires an app that holds the camera permission to have it granted before it can open the camera app). The scanner's live picture is read on the phone to find the pairing code; no frame is stored or sent. If you refuse, you can type the pairing code and use **Choose photo** for receipts instead.
- On both platforms you review what was read before anything is saved.

## 3. Backups and files you share {#backups}

The apps never create a copy outside your device on their own. Each of these happens only when you start it, and the file goes only where you choose.

- **Backups.** Android backups are encrypted with a password you choose (AES-256-GCM, key derived by PBKDF2-SHA256) and can include kept receipt photos. Windows backups include your records, settings and stored receipt files; you choose whether to protect each with a password. **A Windows backup without a password is not encrypted**: anyone who can open the file can read it. We recommend a password for any backup that leaves your computer. We cannot open your encrypted backups or recover a forgotten password.
- **Reports and exports.** Windows can save reports as PDF or CSV files; these are not encrypted.
- **Imports.** Windows can read a CSV file you choose and add its rows; the file stays on your computer.
- **Transfer files**: a password-protected file (AES-256-GCM) holding the records, receipt photos and documents of the book it came from, which you move yourself between your phone and computer. App settings such as the app lock are never included.
- **Your choice of storage.** If you save a file to a cloud folder or app, that service stores it under its own terms.

## 4. Optional local Wi-Fi discovery, pairing and sync {#wifi}

Wi-Fi sync is in Windows {{ windows.version }} and Android {{ android.version }}. It is optional and runs only when you start it.

- **Discovery.** The phone waits for the computer only while its Wi-Fi sync screen is open, and accepts connections only from local network addresses. To find the phone, the computer briefly tries the addresses of its own local network on one port. There is no broadcast to other networks, no server and no account. The computer connects out to the phone; it does not listen for connections, so Windows Firewall is not asked to allow anything.
- **Pairing.** You scan a QR code shown by the computer, or type a 10-character code. The code works once and for 5 minutes. The QR code holds only that one-time code and the computer's name: no records, no address and no lasting key. After pairing, the phone creates a random key that both devices keep, and every sync is encrypted (TLS) with it.
- **Keys.** The pairing key is stored on each device (on Windows also protected by Windows for your user account) and is never included in backup files. You can forget a paired device at any time; it can then no longer connect.
- **Sync.** A sync exchanges, between your two devices only, the records, receipt photos and documents one has and the other lacks, and changes made since the last sync. Nothing goes through the internet or through us.
- **Internet permission (Android).** Android requires its internet permission for any network connection, including one inside your home. Qash Compass for Android uses it only for Wi-Fi sync with your own paired computer; Google Play uses its own connection for purchases.

## 5. Device permissions, and what they are not used for {#permissions}

A permission lets the app use a part of your device. It does not mean the app sends anything anywhere: the sections above say exactly where your information goes.

**Android {{ android.version }}** asks for these permissions:

- **Internet** (`INTERNET`): Android requires it for any network connection, even one inside your home. Qash Compass uses it only for Wi-Fi sync with your own paired computer on your local network; the app accepts and makes connections only to local network addresses and never connects to the internet. Google Play's purchase checks run through the Google Play app's own connection.
- **Network state** (`ACCESS_NETWORK_STATE`): to know whether a network is available, for example before checking a purchase. It does not give internet access.
- **Camera** (`CAMERA`): for the pairing-code scanner and **Take photo** for receipts, as described in section 2. It is optional: the camera is not required to install or use the app.
- **Notifications** (`POST_NOTIFICATIONS`): asked only if you turn on reminders. Reminders are scheduled on the phone.
- **Run at start-up** (`RECEIVE_BOOT_COMPLETED`): to put your reminders back after the phone restarts.
- **Google Play billing** (`com.android.vending.BILLING`): to buy and check Annual access and Lifetime access through Google Play.

The Android app does not use your location, contacts, microphone, photo library, advertising ID or device identifiers. Google ML Kit, which reads receipts and pairing codes on the phone, is built into the app with its usage-statistics upload removed.

**Windows {{ windows.version }}** asks for no permissions beyond running as a normal desktop program. It uses the files you choose and its own data folder, and does not use your location, contacts, camera, microphone or any advertising identifier. Its only network activity is the Microsoft Store's purchase and licence checks (made through Windows) and, if you use it, Wi-Fi sync with your own phone on your local network. **Manage subscription** opens your Microsoft account page in your web browser.

## 6. Store purchasing, licensing and related network activity {#purchases}

- **Free evaluation.** The app counts the financial records you have saved and when you saved the first one ({{ pricing.evaluation }}). The count is stored only on your device (and in your book, so it travels with backups). It is not sent to us.
- **Payment.** Annual access (a subscription) and Lifetime access (a one-time purchase) are bought through the Microsoft Store or Google Play, under their terms. We never receive your card or other payment details.
- **Licence checks.** To unlock paid access, the app asks Windows or the Google Play app on your device which Qash Compass products your account owns, and their current prices. On Windows this happens shortly after start, when you open Paid access, after a purchase and when you choose Restore purchases. The app also asks the system whether the device has internet access and reads only that status. It sends nothing from your records or receipts. The answer (for example which products are active, an annual period's end date, when it was last checked; on Android, Google Play's signed purchase confirmation) is stored on your device, is not included in backups, and is not sent to us.
- **Offline.** Lifetime access keeps working offline once confirmed. Annual access needs a confirmation from the store at least every {{ pricing.offline_days }} days; after that the app asks you to reconnect before saving new records, and everything else keeps working. A temporary connection problem is never treated as an expiry.
- **The stores.** Installing, updating, purchases and purchase checks are handled by Windows and the Microsoft Store using your Microsoft account, or by Google Play using your Google account, under the [Microsoft Privacy Statement](https://privacy.microsoft.com/privacystatement) and the [Google Privacy Policy](https://policies.google.com/privacy). The stores therefore know that your account installed Qash Compass and which products it owns.
- **Installer edition (Windows).** Contains no purchases or licence checks and does not contact the Microsoft Store.

## 7. What we receive {#what-we-receive}

The apps send us nothing automatically. We receive personal information only when:

- **You email us.** We receive your email address and what you include, such as a problem report you copied from the app. We use it only to reply and help you.
- **You buy through a store.** Microsoft (Partner Center) and Google (Play Console) give us order and transaction information for accounting, refunds and support.
- **Store reports.** The stores may show us reports about installations and, depending on your device's diagnostic settings, app crashes. These come from the store, not from the apps, and do not include your records or receipts.

We keep emails only as long as needed to help you or as long as the law requires, and delete them sooner if you ask.

## 8. Problem reports {#problem-reports}

- **Android:** if the app closes unexpectedly, it keeps a short technical note on the phone. Receipt-scan diagnostic reports are kept on the phone and can be deleted in Settings.
- **Windows:** unexpected errors are written to `error_log.txt` in the data folder.

These leave your device only if you copy them and send them to us yourself.

## 9. This website {#website}

- **Hosting.** This website is hosted on Cloudflare Pages. To deliver the pages and protect the service, Cloudflare processes technical information about each request, such as your IP address, browser type and the page requested, under the [Cloudflare Privacy Policy](https://www.cloudflare.com/privacypolicy/). Cloudflare may keep such information in its logs and may show us aggregate statistics about requests.
- **What we add.** We have not added analytics, advertising, tracking, cookies, embedded videos, chat widgets or third-party fonts or scripts. The guide search runs in your browser on a small index downloaded from this site; what you type is not sent anywhere.
- **Links.** Links to the Microsoft Store, Google, Microsoft or Cloudflare take you to their sites, under their own policies. An email link opens your own email program.

## 10. Sharing and selling {#sharing}

We do not sell, rent or share your personal information, and we do not use it for advertising. We do not receive your records or receipts, so we cannot share them.

## 11. Uninstalling, deleting and recovering data {#deleting}

Because we do not hold your records, we cannot delete, export or recover them for you.

- **Windows:** uninstalling removes the program but keeps your data folder, so reinstalling finds your records again. To delete everything, uninstall, then delete the data folder named in section 1 (this also deletes safety copies, the error log and licence information). Make a backup first if you might need your records.
- **Android:** clearing the app's storage, or uninstalling, deletes your records, kept receipt photos, the evaluation count and stored purchase confirmation from the phone.
- **Recovering:** install the app again and restore a backup (Windows: **Restore a backup…**; Android: **Backup & transfer**, **Restore a backup…**). To unlock paid access again, use **Restore purchases**; restoring a backup does not restore purchases.
- **Backups and exports** stay wherever you saved them until you delete them. Uninstalling does not cancel a subscription: turn off renewal in your Microsoft account or Google Play.

## 12. Children {#children}

Qash Compass is not directed at children, and we do not knowingly collect personal information from children.

## 13. Your choices and rights {#rights}

Depending on where you live, you may have the right to ask what personal information we hold about you and to have it corrected or deleted. In practice, the only personal information we may hold is your emails to us and store order information. Contact us at the address below; we will respond within the time the law requires. You may also complain to your local data protection authority.

## 14. Changes to this policy {#changes}

If the way the apps or this website handle information changes, for example a new feature that sends data off your device, we will update this policy before that version is released and change the dates at the top of this page.

## 15. Contact {#contact}

{{ publisher.name }} · Support and privacy: [{{ publisher.email }}](mailto:{{ publisher.email }})

Qash Compass is a personal record-keeping tool. It does not connect to your bank, does not move money and does not give financial advice. {{ publisher.copyright }}
