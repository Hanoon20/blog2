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
Starting a new office job often means working with spreadsheets. You might need to calculate sales totals, check quantities, prepare reports or clean up information copied from different systems.

The good news is that you don't need to know hundreds of Excel functions to get started.

A small group of formulas can handle many everyday spreadsheet tasks. Once you understand these 12, you'll find it much easier to work with numbers, organize information and complete routine office tasks.

In this guide, we'll use one simple example throughout. You can follow along in Excel, enter each formula yourself and compare your results.

## First, let's create a small Excel table

Before trying the formulas, open a blank Excel workbook and enter the following information, starting from cell A1. Type the headings and the three columns of data. Leave the "Line total" column empty for now, because we will calculate it with a formula.

| Item | Qty | Price | Line total |
|---|---:|---:|---:|
| Pens | 10 | 1.50 | |
| Notebooks | 5 | 3.25 | |
| Staplers | 2 | 8.00 | |

Your headings should be in A1:D1, and your three products should occupy rows 2–4.

In cell D2, enter:

`=B2*C2`

This multiplies the quantity by the price. Drag the formula down to D4 to calculate the remaining line totals. You should now see 15.00, 16.25 and 16.00 in D2:D4.

**One thing to remember:** Every Excel formula starts with an equals sign (`=`). Also, a reference such as `D2:D4` means all cells from D2 through D4.

## 1. SUM – Add numbers together

Imagine your manager asks you to calculate the total value of these three products. Instead of adding each number manually, use SUM.

**Formula:**

`=SUM(D2:D4)`

**Result: 47.25**

It adds 15.00, 16.25 and 16.00 together.

SUM is particularly useful when preparing sales reports, calculating expenses, checking stock values or adding up daily transactions.

## 2. AVERAGE – Calculate the average

Sometimes, knowing the total isn't enough. You may also want to know the average value of your sales or expenses.

**Formula:**

`=AVERAGE(D2:D4)`

**Result: 15.75**

Excel adds the three line totals and divides the result by the number of numeric values.

You can use AVERAGE to calculate average sales, employee performance scores or average monthly expenses.

## 3. COUNT – Count cells containing numbers

Suppose you have a list of quantities and want to know how many numeric entries are available.

**Formula:**

`=COUNT(B2:B4)`

**Result: 3**

COUNT only counts cells containing numbers (dates also count, because Excel stores dates as numbers). It does not count ordinary text or empty cells.

This is useful when checking how many records contain numeric information.

## 4. COUNTA – Count cells that are not empty

COUNT and COUNTA sound similar, but they do different jobs.

COUNTA counts cells that contain something, including text, numbers and other non-empty values.

**Formula:**

`=COUNTA(A1:A4)`

**Result: 4**

Why? Because A1 contains the heading Item, while A2, A3 and A4 contain product names.

This is useful when counting customer names, product lists or completed entries in a spreadsheet.

## 5. MAX – Find the highest value

When reviewing sales or expenses, you may want to identify the largest amount.

**Formula:**

`=MAX(D2:D4)`

**Result: 16.25**

MAX returns the largest number in the selected range.

For example, you could use it to find the highest daily sale, most expensive product or largest order.

## 6. MIN – Find the lowest value

MIN does the opposite of MAX. It finds the smallest number in a range.

**Formula:**

`=MIN(D2:D4)`

**Result: 15.00**

This can help you identify the lowest sale, cheapest product or smallest transaction in a report.

## 7. ROUND – Control decimal places

Working with prices and financial reports often means dealing with decimal values.

ROUND changes a number so that it has only the number of decimal places you need. Note that it changes the actual value stored in the cell, not just how it looks. If you only want to change how a number is displayed, use the cell's number format instead.

**Formula:**

`=ROUND(AVERAGE(D2:D4),1)`

**Result: 15.8**

The second argument, `1`, tells Excel to keep one decimal place.

For two decimal places, use `2` instead.

For example:

`=ROUND(15.756,2)`

Result: 15.76.

This is useful when preparing reports and presenting calculated figures neatly.

## 8. IF – Make decisions automatically

This is one of the most useful formulas to learn for everyday office work.

Imagine you want Excel to classify orders as either Big order or Small order based on their line total.

**Formula:**

`=IF(D2>=16,"Big order","Small order")`

**Result for D2: Small order**

Because D2 contains 15.00, it does not meet the condition of 16 or more.

When you copy the formula down, D3 returns Big order because its value is 16.25, and D4 also returns Big order because 16.00 meets the condition of 16 or more.

The IF function follows a simple pattern:

`=IF(condition,value_if_true,value_if_false)`

You can use it to check payment status, identify low stock, classify sales and highlight records that need attention.

## 9. SUMIF – Add only the numbers that meet a condition

Imagine you have a larger product list and only want to calculate the total value of orders where the quantity is five or more.

You don't need to filter the table and add the values manually.

**Formula:**

`=SUMIF(B2:B4,">=5",D2:D4)`

**Result: 31.25**

Here's what each part means:

- `B2:B4` – The range Excel checks.
- `">=5"` – The condition: quantity must be five or more.
- `D2:D4` – The values Excel adds when the condition is met.

Only Pens and Notebooks meet the condition, so Excel adds 15.00 and 16.25.

If you need to apply multiple conditions, see our [SUMIFS tutorial](/excel/excel-sumifs-tutorial/).

## 10. TRIM – Remove unnecessary spaces from text

Have you ever copied a customer name or product code from another system, only to find that an Excel lookup doesn't work?

Sometimes, the problem is extra spaces in the text.

For this example, enter the following text in A6, including the extra spaces:

`   hello world   `

Now enter this in another cell, for example B6:

`=TRIM(A6)`

**Result: hello world**

TRIM removes unnecessary leading and trailing spaces and reduces repeated spaces between words to a single space.

This is particularly helpful when cleaning customer lists, product names and information imported from other systems. (Text copied from web pages sometimes contains non-breaking spaces, which TRIM does not remove.)

A small detail like an extra space can cause unexpected problems when matching text.

## 11. Join text with the & operator

Sometimes, you need to combine information from two different cells into one result.

For example, you may want to display a product name together with its quantity.

**Formula:**

`=A2&" x"&B2`

**Result: Pens x10**

The `&` symbol joins text and cell values together. Strictly speaking, it is an operator rather than a function, but it is used in formulas every day.

You can also use it to combine first and last names, create product descriptions or build simple reference labels.

For example:

`=A2&" - Quantity: "&B2`

Result: Pens - Quantity: 10

## 12. TODAY – Display the current date

If you regularly prepare reports, monitor deadlines or track outstanding payments, knowing today's date can be useful.

**Formula:**

`=TODAY()`

Excel automatically displays the current date and updates it when the workbook recalculates.

You can also use it to calculate how many days remain until a deadline.

For example, enter a future due date in F2, then use this in another cell:

`=F2-TODAY()`

This returns the number of days between today and the due date, provided F2 contains a valid Excel date. If Excel shows the answer as a date instead of a number, change the cell's format to General or Number.

Keep in mind that TODAY is a changing formula. Its result is not a permanently fixed date.

## Two Excel habits that can save you time

Knowing formulas is useful, but understanding how to work with them properly is just as important.

### 1. Learn absolute cell references

When you copy a formula to another row, Excel normally adjusts its cell references automatically.

Sometimes, however, you need a reference to stay fixed.

For example, imagine your tax rate (say 10%, entered as 0.1) is stored in cell G1, away from your table. You want every row in your report to use that same rate to calculate the tax on each line total.

Use an absolute reference in H2:

`=D2*$G$1`

The dollar signs lock the reference to G1. When you copy the formula down to H3 and H4, D2 changes to D3 and D4, but $G$1 stays the same.

You can also select a cell reference in the formula bar and press F4 to toggle reference types in Excel for Windows.

### 2. Always check whether the result makes sense

Don't assume a formula is correct just because Excel displays a number.

Let's say you have three product totals of approximately 15, 16 and 16. A combined total of around 47 makes sense.

If Excel suddenly returns 4,725, stop and check your formula, cell references and number formats.

A quick manual check can prevent mistakes from appearing in your reports.

## Common Excel errors and what they mean

At some point, you'll probably see an error message instead of the result you expected. Don't panic. Most common errors give you a clue about what went wrong.

| Error | What it usually means | What to check |
|---|---|---|
| #DIV/0! | A number is being divided by zero or a blank cell | Check the divisor |
| #NAME? | Excel doesn't recognize a name in the formula | Check function spelling and text quotation marks |
| #VALUE! | The formula contains an unexpected data type | Check whether numbers are stored as text |
| #REF! | A cell reference is no longer valid | Check whether referenced cells were deleted |
| #### | The column is too narrow to display the value, or a date/time result is negative | Widen the column and check the calculation |

These are common causes, not every possible cause. If you encounter an unfamiliar error, check the formula and the data it references before changing anything.

Microsoft also provides a useful guide to [detecting and correcting formula errors in Excel](https://support.microsoft.com/en-us/excel/detect-formula-errors-in-excel).

## Practise these formulas this week

Reading about Excel formulas is a good start, but you'll understand them much better when you actually use them.

Try these small exercises:

1. Rebuild the product table from the beginning.
2. Calculate the total and average using SUM and AVERAGE.
3. Add two more products and update your formulas.
4. Use IF to classify products based on their total value.
5. Try TRIM with a few customer names containing extra spaces.
6. Use TODAY to calculate the days remaining until a future deadline.

You don't need to memorise everything on the first day. Practise a few formulas at a time and use them in your own spreadsheets.

## What should you learn next?

Once you're comfortable with these basics, there are a few useful Excel topics worth exploring.

- **[SUMIFS](/excel/excel-sumifs-tutorial/):** Calculate totals using multiple conditions.
- **[XLOOKUP vs VLOOKUP](/excel/xlookup-vs-vlookup/):** Find information from another table.
- **[Pivot Tables](/excel/excel-pivot-table-beginners/):** Summarise large amounts of data without writing complicated formulas.
- **[Google Sheets](/google-sheets/google-sheets-for-beginners-tutorial/):** Apply many of the same spreadsheet concepts using Google's free spreadsheet tool.

**Final thought:** You don't need to become an Excel expert to be useful in an office. Start with the formulas you use regularly, understand what each one does, and gradually build your skills. Even a few well-understood formulas can make everyday spreadsheet work much easier.
