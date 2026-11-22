---
title: Help and FAQ
description: Answers about installing Qash Compass, getting started, backups, restoring, troubleshooting, availability, paid access and support.
nav: help
---
# Help and FAQ

Can't find an answer? Email [{{ publisher.email }}](mailto:{{ publisher.email }}). The [user guide](/guide/) has step-by-step help for every section.

## Installing {#installing}

### Where do I get Qash Compass for Windows?

From the Microsoft Store: open the Store app on your PC and search for **Qash Compass**, or use the [Store link]({{ windows.store_href }}) on a Windows PC. Version {{ windows.public_version }} is available. It needs {{ windows.requirements }}.

### Is there an Android app?

Qash Compass for Android {{ android.version }} is in testing and not yet available on Google Play. This website will link to it when it is released. Please don't install copies of Qash Compass from other sources.

### What is the "preview" version I see mentioned?

Windows {{ windows.preview_version }} is in a private Microsoft Store package flight, awaiting certification. It is not publicly released yet. Features marked <span class="badge badge-preview">Preview</span> on this site belong to it (and to Android {{ android.version }}). When it is released, the Microsoft Store will update Qash Compass for you and keep your records.

### Does updating keep my records?

Yes. Your records are in a data folder that updates do not replace, and before an update changes how data is stored, Qash Compass makes a checked safety copy. Making your own backup before a big update is still a good idea.

## Getting started {#getting-started}

### What should I set up first?

Your currency, then your wallets with their opening balances and dates, then your first records. See [Getting started](/guide/getting-started/).

### Does Qash Compass connect to my bank?

No. You record your income and spending yourself (or import a CSV file you downloaded, on Windows). This keeps your banking details out of the app.

## Backups and restoring {#backups}

### How do I back up?

Windows: **Settings & backup** (3.3) or **Backup & transfer** (3.4 preview), **Create full backup…**. Android: **Backup & transfer**, **Back up this device…**. Keep a copy off the device. See [Backups](/guide/backups/).

### How do I move to a new computer or phone?

Make a backup on the old device, install Qash Compass on the new one, and choose **Restore a backup…**. For paid access, use **Restore purchases** with the same store account.

### I forgot my backup password.

It cannot be recovered by anyone, including us: the backup is encrypted with it. If you still have the old device, make a new backup with a new password.

### Can I use my Windows backup on Android, or the other way round?

Not directly: a backup restores on the same platform. To combine a phone and a computer, use a [transfer file](/guide/transfer-files/) or [Wi-Fi sync](/guide/wifi-sync/) (both preview).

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

Every new installation includes a free evaluation: {{ pricing.evaluation }}. After that, saving new financial records needs annual or lifetime access, bought in the app through the Microsoft Store or Google Play at the prices the store shows for your country. Everything you already recorded stays available: viewing, editing, deleting, reports, exports, backups and restore.

### I bought access. Why does it ask me to reconnect?

Annual access is confirmed with the store at least every {{ pricing.offline_days }} days. Connect to the internet and open **Paid access**, then **Restore purchases**. Lifetime access works offline once confirmed.

### Does a Windows purchase also unlock Android?

No. Purchases belong to the store account you used: Microsoft Store purchases unlock Windows, Google Play purchases unlock Android.

### How do I cancel a subscription?

In the app, **Paid access**, **Manage subscription** (your Microsoft account or Google Play). You keep annual access until the end of the period already paid.

## Contacting support {#support}

Email [{{ publisher.email }}](mailto:{{ publisher.email }}) with your Windows or Android version (shown in the app), what you were doing, and the exact message if one appeared. Never send us your backup passwords, PINs or full backup files.
