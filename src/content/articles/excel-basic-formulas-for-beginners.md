---
title: "12 Excel Formulas Every New Employee Should Know (With Examples)"
description: "Learn the 12 basic Excel formulas used in almost every office job, with simple examples and results you can check: SUM, IF, ROUND, TRIM, TODAY and more."
category: excel
image: /images/excel-basic-formulas-for-beginners.png
imageAlt: "Cover illustration showing stacked Excel formula cards for SUM, AVERAGE and IF with their results."
tags: ["Excel formulas", "Excel for beginners", "office skills", "SUM and AVERAGE"]
publishedDate: 2026-11-30
seoTitle: "12 Basic Excel Formulas Every Beginner Should Know"
seoDescription: "The 12 basic Excel formulas for new employees and students, with simple examples and checkable results: SUM, AVERAGE, IF, ROUND, TRIM, TODAY and more."
related: ["google-sheets-for-beginners-tutorial", "excel-sumifs-tutorial", "xlookup-vs-vlookup"]
status: published
---
Most office spreadsheet work uses the same small set of formulas. Learn these twelve and you can total an order, find the highest sale, clean up messy text and show today's date. Every example below uses one small table, so you can type it in and check each answer.

## The sample data

Type this into cells **A1:D4**. In **D2** enter `=B2*C2` and fill it down to D4.

| Item | Qty | Price | Line total |
|---|---|---|---|
| Pens | 10 | 1.50 | 15.00 |
| Notebooks | 5 | 3.25 | 16.25 |
| Staplers | 2 | 8.00 | 16.00 |

Formulas always start with `=`. A range such as `D2:D4` means "from D2 down to D4".

## 1. SUM: add numbers

```text
=SUM(D2:D4)
```

Result: **47.25** (15 + 16.25 + 16).

## 2. AVERAGE: the mean

```text
=AVERAGE(D2:D4)
```

Result: **15.75**.

## 3. COUNT: how many numbers

```text
=COUNT(B2:B4)
```

Result: **3**. COUNT only counts cells that contain numbers.

## 4. COUNTA: how many filled cells

```text
=COUNTA(A1:A4)
```

Result: **4**. COUNTA counts anything that is not empty, including the heading and text.

## 5. MAX and 6. MIN

```text
=MAX(D2:D4)    → 16.25
=MIN(D2:D4)    → 15
```

## 7. ROUND: tidy decimals

```text
=ROUND(AVERAGE(D2:D4), 1)
```

Result: **15.8**. The second number is how many decimal places to keep.

## 8. IF: make a decision

```text
=IF(D2>=16, "Big order", "Small order")
```

For D2 (15) the result is **Small order**. Fill down and D3 shows **Big order**. The pattern is `IF(test, result if true, result if false)`.

## 9. SUMIF: total only some rows

```text
=SUMIF(B2:B4, ">=5", D2:D4)
```

Result: **31.25**. It adds the line totals only where Qty is 5 or more (15 + 16.25). For several conditions, see the [SUMIFS tutorial](/excel/excel-sumifs-tutorial/).

## 10. TRIM: remove extra spaces

If A6 holds `  hello    world ` with stray spaces:

```text
=TRIM(A6)
```

Result: **hello world**. TRIM is the first thing to try when a lookup fails for no obvious reason.

## 11. Join text with &

```text
=A2&" x"&B2
```

Result: **Pens x10**. The `&` symbol glues text and cell values together.

## 12. TODAY: the current date

```text
=TODAY()
```

It shows today's date and updates every day, which is useful for due dates and "days left" calculations such as `=D8-TODAY()`.

## Two habits that save hours

**Absolute references.** When you copy a formula, cell references move. To lock one, add dollar signs: `$B$1`. Press **F4** after clicking a reference to add them. Use this for a tax rate or a fixed price that every row should refer to.

**Check the result.** After writing a formula, ask yourself whether the answer is the right size. If three line totals of about 16 give 47.25, that is believable. If you get 4725, something is wrong.

## Common errors and what they mean

| Error | Meaning | Usual fix |
|---|---|---|
| `#DIV/0!` | Dividing by zero or an empty cell | Check the divisor, or wrap in IFERROR |
| `#NAME?` | Excel does not recognise a name | Check the spelling of the function |
| `#VALUE!` | Wrong type of data, for example text in a calculation | Look for text typed where a number belongs |
| `#REF!` | A referenced cell was deleted | Rewrite the reference |
| `####` | The column is too narrow | Widen the column |

## Practise this week

1. Rebuild the table above and check every result.
2. Add a new row and make sure the totals update.
3. Replace the item names with your own project and write formulas for your real data.

## Keep learning

Move on to lookups with [XLOOKUP vs VLOOKUP](/excel/xlookup-vs-vlookup/), summarise data with [pivot tables](/excel/excel-pivot-table-beginners/), or compare with the free Google version in the [Google Sheets beginner tutorial](/google-sheets/google-sheets-for-beginners-tutorial/).
