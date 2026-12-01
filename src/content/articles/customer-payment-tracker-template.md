---
title: "Customer Payment Tracker: Free Excel and Google Sheets Template"
description: "Track invoices, payments received and overdue balances in one sheet with automatic status. Download the free template or build it yourself with these formulas."
category: templates
image: /images/customer-payment-tracker-template.png
imageAlt: "Illustration of an invoice table with Paid, Due and Overdue status labels and an outstanding total of 1150."
tags: ["payment tracker", "invoices", "overdue payments", "template"]
publishedDate: 2026-11-29
seoTitle: "Customer Payment Tracker: Free Excel & Google Sheets Template"
seoDescription: "Free customer payment tracker for Excel and Google Sheets: automatic Paid, Due and Overdue status, balances and a summary. Download it or build it yourself."
related: ["track-business-expenses-excel", "google-sheets-inventory-template", "google-sheets-dropdown-lists"]
download:
  title: "Customer payment tracker template (.xlsx)"
  url: /downloads/customer-payment-tracker-template.xlsx
status: published
---
Chasing late payments is easier when you can see at a glance who owes you what and how overdue it is. This tracker works out each invoice's balance and status automatically, so you only record the invoice and the payments.

Download the finished workbook below, or follow the steps to build it. To use the .xlsx file in Google Sheets, choose **File → Import → Upload**.

## The Payments sheet

Use these headings in row 1:

| A | B | C | D | E | F | G | H | I |
|---|---|---|---|---|---|---|---|---|
| Invoice # | Customer | Invoice date | Due date | Amount | Paid | Balance | Status | Days overdue |

You type columns A to F. Columns G to I are formulas. Example rows:

| Invoice # | Customer | Invoice date | Due date | Amount | Paid |
|---|---|---|---|---|---|
| INV-001 | Acme Ltd | 2026-10-01 | 2026-10-31 | 500 | 500 |
| INV-002 | Bright Co | 2026-10-15 | 2026-11-14 | 800 | 300 |
| INV-003 | Acme Ltd | 2026-11-10 | 2026-12-10 | 400 | 0 |
| INV-004 | Cedar Studio | 2026-09-20 | 2026-10-20 | 250 | 0 |

## The formulas (row 2, fill down)

```text
G2: =E2-F2
H2: =IF(G2<=0, "Paid", IF(D2<TODAY(), "Overdue", IF(F2>0, "Part paid", "Due")))
I2: =IF(AND(G2>0, D2<TODAY()), TODAY()-D2, 0)
```

How the status works, in order:

1. If nothing is left to pay, the invoice is **Paid**.
2. Otherwise, if the due date has passed, it is **Overdue**.
3. Otherwise, if something has been paid already, it is **Part paid**.
4. Otherwise it is **Due**.

Because the formula uses `TODAY()`, statuses update every day without you touching anything. The downloadable file wraps each formula in `IF(A2="","", ...)` so empty rows stay blank.

## What you should see

As of 28 November 2026, the example rows give:

| Invoice | Balance | Status |
|---|---|---|
| INV-001 | 0 | Paid |
| INV-002 | 500 | Overdue |
| INV-003 | 400 | Due |
| INV-004 | 250 | Overdue |

The status of INV-002 and INV-004 depends on today's date, so on other days the results can differ.

## Colour the status

Select the Status column and add conditional formatting rules: red fill when the text is exactly `Overdue`, green for `Paid`, amber for `Part paid`. In Excel use **Home → Conditional Formatting → New Rule → Use a formula**, for example `=$H2="Overdue"`. In Google Sheets use **Format → Conditional formatting → Custom formula**.

## A summary sheet

Create a second sheet named **Summary** with these formulas:

```text
Total invoiced:    =SUM(Payments!E2:E100)
Total paid:        =SUM(Payments!F2:F100)
Outstanding:       =SUM(Payments!G2:G100)
Overdue amount:    =SUMIFS(Payments!G2:G100, Payments!H2:H100, "Overdue")
Overdue invoices:  =COUNTIF(Payments!H2:H100, "Overdue")
```

With the example data: invoiced 1950, paid 800, outstanding 1150, overdue 750 across 2 invoices.

To see what each customer owes, list customer names in a column and use:

```text
=SUMIFS(Payments!$G$2:$G$100, Payments!$B$2:$B$100, A9)
```

## Good habits

- Record a payment the day it arrives, in the Paid column. For a second payment, add to the existing amount.
- Send a polite reminder as soon as an invoice goes overdue. The Days overdue column tells you how late it is.
- Keep invoice numbers unique so you can match payments to invoices.

## Common problems

| Problem | Likely cause |
|---|---|
| Status shows an error | The due date is text, not a real date. |
| Everything says Overdue | The due date column holds the wrong dates, or your computer's date is wrong. |
| Summary totals are too low | Your data runs past row 100. Extend the ranges and formulas. |

## Next steps

Want a dropdown to mark invoices as sent, disputed or paid? See how to [add dropdown lists in Google Sheets](/google-sheets/google-sheets-dropdown-lists/). For expenses, use the [expense tracker](/excel/track-business-expenses-excel/).
