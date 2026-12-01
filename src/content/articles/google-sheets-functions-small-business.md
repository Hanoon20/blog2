---
title: "10 Google Sheets Functions Every Small Business Owner Should Know"
description: "Ten Google Sheets functions that cover most small business tasks, from conditional totals to lookups and reports, each with a short example you can copy."
category: google-sheets
image: /images/google-sheets-functions-small-business.png
imageAlt: "Illustration of ten Google Sheets function cards including SUMIFS, XLOOKUP, FILTER and QUERY."
tags: ["Google Sheets functions", "small business", "formulas", "beginners"]
publishedDate: 2026-11-29
seoTitle: "10 Google Sheets Functions Every Small Business Needs"
seoDescription: "Learn the 10 Google Sheets functions small business owners use most, with simple copy-ready examples for totals, lookups, filters and reports."
related: ["how-to-use-query-function", "excel-sumifs-tutorial", "xlookup-vs-vlookup"]
status: published
---
You do not need to learn hundreds of functions. These ten cover most of what a small business does in a spreadsheet: totalling sales, counting orders, looking up prices, cleaning up reports and building summaries. The examples use a sales table in **A1:D** with these headings: Date, Product, Region, Sales.

## 1. SUMIFS: total with conditions

```text
=SUMIFS(D2:D, C2:C, "North")
```

Adds up Sales only for rows where Region is North. Add more pairs of range and criteria to apply more conditions. See the [SUMIFS tutorial](/excel/excel-sumifs-tutorial/).

## 2. COUNTIFS: count with conditions

```text
=COUNTIFS(C2:C, "North", D2:D, ">500")
```

Counts North orders larger than 500.

## 3. IF: make a decision

```text
=IF(D2>=1000, "Large", "Small")
```

Labels each sale. IF is the building block for statuses such as Paid, Overdue or Reorder.

## 4. IFERROR: hide errors you expect

```text
=IFERROR(D2/E2, 0)
```

Returns 0 instead of an error such as a divide by zero. Use it carefully: it can also hide real mistakes, so test before wrapping.

## 5. XLOOKUP: find a value in a table

```text
=XLOOKUP(A2, Products!A:A, Products!C:C, "Not found")
```

Looks up the value in A2 in one column and returns the matching value from another, or "Not found". Read the [XLOOKUP vs VLOOKUP guide](/excel/xlookup-vs-vlookup/) for details.

## 6. FILTER: show only matching rows

```text
=FILTER(A2:D, C2:C="North")
```

Returns every North row in a new area, and updates when the data changes.

## 7. UNIQUE: remove duplicates

```text
=UNIQUE(B2:B)
```

Lists each product once. Useful for building dropdown lists and category tables.

## 8. ARRAYFORMULA: fill a whole column with one formula

```text
=ARRAYFORMULA(IF(D2:D="", "", D2:D*1.1))
```

Calculates 110% of every Sales value (a 10% uplift, for example) down the whole column. New rows are included automatically, and blank rows stay empty.

## 9. QUERY: build reports with one formula

```text
=QUERY(A1:D, "select B, sum(D) group by B", 1)
```

Groups and totals data in one step. It is the most powerful function on this list, and it has its own [QUERY guide](/google-sheets/how-to-use-query-function/).

## 10. TEXT: format dates and numbers

```text
=TEXT(A2, "mmm yyyy")
```

Turns a date such as 2026-11-05 into `Nov 2026`, handy for monthly labels and report titles.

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
