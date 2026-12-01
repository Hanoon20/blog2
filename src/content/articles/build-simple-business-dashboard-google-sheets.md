---
title: "How to Build a Simple Business Dashboard in Google Sheets"
description: "Build a clear one-page sales dashboard in Google Sheets with KPI cells, a monthly chart, a top products table and a dropdown filter, step by step."
category: dashboards
image: /images/build-simple-business-dashboard-google-sheets.png
imageAlt: "Illustration of a business dashboard with KPI cards, a monthly sales column chart and a top products bar chart."
tags: ["dashboard", "Google Sheets", "sales report", "charts"]
publishedDate: 2026-11-28
seoTitle: "Simple Business Dashboard in Google Sheets: Step-by-Step"
seoDescription: "Build a simple business dashboard in Google Sheets: KPI cards, monthly sales chart, top products and a dropdown filter, using SUMIFS and QUERY."
related: ["excel-sumifs-tutorial", "how-to-use-query-function"]
status: published
---
A good dashboard answers three questions at a glance: how much did we sell, what is trending, and what is selling best. This guide builds a one-page sales dashboard in Google Sheets using only built-in features. No add-ons or scripts are needed.

## What you need

Two tabs in one spreadsheet:

- **Sales**: your raw data, one row per sale.
- **Dashboard**: the summary page people actually look at.

Keeping raw data and the dashboard on separate tabs means you can add new rows without touching the dashboard.

## Step 1: Prepare the Sales tab

Use these columns, starting in row 1:

| Date | Customer | Product | Amount |
|---|---|---|---|
| 2026-01-05 | Acme Ltd | Laptop | 1200 |
| 2026-01-12 | Bright Co | Monitor | 300 |
| 2026-02-03 | Acme Ltd | Keyboard | 80 |

Rules that prevent most dashboard problems:

- One row per sale, with no blank rows and no merged cells.
- Dates must be real dates and amounts real numbers (right-aligned, not text).
- Do not put totals at the bottom of the data. Totals belong on the Dashboard.

## Step 2: Add a product filter and KPI cells

On the **Dashboard** tab, set up cells like this:

| Cell | Content |
|---|---|
| A1 | `Product filter` |
| B1 | A dropdown (see below) |
| A2 | `Total sales` |
| A3 | `Orders` |
| A4 | `Average order` |

Create the dropdown in **B1** with **Data → Data validation → Add rule → Dropdown**. Type the options `All, Laptop, Monitor, Keyboard` (use your own product names) and set B1 to `All`.

Then add the formulas:

```text
B2: =IF(B1="All", SUM(Sales!D2:D), SUMIFS(Sales!D2:D, Sales!C2:C, B1))
B3: =IF(B1="All", COUNTA(Sales!A2:A), COUNTIFS(Sales!C2:C, B1))
B4: =IFERROR(B2/B3, 0)
```

Change the dropdown and all three numbers update. Format B2 and B4 as currency, and make them larger and bold so they read like KPI cards.

## Step 3: Build a monthly sales table

In **A7** type `Month` and in **B7** type `Sales`. Then:

```text
A8: 2026-01-01          (format the cell as Month yyyy)
A9: =EDATE(A8, 1)       (drag down for as many months as you need)
B8: =SUMIFS(Sales!$D$2:$D, Sales!$A$2:$A, ">="&A8, Sales!$A$2:$A, "<"&EDATE(A8,1))
```

Drag B8 down to match. Each row now totals the sales from that month. This uses the same logic explained in our [SUMIFS tutorial](/excel/excel-sumifs-tutorial/).

## Step 4: Add a top products table

In **D7** enter one formula:

```text
=QUERY(Sales!A:D, "select C, sum(D) where C is not null group by C order by sum(D) desc limit 5 label sum(D) 'Sales'", 1)
```

This lists your five best-selling products. If you want to understand each part, read the [QUERY function guide](/google-sheets/how-to-use-query-function/).

## Step 5: Insert charts

1. Select **A7:B** down to your last month. Choose **Insert → Chart**.
2. In the chart editor, pick a **Column chart** (or Line chart for trends).
3. Select the top products table, then insert a **Bar chart**.
4. Give each chart a clear title such as "Monthly sales" and remove anything that does not help the reader, such as heavy gridlines and 3D effects.

Place the KPI cells at the top, the monthly chart below, and the top products chart beside it.

## Step 6: Tidy and share

- Hide gridlines under **View → Show → Gridlines**.
- Use two or three colours at most.
- Protect the formula cells with **Data → Protect sheets and ranges** so nobody overwrites them by accident.
- Share with **Viewer** access for anyone who only needs to read the dashboard.

<div class="callout">

**Note:** the monthly table and top products list show all products. Only the three KPI cells react to the dropdown. Making every element filterable is possible but needs extra formulas, so start simple.

</div>

## Common problems

| Problem | Likely cause |
|---|---|
| Totals are zero | Amounts or dates are stored as text. |
| Monthly numbers are missing | The month cell in column A is not a real date. |
| `#REF!` in the QUERY | The Sales tab was renamed. Update the name in the formula. |
| Dropdown shows an error | The value in B1 is not in the dropdown list. |

## Next steps

Once the dashboard works, try the [inventory template](/templates/google-sheets-inventory-template/) and build a stock dashboard the same way.
