---
title: Backups and restoring
description: Make a full Qash Compass backup with an optional password, keep it safe, and restore it on the same or a new device.
nav: guide
group: Backup and sync
order: 80
---
# Backups and restoring

## What it does

A **full backup** is one file with your whole book: records, wallets, loans, plans, settings and stored receipts (on Android, kept receipt photos if you include them). You can protect it with a password. **Restoring** replaces the book on the device with the backup; a recovery copy of the current book is kept first.

## When it is useful

Regularly, and always before moving to a new computer or phone, before reinstalling, or before a big change. Keep a copy somewhere other than the device itself, such as a USB drive or your own cloud storage.

## Steps on Windows

1. Open **Settings & backup** (3.3) or **Backup & transfer** (3.4 preview).
2. Choose **Create full backup…**, choose where to save it, and optionally type a password. <span class="badge badge-preview">Preview</span> In 3.4 a file name with the date and time is suggested.
3. To restore, choose **Restore a backup…**, pick the file and type its password if it has one. You see what the backup contains before anything is replaced.

## Steps on Android

1. Open the menu and choose **Backup & transfer**, then **Back up this device…**.
2. Choose a password, tick **Include receipt photos** if you want them, and tap **Export backup…**. Choose where to save it (for example Google Drive or Downloads). A file name is suggested.
3. To restore, choose **Restore a backup…**, then **Choose a backup file…**, type the password, check the summary, and tap **Replace my data**.

## Example

Before buying a new laptop, create a full backup with a password on a USB drive. On the new laptop, install Qash Compass from the Microsoft Store, open it, choose **Restore a backup…** (on a new 3.4 book also **Restore a backup instead…** in the welcome), and your records, receipts and settings are back.

## Common mistakes and limitations

- **A forgotten password cannot be recovered.** Without it, nobody can open the backup, including Qash Compass. Write it down somewhere safe.
- **Restoring replaces everything** on that device; it does not merge. To combine a phone and a computer, use a [transfer file](/guide/transfer-files/) or [Wi-Fi sync](/guide/wifi-sync/).
- **A backup on the same disk** is lost with the device. Keep a copy elsewhere.
- Wi-Fi pairings and the app lock are not part of a backup: pair again after restoring.
- Restoring an older backup does not reset the free evaluation.

## Windows and Android differences

- Windows backups include all stored receipts and documents. Android backups include receipt photos only if you tick **Include receipt photos**.
- A Windows backup restores on Windows and an Android backup on Android. To move records between them, use a transfer file.
- Uninstalling Qash Compass for Windows keeps your data folder; on Android, uninstalling or clearing the app's data deletes the book on the phone, so back up first.
