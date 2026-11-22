---
title: Wi-Fi sync and pairing
description: Pair your phone with your computer by QR code or a 10-character code, sync directly on your own Wi-Fi, and forget a device.
nav: guide
group: Backup and sync
order: 90
---
# Wi-Fi sync and pairing <span class="badge badge-preview">Preview</span>

> **Preview:** Wi-Fi sync is in Windows {{ windows.preview_version }} ({{ windows.preview_short }}) and Android {{ android.version }} (in testing). It is not in Windows {{ windows.public_version }}.

## What it does

Wi-Fi sync does the same merge as a [transfer file](/guide/transfer-files/), directly between your phone and your computer on the same Wi-Fi network. The two devices are **paired** once; after that, each sync is encrypted with a key only those two devices have. Nothing goes through the internet, a server or an account. The phone waits for the computer only while its Wi-Fi sync screen is open.

## When it is useful

At home or at work, when both devices are on the same Wi-Fi and you want them to match without moving files.

## Pair by QR code

1. **Computer:** open **Backup & transfer**, choose **Wi-Fi sync…**, then **Pair by QR code…**. A QR code and the same code as text (for example `ABCDE-FGHJK`) appear. The code works once, for 5 minutes.
2. **Phone:** open **Backup & transfer**, **Open Wi-Fi sync**, and tap **Scan the computer's code**. Allow the camera the first time it is asked, and point the phone at the code. It is recognised by itself.
3. **Phone:** confirm that you want to pair with that computer.
4. **Computer:** choose **Find my phone**, then confirm the phone's name.

If you prefer not to allow the camera, tap **Type the computer's code instead** and type the 10 characters (small letters, spaces and a missing dash are fine).

## Pair by typing a code from the phone

1. **Phone:** in Wi-Fi sync, tap **Pair a computer**. The phone shows its address and a 10-character code, valid for 5 minutes and 3 attempts.
2. **Computer:** in **Wi-Fi sync…**, enter the phone's address and the code and choose **Pair**.

## Sync

1. **Phone:** open Wi-Fi sync and tap **Wait for my computer to sync**. Keep the screen open.
2. **Computer:** in **Wi-Fi sync…**, choose the phone and **Sync now**. Check the preview of what will change on both devices, then confirm.
3. Both devices show what was added, updated and held for review.

## Forget a device

On the computer, choose the phone and **Forget this phone**; on the phone, forget the computer in Wi-Fi sync. A forgotten device can no longer connect; pair again with a new code if you need to.

## Example

Your laptop and phone are on your home Wi-Fi. You pair them once by scanning the QR code. Each Sunday you open Wi-Fi sync on the phone, choose **Sync now** on the laptop, check the preview (for example "3 to add, 1 to update") and confirm. Both books now match.

## Common mistakes and limitations

- **Both devices must be on the same network.** Guest or public Wi-Fi often keeps devices apart; use a transfer file there.
- **The phone's Wi-Fi sync screen must stay open** while the computer looks for it.
- **A code works once, for 5 minutes.** After 3 wrong tries it stops working: show a new one.
- **Pair again after restoring a backup** or after updating from a test version: pairings are not kept in backups.
- **Only pair devices you own.** The code is a one-time secret; do not share it or a photo of the QR code.
- Several phones can be paired with one computer; each is listed with its last sync, and **Sync now** and **Forget this phone** act on the phone you choose.

## Windows and Android differences

- The computer starts every sync and connects to the phone; the phone only waits while its screen is open. Windows does not open any network port, so Windows Firewall does not ask anything.
- The live QR scanner uses the phone's camera, asked the first time; receipt photos do not need that permission.
