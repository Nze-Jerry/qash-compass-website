---
title: Help and FAQ
description: Answers about installing Qash Compass for Windows, the Android closed test, working offline, backups, the free evaluation, paid access and support.
nav: help
---
# Help and FAQ

Can't find an answer? Email [{{ publisher.email }}](mailto:{{ publisher.email }}). The [user guide](/guide/) has step-by-step help for every section.

## Installing {#installing}

### Where do I get Qash Compass for Windows?

From the Microsoft Store: open the [Qash Compass Store listing]({{ windows.store_href }}), or open the Store app on your PC and search for **Qash Compass**. The current version is {{ windows.version }}. It needs {{ windows.requirements }}.

### Is there an Android app?

Android is in closed testing: version {{ android.version }} is being tested on Google Play with invited testers and is not available to the public yet. This website will link to Google Play when it is released. Please don't install copies of Qash Compass from other sources.

### Which Windows version do I have?

The version is shown at the bottom of the sidebar (for example "Version {{ windows.version }}"). The Microsoft Store updates Qash Compass for you; to check now, open the Store's **Downloads** (or **Library**) and choose **Get updates**.

### Does updating keep my records?

Yes. Your records are in a data folder that updates do not replace, and before an update changes how data is stored, Qash Compass makes a checked safety copy. Making your own backup before a big update is still a good idea.

## Working offline and the internet {#offline}

### Does Qash Compass work without the internet?

Yes. Recording, editing, budgets, bills, loans, reports, receipts, backups and restoring all work offline. Receipt text is read on your own computer or phone.

### Where are my records stored?

On your own device. On Windows (Microsoft Store edition) the book is in `%USERPROFILE%\QashCompass` on your computer. On Android it is in the app's private storage on your phone. There is no Qash Compass account or server, and your records are never sent to us. A copy leaves your device only when you make one: a backup, an export, a transfer file, or Wi-Fi sync with your own paired device.

### When does Qash Compass need the internet?

To install and update the app, and for purchases and licensing: buying paid access, **Restore purchases**, and an online check of Annual access with the store at least every {{ pricing.offline_days }} days to keep saving new records. Lifetime access works offline indefinitely once confirmed. Wi-Fi sync uses your own local network, not the internet.

## Getting started {#getting-started}

### What should I set up first?

Your currency, then your wallets with their opening balances and dates, then your first records. See [Getting started](/guide/getting-started/).

### Does Qash Compass connect to my bank?

No. You record your income and spending yourself (or import a CSV file you downloaded, on Windows). This keeps your banking details out of the app.

## Backups and restoring {#backups}

### How do I back up?

Windows: **Backup & transfer**, **Create full backup…**. Android: **Backup & transfer**, **Back up this device…**. Keep a copy off the device. See [Backups](/guide/backups/).

### How do I move to a new computer or phone?

Make a backup on the old device, install Qash Compass on the new one, and choose **Restore a backup…**. For paid access, use **Restore purchases** with the same store account.

### I forgot my backup password.

It cannot be recovered by anyone, including us: the backup is encrypted with it. If you still have the old device, make a new backup with a new password.

### Can I use my Windows backup on Android, or the other way round?

Not directly: a backup restores on the same platform. To combine a phone and a computer, use a [transfer file](/guide/transfer-files/) or [Wi-Fi sync](/guide/wifi-sync/). Both need the Android app, which is in closed testing.

## Troubleshooting {#troubleshooting}

### A balance does not match my bank.

Check the wallet's opening balance and date, look for transfers recorded as income or spending, and use **Reconcile…** on the Wallets page. See [Wallets](/guide/wallets/).

### Receipt text is not read on Windows.

Windows' text recognition needs a language pack (English is usually installed). Without one, receipts are still stored and shown. Check Windows Settings, Time & language, Language & region.

### The app says only one copy can be open.

Qash Compass for Windows runs once at a time. Close the other window (check the taskbar) and try again.

### Qash Compass for Windows does not start.

It shows a message saying why, and never deletes your database. Your data is in `%USERPROFILE%\QashCompass` (Store edition). Email us the message and the file `error_log.txt` from that folder; it contains program details, not your records, but look at it first if you are unsure.

### My phone and computer can't find each other for Wi-Fi sync.

Both must be on the same Wi-Fi network, and the phone's Wi-Fi sync screen must be open. Guest or public Wi-Fi often keeps devices apart: use a transfer file instead. See [Wi-Fi sync](/guide/wifi-sync/).

## Paid access {#paid-access}

### Is Qash Compass free?

Every new installation includes a free evaluation: {{ pricing.evaluation }}. No payment details are asked for and nothing is charged when it ends. After that, saving new financial records needs **Annual access** (a yearly subscription that renews until you cancel it) or **Lifetime access** (a one-time purchase), bought in the app. On Windows {{ windows.version }} both are available in the Microsoft Store; on Android (in closed testing) they go through Google Play. The app shows the price for your country.

### What is the difference offline?

- **Lifetime access** works offline indefinitely after it is bought and confirmed.
- **Annual access** needs an online Microsoft Store check at least every {{ pricing.offline_days }} days to keep saving **new** records. After {{ pricing.offline_days }} days without one, the app asks you to reconnect before saving a new record.
- **Whatever happens**, your existing records, receipts, reports, exports and backups stay available, even if you can't reconnect. A failed or offline check never ends access you have.

### What can I still do after the free evaluation?

Everything except saving **new** financial records (income, expenses, transfers, loans, repayments and bills marked as paid). You can still view, edit and delete what you recorded, use reports and PDF or CSV exports, look at receipts, and make and restore backups. Nothing is locked or deleted. When you try to save a new record, the app explains what is needed and keeps what you typed, so you can save it after buying.

### I bought access. Why does it ask me to reconnect?

Annual access is confirmed with the store at least every {{ pricing.offline_days }} days. Connect to the internet, open **Paid access** (Windows: **Settings**, **Paid access**), then **Restore purchases**. Lifetime access works offline once confirmed. Until you reconnect, only saving new records waits; everything else keeps working.

### Does a Windows purchase also unlock Android?

No. Purchases belong to the store account you used: Microsoft Store purchases unlock Windows, Google Play purchases unlock Android.

### How do I cancel a subscription?

In the app, **Paid access**, **Manage subscription** (your Microsoft account or Google Play). You keep Annual access until the end of the period already paid.

## Contacting support {#support}

Email [{{ publisher.email }}](mailto:{{ publisher.email }}) with your Windows or Android version (shown in the app), what you were doing, and the exact message if one appeared. Never send us your backup passwords, PINs or full backup files.
