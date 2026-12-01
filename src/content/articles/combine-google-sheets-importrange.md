---
title: "How to Combine Data from Multiple Google Sheets with IMPORTRANGE"
description: "Use IMPORTRANGE to pull data from other Google Sheets files into one master sheet, join several files together, and avoid the common permission errors."
category: google-sheets
image: /images/combine-google-sheets-importrange.png
imageAlt: "Illustration of two source Google Sheets feeding into one combined sheet through an IMPORTRANGE formula."
tags: ["IMPORTRANGE", "combine sheets", "Google Sheets", "reporting"]
publishedDate: 2026-11-29
seoTitle: "Combine Multiple Google Sheets with IMPORTRANGE (Guide)"
seoDescription: "Learn IMPORTRANGE in Google Sheets: pull data from another file, stack several sheets into one table, and fix the #REF! permission error."
related: ["how-to-use-query-function", "build-simple-business-dashboard-google-sheets"]
status: published
---
Many teams keep separate spreadsheets: one per branch, per salesperson or per month. `IMPORTRANGE` lets you read data from those files live into a single master sheet, so you build one report instead of copying and pasting.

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

## Fixing common errors

| Message or symptom | What to do |
|---|---|
| `#REF!` asking to connect sheets | Click **Allow access** in the cell. |
| `Internal error` or `Could not fetch URL` | Check the URL is complete and you can open the source file. |
| `Imported range is empty` or missing | The sheet name or range in the quotes is wrong. Sheet names are case-sensitive. |
| `Array result was not expanded` | There is data in the cells where the result needs to spread. Clear them. |
| Data is slow to update | Importing very large ranges is slow. Import only the columns you need. |

## Good practice

- You need at least view access to the source file.
- Avoid importing whole columns from many large files. Import only what the report needs.
- Remember that imported data is read-only. Edit it in the source file.
- If someone moves or renames a source sheet, the import breaks until you update the formula.

## Next steps

Once your data is in one place, turn it into a [dashboard](/dashboards/build-simple-business-dashboard-google-sheets/) with charts and KPIs.
