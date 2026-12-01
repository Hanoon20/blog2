---
title: "How to Build a Sales Dashboard in Excel with PivotCharts and Slicers"
description: "Build an interactive Excel sales dashboard step by step using pivot tables, PivotCharts and slicers so you can filter every chart with a single click."
category: dashboards
image: /images/excel-sales-dashboard-pivot-charts-slicers.png
imageAlt: "Illustration of an Excel dashboard with slicer buttons, a regional bar chart and a product share donut chart."
tags: ["Excel dashboard", "PivotChart", "slicers", "sales report"]
publishedDate: 2026-11-29
seoTitle: "Excel Sales Dashboard with PivotCharts and Slicers"
seoDescription: "Create an interactive Excel sales dashboard with pivot tables, PivotCharts and slicers, step by step, so one click filters every chart."
related: ["excel-pivot-table-beginners", "build-simple-business-dashboard-google-sheets", "excel-sumifs-tutorial"]
status: published
---
An Excel dashboard becomes interactive when you add slicers: buttons that filter several charts at once. This guide builds one from a simple sales table, using only built-in Excel features.

This guide assumes you can already create a pivot table. If not, start with the [pivot table guide](/excel/excel-pivot-table-beginners/).

## The data

Use a sales table with these columns, converted to an Excel Table (**Ctrl + T**) and named `tblSales` under **Table Design → Table Name**:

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

## Step 1: Create the pivot tables

Insert two pivot tables on a new sheet named **Calc**:

1. **Sales by region**: Region in Rows, Sum of Amount in Values.
2. **Sales by product**: Product in Rows, Sum of Amount in Values.

For this data, sales by region are North 2850, South 1150 and East 1500, and sales by product are Laptop 4200 and Monitor 1300. Both total 5500.

## Step 2: Add PivotCharts

1. Click inside the region pivot table and choose **PivotTable Analyze → PivotChart**. Pick a **Clustered Column** chart.
2. Click inside the product pivot table and insert a **Doughnut** or **Bar** chart.

Cut each chart (Ctrl + X) and paste it onto a new sheet called **Dashboard**.

## Step 3: Add a slicer

1. Click inside a pivot table.
2. Choose **PivotTable Analyze → Insert Slicer** and tick **Salesperson** (or Product, Region).
3. Click OK. A panel of buttons appears.

Click a button and the connected pivot table and chart filter instantly. Hold **Ctrl** to select several buttons.

## Step 4: Connect the slicer to every pivot table

By default a slicer controls only one pivot table. To control both:

1. Right-click the slicer and choose **Report Connections**.
2. Tick both pivot tables and click OK.

Now one click on **Asha** updates the region chart and the product chart together. Slicers can only connect to pivot tables created from the same source data.

## Step 5: Add a KPI cell

Slicers do not filter normal formulas, so for a total that responds to filters, use a pivot table too: create a pivot with only **Sum of Amount** in Values, connect the slicer to it, and link a cell on the Dashboard to its value. As a simple fixed total, a formula works:

```text
=SUM(tblSales[Amount])
```

This always shows the overall total of 5500, regardless of slicer choices, so label it clearly as "All sales".

## Step 6: Tidy the dashboard

- Hide gridlines: **View → untick Gridlines**.
- Align the charts and slicer on a clean grid, with the slicer on the left.
- Give every chart a clear title and remove clutter such as legends you do not need.
- Hide the **Calc** sheet's gridlines, or hide the sheet entirely with right-click and Hide.

## Step 7: Keep it up to date

Pivot tables do not refresh automatically. After adding data, choose **Data → Refresh All**. Because the source is a table, new rows are included.

## Common problems

| Problem | Likely cause |
|---|---|
| Slicer does not change a chart | That pivot table is not ticked in Report Connections. |
| New rows are not included | The pivot source is a fixed range, not the table. Change the data source to `tblSales`. |
| Slicer is greyed out | The file is saved in an old format, or you clicked outside the pivot table. |
| KPI does not change with the slicer | It uses a normal formula. Use a connected pivot table instead. |

## Next steps

Prefer Google Sheets? See the [Google Sheets business dashboard guide](/dashboards/build-simple-business-dashboard-google-sheets/), which uses formulas and a dropdown filter instead of slicers.
