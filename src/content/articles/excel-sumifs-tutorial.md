---
title: "Excel SUMIFS Function: Practical Examples"
description: "Learn how to total values that meet one or more conditions with the Excel SUMIFS function, using clear, checkable examples."
category: excel
image: /images/excel-sumifs-tutorial.png
imageAlt: "Illustration of an Excel sales table with the North rows highlighted and a SUMIFS formula giving a total of 2850."
tags: ["SUMIFS", "Excel formulas", "conditional sum"]
publishedDate: 2026-11-28
seoTitle: "Excel SUMIFS Function: Practical Examples for Beginners"
seoDescription: "Learn the Excel SUMIFS function with practical examples: multiple criteria, comparison operators, wildcards, cell references and common errors."
related: ["how-to-use-query-function"]
status: published
---
`SUMIFS` adds up numbers only when every condition you set is met, for example total sales for one region and one product. The same function works in Google Sheets.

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

All eight amounts add up to 5500, which helps you sanity-check the results below.

## The syntax

```text
=SUMIFS(sum_range, criteria_range1, criteria1, [criteria_range2, criteria2], ...)
```

The range you want to **add** comes first. Then each condition is a pair: where to look, and what to look for.

## Example 1: one condition

```text
=SUMIFS(D2:D9, A2:A9, "North")
```

Result: **2850** (1200 + 300 + 1000 + 350).

## Example 2: two conditions

```text
=SUMIFS(D2:D9, A2:A9, "North", B2:B9, "Laptop")
```

Result: **2200** (1200 + 1000). A row must match both conditions.

## Example 3: comparison operators

Put the operator and the number inside quotes:

```text
=SUMIFS(D2:D9, B2:B9, "Laptop", D2:D9, ">=1000")
```

Result: **3300** (1200 + 1100 + 1000). Use `"<>North"` for "not North", which returns **2650** here.

## Example 4: wildcards

```text
=SUMIFS(D2:D9, C2:C9, "A*")
```

`*` matches any characters. This totals salespeople whose name starts with A, giving **1500** (Asha: 1200 + 300). Use `?` for exactly one character.

## Example 5: criteria from cells

Type a region in **F2**, then:

```text
=SUMIFS($D$2:$D$9, $A$2:$A$9, F2)
```

To join an operator with a cell, use `">="&G1`. For a date range, add a Date column in E and use:

```text
=SUMIFS(D2:D9, E2:E9, ">="&G1, E2:E9, "<="&G2)
```

<div class="callout">

**Watch out:** `SUMIF` (single condition) puts the sum range **last**, while `SUMIFS` puts it **first**. Mixing them up is a very common mistake.

</div>

## Common problems

| Problem | Fix |
|---|---|
| `#VALUE!` | All ranges must be the same size and shape. |
| Result is 0 but you expect a total | Numbers stored as text, or extra spaces in the criteria column. |
| Operator ignored | Wrap it in quotes, for example `">500"`, not `>500`. |
| Wildcard not working | Make sure the criteria is text such as `"A*"`; use `~*` to find a literal asterisk. |

## Where to go next

For filtering and grouping in Google Sheets with a single formula, see the [QUERY function guide](/google-sheets/how-to-use-query-function/).
