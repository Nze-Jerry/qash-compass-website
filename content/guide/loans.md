---
title: Loans
description: Track money you borrow or lend in Qash Compass, enter a loan that was already running, record repayments and use a repayment plan that separates principal and interest.
nav: guide
group: Money
order: 30
---
# Loans

## What it does

A loan records money you borrowed or lent. Receiving a loan puts money in a wallet without counting it as income; lending takes money out without counting it as spending. Repayments lower what is outstanding. A repayment plan lists each instalment with its principal and interest, so interest is counted as an expense (or income, for money you lent) once, on the day it is paid.

## When it is useful

A bank or credit union loan, a card instalment plan, money a friend lent you, or money you lent to someone.

## Steps on Windows

<span class="badge badge-preview">Preview</span> These steps are for Windows {{ windows.preview_version }}. The form's labels follow your choices at once, and anything you typed stays when you change them.

### Record new borrowing

1. Open **Loans** and choose **+ New loan** (or **+ Loan** on the Dashboard).
2. Under **New or existing?** choose **New loan now**, and under **Borrowed or lent?** choose **I borrowed**.
3. Under **Lender**, choose a name or type a new one. Names you used before and your wallets' names are offered; type to search. A name is only a name: choosing one never moves money or links the loan to that wallet.
4. Enter the **Amount borrowed**, the **Date**, and under **Money received in** the wallet the money went into. If the lender kept fees, enter them: they are saved as their own expense.
5. To set up interest and instalments, tick **Interest and instalments: set them up next** and save; the **Repayment plan** opens.

If you borrowed by drawing on one of your credit cards, choose the card under **Borrowed on one of your credit cards?**. The card then owes the amount and the wallet under **Money received in** receives it, once. It is saved as a transfer from the card, not as a second loan, so the debt is counted once (under "Owed on credit cards").

### Record new lending

1. Choose **New loan now** and **I lent**.
2. Under **Borrower**, choose or type the name.
3. Enter the **Amount lent**, the **Date**, and under **Money paid from** the wallet the money left.

### Record a loan that was already running

1. Choose **Existing loan (already owed)** and **I borrowed** or **I lent**.
2. Enter what is **Still outstanding** (the principal) and the date it was outstanding on, and, if you know them, the original amount and any interest or fees already due.
3. No wallet is asked for: an existing loan records the debt (or what is owed to you) without moving the original money again. Any of that money you still have is already in your wallet balances. Repayments you record later come from (or go into) the wallet you choose each time.

### Repayments and plans

1. To record a repayment, select the loan and choose **Record repayment**.
2. For a loan with instalments, choose **Repayment plan**. Enter the lender's figures (principal, interest, number and amount of instalments, first due date) or a rate. If the lender's instalment and principal plus interest differ, even by a cent, you choose which figure to keep.
3. Each month choose **Record instalment**: the principal is saved as a repayment and the interest as its own expense.
4. **Details** shows everything about the loan, its instalments and repayments. **Attach receipt** links a document.

## Steps on Android

1. Tap **+** and choose **+ Loan**, or open the **Loans** tab and tap **+ New loan**.
2. Choose **New loan now** or **Existing loan**, then **I borrowed** or **I lent**. The form says **Lender** or **Borrower**, and **Money received in** or **Money paid from**, to match.
3. Choose who the loan is with from **Lenders and institutions**, a name you used before or one of your wallets' names (as a name only), or tap **+ Add lender** (or **+ Add borrower**). A long list can be searched. To borrow on one of your credit cards, choose the card marked **(draw on this credit card)**: the card owes the money and the instalment plan stays on the card.
4. Enter the amount and date, and for a new loan the wallet. Choose the interest and instalments in the same form.
5. Open a loan to see the outstanding balance, payments and the repayment schedule. Tap **+ Record a payment** to record a repayment.
6. Use the filters (**All**, **Borrowed**, **Lent**, **Outstanding**, **Repaid**) to find a loan.

## Example

On 10 August you borrow USD 6,000.00 from Riverbend Bank for a used car, received in Everyday Checking. The plan is 12 monthly instalments of USD 530.00: 500.00 principal and 30.00 interest. Each month **Record instalment** saves a 500.00 repayment and a 30.00 "Loan interest" expense. After three instalments the loan shows USD 4,500.00 outstanding, and only the 90.00 of interest has been counted as spending.

You also drew USD 1,000.00 on your Visa card into Everyday Checking. Everyday Checking goes up by 1,000.00 once, and what you owe on the card goes up by 1,000.00 once.

## Common mistakes and limitations

- **Recording the loan as income** inflates income and spending. Use a loan.
- **Recording a repayment as an expense** as well as a repayment counts it twice. If you did this before, the Loans page offers to review records that may repeat a loan.
- **Entering an old loan as a new one** adds its money to a wallet again. Use **Existing loan**.
- Qash Compass does not calculate interest you were not told about; it uses your lender's figures or the rate you enter.

## Windows and Android differences

- Both use the same order of questions and the same arithmetic. Windows sets up interest and instalments in the **Repayment plan** window right after saving; Android asks in the same form.
- An instalment plan on a credit card is kept on the card on Android. Windows {{ windows.preview_version }} records money drawn on a card (the card owes it once) and shows the card's statements; the card's instalment plan stays on the phone.
- Android lists lenders under **Lenders and institutions**; Windows offers the names used before and your wallets' names.
