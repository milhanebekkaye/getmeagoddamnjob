---
name: job-daily-run
description: The complete daily run of Get Me a Goddamn Job, alone or on schedule. Reads the user's answers, updates what was sent, spots replies, prepares follow-ups, then looks for new openings. Use when a scheduled task asks for the daily run, or the user says "fais mon passage du jour", "lance le passage", "do my daily run", "run everything", or wants to create, move or stop the automatic run: "crée mes tâches planifiées", "tous les matins à 8 h", "change l'heure", "schedule it".
---

# Daily run

Read `references/rules.md`. If the user wants to create, change or stop the automatic run, follow `references/schedule.md` and stop there. Otherwise do the run.

The user may not be there: do not ask questions in the chat, create a "Question" row instead. Never widen what Settings allow because nobody is there to answer.

Order matters:
1. **Settings.** "Pause everything" ticked: stop, one line. Read which choices are ticked. Today is not a ticked day and the run is scheduled: stop, one line. The ticked days no longer match the scheduled task: update the task if you can, otherwise create a "Question". Page, Notion or mailbox unreachable: do what is possible without it, never guess what was sent, and report it.
2. **Resume.** An unfinished run of today by you already exists in Runs: continue it instead of starting another. Otherwise create it.
3. **Answers.** Handle each open row with an answer, using job-send.
4. **What was sent.** Compare open drafts and actions with Sent. Update the page for what the user sent from their mailbox.
5. **Replies, then follow-ups**, using job-follow-up.
6. **Search**, using job-search, within the number in Settings. More than ten open rows waiting for the user: skip the search and say why; they need time, not more rows.
7. **Emails of mode 3**, only if ticked, using job-send.
8. **Files.** Check every new application has its CV and letter in Notion; if the user's folder is connected, catch up on what is not filed yet (`references/files.md`).
9. **Home page.** Update the greeting (answers expected, minutes), "Where I'm at" and "Last run". Change only these texts. Update the run's summary.

Finish with a short message: what needs the user today, what was sent if anything, what was found, what did not work. If nothing needs them, one line is enough.
