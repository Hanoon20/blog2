---
title: "XLOOKUP vs VLOOKUP: Which Should You Use in Excel?"
description: "Compare XLOOKUP and VLOOKUP with the same price list: syntax, left-side lookups, missing values and which Excel versions support each, with examples."
category: excel
image: /images/xlookup-vs-vlookup.png
imageAlt: "Illustration comparing a VLOOKUP formula and an XLOOKUP formula that both return 3.25 from a price list."
tags: ["XLOOKUP", "VLOOKUP", "Excel lookup", "formulas"]
publishedDate: 2026-11-29
updatedDate: 2026-12-05
seoTitle: "XLOOKUP vs VLOOKUP in Excel: Differences and Examples"
seoDescription: "XLOOKUP vs VLOOKUP explained with one price list: syntax, left lookups, not-found values and Excel version support, so you can choose the right one."
related: ["google-sheets-functions-small-business", "excel-pivot-table-beginners"]
status: published
---
Both functions find a value in a table and return something from the same row. XLOOKUP is the newer one and fixes most of VLOOKUP's frustrations. This guide compares them using the same small price list so you can see the difference.

## The sample data

Enter this in cells **A1:C4**:

| ID | Name | Price |
|---|---|---|
| P001 | Pen | 1.50 |
| P002 | Notebook | 3.25 |
| P003 | Stapler | 8.00 |

## The same lookup, both ways

Find the price of product `P002`:

```text
=VLOOKUP("P002", A2:C4, 3, FALSE)
=XLOOKUP("P002", A2:A4, C2:C4)
```

Both return **3.25**.

- **VLOOKUP** needs the whole table, the **column number** to return (3 means the third column), and `FALSE` to ask for an exact match.
- **XLOOKUP** takes the column to search and the column to return as two separate ranges, so there is no column counting.

## Looking to the left

VLOOKUP can only return values to the **right** of the column it searches. To find the ID for the product named Stapler, VLOOKUP cannot do it directly. XLOOKUP can:

```text
=XLOOKUP("Stapler", B2:B4, A2:A4)
```

Result: **P003**.

## Handling missing values

If the value does not exist, both return `#N/A`. XLOOKUP has a built-in fourth argument for that case:

```text
=XLOOKUP("P009", A2:A4, C2:C4, "Not found")
```

With VLOOKUP you would wrap the formula:

```text
=IFERROR(VLOOKUP("P009", A2:C4, 3, FALSE), "Not found")
```

## Return more than one column

XLOOKUP can return several columns at once. Select the name and price columns as the return range:

```text
=XLOOKUP("P003", A2:A4, B2:C4)
```

The result spills into two cells: **Stapler** and **8.00**. With VLOOKUP you would write one formula for each column. Keep the cells to the right empty, or you will see a `#SPILL!` error in Excel.

## Search by part of a word

XLOOKUP needs match mode `2` before it treats `*` and `?` as wildcards:

```text
=XLOOKUP("Note*", B2:B4, C2:C4, "Not found", 2)
```

Result: **3.25**, the price of Notebook.

## The approximate match trap

If you leave out the last argument of VLOOKUP, it defaults to an **approximate** match, which expects sorted data and can silently return a wrong row. Always type `FALSE` for an exact match. XLOOKUP defaults to an exact match, which is much safer.

## When an approximate match is useful

Discount bands are a good example. Enter this in **E1:F5**:

| Minimum quantity | Discount |
|---|---|
| 0 | 0% |
| 10 | 5% |
| 50 | 10% |
| 100 | 15% |

An order of 60 units should get 10%:

```text
=XLOOKUP(60, E2:E5, F2:F5, , -1)
=VLOOKUP(60, E2:F5, 2, TRUE)
```

Both return **10%**. In XLOOKUP, `-1` means "exact match, or the next smaller value". The empty space between the two commas skips the not-found argument. VLOOKUP needs the first column sorted from smallest to largest.

## Find the latest entry

Enter this order list in **H1:I5**:

| ID | Quantity |
|---|---|
| P001 | 5 |
| P002 | 3 |
| P001 | 12 |
| P003 | 1 |

A normal lookup finds the first P001 row. Search mode `-1` starts from the bottom:

```text
=XLOOKUP("P001", H2:H5, I2:I5)
=XLOOKUP("P001", H2:H5, I2:I5, "Not found", 0, -1)
```

The first returns **5** and the second returns **12**. This is handy for the most recent price or stock count, as long as new rows are added at the bottom.

## The option for older Excel: INDEX and MATCH

If your file must work in Excel 2016 or 2019 and you need to look to the left, combine two functions:

```text
=INDEX(A2:A4, MATCH("Stapler", B2:B4, 0))
```

Result: **P003**. `MATCH` finds the position of Stapler and `INDEX` returns the ID at that position. The `0` asks for an exact match.

## Side-by-side

| | VLOOKUP | XLOOKUP |
|---|---|---|
| Looks to the left | No | Yes |
| Return column | Number you count | A range you select |
| Default match | Approximate | Exact |
| Not-found value | Needs IFERROR | Built-in argument |
| Breaks if you insert a column | Yes, column number may be wrong | No |
| Available in | All Excel versions | Excel 365, Excel 2021 and later, Excel for the web |

Google Sheets also supports XLOOKUP, so these examples work there too.

## Which should you use?

- Use **XLOOKUP** if everyone who opens the file has a version of Excel that supports it. It is clearer and safer.
- Use **VLOOKUP** if the file is shared with people on older Excel versions such as 2016 or 2019, because XLOOKUP will show an error for them.
- If you are building something new and are not sure, check your version first with a quick test: type `=XLOOKUP(1,{1},{2})`. A result of 2 means it works.

## Common problems

| Problem | Likely cause |
|---|---|
| `#N/A` although the value exists | Extra spaces, or the lookup value is text in one place and a number in the other. |
| `#NAME?` on XLOOKUP | Your Excel version does not support it. |
| Wrong value returned by VLOOKUP | You left out FALSE, or the column number is off after a column was inserted. |

## Practice questions

1. What is the name of product P001?
2. What discount does an order of 100 units get?
3. What should the formula show for product P010?

Answers:

1. `=XLOOKUP("P001", A2:A4, B2:B4)` gives **Pen**.
2. `=XLOOKUP(100, E2:E5, F2:F5, , -1)` gives **15%**.
3. `=XLOOKUP("P010", A2:A4, B2:B4, "Not found")` gives **Not found**.

## Next steps

For a full list of the functions most useful in small businesses, see [10 functions every small business owner should know](/google-sheets/google-sheets-functions-small-business/).
