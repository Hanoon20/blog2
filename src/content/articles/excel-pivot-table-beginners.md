---
title: "Excel Pivot Tables for Beginners: A Step-by-Step Guide"
description: "Learn how to create an Excel pivot table from scratch, summarise sales by product and region, group dates, refresh data and fix the common problems."
category: excel
image: /images/excel-pivot-table-beginners.png
imageAlt: "Illustration of an Excel pivot table summarising sales by product and region next to a PivotTable fields panel."
tags: ["pivot table", "Excel", "data analysis", "beginners"]
publishedDate: 2026-11-29
seoTitle: "Excel Pivot Tables for Beginners: Step-by-Step Guide"
seoDescription: "Create your first Excel pivot table step by step: summarise sales by product and region, group by month, refresh data and avoid common errors."
related: ["excel-sumifs-tutorial", "excel-sales-dashboard-pivot-charts-slicers", "track-business-expenses-excel"]
status: published
---
A pivot table summarises a long list of rows into a compact report, such as total sales by product and region, in a few clicks and without writing formulas. If you have ever used SUMIFS many times to build a report, a pivot table is often faster.

## The sample data

Enter this in cells **A1:D9**:

| Region | Product | Salesperson | Amount |
|---|---|---|---|
| North | Laptop | Asha | 1200 |
| South | Laptop | Ben | 900 |
| North | Monitor | Asha | 300 |
| East | Laptop | Chen | 1100 |
| North | Laptop | Dev | 1000 |
| South | Monitor | Ben | 250 |
| East | Monitor | Chen | 400 |
| North | Monitor | Dev | 350 |

Good source data has one heading per column, no blank rows or columns, and no merged cells.

## Step 1: Turn the data into a table

Click anywhere in the data and press **Ctrl + T** (Cmd + T on Mac), tick **My table has headers**, and click OK. A table grows automatically when you add rows, so your pivot table can include them later.

## Step 2: Insert the pivot table

1. With a cell in the table selected, choose **Insert → PivotTable**.
2. Choose **New Worksheet** and click OK.

An empty pivot table appears with a **PivotTable Fields** panel on the right.

## Step 3: Drag in the fields

- Drag **Product** to **Rows**.
- Drag **Region** to **Columns**.
- Drag **Amount** to **Values**. Excel shows it as Sum of Amount.

You should see:

| | East | North | South | Grand Total |
|---|---|---|---|---|
| Laptop | 1100 | 2200 | 900 | 4200 |
| Monitor | 400 | 650 | 250 | 1300 |
| **Grand Total** | 1500 | 2850 | 1150 | 5500 |

Excel lists the region columns alphabetically. The 5500 matches the total of all eight amounts, which is a quick check that nothing is missing.

## Step 4: Change what the numbers mean

Click a value in the pivot table, then right-click and choose **Summarize Values By** to switch from Sum to Count, Average, Max or Min. Choose **Show Values As → % of Grand Total** to see each cell as a share of the whole.

## Step 5: Filter with a Filters field

Drag **Salesperson** to the **Filters** area. A dropdown appears above the pivot table so you can show one person's sales at a time.

## Step 6: Group dates by month

If your data has a Date column, add it to Rows. In many Excel versions dates group automatically; if not, right-click a date, choose **Group**, and select **Months** and **Years**. This turns hundreds of daily rows into a tidy monthly report.

## Step 7: Refresh when data changes

A pivot table does **not** update by itself when the source data changes. Click inside it and choose **PivotTable Analyze → Refresh** (or **Data → Refresh All**).

## Common problems

| Problem | Likely cause |
|---|---|
| New rows are missing | You did not refresh, or the source is not a table and the range is fixed. |
| Amounts are counted instead of summed | The Amount column contains text. Convert it to numbers. |
| Blank appears in the rows | The source data has empty cells in that column. |
| Field list disappears | Click inside the pivot table. The panel only shows when it is selected. |

## Pivot table or SUMIFS?

Use a **pivot table** to explore data quickly and build summaries that you can rearrange. Use [SUMIFS](/excel/excel-sumifs-tutorial/) when you need one specific number inside a formatted report or a dashboard cell.

## Next steps

Turn your pivot tables into charts with filter buttons in the [Excel sales dashboard guide](/dashboards/excel-sales-dashboard-pivot-charts-slicers/).
