---
title: Wallets and accounts
description: Set up cash, bank and mobile money wallets in Qash Compass, move money between them and reconcile a balance.
nav: guide
group: Money
order: 20
---
# Wallets and accounts

## What it does

A wallet is a place where you keep money: cash, a bank account, mobile money, or another account. Each wallet has an opening balance on a date; its balance today is that amount plus the income, minus the expenses, plus and minus the transfers recorded in it since. The totals separate money you can spend from savings and restricted money.

## When it is useful

Whenever you want to know how much is where, and to check the app against your bank statement or the cash in your pocket.

## Steps on Windows

1. Open **Wallets**. To add one, choose **+ Add wallet**, enter the name, kind, opening balance and opening date, and whether the money is spendable (savings you do not touch day to day can be marked as not freely usable).
2. To move money between your own wallets, select a wallet and choose **Transfer** (or **↔ Transfer** on the Dashboard). Enter the amount and any fee; the fee is recorded as an expense.
3. To check a balance against your bank, select the wallet and choose **Reconcile…**. Enter the balance your bank shows; the difference is shown so you can find what is missing.
4. **Balance history** shows how a wallet's balance changed. **Make default** chooses the wallet new records use. **Archive / unarchive** hides a wallet you no longer use; its past records still count.
5. Use **Opening balances** or **Setup guide** to set up several wallets at once.

## Steps on Android

1. Open the menu and choose **Wallets and transfers**.
2. Tap **+ Wallet** to add one, or **Set up** to be guided. Android also offers SACCOs and savings groups as account types.
3. Tap **Transfer** to move money between wallets.
4. Tap a wallet to see its records, **Edit**, **Reconcile**, **Make default** or archive it.

## Example

You hold USD 2,860.00 in Everyday Checking and USD 140.00 in cash on 1 August. On 5 November you withdraw USD 120.00 at an ATM with a USD 2.50 fee. Record a transfer of 120.00 from Everyday Checking to Cash with a 2.50 fee: Cash goes up by 120.00, checking goes down by 122.50, and only the 2.50 fee counts as spending.

## Common mistakes and limitations

- **Recording a withdrawal as an expense** counts it as spending and lowers your total twice when you later spend the cash. Use a transfer.
- **Deleting a wallet that has records.** Archive it instead, so history and balances stay right.
- **Opening date after the first records.** Records before a wallet's opening date are not in its balance.

## Windows and Android differences

- Android has extra account types (SACCOs, groups) and a **Lenders and institutions** list; Windows {{ windows.preview_version }} keeps the "Held at" institution with each wallet <span class="badge badge-preview">Preview</span>.
- Credit cards as wallets are in Android and Windows {{ windows.preview_version }} only. See [Credit cards](/guide/credit-cards/).
