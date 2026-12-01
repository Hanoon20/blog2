---
title: "How to Build a Personal Budget Dashboard in Google Sheets"
description: "Build a simple budget dashboard in Google Sheets that shows income, spending, savings and where your money goes. Ideal for students and first-time earners."
category: dashboards
image: /images/student-budget-dashboard-google-sheets.png
imageAlt: "Cover illustration of a personal budget dashboard with income, expenses and savings tiles and a spending breakdown."
tags: ["budget dashboard", "personal finance", "Google Sheets", "students"]
publishedDate: 2026-11-30
seoTitle: "Personal Budget Dashboard in Google Sheets (Step-by-Step)"
seoDescription: "Build a personal budget dashboard in Google Sheets with SUMIFS and QUERY: track income, spending, savings rate and a spending breakdown by category."
related: ["build-simple-business-dashboard-google-sheets", "how-to-use-query-function", "google-sheets-for-beginners-tutorial"]
status: published
---
A budget works best when you can see it at a glance. This guide builds a one-page dashboard that answers four questions: how much came in, how much went out, how much is left, and where the money went. It is built for students and people with their first job, but the same layout works for a small household or a side project.

## What you will build

Two tabs:

- **Transactions**: one row for every amount in or out.
- **Dashboard**: summary tiles and a spending chart that update automatically.

## Step 1: Set up the Transactions tab

Use these headings in row 1:

| A | B | C | D |
|---|---|---|---|
| Date | Type | Category | Amount |

Enter the amounts as positive numbers and use `Income` or `Expense` in the Type column. Example data:

| Date | Type | Category | Amount |
|---|---|---|---|
| 2026-11-01 | Income | Part-time job | 600 |
| 2026-11-01 | Income | Allowance | 200 |
| 2026-11-03 | Expense | Food | 90 |
| 2026-11-07 | Expense | Transport | 60 |
| 2026-11-10 | Expense | Phone | 20 |
| 2026-11-14 | Expense | Fun | 70 |
| 2026-11-18 | Expense | Books | 45 |
| 2026-11-25 | Expense | Food | 90 |

Tip: add a dropdown to column B (`Income, Expense`) so nobody mistypes it. The [dropdown guide](/google-sheets/google-sheets-dropdown-lists/) shows how.

## Step 2: Create the summary tiles

On a new tab named **Dashboard**, type labels in column A and formulas in column B:

| Cell | Label | Formula |
|---|---|---|
| A1 / B1 | Income | `=SUMIFS(Transactions!D2:D, Transactions!B2:B, "Income")` |
| A2 / B2 | Spent | `=SUMIFS(Transactions!D2:D, Transactions!B2:B, "Expense")` |
| A3 / B3 | Saved | `=B1-B2` |
| A4 / B4 | Savings rate | `=IF(B1=0, 0, B3/B1)` |

Format B4 as a percentage. With the example data you should see:

| Tile | Result |
|---|---|
| Income | 800 |
| Spent | 375 |
| Saved | 425 |
| Savings rate | 53.1% |

If your numbers match, the formulas work.

## Step 3: Show where the money goes

Click cell **D1** and enter one formula:

```text
=QUERY(Transactions!A:D, "select C, sum(D) where B = 'Expense' group by C order by sum(D) desc label sum(D) 'Spent'", 1)
```

It lists each spending category from highest to lowest: Food 180, Fun 70, Transport 60, Books 45, Phone 20. Each part of this formula is explained in the [QUERY guide](/google-sheets/how-to-use-query-function/).

## Step 4: Add a chart

1. Select the QUERY result (D1:E6).
2. Click **Insert → Chart**.
3. In the Chart editor choose a **Pie chart** (or **Donut**) for a quick view, or a **Bar chart** if you have many categories.
4. Add a title such as "Where my money went".

## Step 5: Set a savings goal

In **A6** type `Savings goal` and a number in **B6**, for example 300. Then in **A7 / B7**:

```text
=IF(B3>=B6, "On track", "Below goal")
```

With the example data, a goal of 300 shows **On track** because 425 is above it. Add conditional formatting (**Format → Conditional formatting**) to turn the cell green or red.

## Step 6: Make it look good

- Make B1:B4 larger and bold so they read like dashboard tiles.
- Hide gridlines: **View → Show → Gridlines**.
- Use two or three colours and keep the chart beside the tiles.

<div class="callout">

**Rule of thumb:** many people use the 50/30/20 guideline as a starting point, with about half of income on needs, 30% on wants and 20% on saving. It is a rough guide, not financial advice, so adjust it to your situation.

</div>

## Handling more than one month

Add a month column or filter by date in your formulas. A SUMIFS with a start and end date does the job, as shown in the [business dashboard guide](/dashboards/build-simple-business-dashboard-google-sheets/).

## Common problems

| Problem | Likely cause |
|---|---|
| Income shows 0 | The word in the Type column is spelled differently, such as `income ` with a space. |
| QUERY returns an error | The tab name is not `Transactions`, or headers are missing. |
| Totals are wrong | Some amounts are text. Check that numbers are right-aligned. |

## Keep it private

A budget contains personal information. Keep the sheet private, share it only with people you trust, and never put bank passwords or card numbers in a spreadsheet.
