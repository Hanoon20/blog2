---
title: "How to Combine Data from Multiple Google Sheets with IMPORTRANGE"
description: "Use IMPORTRANGE to pull data from other Google Sheets files into one master sheet, join several files together, and avoid the common permission errors."
category: google-sheets
image: /images/combine-google-sheets-importrange.png
imageAlt: "Illustration of two source Google Sheets feeding into one combined sheet through an IMPORTRANGE formula."
tags: ["IMPORTRANGE", "combine sheets", "Google Sheets", "reporting"]
publishedDate: 2026-11-29
updatedDate: 2026-12-05
seoTitle: "Combine Multiple Google Sheets with IMPORTRANGE (Guide)"
seoDescription: "Learn IMPORTRANGE in Google Sheets: pull data from another file, stack several sheets into one table, and fix the #REF! permission error."
related: ["how-to-use-query-function", "build-simple-business-dashboard-google-sheets"]
status: published
---
Many teams keep separate spreadsheets: one per branch, per salesperson or per month. `IMPORTRANGE` lets you read data from those files live into a single master sheet, so you build one report instead of copying and pasting.

## What you need before you start

- Two or more source spreadsheets and one master spreadsheet.
- The same column order in every source file. The examples here use **Date, Region, Product, Sales** in columns A to D, on a tab named `Sales`.
- Permission to open each source file.

## The syntax

```text
=IMPORTRANGE("spreadsheet_url", "range_string")
```

- **spreadsheet_url**: the full link to the source file, or just its ID, inside quotes.
- **range_string**: the sheet name and range, inside quotes, such as `"Sheet1!A1:D"`.

Example:

```text
=IMPORTRANGE("https://docs.google.com/spreadsheets/d/YOUR_FILE_ID/edit", "Sales!A1:D")
```

## Step 1: Pull in one sheet

1. Open the source spreadsheet and copy its URL from the browser address bar.
2. In your master spreadsheet, click an empty cell and type the formula with that URL.
3. Press Enter. The cell shows `#REF!` with a message asking you to connect the sheets.
4. Click **Allow access**.

The data now appears and updates when the source changes. You only need to allow access once per source file.

## Step 2: Keep the URL in a cell

Long URLs inside formulas are hard to maintain. Put the URL in a cell such as **A1** and refer to it:

```text
=IMPORTRANGE(A1, "Sales!A1:D")
```

When the source file changes, you only update A1.

## Step 3: Stack several files into one table

If two files have the same columns, join them one above the other with curly braces and a semicolon:

```text
={IMPORTRANGE(A1, "Sales!A2:D"); IMPORTRANGE(A2, "Sales!A2:D")}
```

Here A1 and A2 hold the two file URLs. Starting at row 2 skips the heading row of each file so headings are not repeated. Both ranges must have the **same number of columns**, or you get an error.

## Step 4: Summarise imported data with QUERY

Imported data is an array, so refer to columns as `Col1`, `Col2` and so on instead of letters:

```text
=QUERY({IMPORTRANGE(A1, "Sales!A2:D"); IMPORTRANGE(A2, "Sales!A2:D")},
  "select Col2, sum(Col4) where Col2 is not null group by Col2", 0)
```

This totals the fourth column by the second column across both files. See the [QUERY guide](/google-sheets/how-to-use-query-function/) for what each part does.

## A small worked example

Say the first branch file has these rows:

| Date | Region | Product | Sales |
|---|---|---|---|
| 2026-11-02 | North | Pen | 450 |
| 2026-11-05 | South | Notebook | 1200 |

And the second has:

| Date | Region | Product | Sales |
|---|---|---|---|
| 2026-11-09 | North | Stapler | 800 |
| 2026-11-12 | East | Pen | 300 |

Stacking them gives four rows. The QUERY summary from Step 4 then returns East **300**, North **1250** and South **1200**.

## Ignore blank rows

An open range such as `A2:D` also imports empty rows, which can leave large gaps between files. Filter them out:

```text
=QUERY({IMPORTRANGE(A1, "Sales!A2:D"); IMPORTRANGE(A2, "Sales!A2:D")},
  "select * where Col1 is not null", 0)
```

If your date column shows numbers instead of dates, select it and choose **Format → Number → Date**.

## Import only the rows or columns you need

To bring in only the date and sales for the North region from one file:

```text
=QUERY(IMPORTRANGE(A1, "Sales!A2:D"), "select Col1, Col4 where Col2 = 'North'", 0)
```

Text inside the query uses single quotes, and it is case-sensitive.

## Show which file each row came from

After stacking, it helps to know the branch. Add a fixed label inside each query:

```text
={QUERY(IMPORTRANGE(A1, "Sales!A2:D"), "select 'Branch 1', Col1, Col2, Col3, Col4 where Col1 is not null label 'Branch 1' ''", 0);
  QUERY(IMPORTRANGE(A2, "Sales!A2:D"), "select 'Branch 2', Col1, Col2, Col3, Col4 where Col1 is not null label 'Branch 2' ''", 0)}
```

Change the two labels to your own branch names.

## Access, limits and refresh

- **Be careful who edits the master file.** Once access has been allowed, editors of the destination spreadsheet can use IMPORTRANGE to pull from any part of that source file, not only the range you chose. Keep private data, such as salaries, in a separate file.
- **Size limit.** Google caps each request at 10 MB of received data. Import a smaller range, or summarise in the source file first.
- **Refresh.** Changes usually flow through to an open destination file, and IMPORTRANGE also checks for updates every hour. Long chains of files importing from each other can lag.
- **Locale.** In spreadsheets that use a comma as the decimal separator, the separators inside formulas and curly braces differ. If a formula copied from here is rejected, check **File → Settings → Locale**.

## Fixing common errors

| Message or symptom | What to do |
|---|---|
| `#REF!` asking to connect sheets | Click **Allow access** in the cell. |
| `Internal error` or `Could not fetch URL` | Check the URL is complete and you can open the source file. |
| `Imported range is empty` or missing | Check that the sheet name and range in the quotes match the source file exactly. |
| A stacked formula fails with an array literal error | Test each `IMPORTRANGE` alone first, allow access for each file, and check the column counts match. |
| `Array result was not expanded` | There is data in the cells where the result needs to spread. Clear them. |
| Data is slow to update | Importing very large ranges is slow. Import only the columns you need. |

## Good practice

- You need at least view access to the source file.
- Avoid importing whole columns from many large files. Import only what the report needs.
- Remember that imported data is read-only. Edit it in the source file.
- If someone moves or renames a source sheet, the import breaks until you update the formula.

## Next steps

Once your data is in one place, turn it into a [dashboard](/dashboards/build-simple-business-dashboard-google-sheets/) with charts and KPIs.
