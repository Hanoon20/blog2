---
title: "Google Forms to Google Sheets: Automate Responses and Email Alerts"
description: "Collect answers with Google Forms, send them to Google Sheets automatically and get an email for each new response, using built-in features or Apps Script."
category: automation
image: /images/google-forms-to-google-sheets-automation.png
imageAlt: "Cover illustration showing a form, a spreadsheet of responses and an email alert connected by arrows."
tags: ["Google Forms", "Google Sheets", "Apps Script", "automation"]
publishedDate: 2026-11-30
seoTitle: "Google Forms to Google Sheets: Automate Responses & Alerts"
seoDescription: "Learn how to send Google Forms responses to Google Sheets and get automatic email alerts using built-in settings or a short Apps Script."
related: ["google-apps-script-email-notifications", "google-sheets-automatic-backup-apps-script", "google-sheets-dropdown-lists"]
status: published
---
Sign-up sheets, order requests, class registrations and customer enquiries all follow the same pattern: someone fills in a form and you need the answers in a spreadsheet. Google Forms and Google Sheets connect with almost no setup, and you can add an email alert so you never miss a response.

## Step 1: Create the form

1. Go to **forms.google.com** and click **Blank form**.
2. Give the form a title, such as `Order request`.
3. Add questions: **Name** (short answer), **Email** (short answer), **Request** (paragraph) and **Priority** (dropdown with Low, Normal, Urgent).
4. Mark important questions as **Required**.

Keep forms short. Every extra question lowers the number of people who finish.

## Step 2: Send the answers to Google Sheets

1. Open the **Responses** tab.
2. Click **Link to Sheets** (the green spreadsheet icon).
3. Choose **Create a new spreadsheet** and click **Create**.

Every submission now appears as a new row, with a timestamp in column A and one column for each question.

## Step 3: The quickest alert, with no code

In the Responses tab, click the three dots and choose **Get email notifications for new responses**. Google emails you each time someone submits. This is enough for many small jobs.

## Step 4: A custom alert with Apps Script

If you want to choose the wording, the recipient, or only send for urgent requests, use a short script.

1. Open the linked response spreadsheet.
2. Click **Extensions → Apps Script** and paste this:

```javascript
function onFormSubmit(e) {
  const answers = e.namedValues; // { 'Question title': ['answer'] }
  let body = 'New form response:\n\n';
  for (const question in answers) {
    body += question + ': ' + answers[question].join(', ') + '\n';
  }
  MailApp.sendEmail({
    to: 'you@example.com', // change this to your address
    subject: 'New response received',
    body: body
  });
}
```

3. Replace `you@example.com` with your email address and click **Save**.

## Step 5: Add the trigger

The script only runs when a trigger tells it to.

1. Click **Triggers** (the clock icon) in the sidebar, then **Add Trigger**.
2. Choose the function `onFormSubmit`.
3. Set **Event source** to **From spreadsheet** and **Event type** to **On form submit**.
4. Click **Save** and allow the permissions when Google asks. Because the script is your own, you may see an "unverified app" warning. Click **Advanced** and continue.

Submit a test response in the form. Within a minute you should receive an email listing every answer.

## Only alert for urgent requests

Change the script to send an email only when Priority is Urgent:

```javascript
function onFormSubmit(e) {
  const a = e.namedValues;
  if (a['Priority'][0] !== 'Urgent') return;
  MailApp.sendEmail('you@example.com', 'Urgent request from ' + a['Name'][0], a['Request'][0]);
}
```

The names in the brackets must match your question titles exactly, including capital letters.

## Ideas for using this

- A class or workshop registration list.
- A customer order or quote request form.
- A simple complaint or suggestions box.
- Attendance or leave requests in a small office.

## Troubleshooting

| Problem | Fix |
|---|---|
| Nothing happens on submit | The trigger event type must be **On form submit**, from the spreadsheet. |
| `Cannot read properties of undefined` | A question title in the script does not match the form. Check spelling. |
| Email arrives in spam | Mark it as not spam. The email is sent from your own Google account. |
| Answers land in the wrong sheet | You linked the form to a different spreadsheet. Check the Responses tab. |

<div class="callout">

**Privacy note:** forms often collect personal details. Ask only for what you need, keep the spreadsheet private, and do not collect sensitive information such as passwords or full card numbers.

</div>

## Next steps

Protect your response data with an [automatic backup](/automation/google-sheets-automatic-backup-apps-script/), or learn more about email alerts in the [low-stock Apps Script guide](/automation/google-apps-script-email-notifications/).
