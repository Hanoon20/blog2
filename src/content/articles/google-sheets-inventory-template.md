---
title: "Free Google Sheets Inventory Template: Build Yours in 20 Minutes"
description: "A complete layout and formulas for a Google Sheets inventory tracker with stock in, stock out, reorder alerts and stock value. Copy the structure and build it free."
category: templates
image: /images/google-sheets-inventory-template.png
imageAlt: "Illustration of an inventory table with on-hand quantities, reorder levels and status labels, beside totals for items to reorder and products tracked."
tags: ["inventory", "template", "Google Sheets", "stock control"]
publishedDate: 2026-11-28
updatedDate: 2026-11-29
seoTitle: "Free Google Sheets Inventory Template (Step-by-Step Build)"
seoDescription: "Build a free inventory tracker in Google Sheets with stock in/out, automatic on-hand quantities, reorder status and stock value. Layout and formulas included."
related: ["google-apps-script-email-notifications", "build-simple-business-dashboard-google-sheets"]
featured: false
download:
  title: "Inventory tracker template (.xlsx)"
  url: /downloads/inventory-tracker-template.xlsx
status: published
---
This guide gives you the full structure of a simple inventory tracker you can build yourself in about 20 minutes. It records stock coming in and going out, works out quantity on hand automatically, flags items to reorder and totals your stock value. It is built with ordinary formulas, so you can customise every part.

You can download the finished workbook with the button below, or build it yourself by following the layout. To use the .xlsx file in Google Sheets, choose **File → Import → Upload**. The download wraps each formula in `IF(A2="","", ...)` so blank rows stay empty.

## How the template works

Two tabs:

- **Transactions**: a simple log. Every time stock arrives or leaves, you add one row.
- **Inventory**: one row per product. Formulas read the log and calculate what is on hand.

You only ever type into the Transactions tab (and add new products to Inventory), so the numbers stay consistent.

## Step 1: Create the Transactions tab

Name the tab **Transactions** and add these headings in row 1:

| A | B | C | D | E |
|---|---|---|---|---|
| Date | SKU | Type | Quantity | Note |

- **Type** is either `In` (received) or `Out` (sold or used). Add a dropdown: select column C, then **Data → Data validation → Dropdown** with the options `In, Out`.
- **Quantity** is always a positive number.

Example rows:

| Date | SKU | Type | Quantity | Note |
|---|---|---|---|---|
| 2026-11-01 | PEN-01 | In | 100 | Supplier delivery |
| 2026-11-03 | PEN-01 | Out | 25 | Office use |

## Step 2: Create the Inventory tab

Name the tab **Inventory** and add these headings in row 1:

| A | B | C | D | E | F | G | H | I | J | K |
|---|---|---|---|---|---|---|---|---|---|---|
| SKU | Item | Category | Opening stock | Received | Used/Sold | On hand | Reorder level | Unit cost | Stock value | Status |

Type your products into columns A to D, then H and I (SKU, item, category, opening stock, reorder level, unit cost). The other columns are formulas.

## Step 3: Add the formulas in row 2

```text
E2: =SUMIFS(Transactions!$D:$D, Transactions!$B:$B, $A2, Transactions!$C:$C, "In")
F2: =SUMIFS(Transactions!$D:$D, Transactions!$B:$B, $A2, Transactions!$C:$C, "Out")
G2: =D2+E2-F2
J2: =G2*I2
K2: =IF(G2<=H2, "Reorder", "OK")
```

Select E2:K2 (or each formula cell) and drag the fill handle down as far as you have products. Each row now reads only its own SKU from the Transactions log. The SUMIFS function is explained in our [SUMIFS tutorial](/excel/excel-sumifs-tutorial/).

## Step 4: Highlight items to reorder

1. Select **K2:K1000**.
2. Choose **Format → Conditional formatting**.
3. Under "Format cells if", choose **Text is exactly** and type `Reorder`.
4. Pick a light red fill and click **Done**.

## Step 5: Add summary totals

Put these in cells above or beside the table (for example in M1:N3):

```text
Total stock value:  =SUM(J2:J)
Items to reorder:   =COUNTIF(K2:K, "Reorder")
Number of products: =COUNTA(A2:A)
```

## Test it

Enter one product with opening stock 50, reorder level 10 and unit cost 2. Add an `Out` transaction of 45 for that SKU. You should see On hand = 5, Stock value = 10 and Status = Reorder. If so, the whole chain works.

## Tips for using it every day

- Always type the SKU exactly as it appears in the Inventory tab. A typo means that transaction is not counted.
- Never overwrite the formula columns. Protect them under **Data → Protect sheets and ranges**.
- Do a physical stock count now and then and compare it with On hand.

## Take it further

- Get an automatic email when stock runs low with [Google Apps Script](/automation/google-apps-script-email-notifications/). The script is written for exactly this layout.
- Turn the numbers into charts with the [business dashboard guide](/dashboards/build-simple-business-dashboard-google-sheets/).
