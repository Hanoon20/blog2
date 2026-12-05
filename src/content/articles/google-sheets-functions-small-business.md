---
title: "10 Google Sheets Functions Every Small Business Owner Should Know"
description: "Ten Google Sheets functions that cover most small business tasks, from conditional totals to lookups and reports, each with a short example you can copy."
category: google-sheets
image: /images/google-sheets-functions-small-business.png
imageAlt: "Illustration of ten Google Sheets function cards including SUMIFS, XLOOKUP, FILTER and QUERY."
tags: ["Google Sheets functions", "small business", "formulas", "beginners"]
publishedDate: 2026-11-29
updatedDate: 2026-12-05
seoTitle: "10 Google Sheets Functions Every Small Business Needs"
seoDescription: "Learn the 10 Google Sheets functions small business owners use most, with simple copy-ready examples for totals, lookups, filters and reports."
related: ["how-to-use-query-function", "excel-sumifs-tutorial", "xlookup-vs-vlookup"]
status: published
---
You do not need to learn hundreds of functions. These ten cover most of what a small business does in a spreadsheet: totalling sales, counting orders, looking up prices, cleaning up reports and building summaries. The examples all use the same small sales table, so you can type it in and check every result.

## Sample data

Enter this in **A1:D7** on a new sheet:

| Date | Product | Region | Sales |
|---|---|---|---|
| 2026-11-02 | Pen | North | 450 |
| 2026-11-05 | Notebook | South | 1200 |
| 2026-11-09 | Stapler | North | 800 |
| 2026-11-12 | Pen | East | 300 |
| 2026-11-18 | Notebook | North | 650 |
| 2026-11-24 | Stapler | South | 1500 |

Total sales are 4900.

## 1. SUMIFS: total with conditions

```text
=SUMIFS(D2:D, C2:C, "North")
```

Result: **1900**. It adds up Sales only for rows where Region is North. Add more pairs of range and criteria to apply more conditions. See the [SUMIFS tutorial](/excel/excel-sumifs-tutorial/).

## 2. COUNTIFS: count with conditions

```text
=COUNTIFS(C2:C, "North", D2:D, ">500")
```

Result: **2**. It counts North orders larger than 500.

## 3. IF: make a decision

```text
=IF(D2>=1000, "Large", "Small")
```

Copy it down from row 2. The first sale shows Small and the second shows Large. IF is the building block for statuses such as Paid, Overdue or Reorder.

## 4. IFERROR: hide errors you expect

```text
=IFERROR(AVERAGEIFS(D2:D, C2:C, "West"), 0)
```

There are no West sales, so the average alone would show a divide by zero error. This shows **0** instead. Use it carefully: it can also hide real mistakes, so test before wrapping.

## 5. XLOOKUP: find a value in a table

```text
=XLOOKUP(B2, Products!A:A, Products!B:B, "Not found")
```

First make a second sheet named **Products** with product names in column A and prices in column B: Pen 1.50, Notebook 3.25, Stapler 8.00. The formula looks up the product in B2 and returns its price, here **1.50**, or "Not found". Read the [XLOOKUP vs VLOOKUP guide](/excel/xlookup-vs-vlookup/) for details.

## 6. FILTER: show only matching rows

```text
=FILTER(A2:D, C2:C="North")
```

Put it in an empty area such as F2. It returns the three North rows and updates when the data changes.

## 7. UNIQUE: remove duplicates

```text
=UNIQUE(B2:B)
```

Lists Pen, Notebook and Stapler once each. Useful for building dropdown lists and category tables.

## 8. ARRAYFORMULA: fill a whole column with one formula

```text
=ARRAYFORMULA(IF(D2:D="", "", D2:D*1.1))
```

Calculates 110% of every Sales value down the whole column: 495, 1320, 880 and so on. Put it in an empty column with nothing below it. New rows are included automatically, and blank rows stay empty.

## 9. QUERY: build reports with one formula

```text
=QUERY(A1:D, "select B, sum(D) where B is not null group by B", 1)
```

Groups and totals by product: Notebook **1850**, Pen **750**, Stapler **2300**. It is the most powerful function on this list, and it has its own [QUERY guide](/google-sheets/how-to-use-query-function/).

## 10. TEXT: format dates and numbers

```text
=TEXT(A2, "mmm yyyy")
```

Turns the date in A2 into `Nov 2026`, handy for monthly labels and report titles.

## Combine functions for real questions

**How much did we sell in the first half of November?**

```text
=SUMIFS(D2:D, A2:A, ">="&DATE(2026,11,1), A2:A, "<="&DATE(2026,11,15))
```

Result: **2750**.

**Which sales were the biggest?**

```text
=SORT(FILTER(A2:D, D2:D>=800), 4, FALSE)
```

Lists the sales of 800 or more, largest first: 1500, 1200, 800.

**What share of sales came from the North?**

```text
=IFERROR(SUMIFS(D2:D, C2:C, "North") / SUM(D2:D), 0)
```

Format the cell as a percentage to see about **38.8%**.

## Common mistakes

| Mistake | What happens | Fix |
|---|---|---|
| Numbers typed with text, such as `450 Rs` | Totals ignore them | Type the number only and use number formatting for currency |
| Dates typed as text | Date conditions return 0 | Enter dates as yyyy-mm-dd and check they align right |
| Ranges of different sizes in SUMIFS | Error | Keep all ranges the same height |
| Data in the way of FILTER or UNIQUE | `#REF!` | Clear the cells below and beside the formula |

## Quick reference

| Function | Use it to |
|---|---|
| SUMIFS | Total with conditions |
| COUNTIFS | Count with conditions |
| IF | Choose between two results |
| IFERROR | Replace expected errors |
| XLOOKUP | Find matching values |
| FILTER | Show matching rows |
| UNIQUE | List each value once |
| ARRAYFORMULA | Apply a formula to a whole column |
| QUERY | Group, filter and sort in one formula |
| TEXT | Format dates and numbers as text |

## How to learn them

Do not memorise all ten at once. Pick the one that solves a task you do every week, try the example on a copy of your own data, and add the next function when you need it.

## Next steps

Put these functions to work in a [business dashboard](/dashboards/build-simple-business-dashboard-google-sheets/), or ask an AI assistant to draft formulas and check them using the [safe AI formula method](/ai-workflows/use-ai-to-write-spreadsheet-formulas/).
