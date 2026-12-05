---
title: "Excel SUMIFS Function: Practical Examples"
description: "Learn how to total values that meet one or more conditions with the Excel SUMIFS function, using clear, checkable examples."
category: excel
image: /images/excel-sumifs-tutorial.png
imageAlt: "Illustration of an Excel sales table with the North rows highlighted and a SUMIFS formula giving a total of 2850."
tags: ["SUMIFS", "Excel formulas", "conditional sum"]
publishedDate: 2026-11-28
updatedDate: 2026-12-05
seoTitle: "Excel SUMIFS Function: Practical Examples for Beginners"
seoDescription: "Learn the Excel SUMIFS function with practical examples: multiple criteria, comparison operators, wildcards, cell references and common errors."
related: ["how-to-use-query-function"]
status: published
---
`SUMIFS` adds up numbers only when every condition you set is met, for example total sales for one region and one product. The same function works in Google Sheets.

## The sample data

Enter this in cells **A1:E9**:

| Region | Product | Salesperson | Amount | Date |
|---|---|---|---|---|
| North | Laptop | Asha | 1200 | 2026-01-05 |
| South | Laptop | Ben | 900 | 2026-01-12 |
| North | Monitor | Asha | 300 | 2026-01-20 |
| East | Laptop | Chen | 1100 | 2026-02-03 |
| North | Laptop | Dev | 1000 | 2026-02-14 |
| South | Monitor | Ben | 250 | 2026-02-25 |
| East | Monitor | Chen | 400 | 2026-03-04 |
| North | Monitor | Dev | 350 | 2026-03-18 |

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

To join an operator with a cell, use `">="&G1`.

## Example 6: a date range

Total the sales made in February 2026:

```text
=SUMIFS(D2:D9, E2:E9, ">="&DATE(2026,2,1), E2:E9, "<="&DATE(2026,2,28))
```

Result: **2350** (1100 + 1000 + 250). The same date column is used twice, once for the start and once for the end. If you keep the start date in G1 and the end date in G2, replace the two `DATE` parts with `G1` and `G2`.

## Example 7: this region OR that region

`SUMIFS` conditions work as AND. To total North **or** East, give a list in curly braces and wrap the formula in `SUM`:

```text
=SUM(SUMIFS(D2:D9, A2:A9, {"North","East"}))
```

Result: **4350** (2850 for North plus 1500 for East). This form is for Excel. In Google Sheets, wrap it as `=SUM(ARRAYFORMULA(SUMIFS(D2:D9, A2:A9, {"North","East"})))`.

## Build a summary table

You can turn one formula into a small report. Type `North`, `South` and `East` in **G2:G4**, then `Laptop` in **H1** and `Monitor` in **I1**. Put this in **H2** and copy it across and down:

```text
=SUMIFS($D$2:$D$9, $A$2:$A$9, $G2, $B$2:$B$9, H$1)
```

| Region | Laptop | Monitor |
|---|---|---|
| North | 2200 | 650 |
| South | 900 | 250 |
| East | 1100 | 400 |

The dollar signs do the work. `$G2` always reads the region from column G, `H$1` always reads the product from row 1, and the data ranges never move. The six results add up to 5500, so nothing has been missed.

To show a share of the total, divide by the sum of all amounts and format the cell as a percentage:

```text
=SUMIFS(D2:D9, A2:A9, "North") / SUM(D2:D9)
```

North is about **51.8%** of sales.

## Related functions with the same pattern

Once you understand the criteria pairs, these are easy:

| Formula | What it returns | Result |
|---|---|---|
| `=COUNTIFS(A2:A9, "North")` | Number of North rows | 4 |
| `=AVERAGEIFS(D2:D9, A2:A9, "North")` | Average North sale | 712.5 |
| `=MAXIFS(D2:D9, A2:A9, "North")` | Largest North sale | 1200 |
| `=MINIFS(D2:D9, A2:A9, "North")` | Smallest North sale | 300 |

`MAXIFS` and `MINIFS` need Microsoft 365, Excel 2019 or later.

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

## Practice questions

Try these before reading the answers.

1. What did Ben sell in total?
2. What is the total of Monitor sales below 350?
3. What is the total of Monitor sales outside the North region?

Answers:

1. `=SUMIFS(D2:D9, C2:C9, "Ben")` gives **1150**.
2. `=SUMIFS(D2:D9, B2:B9, "Monitor", D2:D9, "<350")` gives **550**.
3. `=SUMIFS(D2:D9, B2:B9, "Monitor", A2:A9, "<>North")` gives **650**.

## Where to go next

For filtering and grouping in Google Sheets with a single formula, see the [QUERY function guide](/google-sheets/how-to-use-query-function/).
