---
title: "Google Sheets for Beginners: A Complete Step-by-Step Tutorial"
description: "New to Google Sheets? Learn the basics in one guide: entering data, formulas, formatting, sorting, filters, sharing and the shortcuts that save you time."
category: google-sheets
image: /images/google-sheets-for-beginners-tutorial.png
imageAlt: "Cover illustration for a Google Sheets beginner tutorial showing a spreadsheet with a sum formula and a formatting toolbar."
tags: ["Google Sheets tutorial", "beginners", "spreadsheet basics", "students"]
publishedDate: 2026-11-30
seoTitle: "Google Sheets for Beginners: Complete Step-by-Step Tutorial"
seoDescription: "Learn Google Sheets from scratch: enter data, use SUM and AVERAGE, format, sort, filter, share and use shortcuts. A clear tutorial for students and workers."
related: ["google-sheets-functions-small-business", "google-sheets-dropdown-lists", "excel-basic-formulas-for-beginners"]
featured: true
status: published
---
Google Sheets is a free spreadsheet that runs in your browser. You can use it to keep a budget, track homework marks, manage a small business or share a task list with a team. Because it saves automatically and lives online, you can open the same file from a phone, a laptop or a computer at work.

This tutorial takes you from a blank sheet to a useful, shareable table. You do not need any experience.

## Step 1: Create your first spreadsheet

1. Go to **sheets.google.com** and sign in with a Google account.
2. Click **Blank spreadsheet**.
3. Click "Untitled spreadsheet" at the top left and give it a clear name, such as `Class marks`.

A spreadsheet is a grid. Each box is a **cell**, each horizontal line is a **row** (1, 2, 3), and each vertical line is a **column** (A, B, C). A cell's address is its column and row, for example `B2`.

## Step 2: Enter data

Click a cell and type. Press **Enter** to move down or **Tab** to move right. Type this table starting in **A1**:

| Name | Maths | Science | Total | Average |
|---|---|---|---|---|
| Asha | 78 | 85 | | |
| Ben | 64 | 72 | | |
| Chen | 91 | 88 | | |

Keep headings in the first row, one piece of information per cell, and no empty rows inside the table. This makes sorting, filtering and formulas work correctly later.

## Step 3: Use your first formulas

Every formula starts with `=`. Click **D2** and type:

```text
=SUM(B2:C2)
```

Press Enter. You get **163** (78 + 85). Now click **E2** and type:

```text
=AVERAGE(B2:C2)
```

You get **81.5**. To copy a formula down, select D2:E2 and drag the small square at the bottom-right corner of the selection down to row 4. Sheets adjusts the cell references for each row automatically. You should now see:

| Name | Total | Average |
|---|---|---|
| Asha | 163 | 81.5 |
| Ben | 136 | 68 |
| Chen | 179 | 89.5 |

Try a few more:

```text
=MAX(B2:B4)      → 91, the highest Maths mark
=MIN(B2:B4)      → 64, the lowest Maths mark
=ROUND(AVERAGE(B2:B4), 1)   → 77.7, the class average for Maths
```

## Step 4: Format so it is easy to read

- Select the heading row and click **Bold** (or press Ctrl + B).
- Use **Format → Number** to show currency, percentages or dates.
- Use the **fill colour** button to shade the header.
- Double-click the line between column letters to auto-fit the column width.

## Step 5: Freeze the header row

When a table gets long, the headings scroll away. Click **View → Freeze → 1 row** to keep the headings visible.

## Step 6: Sort and filter

- **Sort:** select the table, then choose **Data → Sort range → Advanced range sorting options**, tick "Data has header row", and sort by Total from Z to A to see the top student first.
- **Filter:** select the table and click **Data → Create a filter**. Small arrows appear in the header cells so you can show only certain rows.

## Step 7: Highlight with conditional formatting

To colour totals below 140 in red, select **D2:D4**, choose **Format → Conditional formatting**, set the rule to **Less than** `140`, pick a red fill and click **Done**. Ben's 136 is now highlighted.

## Step 8: Share your sheet

Click the green **Share** button, enter an email address and choose a role:

| Role | Can they edit? |
|---|---|
| Viewer | No, read only |
| Commenter | Can comment, not change data |
| Editor | Yes, full editing |

If you make a mistake, use **File → Version history → See version history** to go back to an earlier copy.

## Shortcuts worth learning

| Windows | Mac | What it does |
|---|---|---|
| Ctrl + Z | Cmd + Z | Undo |
| Ctrl + C / V | Cmd + C / V | Copy and paste |
| Ctrl + Shift + V | Cmd + Shift + V | Paste values only |
| Ctrl + ; | Cmd + ; | Insert today's date |
| Ctrl + Space | Ctrl + Space | Select the column |
| Shift + Space | Shift + Space | Select the row |

## Common beginner mistakes

- **Typing numbers with symbols** (such as `$50 USD`). Type 50 and format the cell instead.
- **Merging cells** in a data table. It breaks sorting and formulas.
- **Leaving blank rows** inside your table.
- **Typing a result instead of a formula.** The number will not update when the data changes.

## What to learn next

Once you are comfortable here, learn the [10 functions every small business owner should know](/google-sheets/google-sheets-functions-small-business/), add [dropdown lists](/google-sheets/google-sheets-dropdown-lists/) to keep data clean, and try the same ideas in Excel with [12 basic Excel formulas](/excel/excel-basic-formulas-for-beginners/).
