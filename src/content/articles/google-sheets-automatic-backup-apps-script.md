---
title: "How to Automatically Back Up a Google Sheet with Apps Script"
description: "Create a dated copy of your Google Sheet on a schedule with a short Apps Script, send it to a Drive folder and clean up old backups after 30 days."
category: automation
image: /images/google-sheets-automatic-backup-apps-script.png
imageAlt: "Illustration of a Google Sheet being copied on a schedule into a Drive folder of dated backup files."
tags: ["Google Apps Script", "backup", "Google Drive", "automation"]
publishedDate: 2026-11-29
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

Backups pile up. This second function moves old ones to the trash:

```javascript
function deleteOldBackups() {
  const folder = DriveApp.getFolderById('PASTE_FOLDER_ID_HERE');
  const cutoff = new Date();
  cutoff.setDate(cutoff.getDate() - 30);
  const files = folder.getFiles();
  while (files.hasNext()) {
    const f = files.next();
    if (f.getName().indexOf('backup') !== -1 && f.getDateCreated() < cutoff) {
      f.setTrashed(true);
    }
  }
}
```

Add a second time-driven trigger for it, for example monthly. The script only touches files in that folder whose name contains `backup`, and trashed files can be restored from Drive's bin for a limited time. Test it on a folder that contains only copies first.

## Troubleshooting

| Problem | Fix |
|---|---|
| "Exception: No item with the given ID could be found" | The folder ID is wrong or you do not have access to it. |
| No backup appears | Open **Executions** in the sidebar to see the error message. |
| Backups are very large | The file is large. Back up less often, or delete old copies sooner. |
| Copy has no scripts or triggers | Copies of the spreadsheet do not carry over your trigger settings. Add triggers to the original file only. |

<div class="callout">

**Good to know:** a backup protects you from mistakes, not from losing access to your Google account. For important business data, also export a copy occasionally with **File → Download**.

</div>

## Next steps

Pair this with the [low-stock email alert](/automation/google-apps-script-email-notifications/) to build a small automation toolkit around the same spreadsheet.
