---
title: Wallets and accounts
description: Set up cash, bank, savings, mobile money and other wallets in Qash Compass, make your own wallet kinds, move money between them and reconcile a balance.
nav: guide
group: Money
order: 20
---
# Wallets and accounts

## What it does

A wallet is a place where you keep money: cash, a bank account, mobile money, or another account. Each wallet has an opening balance on a date; its balance today is that amount plus the income, minus the expenses, plus and minus the transfers recorded in it since. The totals separate money you can spend from savings and restricted money.

A wallet has three separate things: its **name** (your own, such as "Everyday Checking"), its **kind** (what sort of wallet it is), and, if you want, where it is **held at** (the bank or provider). How its balance counts is decided by what the wallet holds (money you own and can use, money you own but can't freely use, or credit you owe), never by its name.

<span class="badge badge-preview">Preview</span> In Windows {{ windows.preview_version }} and Android {{ android.version }} the kinds are the same on both: **Cash**, **Bank account**, **Savings account**, **Mobile money**, **E-wallet**, **Credit card**, **SACCO**, **Group / Chama savings**, and **Custom kind…** for a kind you name yourself.

## When it is useful

Whenever you want to know how much is where, and to check the app against your bank statement or the cash in your pocket.

## Steps on Windows

1. Open **Wallets**. To add one, choose **+ Add wallet**, enter the **Wallet name**, choose the **Kind**, the opening balance and opening date, and whether the money is for day-to-day spending (savings you do not touch day to day can be left out of Available to spend).
2. To move money between your own wallets, select a wallet and choose **Transfer** (or **↔ Transfer** on the Dashboard). Enter the amount and any fee; the fee is recorded as an expense.
3. To check a balance against your bank, select the wallet and choose **Reconcile…**. Enter the balance your bank shows; the difference is shown so you can find what is missing.
4. **Balance history** shows how a wallet's balance changed. **Make default** chooses the wallet new records use. **Archive / unarchive** hides a wallet you no longer use; its past records still count.
5. Use **Opening balances** or **Setup guide** to set up several wallets at once.

### Add your own wallet kind <span class="badge badge-preview">Preview</span>

1. In **+ Add wallet** (or **Edit**), open **Kind** and choose **Custom kind…**.
2. Type the kind's name under **Name of the new kind**, for example "Prepaid card" (up to 40 characters, any language).
3. Under **This wallet holds**, choose what it is: money you own and can use, money you own but can't freely use, or credit you owe. The kind's name never decides this.
4. Save. Next time, your kind is in the **Kind** list for any wallet. Typing the same name again in other capitals or spacing uses the same kind; typing a built-in name such as "Savings account" chooses the built-in kind.
5. To correct a kind's spelling, choose **Kinds…** on the Wallets page, pick the kind and type the corrected name. Every wallet of that kind follows, archived ones too; their names, balances and history do not change.

## Steps on Android

1. Open the menu and choose **Wallets and transfers**.
2. Tap **+ Wallet** to add one, or **Set up** to be guided. Choose the **Kind**; for a bank account or a SACCO you can also choose the kind of account (for example a fixed deposit).
3. <span class="badge badge-preview">Preview</span> For your own kind, choose **Custom kind…**, then under **Custom kind** tap **+ Add a new kind** and type its name. It is offered again for other wallets. To correct its spelling, open a wallet of that kind and tap **Correct the spelling of this kind…**.
4. Tap **Transfer** to move money between wallets.
5. Tap a wallet to see its records, **Edit**, **Reconcile**, **Make default** or archive it.

## Example

You hold USD 2,860.00 in Everyday Checking and USD 140.00 in cash on 1 August. On 5 November you withdraw USD 120.00 at an ATM with a USD 2.50 fee. Record a transfer of 120.00 from Everyday Checking to Cash with a 2.50 fee: Cash goes up by 120.00, checking goes down by 122.50, and only the 2.50 fee counts as spending.

A travel card you top up yourself can be a wallet named "Travel card" of your own kind "Prepaid card", holding money you own and can use. A second one, "Gift card", can use the same kind.

## Common mistakes and limitations

- **Recording a withdrawal as an expense** counts it as spending and lowers your total twice when you later spend the cash. Use a transfer.
- **Deleting a wallet that has records.** Archive it instead, so history and balances stay right.
- **Opening date after the first records.** Records before a wallet's opening date are not in its balance.
- **Changing what a wallet holds after it has records** (for example from money you own to credit you owe) is refused, because it would change what its history means. Add a new wallet instead.

## Windows and Android differences

- Both offer the same kinds and your own kinds in {{ windows.preview_version }} and {{ android.version }} <span class="badge badge-preview">Preview</span>; your own kinds and their corrected spelling travel with Wi-Fi sync, transfer files and backups. Windows {{ windows.public_version }} offers Cash, Bank, Mobile money and Other.
- Android has a **Lenders and institutions** list; Windows keeps the "Held at" institution with each wallet.
- Credit cards as wallets are in Android and Windows {{ windows.preview_version }} only. See [Credit cards](/guide/credit-cards/).
