---
title: "Google Sheets QUERY Function Explained for Beginners"
description: "Learn how the Google Sheets QUERY function works, with copy-ready examples for filtering, grouping, sorting and summarising your data."
category: google-sheets
image: /images/how-to-use-query-function.png
imageAlt: "Illustration of a sales table in Google Sheets with the North rows highlighted and a QUERY formula returning only those rows."
tags: ["QUERY function", "Google Sheets formulas", "data analysis"]
publishedDate: 2026-11-28
updatedDate: 2026-11-29
seoTitle: "Google Sheets QUERY Function: Beginner's Guide with Examples"
seoDescription: "A beginner-friendly guide to the Google Sheets QUERY function: select, where, group by, order by and label, with worked examples and common errors."
related: ["excel-sumifs-tutorial"]
featured: true
status: published
---
The `QUERY` function lets you filter, sort and summarise a table with a short, SQL-like instruction. One formula can replace several filters, pivot tables and `SUMIF` formulas. This guide uses a small sales table so you can follow along and check each result yourself.

## The sample data

Paste this into a new sheet, starting at cell **A1**:

| Date | Product | Region | Sales |
|---|---|---|---|
| 2026-01-05 | Laptop | North | 1200 |
| 2026-01-12 | Monitor | South | 300 |
| 2026-01-20 | Laptop | South | 900 |
| 2026-02-03 | Keyboard | North | 80 |
| 2026-02-14 | Monitor | North | 320 |
| 2026-02-21 | Laptop | North | 1000 |
| 2026-03-02 | Keyboard | South | 90 |
| 2026-03-15 | Monitor | South | 280 |

Make sure the Date column is real dates and the Sales column is real numbers (right-aligned), not text.

## The syntax

```text
=QUERY(data, query, [headers])
```

- **data**: the range, for example `A1:D9`.
- **query**: your instruction, written in quotes.
- **headers**: how many header rows the data has. Use `1` for this table.

When `data` is a normal range, refer to columns by their sheet letters (`A`, `B`, `C`, `D`). Text values inside the query go in single quotes, such as `'North'`.

## Example 1: choose columns

```text
=QUERY(A1:D9, "select B, D", 1)
```

Returns only the Product and Sales columns. Use `select *` to return everything.

## Example 2: filter rows with where

```text
=QUERY(A1:D9, "select * where C = 'North'", 1)
```

Returns the four North rows. For numbers, leave out the quotes:

```text
=QUERY(A1:D9, "select * where D > 500", 1)
```

This returns the three rows with sales above 500 (1200, 900 and 1000). Combine conditions with `and` / `or`.

## Example 3: total by group

```text
=QUERY(A1:D9, "select B, sum(D) group by B", 1)
```

Gives one row per product: Keyboard 170, Laptop 3100 and Monitor 900. Other aggregate functions include `count`, `avg`, `min` and `max`.

## Example 4: sort and limit

```text
=QUERY(A1:D9, "select * order by D desc limit 3", 1)
```

Returns the three biggest sales, largest first.

## Example 5: rename a column

```text
=QUERY(A1:D9, "select B, sum(D) group by B label sum(D) 'Total Sales'", 1)
```

`label` replaces the default heading `sum Sales` with a name you choose.

## Example 6: filter by a date

```text
=QUERY(A1:D9, "select * where A >= date '2026-02-01'", 1)
```

Dates must be written as `date 'yyyy-mm-dd'` inside the query.

## Example 7: use a value from another cell

Type a region in **F1**, then:

```text
=QUERY(A1:D9, "select * where C = '" & F1 & "'", 1)
```

Change F1 and the result updates. For a number in F2, use `"select * where D > " & F2` with no quotes around the cell.

<div class="callout">

**Tip:** build the query one clause at a time. Start with `select *`, confirm it works, then add `where`, then `group by`.

</div>

## Common errors

| Problem | Likely cause |
|---|---|
| `Unable to parse query string` | A typo, a missing quote, or clauses in the wrong order. The order is select, where, group by, order by, limit, label. |
| Empty or missing values in a column | The column mixes numbers and text. QUERY expects one type per column, so clean the data first. |
| Wrong column returned | When `data` is an array such as `{A1:D9}` or `IMPORTRANGE`, use `Col1`, `Col2` instead of letters. |
| First row treated as data | Set the third argument to `1`. |

## Where to go next

If you only need a conditional total, see the [SUMIFS tutorial](/excel/excel-sumifs-tutorial/). To see your totals visually, build a [business dashboard](/dashboards/build-simple-business-dashboard-google-sheets/) from a QUERY result, or learn [10 functions every small business owner should know](/google-sheets/google-sheets-functions-small-business/).
