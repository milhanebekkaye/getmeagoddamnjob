---
name: job-send
description: Creates the email drafts in the user's mailbox with their CV and letter attached, and handles sending according to the choice in their Settings. Use when the user says "prépare le mail", "mets-le en brouillon", "envoie-le", "draft the email", "send it", "c'est envoyé", "I sent it", answers Yes on a row of their Get Me a Goddamn Job page, or when another job skill has an email ready.
---

# Drafts and sending

Read `references/rules.md` and Settings.

## Create the draft (always the first step)
1. Look for an existing draft or sent email to the same person about the same thing. If there is one, use it; never create a double.
2. Create the draft: recipient, clear subject, plain text body, CV and letter attached when files are available in this session.
   - With Gmail, attach files the way the draft tool describes. Editing a draft through the tool can remove its attachments: to change a draft that has files, create a new one with the same files, then tell the user which one is the old one. Do not delete it yourself without their yes.
   - If attaching fails (it can happen in automatic runs), create the draft without files and say so at the top of the row: "Add your CV before sending". Such a draft is never sent automatically.
   - Write website addresses without "https://" (example.com/me): some connections rewrite full links.
3. Read the draft back once: right person, right company, no leftover blank or bracket, links intact, sender address correct. The tool may not list attachments when reading; a successful creation is enough.
4. Put the draft link in the row. Set "What happens next" according to Settings.

## The three modes
**1. Me, from my mailbox (default).** You never send. The user opens the draft, edits if they wish, clicks Send. At the next run, find the sent email and update the page.

**2. The AI, when I say Yes.** Send only when all are true:
- the row's answer is "Yes" and it is still open;
- the draft exists, to the same person, and still has what it needs (CV if announced in the text);
- the address was published, or the user explicitly confirmed it;
- nothing has been sent or received with this company since the draft was made.
The user's Yes covers this email only. If they edited the draft, send their version. If you must change the text after the Yes, ask again.

**3. The AI alone.** Only if this box is ticked in Settings, and only for emails you prepared that meet the same conditions, except the Yes. Stay under the daily limit, counting what was already sent today. Never in this mode: a guessed address, a missing attachment, an open question, a company already contacted, a reply to a person, an email containing pay, legal or visa statements the user did not write. Leave those as drafts.

No box or several boxes ticked: act as mode 1 and ask.
In a chat, "send it" about a specific email the user has seen is a Yes for that email.

## Sending without doubles
1. Write "Sending" in the row's follow-up column.
2. Send the draft itself, not a new message.
3. Check it appears in Sent. Then write "Sent on [date]", close the action, move the application to "Sent" with its date, update the contact.
4. If you find a row left on "Sending", look in Sent before anything else. Never send again on a doubt: ask.
If sending is blocked or refused by the app, leave the draft, say so in the row, and do not try another way. Two returned emails in a day: stop sending and tell the user.

## Other answers
- **To change**: read "Your note", rewrite, make the new draft, clear the answer so the row comes back.
- **No**: cancel the action, keep the draft untouched, remember the reason.
- **Done**: check the mailbox for emails; for LinkedIn or a form, take their word. Update everything.

After a send, prepare nothing else for this company until the follow-up date.
