---
title: "How to Automatically Back Up a Google Sheet with Apps Script"
description: "Create a dated copy of your Google Sheet on a schedule with a short Apps Script, send it to a Drive folder and clean up old backups after 30 days."
category: automation
image: /images/google-sheets-automatic-backup-apps-script.png
imageAlt: "Illustration of a Google Sheet being copied on a schedule into a Drive folder of dated backup files."
tags: ["Google Apps Script", "backup", "Google Drive", "automation"]
publishedDate: 2026-11-29
updatedDate: 2026-12-05
seoTitle: "Automatic Google Sheets Backup with Apps Script"
seoDescription: "Back up a Google Sheet automatically with Apps Script: create dated copies in a Drive folder on a schedule and delete old backups after 30 days."
related: ["google-apps-script-email-notifications", "combine-google-sheets-importrange"]
status: published
---
Spreadsheets break: someone deletes a column, a formula gets overwritten, or a script goes wrong. Version history helps, but a dated copy gives you a clean restore point you can open like any other file. This script makes one automatically every week.

## Step 1: Open Apps Script

Open your spreadsheet, click **Extensions → Apps Script**, and delete any code in the editor.

## Step 2: The backup script

```javascript
function backupSpreadsheet() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const stamp = Utilities.formatDate(new Date(), Session.getScriptTimeZone(), 'yyyy-MM-dd');
  const name = ss.getName() + ' - backup ' + stamp;
  const file = DriveApp.getFileById(ss.getId());
  file.makeCopy(name);
}
```

This creates a copy named like `Sales - backup 2026-11-29` in your Drive, using the date in your script's time zone.

## Step 3: Save the backups in a folder

Create a folder in Google Drive named `Sheet backups`. Open it and copy the ID from the address bar: it is the long text after `/folders/`. Then change the last line of the script:

```javascript
const folder = DriveApp.getFolderById('PASTE_FOLDER_ID_HERE');
file.makeCopy(name, folder);
```

Replace the `file.makeCopy(name);` line with these two lines, and paste your real folder ID.

## Step 4: Run it once

1. Click **Save**, then choose the function `backupSpreadsheet` and click **Run**.
2. Google asks for permission to view and manage your Drive files. Choose your account, then **Advanced**, then **Go to (project name)**, then **Allow**. This warning appears because the script is your own and has not been through Google's verification.
3. Check the folder: a copy should appear.

## Step 5: Schedule it

1. Click **Triggers** (the clock icon) in the left sidebar.
2. Click **Add Trigger** and choose the function `backupSpreadsheet`.
3. Set the event source to **Time-driven**, pick **Week timer**, choose a day and time, and click **Save**.

## Optional: delete backups older than 30 days

Backups pile up and use your Google storage. This second function moves old ones to the trash:

```javascript
function deleteOldBackups() {
  const KEEP_AT_LEAST = 4;
  const folder = DriveApp.getFolderById('PASTE_FOLDER_ID_HERE');
  const prefix = SpreadsheetApp.getActiveSpreadsheet().getName() + ' - backup ';
  const cutoff = new Date();
  cutoff.setDate(cutoff.getDate() - 30);

  const backups = [];
  const files = folder.getFiles();
  while (files.hasNext()) {
    const f = files.next();
    if (f.getName().indexOf(prefix) === 0) backups.push(f);
  }

  // Newest first, so the latest copies are never touched
  backups.sort((a, b) => b.getDateCreated() - a.getDateCreated());
  backups.slice(KEEP_AT_LEAST)
    .filter((f) => f.getDateCreated() < cutoff)
    .forEach((f) => f.setTrashed(true));
}
```

It has two safety rules. It only touches files whose names start with this spreadsheet's name followed by ` - backup `. It also always keeps the four newest backups, so if the backup job stops working, the cleanup cannot remove your last copies. If you rename the spreadsheet, older backups no longer match and you can delete them by hand.

Add a second time-driven trigger for it, for example monthly. Test it first on a folder that contains only copies. Trashed files can be restored from Drive's bin for a limited time.

## Get told when a backup fails

A backup that silently stops is the real risk. When you add a trigger, look for **Failure notification settings** and choose to be notified immediately. Also open the folder once a month and check that the newest copy has a recent date.

## How to restore from a backup

Do not rush to overwrite the original.

1. Open the backup copy from your folder and check that it holds the data you need.
2. To recover one tab, right-click the tab name, choose **Copy to → Existing spreadsheet** and pick the original file.
3. Compare the restored tab with the current one, then move the rows or formulas you need.
4. Check formulas that referred to the old tab, because the restored tab arrives with a new name such as "Copy of Sales".

## How often should you back up?

| How the sheet is used | Suggested schedule |
|---|---|
| Edited many times a day, such as sales or stock | Daily (choose **Day timer**) |
| Edited a few times a week | Weekly |
| Rarely changed reference lists | Monthly |

If you run it more than once a day, add the time to the file name by changing the date pattern to `'yyyy-MM-dd HHmm'`.

## Troubleshooting

| Problem | Fix |
|---|---|
| "Exception: No item with the given ID could be found" | The folder ID is wrong or you do not have access to it. |
| No backup appears | Open **Executions** in the sidebar to see the error message. |
| Backups are very large | The file is large. Back up less often, or delete old copies sooner. |
| The backup copy also contains the script | This is expected, because a script attached to a spreadsheet is copied with it. Your triggers belong to the original, so do not add new ones on the copies. |

<div class="callout">

**Good to know:** a backup protects you from mistakes, not from losing access to your Google account. For important business data, also export a copy occasionally with **File → Download**.

</div>

## Next steps

Pair this with the [low-stock email alert](/automation/google-apps-script-email-notifications/) to build a small automation toolkit around the same spreadsheet.
