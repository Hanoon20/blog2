---
title: "How to Send an Automatic Email Alert from Google Sheets with Apps Script"
description: "Use Google Apps Script to email yourself automatically when a Google Sheet shows items below a reorder level. Includes full code and trigger setup."
category: automation
image: /images/google-apps-script-email-notifications.png
imageAlt: "Illustration of a Google Sheet with a low-stock row feeding an Apps Script function that sends a low stock email alert."
tags: ["Google Apps Script", "email automation", "inventory", "triggers"]
publishedDate: 2026-11-28
seoTitle: "Google Apps Script Email Notifications from Google Sheets"
seoDescription: "Step-by-step Google Apps Script tutorial: send an automatic low-stock email from Google Sheets on a daily schedule, with working code and trigger setup."
related: ["google-sheets-inventory-template", "how-to-use-query-function"]
status: published
---
Checking a spreadsheet every morning just to see whether anything needs attention is exactly the kind of busywork a script can do for you. In this guide you will write a short Google Apps Script that emails you a list of low-stock items, and then schedule it to run every day. No coding experience is required, but you should be comfortable copying and pasting.

## What this script does

It reads a sheet called **Inventory**, finds every row where the quantity on hand is at or below the reorder level, and sends one email listing those items. If nothing is low, it sends nothing.

The script expects the layout from our [inventory template guide](/templates/google-sheets-inventory-template/): item name in column **B**, quantity on hand in column **G**, and reorder level in column **H**, with headings in row 1. If your sheet is different, the "Adapting it" section below shows what to change.

## Step 1: Open the script editor

1. Open your spreadsheet.
2. Click **Extensions → Apps Script**.
3. Delete anything already in the editor.

## Step 2: Paste the code

```javascript
function sendLowStockAlert() {
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Inventory');
  const rows = sheet.getDataRange().getValues();
  const low = [];

  // Start at 1 to skip the heading row
  for (let i = 1; i < rows.length; i++) {
    const item = rows[i][1];     // column B
    const onHand = rows[i][6];   // column G
    const reorder = rows[i][7];  // column H
    if (item && onHand !== '' && onHand <= reorder) {
      low.push(item + ' (' + onHand + ' left, reorder at ' + reorder + ')');
    }
  }

  if (low.length === 0) return; // nothing to report

  MailApp.sendEmail({
    to: 'you@example.com', // change this to your address
    subject: 'Low stock alert: ' + low.length + ' item(s)',
    body: 'These items need reordering:\n\n' + low.join('\n')
  });
}
```

Replace `you@example.com` with your own email address, then click **Save** (the disk icon).

## Step 3: Run it once and give permission

1. Make sure `sendLowStockAlert` is selected in the function dropdown at the top.
2. Click **Run**.
3. Google asks for authorisation. Choose your account. Because this is your own script, you may see a "Google hasn't verified this app" warning. Click **Advanced**, then **Go to (your project name)**, then **Allow**.

If at least one item is low, you should receive an email within a minute. If not, set a reorder level above a quantity on hand in your sheet and run it again to test.

## Step 4: Schedule it

1. In the editor's left sidebar, click **Triggers** (the clock icon).
2. Click **Add Trigger**.
3. Choose function **sendLowStockAlert**.
4. Set the event source to **Time-driven**, type to **Day timer**, and pick a time window such as 8am to 9am.
5. Click **Save**.

The script now runs every day without you opening the sheet.

## Adapting it

| You want to | Change |
|---|---|
| Use different columns | Change the numbers in `rows[i][1]`, `[6]` and `[7]`. Column A is 0, B is 1, C is 2, and so on. |
| Use a different sheet name | Change `'Inventory'` in the first line. |
| Email several people | Use `to: 'a@example.com,b@example.com'`. |
| Send weekly instead of daily | Choose **Week timer** when adding the trigger. |

## Troubleshooting

- **No email arrives.** Check the spam folder, then open **Executions** in the left sidebar to see whether the run succeeded or failed.
- **"Cannot read properties of null".** The sheet name in the code does not match the tab name exactly.
- **Wrong items listed.** Quantities stored as text compare incorrectly. Make sure columns G and H hold real numbers.
- **Daily limits.** Google limits how many emails a script can send per day, and the limit differs between personal and Workspace accounts. One summary email a day is well within any limit.

<div class="callout">

**Good to know:** the script runs under your Google account, so emails are sent from your address. Never paste passwords or API keys into a script that you share with others.

</div>

## Next steps

Once this works, the same pattern can send weekly sales summaries or reminders for unpaid invoices. Build the stock data first with the [inventory template](/templates/google-sheets-inventory-template/).
