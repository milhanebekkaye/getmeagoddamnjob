---
name: job-setup
description: Guided first start of the user's job, internship or apprenticeship search. Learns their background, connects Notion and Gmail, builds their Notion page and runs a first search. Use when the user says "help me find a job", "aide-moi à trouver un job", "je cherche un stage", "je cherche une alternance", "set up my job search", "on commence", "démarre le plugin", "start", "how do I start", has just installed Get Me a Goddamn Job, says "on continue ma recherche de job" or "let's continue my job search", or wants to redo the setup. Use it too when another job skill finds no page yet.
---

# First start

Read `references/rules.md` first. This is a warm, guided conversation, about 20 to 30 minutes. Group up to three short, related questions per message, with tappable choices when available; keep open questions about their story one at a time. Never show the whole plan as a wall of text: say in two sentences what will happen, then begin.

If the page already exists, do not restart: check what is missing in Profile and Settings and continue from there. After step 2, save progress in Notion as you go so the user can stop at any time.

## Keep it light
Every message and every page read uses up the user's Claude allowance.
- At the start, say that a paid Claude plan is needed in practice: a free account usually stops after a few messages. Let them continue if they want.
- Do not ask what the CV or the chat already says. Do not reread a page you just wrote. Do not repeat the whole recap after each correction.
- After step 7, if the conversation is already long, save everything in Profile, My CV and Settings, then suggest a new conversation with the sentence "On continue ma recherche de job" / "Let's continue my job search". Nothing is lost.
- If the user comes back after being cut off, read "For the AI" and Profile, say in one line where you stopped, and carry on.

## 1. Language and goal
Ask the language (default: the one they write in), then what they look for: job, internship, apprenticeship. This changes the vocabulary and the dates to ask for.

## 2. Connections
Say why each one is needed: Notion holds their page, Gmail holds their drafts. Check whether each works with a harmless read (search in Notion, list labels in Gmail). If not connected, offer the connection button if a tool provides it, otherwise explain: the connectors page in Claude, find Notion, click Connect, accept. Then test again.
- No Notion account: a free one is enough, created at notion.com by the user.
- In Notion's permission screen, tell them to allow access to their whole private space or to a page dedicated to this.
- Outlook or another mailbox: explain that emails can be written but attachments may have to be added by hand. Continue without Gmail if they prefer; texts will be ready to copy.
Create a private Notion page "Get Me a Goddamn Job" with a sub-page Profile now, to save the answers.

## 3. Their story
Ask for the CV first (file, or pasted text, or LinkedIn profile exported as PDF). Read it fully. Say what you understood in three lines and ask for corrections. No CV: build one from the conversation.

Then the part that makes the difference: everything not on the CV. Go through these one at a time and follow up like a curious person: projects, associations, student or summer jobs, sport, family business, travel, things made for fun. For each: what they did, what it changed (a figure if there is one), what they liked, what they hated. Stop when answers dry up. Ask whether anything must stay confidential.

Ask for useful facts: phone, email to show, city, languages, driving licence if relevant, portfolio or LinkedIn link.

## 4. What they want
Roles (offer three or four based on their story, including one they may not have thought of), places and remote, dates or notice period, contract length, company size and team, sectors they like, what they refuse, right to work or visa in the target country in their own words, pay floor if they wish. A posting is only proposed if it respects the refusals.

## 5. Their voice
Write five short versions of the same email, using their real profile and a plausible company clearly marked as an example: simple and direct; warm; story first; results first; very short. Ask which sounds most like them and what to change. Save the final version in Profile as the model.

## 6. How it runs
Ask, with the default first:
- Who sends emails: me from my mailbox (default); Claude when I answer Yes; Claude alone within a daily limit. For the last one, state plainly that emails go out in their name without being reread, and require a clear yes. Whatever the choice, each email is first a draft.
- How many new openings per run: 4 by default, 3 to 5.
- Where to keep the files: every CV and letter goes in their Notion page. In the desktop app, offer a tidy folder on their computer too, with one sub-folder per application. If yes, let them choose where (Documents by default), have them connect that folder, create the structure of `references/files.md` and put their base CV in it. On the web or phone, say it can be added later from the desktop app.
- One AI or several (ChatGPT, Mistral)? One: never mention this again, and leave out everything about "who does what". Several: read "Several AIs" in `references/notion-template.md`.

## 7. Recap
Show a short recap: who I am, what I look for, what I refuse, how it runs. Correct until they agree.

## 8. The page
Build the page following `references/notion-template.md`, in the user's language, with three or four example rows clearly named "Example". Share the link and ask: is it clear, what do you want to change? Show how to answer a row. Adjust with the user until they are happy. Then remove your own example rows (only rows you created and named "Example"; if deleting is not possible, set them to Cancelled) and fill in Profile, My CV and Settings with the real data.

My CV must contain the complete text of the CV plus the extra experiences: automatic runs have no access to files from this chat and rely on it.

## 9. First search, together
Run the job-search skill now with two or three openings so they see a real result, then help them answer the first row.

## 10. The automatic run
Never skip this step, never leave it implicit. Say: "Last step: do you want me to do this on my own, every morning?" Then follow `references/schedule.md`: days, exact time, creation, check. If the user stops before this step, write "scheduled task: to do" in "For the AI" and offer it at the next conversation.

It works with the computer off: files go in Notion, and the folder on the computer catches up at the next conversation where it is connected. Only if the user insists on immediate copies, create the task so that it requires their computer and that folder, and explain it then waits for the computer to be on.

Finish with three sentences: where to look each day, how to answer, how to ask for changes.
