---
title: Transfer files
description: Merge records between Qash Compass on your phone and your computer with a password-protected transfer file you move yourself.
nav: guide
group: Backup and sync
order: 85
---
# Transfer files

> **Preview:** two-way transfer files are in Windows {{ windows.preview_version }} ({{ windows.preview_short }}) and Android {{ android.version }} (in testing). Windows {{ windows.public_version }} can import a one-way backup file from the earlier Android test version: **Settings & backup**, **Import from Android (build 101 file)…**.

## What it does

A transfer file merges two books instead of replacing one. What only one device has is added to the other; edits and deletions travel; nothing is replaced wholesale. Deletions and conflicting changes are held for you to review on each device. The file is protected with a password you choose, and you move it yourself (USB cable, USB drive or your own storage). The app never sends it anywhere.

## When it is useful

When you use Qash Compass on both a phone and a computer, and Wi-Fi sync is not possible (for example on guest Wi-Fi).

## Steps on Android

1. Open **Backup & transfer**, then **Transfer by file…**.
2. Tap **Export a transfer file…**, choose a password, and save the file (a name like `QashCompass-transfer-from-phone-<date>_<time>.qctransfer` is suggested).
3. To bring in a file from Windows, tap **Choose a transfer file…**, type its password, check what will change, and tap **Apply**.

## Steps on Windows (preview)

1. Open **Backup & transfer**.
2. To bring in the phone's file, choose **Import a transfer file…**, pick the file (any name works), type the password, and check the preview: additions, updates, items to review and files. Then apply.
3. To send this computer's records to the phone, choose **Export a transfer file…** and move the file to the phone.

## Example

You record a few expenses on your phone during the week and some bills on your laptop. On Friday you export a transfer file from the phone, copy it to the laptop with a cable, and import it: the phone's records are added, and nothing on the laptop is lost. Then export from the laptop and import on the phone so both match.

## Common mistakes and limitations

- **Import both ways** if you want both devices to match.
- **Items held for review** (a record deleted on one device, or changed on both) wait until you decide on that device.
- **Windows {{ windows.public_version }}** cannot read transfer files from Android {{ android.version }}. On the phone, **Export for Windows 3.3…** makes a one-way file it can import, with the limits listed when you export.
- Keep transfer files as private as backups: they contain your records.

## Windows and Android differences

- The merge rules are the same on both. Android 1.1 can still make the older one-way file for Windows 3.3.
