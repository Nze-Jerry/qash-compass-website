---
title: Credit cards
description: Track spending on a credit card and paying it off in Qash Compass, without counting the payment as spending twice.
nav: guide
group: Money
order: 25
---
# Credit cards <span class="badge badge-preview">Preview</span>

> **Preview:** credit cards as wallets are in Windows {{ windows.preview_version }} ({{ windows.preview_short }}) and Android {{ android.version }} (in testing). Windows {{ windows.public_version }} does not have them; there, card instalment plans can be kept as loans (see [Loans](/guide/loans/)).

## What it does

A credit card is a wallet that holds money you owe. Buying something with the card is an expense from the card: spending goes up and so does what you owe. Paying the card from your bank account is a transfer from the bank to the card: what you owe goes down, and it is not counted as spending a second time.

## When it is useful

When you pay with a card and want spending to show in the month you bought things, and the card's debt to show separately from your own money.

## Steps on Windows (preview)

1. Open **Wallets**, choose **+ Add wallet**, and choose **Credit card** as the kind.
   <span class="badge badge-preview">Preview</span> Money borrowed on the card and paid into a wallet (a card cash loan): on Windows {{ windows.preview_version }}, choose **Add loan**, **I borrowed**, then under **Borrowed on one of your credit cards?** choose the card and, under **Money received in**, the wallet. The card owes the amount and the wallet receives it, once; it is not a second loan. On Android, choose the card marked **(draw on this credit card)** as the lender.
2. Enter what you owed on the opening date, the credit limit, the statement day and either the due day or the number of days after the statement.
3. Record purchases as expenses with the card as the wallet.
4. When you pay the card, record a **Transfer** from your bank wallet to the card.

## Steps on Android

1. Open **Wallets and transfers**, tap **+ Wallet** and choose a credit card (or use **This account is really a credit card…** on an existing account).
2. Enter what you owe now, the limit, statement day and due day, the bank and the last digits of the card if you want.
3. Record purchases with the card as the wallet. Use **Pay card** to record a payment from another wallet.

## Example

Your Everyday Visa owes USD 412.30 on 1 August. In November you spend USD 562.80 on groceries and fuel with it, and on 18 November you pay USD 680.00 from checking. Spending for November includes the 562.80 of purchases; the 680.00 payment lowers what you owe and your checking balance, but is not spending again. The Dashboard shows "Owed on credit cards" separately.

## Common mistakes and limitations

- **Recording the card payment as an expense** counts the same purchases twice. Use a transfer (Windows) or **Pay card** (Android).
- **Entering the debt as a positive balance.** Enter what you owe as an amount owed; the app shows it as debt.
- Interest and fees charged by the bank are expenses on the card: record them when they appear on the statement.

## Windows and Android differences

- Android has **Statement**, **Instalments** and **Cash advance** actions on a card. On Windows {{ windows.preview_version }}, card details are kept and shown, and they travel between devices by transfer file or Wi-Fi sync.
