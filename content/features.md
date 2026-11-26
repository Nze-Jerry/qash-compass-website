---
title: Features
description: What Qash Compass does today on Windows 3.4.1 (Microsoft Store) and Android 1.1.2 (closed testing): records, wallets, loans, budgets, bills, receipts, reports, backups and local Wi-Fi sync.
nav: features
---
# Features

Qash Compass is one money book with two apps. **Windows {{ windows.version }} is available in the Microsoft Store.** **{{ android.label }}:** version {{ android.version }} is being tested on Google Play with invited testers and is not available to the public yet. Everything on this page is in those versions today; nothing here is a plan for later.

## At a glance {#compare}

| Feature | Windows {{ windows.version }} (available) | Android {{ android.version }} (closed testing) |
| --- | --- | --- |
| Income and expense records, refunds, merchant and tags | Yes | Yes |
| Split one payment across categories | Yes | No |
| Wallets: cash, bank account, savings account, mobile money, e-wallet, credit card, SACCO, group / chama savings | Yes | Yes |
| Your own wallet kinds (Custom kind…) | Yes | Yes |
| Credit cards with limit, statement day and due day | Yes | Yes, plus statement, instalment and cash-advance actions |
| Loans, repayments, repayment plans and loans already running | Yes | Yes |
| Budgets with rollover | Yes | Yes |
| Bills, savings goals, planned purchases, until payday | Yes | Yes |
| Today's Compass and calendar | Yes, overdue items and the next 30 days | Yes |
| Tasks, notes and shopping lists | Yes (Notebook) | Yes (To-Do) |
| Receipts read on the device | Yes: import photos and PDFs | Yes: take a photo or choose one |
| Reports | Yes, with PDF and CSV export and a Monthly review | Yes, with statements |
| Import a bank CSV file | Yes | No |
| Full backups with an optional password | Yes | Yes, optionally with receipt photos |
| Two-way transfer file between phone and computer | Yes | Yes |
| Local Wi-Fi sync, paired by QR code | Yes, shows the QR code | Yes, scans it with the camera |
| App lock (PIN) | No | Yes |

## Records

Every income and expense is a record with a date, amount, category, wallet and optional description, merchant and tags. On Windows one payment can be split across several categories (for example a supermarket bill that was partly groceries and partly household items). A refund is linked to the purchase it reverses, so it lowers spending instead of looking like income.

*Example:* you pay USD 124.50 at a home store, 84.50 for a lamp and 40.00 for food. On Windows, one split record puts each part in its own category, and when you return the lamp, the refund reduces "Shopping" for that month.

## Wallets and credit cards

A wallet is where money is held. Both apps offer the same kinds: **Cash**, **Bank account**, **Savings account**, **Mobile money**, **E-wallet**, **Credit card**, **SACCO** and **Group / Chama savings**, plus **Custom kind…** for a kind you name yourself (for example "Prepaid card"). Each wallet starts with an opening balance on a date, and its balance follows from the records and transfers since. Transfers between wallets are neither income nor spending, and a transfer fee is recorded as an expense.

<div class="feature-shots">
<figure><a href="/img/windows-3.4.1/03-wallets.webp"><img src="/img/windows-3.4.1/03-wallets-small.webp" width="683" height="384" loading="lazy" alt="Windows 3.4.1 Wallets page: Cash, Digital Wallet (mobile money), Everyday Checking (bank account), Everyday Visa (credit card, showing what is owed) and High-Yield Savings, with each kind, opening balance and balance today."></a><figcaption>Windows {{ windows.version }}: wallets with their kinds and balances. Sample data.</figcaption></figure>
<figure class="phone"><a href="/img/android-1.1.2/03-wallets.webp"><img src="/img/android-1.1.2/03-wallets-small.webp" width="360" height="720" loading="lazy" alt="Android 1.1.2 Wallets screen: available to spend, savings and restricted funds, credit card debt, and the Cash and Everyday Bank wallets with their balances."></a><figcaption>Android {{ android.version }} (closed testing). Sample data.</figcaption></figure>
</div>

Credit cards are wallets that hold money you owe. Spending on the card raises what you owe; a payment from your bank lowers it. The card keeps its limit, statement day and due day, and the Dashboard shows "Owed on credit cards" separately from your own money.

## Loans

Money you borrow or lend is a loan, not income or spending. Repayments lower the outstanding balance. A repayment plan works out each instalment's principal and interest from your lender's figures (or a rate), and **Record instalment** saves the principal as a repayment and the interest as its own expense, once. Loans you already owed before you started using the app can be entered with what is still owed, without disturbing your balances. The form says **Lender** or **Borrower**, and **Money received in** or **Money paid from**, to match your choice, and suggests names you used before and your wallets' names (as names only: choosing one never moves money). On Windows, money borrowed on one of your credit cards is recorded once: the card owes it and the wallet that received it goes up.

<div class="feature-shots">
<figure><a href="/img/windows-3.4.1/04-loans.webp"><img src="/img/windows-3.4.1/04-loans-small.webp" width="683" height="384" loading="lazy" alt="Windows 3.4.1 Loan details for a used-car loan from Riverbend Bank: amount 6,000.00, repaid 1,500.00, outstanding 4,500.00, the instalment schedule with principal and interest, and three recorded repayments."></a><figcaption>Windows {{ windows.version }}: a loan with its repayment plan. Sample data.</figcaption></figure>
<figure class="phone"><a href="/img/android-1.1.2/04-loans.webp"><img src="/img/android-1.1.2/04-loans-small.webp" width="360" height="720" loading="lazy" alt="Android 1.1.2 Loans screen: what you owe and what is owed to you, a loan given to Alex and an existing loan from a savings co-op."></a><figcaption>Android {{ android.version }} (closed testing). Sample data.</figcaption></figure>
</div>

## Planning: budgets, bills, savings and payday

- **Budgets** set a planned amount per category per month. Unspent money can roll over to the next month.
- **Bills** repeat weekly, monthly or yearly. Marking a bill as paid records the payment.
- **Savings goals** reserve money in a wallet without moving it, so "Until payday" does not count it as spendable.
- **Planned purchases** list what you intend to buy, and when.
- **Until payday** estimates what is left before your next payday: spendable balances, minus money reserved for goals and bills due before then. It is an estimate, not a promise; expected income is not counted.

## Today's Compass and calendar

Today's Compass shows what needs attention: bills due, loan instalments, tasks and planned purchases. On Windows the list covers overdue items, today and the next 30 days, and choosing a day in the calendar shows what is scheduled and what was recorded. Scheduled amounts are plans; they are not counted as spending until you record them.

## Receipts {#receipts}

<div class="feature-shots">
<figure><a href="/img/windows-3.4.1/08-receipts.webp"><img src="/img/windows-3.4.1/08-receipts-small.webp" width="683" height="384" loading="lazy" alt="Windows 3.4.1 Receipts page: a sample grocery receipt from Maple and Mint Grocers, with the shop, the date 21 November 2026 and the total 44.05 read from it, each with the line it was read from."></a><figcaption>Windows {{ windows.version }}: a sample receipt read on the computer. Sample data.</figcaption></figure>
<figure class="phone"><a href="/img/android-1.1.2/08-receipts.webp"><img src="/img/android-1.1.2/08-receipts-small.webp" width="360" height="720" loading="lazy" alt="Android 1.1.2 Receipts screen: find a receipt by date, shop or amount, and a list of saved sample receipts with their dates, shops and totals."></a><figcaption>Android {{ android.version }} (closed testing): saved receipts, searchable. Sample data.</figcaption></figure>
</div>

Keep receipt photos and PDFs with your records. On Windows, files are imported into the Receipt Library and the text is read on your computer by Windows' own text recognition (it needs a Windows language pack, usually already installed). On Android, **Scan a receipt** takes a photo with your camera app or uses one you choose, and reads it on the phone. In both, the total, date and shop are suggested and you check them before anything is saved; the shop goes into Merchant, and totals are told apart from subtotals, tax and change. When no currency is printed, your book's currency is used and shown so you can change it. The original file is never changed, and no receipt is sent anywhere to be read.

## Reports

Reports summarise a day, a week, a month, all time or dates you choose: balances and cash flow, spending and income by category, trends, budget against actual, and comparisons between periods. Windows prints reports to PDF, saves CSV files, and has a **Monthly review** (the month so far compared with the same days of the month before); its Weekly review is on Today &amp; calendar. Android has reports, statements and a weekly review.

## Backups and moving between devices

A full backup copies your records, settings and stored receipts into one file, optionally protected with a password you choose. Restoring replaces the current book with the backup (a recovery copy of the current book is kept first). A forgotten backup password cannot be recovered by anyone.

A **transfer file** merges a phone and a computer: what only one device has is added to the other, edits and deletions travel, and conflicts are held for you to review.

## Optional Wi-Fi sync {#wifi-sync}

Pair your phone and computer once, by scanning the QR code shown on the computer or typing a 10-character code, then sync directly over your own Wi-Fi. The connection is encrypted and goes nowhere else: no internet, no server, no account. The phone waits for the computer only while its Wi-Fi sync screen is open. If your network keeps devices apart (guest or public Wi-Fi), use a transfer file instead. Syncing with a phone needs the Android app, which is in closed testing.

## Paid access {#paid-access}

Every new installation starts with a free evaluation: {{ pricing.evaluation }}. After that, saving **new** financial records needs paid access, bought in the app. On Windows {{ windows.version }} both choices are available in the Microsoft Store:

- **Annual access:** a yearly subscription that renews each year until you cancel it. It needs an online Microsoft Store check at least every {{ pricing.offline_days }} days to keep saving new records.
- **Lifetime access:** a one-time purchase. Once confirmed, it works offline indefinitely.

Your existing records, receipts, reports, exports, backups and restore always stay available, with or without paid access, even if you can't reconnect. The app shows the price for your country before you buy. On Android (in closed testing), the same choices go through Google Play. See [Paid access](/guide/paid-access/).
