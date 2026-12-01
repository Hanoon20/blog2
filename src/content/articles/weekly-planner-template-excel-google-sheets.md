---
title: "Free Weekly Planner Template for Students and Workers (Excel and Google Sheets)"
description: "Download a free weekly planner template with hourly time blocks, activity dropdowns and an automatic summary of how you spend your week. Works in Excel and Sheets."
category: templates
image: /images/weekly-planner-template-excel-google-sheets.png
imageAlt: "Cover illustration of a colour-coded weekly planner grid with study, class, exercise and rest blocks."
tags: ["weekly planner", "time blocking", "study planner", "template"]
publishedDate: 2026-11-30
seoTitle: "Free Weekly Planner Template (Excel & Google Sheets)"
seoDescription: "Free weekly planner template for students and workers: hourly time blocks, activity dropdowns, colour coding and an automatic weekly hours summary."
related: ["google-sheets-dropdown-lists", "customer-payment-tracker-template", "google-sheets-for-beginners-tutorial"]
download:
  title: "Weekly planner template (.xlsx)"
  url: /downloads/weekly-planner-template.xlsx
status: published
---
A weekly plan turns "I will get to it" into a time on the calendar. This planner uses **time blocking**: you give every hour of the week a purpose, such as study, work, exercise or rest. The sheet colours the blocks and totals the hours for you, so you can see at a glance whether your week matches your goals.

Download the finished file below, or build it yourself with the steps. To use the .xlsx in Google Sheets, choose **File → Import → Upload**.

## What is inside

- **Planner sheet:** hourly rows from 06:00 to 21:00 and a column for each day, Monday to Sunday.
- **Dropdowns:** click any cell and pick an activity: Study, Work, Class, Exercise, Meals, Rest or Free.
- **Colour coding:** each activity gets its own colour automatically.
- **Summary sheet:** hours per activity, percentage of your planned time, and how many hours are still empty.

## How to use it

1. Open the **Planner** sheet.
2. Start with fixed commitments: classes, work shifts and meals.
3. Add study or work blocks around them.
4. Schedule exercise and rest on purpose. They are easy to skip if they are not in the plan.
5. Leave some **Free** slots. A plan with no spare time breaks by Wednesday.

Check the **Summary** sheet. If you wanted 20 study hours and the total says 12, you can see the gap immediately.

## The example week

The file includes a sample week so you can see how it works. Replace it with your own schedule. For the sample plan the Summary shows:

| Activity | Hours |
|---|---|
| Study | 19 |
| Class | 15 |
| Exercise | 7 |
| Meals | 21 |
| Rest | 7 |
| Free | 5 |
| Work | 0 |
| **Total planned** | **74** |

With 112 hourly slots in the grid, that leaves 38 slots unplanned.

## Build it yourself

1. In **A1** type `Time`, and in **B1:H1** type Mon to Sun.
2. In **A2:A17** type the hours `06:00` to `21:00`.
3. Select **B2:H17**, then add a dropdown: in Excel use **Data → Data Validation → List** and type `Study,Work,Class,Exercise,Meals,Rest,Free`; in Google Sheets use **Data → Data validation → Dropdown**. The steps are explained in our [dropdown lists guide](/google-sheets/google-sheets-dropdown-lists/).
4. Add colours with conditional formatting: a rule such as `=B2="Study"` with a green fill, repeated for each activity.
5. On a **Summary** sheet, list the activities in column A and use this formula in column B:

```text
=COUNTIF(Planner!$B$2:$H$17, A2)
```

6. Add the total with `=SUM(B2:B8)` and count empty slots with `=COUNTBLANK(Planner!B2:H17)`.

Each hourly cell counts as one hour. If you prefer half-hour blocks, add more rows and divide the result by 2.

## Tips for a plan you will actually follow

- **Plan on Sunday evening,** for ten minutes.
- **Protect your hardest task** by putting it in your best-energy hour.
- **Use realistic blocks.** Three study hours with a break often beat one exhausted six-hour session.
- **Review on Friday.** Move what did not happen, and notice why.
- **Keep it visible.** Pin the sheet on your phone's home screen or print it.

## For workers and freelancers

Replace Class with Meetings, or use Work for client tasks. To rename an activity, edit the dropdown list and the matching name on the Summary sheet.

## Common problems

| Problem | Likely cause |
|---|---|
| Colours do not appear | The text in the cell does not exactly match the rule, for example `study` with a space. |
| Summary shows 0 | The activity names on the Summary sheet are spelled differently from the dropdown. |
| Dropdown missing after import | Re-add it with Data validation on B2:H17. |

## Next steps

Track money the same way with the [customer payment tracker](/templates/customer-payment-tracker-template/), or learn the basics in the [Google Sheets beginner tutorial](/google-sheets/google-sheets-for-beginners-tutorial/).
