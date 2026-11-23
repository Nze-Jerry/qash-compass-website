---
title: Features
description: What Qash Compass does on Windows and Android: records, wallets, loans, budgets, bills, savings, Today's Compass, receipts, reports, backups and optional Wi-Fi sync.
nav: features
---
# Features

Qash Compass is one money book with two apps. **Windows {{ windows.public_version }} is available now.** Features marked <span class="badge badge-preview">Preview</span> are in Windows {{ windows.preview_version }} ({{ windows.preview_short }}) and in Android {{ android.version }}, which is in testing and not on Google Play yet. Preview details can still change before release.

## At a glance {#compare}

| Feature | Windows {{ windows.public_version }} (available) | Windows {{ windows.preview_version }} (preview) | Android {{ android.version }} (in testing) |
| --- | --- | --- | --- |
| Income and expense records, splits, refunds, merchant and tags | Yes | Yes | Yes (splits: Windows only) |
| Wallets: cash, bank, mobile money | Yes | Yes | Yes |
| More wallet kinds (savings account, e-wallet, SACCO, group / chama savings) and your own custom kinds | No | Yes | Yes |
| Credit cards with limit, statement and due day | No | Yes | Yes |
| Loans, repayments and repayment plans | Yes | Yes, plus loans already running | Yes, plus loans already running |
| Budgets with rollover | Yes | Yes | Yes |
| Bills, savings goals, planned purchases, until payday | Yes | Yes | Yes |
| Today's Compass and calendar | Yes | Yes, 30 days ahead with each day's schedule | Yes |
| Tasks, notes and shopping lists | Yes (Notebook) | Yes (Notebook) | Yes (To-Do) |
| Receipts: import and read the text on the device | Yes (files: photos and PDFs) | Yes, shop goes into Merchant | Yes (camera or a photo) |
| Reports, PDF and CSV export | Yes | Yes, plus Monthly review | Reports and statements |
| Full backups with an optional password | Yes | Yes, with suggested file names | Yes, optionally with receipt photos |
| Transfer between phone and computer | One way: import an Android build 101 backup | Two-way transfer file | Two-way transfer file |
| Wi-Fi sync with QR pairing | No | Yes | Yes, with a live QR scanner |
| App lock (PIN) | No | No | Yes |

## Records

Every income and expense is a record with a date, amount, category, wallet and optional description, merchant and tags. On Windows one payment can be split across several categories (for example a supermarket bill that was partly groceries and partly household items). A refund is linked to the purchase it reverses, so it lowers spending instead of looking like income.

*Example:* you pay USD 124.50 at a home store, 84.50 for a lamp and 40.00 for food. One split record puts each part in its own category, and when you return the lamp, the refund reduces "Shopping" for that month.

## Wallets and credit cards

A wallet is where money is held: cash, a bank or savings account, mobile money, an e-wallet, a credit card, a SACCO or a group / chama pot, or a kind you name yourself <span class="badge badge-preview">Preview</span>. Each starts with an opening balance on a date, and its balance follows from the records and transfers since. Transfers between wallets are neither income nor spending, and a transfer fee is recorded as an expense.

<span class="badge badge-preview">Preview</span> Credit cards are wallets that hold money you owe. Spending on the card raises what you owe; a payment from your bank lowers it. The card keeps its limit, statement day and due day, and the Dashboard shows "Owed on credit cards" separately from your own money.

## Loans

Money you borrow or lend is a loan, not income or spending. Repayments lower the outstanding balance. A repayment plan works out each instalment's principal and interest from your lender's figures (or a rate), and **Record instalment** saves the principal as a repayment and the interest as its own expense, once. <span class="badge badge-preview">Preview</span> Loans you already owed before you started using the app can be entered with what is still owed, without disturbing your balances. The loan form says **Lender** or **Borrower**, and **Money received in** or **Money paid from**, to match what you choose, and offers your wallets' names as names only.

## Planning: budgets, bills, savings and payday

- **Budgets** set a planned amount per category per month. Unspent money can roll over to the next month.
- **Bills** repeat weekly, monthly or yearly. Marking a bill as paid records the payment.
- **Savings goals** reserve money in a wallet without moving it, so "Until payday" does not count it as spendable.
- **Planned purchases** list what you intend to buy, and when.
- **Until payday** estimates what is left before your next payday: spendable balances, minus money reserved for goals and bills due before then. It is an estimate, not a promise; expected income is not counted.

## Today's Compass and calendar

Today's Compass shows what needs attention: bills due, loan instalments, tasks and planned purchases. The calendar marks money recorded on each day and what is due. <span class="badge badge-preview">Preview</span> On Windows 3.4 the list covers overdue items, today and the next 30 days, and choosing a day shows both what is scheduled and what was recorded. Scheduled amounts are plans; they are not counted as spending until you record them.

## Receipts

Keep receipt photos and PDFs with your records. On Windows, files are imported into the Receipt Library and the text is read on your computer by Windows' own text recognition (it needs a Windows language pack, usually already installed). On Android, **Scan a receipt** takes a photo with your camera app or uses one you choose, and reads it on the phone. In both, the total, date and shop are suggested and you check them before anything is saved. The original file is never changed.

<span class="badge badge-preview">Preview</span> The shop name now goes into Merchant, totals are told apart from subtotals, tax and change, and when no currency is printed, your book's currency is used and shown so you can change it.

## Reports

Reports summarise a day, a week, a month, all time or dates you choose: balances and cash flow, spending and income by category, trends, budget against actual, and comparisons between periods. Windows prints reports to PDF and saves CSV files. There is also a report per wallet and a weekly review. <span class="badge badge-preview">Preview</span> Windows 3.4 adds a Monthly review (the month so far compared with the same days of the month before); the Weekly review moves to Today &amp; calendar.

## Backups and moving between devices

A full backup copies your records, settings and stored receipts into one file, optionally protected with a password you choose. Restoring replaces the current book with the backup (a recovery copy of the current book is kept first). A forgotten backup password cannot be recovered by anyone.

<span class="badge badge-preview">Preview</span> A **transfer file** merges a phone and a computer: what only one device has is added to the other, edits and deletions travel, and conflicts are held for you to review. Windows {{ windows.public_version }} can already import a one-way backup file from the earlier Android test version (build 101).

## Optional Wi-Fi sync <span class="badge badge-preview">Preview</span> {#wifi-sync}

Pair your phone and computer once, by scanning a QR code shown on the computer or typing a 10-character code, then sync directly over your own Wi-Fi. The connection is encrypted and goes nowhere else: no internet, no server, no account. The phone waits for the computer only while its Wi-Fi sync screen is open. If your network keeps devices apart (guest or public Wi-Fi), use a transfer file instead.

## Paid access

Every new installation starts with a free evaluation: {{ pricing.evaluation }}. After that, saving **new** financial records needs annual or lifetime access, bought in the app through the Microsoft Store (Windows) or Google Play (Android). Your existing records, reports, exports, backups and restore always stay available, with or without paid access. Prices are shown by the store for your country. See [Help: paid access](/help/#paid-access).
