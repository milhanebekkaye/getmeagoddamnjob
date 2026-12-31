# The automatic run

One scheduled task does everything, through the job-daily-run skill. Create it at the end of the setup, or whenever the user asks: "crée mes tâches planifiées", "lance-toi tous les matins à 8 h", "change l'heure", "arrête le passage automatique".

## Before creating
1. Setup must be finished: Profile, My CV and Settings filled. Otherwise finish it first.
2. Look at the tasks that already exist. One is there for this search: change it, never create a double.
3. Ask with one card to tap (never as text when a question tool is available), default first:
   - days: Monday to Friday;
   - exact time: 7:00, 8:00 (recommended), 12:00 or 18:00, or any time they type, in their own time zone (ask the city if unknown);
   - only if they chose "The AI, when I say Yes": a second short run in the late afternoon, for example 18:00, which reads answers and sends, without searching. Otherwise their Yes waits for the next morning. Default: yes.

Use the exact time they gave. Say that the run may start a few minutes late and lasts a while, so the page is ready somewhat after that time.

## Create
Use the scheduling tool of this session; load it first if it has to be loaded. Show the user the name, days, time and what it will do, get their yes with a card, then create. Each run starts in a new conversation that knows nothing: the instruction must be complete. Translate it and fill in every bracket.

Name: "Get Me a Goddamn Job, morning run"
> Do the daily run of "Get Me a Goddamn Job" using the job-daily-run skill. Everything about me is in my Notion page "Get Me a Goddamn Job": [link]. Read Profile, My CV, Settings and Advanced first. Follow the sending choice ticked in Settings. If the skill, Notion or my mailbox is unavailable, do not improvise: do what is safely possible and tell me what is missing.

Name: "Get Me a Goddamn Job, evening run"
> Do the short run of "Get Me a Goddamn Job" using the job-daily-run skill, steps 1 to 5 only: no search for new openings. My Notion page: [link]. Follow the sending choice ticked in Settings. If something is unavailable, do not improvise and tell me.

## After creating
- Read the task back and check days, time and time zone. Never say it exists without that check.
- Tick the days in "My choices", write the time in the limits of Settings, and "scheduled task: yes" in "For the AI".
- Explain whether runs go ahead alone or wait for approval, as the tool reports it, and where to change it. If they wait for approval, say so clearly: nothing will happen until the user approves.
- Offer to do one run now, to see the result.
- To pause: the "Pause everything" box in Settings. To stop: "stop the automatic run".

## When it cannot be created
No scheduling tool, a free plan or a refusal: say it simply, do not pretend. A paid Claude plan is needed. Meanwhile the user types "Fais mon passage du jour" / "Do my daily run". Write "scheduled task: no" in "For the AI".
