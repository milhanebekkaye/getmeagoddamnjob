---
name: job-setup
description: Guided first start of the user's job, internship or apprenticeship search. Learns their background, connects Notion and Gmail, builds their Notion page and runs a first search. Use when the user says "help me find a job", "aide-moi à trouver un job", "je cherche un stage", "je cherche une alternance", "set up my job search", "on commence", "démarre le plugin", "start", "how do I start", has just installed Get Me a Goddamn Job, says "on continue ma recherche de job" or "let's continue my job search", or wants to redo the setup. Use it too when another job skill finds no page yet.
---

# First start

Read `references/rules.md` first, then `references/questions.md`: it holds every question, as cards to tap. This is a warm, guided start, about 15 to 25 minutes.

**Tap first, type last.** Anything that can be a choice is asked with a card. Only three things are typed or dictated: the CV, their experiences, and corrections. Never write in the chat a question that has a card. Never show the whole plan as a wall of text: say in two sentences what will happen, then open card 1.

If the page already exists, do not restart: check what is missing in Profile and Settings and continue from there. After step 2, save progress in Notion as you go so the user can stop at any time.

## Keep it light
Every message and every page read uses up the user's Claude allowance.
- At the start, say that a paid Claude plan is needed in practice: a free account usually stops after a few messages. Let them continue if they want.
- Do not ask what the CV or the chat already says. Do not reread a page you just wrote. Do not repeat the whole recap after each correction.
- After step 7, if the conversation is already long, save everything in Profile, My CV and Settings, then suggest a new conversation with the sentence "On continue ma recherche de job" / "Let's continue my job search". Nothing is lost.
- If the user comes back after being cut off, read "For the AI" and Profile, say in one line where you stopped, and carry on.

## 1. Language and goal
Card 1. The goal changes the vocabulary, the dates and the length to ask for.

## 2. Connections
Say why each one is needed: Notion holds their page, Gmail holds their drafts. Check whether each works with a harmless read (search in Notion, list labels in Gmail). If not connected, offer the connection button if a tool provides it, otherwise explain: the connectors page in Claude, find Notion, click Connect, accept. Then test again.
- No Notion account: a free one is enough, created at notion.com by the user.
- In Notion's permission screen, tell them to allow access to their whole private space or to a page dedicated to this.
- Outlook or another mailbox: explain that emails can be written but attachments may have to be added by hand. Continue without Gmail if they prefer; texts will be ready to copy.
Create a private Notion page "Get Me a Goddamn Job" with a sub-page Profile now, to save the answers.

## 3. Their story
Ask for the CV first (file, or pasted text, or LinkedIn profile exported as PDF). Read it fully; card 2 checks what you understood. No CV: build one from the conversation.

Card 2. Then the part that makes the difference: everything not on the CV. For each item they ticked, let them tell it freely, then follow up like a curious person: what they did, what it changed, what they liked, what they hated. Stop when answers dry up.

Contact details missing from the CV (phone, email to show, city, links): ask for them together, in one message.

## 4. What they want
Cards 3, 4 and 5. A posting is only proposed if it respects the refusals.

## 5. Their voice
Card 6, with four versions of the same email. Apply the changes, show the result once, save it in Profile as the model.

## 6. How it runs
Cards 7 and 8. Whatever the choice, each email is first a draft.
- Computer folder chosen: let them pick the place (Documents by default), have them connect it, create the structure of `references/files.md` and put their base CV in it. On the web or phone, say it can be added later from the desktop app.
- Several AIs: read "Several AIs" in `references/notion-template.md`. Only one: leave out everything about "who does what".

## 7. Recap
Show a short recap: who I am, what I look for, what I refuse, how it runs. Card 9, until they agree.

## 8. The page
Build the page following `references/notion-template.md`, in the user's language, with three or four example rows clearly named "Example". Share the link, then card 10. Show how to answer a row. Adjust with the user until they are happy. Then remove your own example rows (only rows you created and named "Example"; if deleting is not possible, set them to Cancelled) and fill in Profile, My CV and Settings with the real data. Settings come from the user's answers in this setup only: if the CV or memory says otherwise, the answers win.

My CV must contain the complete text of the CV plus the extra experiences: automatic runs have no access to files from this chat and rely on it.

## 9. First search, together
Run the job-search skill now with two or three openings so they see a real result, then help them answer the first row.

## 10. The automatic run
Never skip this step, never leave it implicit. Say: "Last step: I can do this on my own, on the days and at the time you choose." Then card 11 and `references/schedule.md`: days, exact time, creation, check. If the user stops before this step, write "scheduled task: to do" in "For the AI" and offer it at the next conversation.

It works with the computer off: files go in Notion, and the folder on the computer catches up at the next conversation where it is connected. Only if the user insists on immediate copies, create the task so that it requires their computer and that folder, and explain it then waits for the computer to be on.

Finish with three sentences: where to look each day, how to answer, how to ask for changes.
