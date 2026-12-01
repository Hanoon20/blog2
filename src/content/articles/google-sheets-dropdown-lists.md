---
title: "How to Create Dropdown Lists in Google Sheets"
description: "Add dropdown lists to Google Sheets using a fixed list or a range, colour the options, reject wrong entries and keep your data consistent and clean."
category: google-sheets
image: /images/google-sheets-dropdown-lists.png
imageAlt: "Illustration of a Google Sheets status column with an open dropdown showing To do, In progress and Done options."
tags: ["dropdown list", "data validation", "Google Sheets", "data entry"]
publishedDate: 2026-11-29
seoTitle: "How to Create Dropdown Lists in Google Sheets (Step-by-Step)"
seoDescription: "Learn how to add dropdown lists in Google Sheets from a fixed list or a range, colour options and block invalid entries for cleaner data."
related: ["customer-payment-tracker-template", "google-sheets-functions-small-business"]
status: published
---
Dropdown lists make spreadsheets faster and cleaner. Instead of typing "Done", "done" and "Finished" in different rows, everyone picks from the same options. That means your formulas, filters and charts count things correctly.

## Method 1: a fixed list of options

1. Select the cells that should have a dropdown, for example **B2:B50**.
2. Click **Data → Data validation**, then **Add rule**.
3. Under **Criteria**, choose **Dropdown**.
4. Click **Add another item** and type each option, for example `To do`, `In progress`, `Done`.
5. Click **Done**.

Each cell now shows a small arrow. Click it to pick an option.

## Colour the options

In the same rule, each option has a coloured circle next to it. Click the circle to choose a colour, for example grey for To do, amber for In progress and green for Done. The selected value then appears as a coloured chip in the cell. This works without any conditional formatting.

## Method 2: a list taken from a range

If your options are already in a column, or change often, use a range instead of typing them again:

1. Put the options in a column, for example **Lists!A2:A10**.
2. In the data validation rule, choose **Dropdown (from a range)**.
3. Enter the range `Lists!A2:A10` and click **Done**.

Now you only change the list in one place, and every dropdown updates. This is ideal for categories, product names and customer names.

## Handling wrong entries

Under **Advanced options** in the rule you can choose what happens when someone types something that is not in the list:

- **Show a warning**: the cell is marked, but the value is allowed.
- **Reject the input**: the value is not accepted. Use this when accuracy matters.

You can also tick **Show validation help text** to remind people what to choose.

## Build a unique list automatically

If you already have messy data and want a clean list of its values, place this in a spare column:

```text
=UNIQUE(B2:B)
```

It shows each different value once. Copy it as values, tidy it up, and use it as your dropdown source.

## Use the dropdown in formulas

A dropdown becomes powerful when other cells react to it. If B2 holds a status, this formula counts how many rows are marked Done:

```text
=COUNTIF(B2:B50, "Done")
```

And this one shows a label that changes with the choice:

```text
=IF(B2="Done", "Completed", "Open")
```

## Remove or edit a dropdown

Select the cells, open **Data → Data validation**, and either edit the rule or click **Remove rule**. Cells that already contain a value keep that value.

## Common problems

| Problem | Likely cause |
|---|---|
| Dropdown shows no options | The source range is empty or on a sheet whose name was mistyped. |
| A valid value is rejected | The list item has an extra space, or different spelling. |
| Pasted values bypass the dropdown | Pasting can overwrite validation. Paste values only, or protect the range. |

## Next steps

Dropdowns work well for payment status in the [customer payment tracker](/templates/customer-payment-tracker-template/). For more formulas that react to dropdown choices, see the [10 essential functions](/google-sheets/google-sheets-functions-small-business/).
