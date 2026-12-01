---
title: "How to Track Business Expenses in Excel (Free Template)"
description: "Set up a simple Excel expense tracker with categories, a dropdown, category and monthly totals, and download a ready-made .xlsx template to start with."
category: excel
image: /images/track-business-expenses-excel.png
imageAlt: "Illustration of an Excel expenses table with categories and a total of 1064 calculated by SUMIFS."
tags: ["expense tracker", "Excel template", "SUMIFS", "small business"]
publishedDate: 2026-11-29
seoTitle: "How to Track Business Expenses in Excel (Free Template)"
seoDescription: "Build an Excel expense tracker with category dropdowns, SUMIFS totals and a monthly summary. Free downloadable .xlsx template included."
related: ["excel-sumifs-tutorial", "excel-pivot-table-beginners", "customer-payment-tracker-template"]
download:
  title: "Expense tracker template (.xlsx)"
  url: /downloads/expense-tracker-template.xlsx
status: published
---
A simple expense tracker answers three questions: where is the money going, how much did we spend this month, and what can we cut. You do not need accounting software for that. Two sheets and a handful of formulas are enough.

You can download the finished workbook with the download button below, or build it yourself in about 15 minutes by following the steps here.

## What you will build

- An **Expenses** sheet where you log one row per expense.
- A **Summary** sheet that totals expenses by category and by month automatically.

## Step 1: Create the Expenses sheet

Use these headings in row 1:

| A | B | C | D | E | F |
|---|---|---|---|---|---|
| Date | Category | Vendor | Description | Amount | Payment method |

Example rows:

| Date | Category | Vendor | Description | Amount | Payment method |
|---|---|---|---|---|---|
| 2026-11-02 | Rent | Office landlord | Monthly rent | 900 | Bank transfer |
| 2026-11-05 | Software | Cloud storage | Monthly plan | 12 | Card |
| 2026-11-08 | Supplies | Stationery shop | Paper and pens | 38.50 | Cash |
| 2026-11-15 | Travel | Taxi | Client visit | 24 | Card |
| 2026-11-20 | Software | Accounting app | Monthly subscription | 25 | Card |
| 2026-11-25 | Supplies | Stationery shop | Toner | 64.50 | Card |

Keep one expense per row, use real dates, and never merge cells.

## Step 2: List your categories

Create a sheet named **Summary**. In **A1** type `Category`, in **B1** `Total`, in **C1** `% of total`. Then type your categories in **A2:A7**:

`Rent`, `Software`, `Supplies`, `Travel`, `Marketing`, `Other`

## Step 3: Add a category dropdown

On the Expenses sheet, select **B2:B501**, then choose **Data → Data Validation**. Set **Allow** to **List** and **Source** to:

```text
=Summary!$A$2:$A$7
```

Now every expense must use one of your categories, which keeps the totals accurate. A typo such as "Suplies" would otherwise create a category that never gets counted.

## Step 4: Total by category

On the Summary sheet, enter these formulas in row 2 and fill them down to row 7:

```text
B2: =SUMIFS(Expenses!$E:$E, Expenses!$B:$B, A2)
C2: =IF($B$8=0, 0, B2/$B$8)
```

In **B8** enter `=SUM(B2:B7)` for the grand total. Format column C as a percentage. With the example data you should see:

| Category | Total |
|---|---|
| Rent | 900 |
| Software | 37 |
| Supplies | 103 |
| Travel | 24 |
| **Total** | **1064** |

If your numbers match, the whole chain works. The SUMIFS function is explained in the [SUMIFS tutorial](/excel/excel-sumifs-tutorial/).

## Step 5: Total by month

In **A11** type `Month` and in **B11** `Total`. Then:

```text
A12: 2026-01-01          (format as mmm yyyy)
A13: =EDATE(A12, 1)      (fill down to A23)
B12: =SUMIFS(Expenses!$E:$E, Expenses!$A:$A, ">="&A12, Expenses!$A:$A, "<"&EDATE(A12, 1))
```

Fill B12 down to B23. Each row now shows the total for that month, whatever day of the month the expense happened.

## Step 6: Add a chart

Select the category names and totals (A1:B7), choose **Insert → Pie or Bar chart**, and give it a clear title. A bar chart is usually easier to read than a pie when you have more than four categories.

## Keeping it reliable

- Enter expenses the same day you pay them.
- Keep receipts or invoice numbers somewhere you can find them. Add a column for the invoice number if that helps.
- Review the Summary once a month and ask what looks higher than expected.

<div class="callout">

**Note:** this tracker is a record-keeping aid. It is not tax or accounting advice, so check the rules that apply in your country with a qualified professional.

</div>

## Common problems

| Problem | Likely cause |
|---|---|
| A category shows 0 | The category text does not exactly match the Expenses sheet, or the amounts are stored as text. |
| Monthly totals are 0 | The dates are text rather than real dates. |
| Totals ignore new rows | Your formulas use fixed ranges. Whole-column references such as `$E:$E` avoid this. |

## Next steps

To explore the same data in a different way, try a [pivot table](/excel/excel-pivot-table-beginners/). If you also invoice customers, the [customer payment tracker](/templates/customer-payment-tracker-template/) follows the same approach.
