# The Notion page

Built and checked once in a real workspace, in French. Text below is French; use the English table at the end for English, or translate for another language. Use one language everywhere. Adapt columns and cards to what the user said they care about.

Sub-pages of "Get Me a Goddamn Job": Mon profil, Mon CV, Réglages, Mode d'emploi, Avancé.
Before writing page content, read Notion's own formatting guide if the connection offers one (`notion://docs/notion-flavored-markdown-spec`).

## Order of work
1. Home page (icon 🎯, full width, cover `https://app.notion.com/images/page-cover/gradients_8.png`) and the five sub-pages.
2. The six databases, created inside Avancé, in this order: Passages, Entreprises, Candidatures, Contacts, Prochaines actions, Mes choix (see Réglages). Replace `<...>` with the data source just created.
3. Linked views on the home page, one at a time, hiding the source title.
4. Fetch the home page, then arrange with one full write that copies the exact database and page tags found. Fetch again: blocks can be shuffled. Fix with small edits.
5. Look at the page if a browser is available, otherwise ask the user what they see.

## Databases
**Passages de l'IA**
`"Passage" TITLE, "Date" DATE, "IA" SELECT('Claude':purple), "Nouvelles entreprises" NUMBER, "Résumé" RICH_TEXT`

**Entreprises**
`"Entreprise" TITLE, "Ville" RICH_TEXT, "Note" NUMBER, "Pourquoi toi" RICH_TEXT, "Activité" RICH_TEXT, "Trouvée par" SELECT('Claude':purple), "Ajoutée" CREATED_TIME, "Passage" RELATION('<Passages>', DUAL 'Entreprises')`

**Candidatures**
`"Candidature" TITLE, "Étape" STATUS('Prête':blue:to_do,'Envoyée':yellow:in_progress,'Relancée':orange:in_progress,'Entretien':purple:in_progress,'Offre':green:complete,'Refusée':red:complete), "Entreprise" RELATION('<Entreprises>', DUAL 'Candidatures'), "Envoyée le" DATE, "Annonce" URL, "CV et lettre" FILES, "Rangé sur l'ordi" CHECKBOX`

**Contacts**
`"Nom" TITLE, "Rôle" RICH_TEXT, "Où on en est" SELECT('À contacter':gray,'Contacté':yellow,'A répondu':green,'Ne plus écrire':red), "Entreprise" RELATION('<Entreprises>', DUAL 'Contacts'), "Email" EMAIL, "Email vu où" RICH_TEXT, "LinkedIn" URL, "Dernier message" DATE`

**Prochaines actions**
`"Action" TITLE, "Ta réponse" SELECT('✅ Oui':green,'✏️ À changer':yellow,'❌ Non':red,'🙌 C''est fait':blue), "Et après ?" RICH_TEXT, "Ton mot" RICH_TEXT, "Suivi" RICH_TEXT, "Type" SELECT('✉️ Mail':blue,'📝 Candidature':green,'💼 LinkedIn':purple,'🔁 Relance':orange,'❓ Question':red), "Temps" RICH_TEXT, "Quand" DATE, "Statut" STATUS('Ouverte':blue:to_do,'Terminée':green:complete,'Annulée':gray:complete), "Ordre" NUMBER, "Lien" URL, "Préparée par" SELECT('Claude':purple), "Entreprise" RELATION('<Entreprises>', DUAL 'Actions'), "Contact" RELATION('<Contacts>', DUAL 'Actions'), "Candidature" RELATION('<Candidatures>', DUAL 'Actions')`

If a type is refused, create the simplest equivalent (a select for a status) and record it in "For the AI".
On an action's page, pin "Ta réponse", "Et après ?", "Ton mot" and "Lien" under the title when the connection allows it.

"Et après ?" is written for each row and says what the answer does, for example with the default sending choice: "Oui : ouvre le brouillon et clique sur Envoyer. À changer : écris quoi dans Ton mot, je refais. Non : j'annule." A question says: "Écris ta réponse dans Ton mot, puis choisis Oui."

## Home page, top to bottom, two screens at most
1. Blue callout 👋: "**Salut [prénom], [n] réponses à donner, [n] minutes.** Clique sur une ligne pour lire, puis choisis **Ta réponse**."
2. Table of actions, three tabs:
   - À toi de jouer: `FILTER "Statut" = "Ouverte"; FILTER "Ta réponse" IS EMPTY; FILTER "Quand" <= "today"; SORT BY "Ordre" ASC; SHOW "Action","Ta réponse","Et après ?","Temps"`
   - L'IA s'en occupe: `FILTER "Statut" = "Ouverte"; FILTER "Ta réponse" IS NOT EMPTY; SHOW "Action","Ta réponse","Ton mot","Suivi"`
   - Terminé: `FILTER "Statut" != "Ouverte"; SHOW "Action","Ta réponse","Suivi"`
   An answered row leaves the first tab by itself. "Quand" is always filled, otherwise the row is invisible.
3. Four cards in columns, each a coloured callout with a bold title, one line, and a link to a sub-page:
   🔎 purple "Je cherche" → Mon profil; 🟢 green "L'IA est active" → Réglages; 📊 yellow "Où j'en suis" → Mode d'emploi; 🕘 pink "Dernier passage" → Avancé.
4. Four lists in columns: Entreprises (`FILTER "Note" >= 7; SORT BY "Note" DESC; SHOW "Entreprise","Ville"`), Candidatures (`FILTER "Étape" != "Refusée"; SHOW "Candidature","Étape"`), À venir (actions: `FILTER "Statut" = "Ouverte"; FILTER "Quand" > "today"; SORT BY "Quand" ASC; SHOW "Action"`), Contacts (`SHOW "Nom"`).
No charts: a free Notion workspace allows only one. Figures are text updated at each run.

## Mon profil
Short sections: Qui je suis; Mon histoire (each experience: what, result, liked or not); Ce que je cherche; Ce que je refuse; Mon ton (the chosen example email); À garder confidentiel.

## Mon CV
Full text of the CV, then "Expériences en plus". This is what automatic runs use.

## Réglages
Full width, same cover as the home page. Choices live in a sixth database, "Mes choix", created inside Avancé; the page shows it as eight small tables, one per list, in columns. People tick a real box, type a new city or company on the empty last line, and nothing is struck through. Never use to-do boxes inside coloured cards for settings: they get lost when the page is created.

**Mes choix**
`"Choix" TITLE, "Actif" CHECKBOX, "Liste" SELECT('Envoi des mails':green, 'Travail de l''IA':blue, 'Jours':gray, 'Villes et pays':purple, 'Métiers':yellow, 'Contrat':orange, 'Entreprises à viser':pink, 'À éviter':red), "Précision" RICH_TEXT, "Ordre" NUMBER`

Rows to create ("Actif" follows the user's answers):
- Villes et pays: what they chose, ticked, plus three or four plausible ones unticked.
- Métiers: same, with two or three neighbouring roles unticked.
- Contrat: Job, Stage, Alternance, Sur place, Hybride, Télétravail complet.
- Entreprises à viser: those they named. Empty is fine.
- À éviter: each refusal that is a company, a type of company or a sector; the detail goes in "Précision".
- Envoi des mails: Moi, depuis ma boîte mail / L'IA, quand je dis Oui / L'IA, toute seule. One ticked.
- Travail de l'IA: Chercher des offres, Adapter mon CV, Écrire mes lettres, Repérer les réponses, Préparer les relances, Tout mettre en pause (unticked).
- Jours: Lundi to Dimanche; ticked only once the automatic run exists.

One linked table view per list, on the Réglages page, source title hidden:
`FILTER "Liste" = "Villes et pays"; SORT BY "Ordre" ASC; SHOW "Actif", "Choix"; WIDTH "Actif" 60, "Choix" 240`

Layout. Above each table, a small coloured callout with its question:
1. Blue callout 👇: "**Coche ce que tu veux, décoche le reste.** Pour ajouter une ville ou une entreprise, clique sur la ligne vide en bas de la liste, écris son nom, puis coche. L'IA en tient compte à son prochain passage."
2. "🤖 L'IA", three columns: ✉️ Qui envoie les mails ? Un seul choix | ⚙️ Que fait l'IA pour moi ? | 📅 Quels jours ?
3. "🔎 Ce que je cherche", three columns: 📍 Où ? | 💼 Quels métiers ? | 📄 Quel contrat ?
4. "🏢 Les entreprises", two columns: 🎯 À viser (L'IA regarde celles-ci en premier) | 🚫 À éviter
5. "📏 Mes limites", a two-column table: Heure du passage automatique; Nouvelles entreprises par passage; Salaire minimum; Mails envoyés par l'IA, maximum par jour (5); Relance sans réponse (après 7 jours, une seule fois); Langue des messages (celle de l'entreprise).

Then check: fetch the page, confirm eight tables under the right question, sections in this order, and ticked rows matching the answers. Sections shuffled: move the headings and callouts with small edits, not the tables.

## Mode d'emploi
Half a page: every day (open the page, answer the rows), what each answer does, how to talk to the AI (five example sentences), how to pause.

## Avancé
One line: "Tu n'as pas besoin d'ouvrir cette page." Then the six databases, then a closed toggle "Pour l'IA / For the AI" with: links to each database, language, time zone, names of columns and answers in use, scheduled task yes or no, folder on the computer (its path, or none), AIs in use.

## Several AIs
Only if the user has several. Add their names to the "IA", "Trouvée par" and "Préparée par" choices. In Réglages add a "Qui fait quoi" table: AI, zone (places or types of company, no overlap), time (at least 45 minutes apart), sends emails yes or no (one only). Another assistant cannot use this plugin: write for it a complete instruction to paste, with the link to the page, its zone, the shared rules, the four checks before preparing, and "never send". Notion must also be connected there.

## English names
| French | English |
|---|---|
| Mon profil, Mon CV, Réglages, Mode d'emploi, Avancé | Profile, My CV, Settings, How it works, Advanced |
| Passages de l'IA, Passage, Résumé, Nouvelles entreprises | AI runs, Run, Summary, New companies |
| Entreprises, Ville, Note, Pourquoi toi, Activité, Trouvée par, Ajoutée | Companies, City, Score, Why you, What they do, Found by, Added |
| Candidatures, Étape, Envoyée le, Annonce, CV et lettre, Rangé sur l'ordi | Applications, Stage, Sent on, Posting, CV and letter, Filed on computer |
| Prête, Envoyée, Relancée, Entretien, Offre, Refusée | Ready, Sent, Followed up, Interview, Offer, Refused |
| Contacts, Nom, Rôle, Où on en est, Email vu où, Dernier message | Contacts, Name, Role, Status, Email seen where, Last message |
| À contacter, Contacté, A répondu, Ne plus écrire | To contact, Contacted, Replied, Do not write |
| Prochaines actions, Ta réponse, Et après ?, Ton mot, Suivi | Next actions, Your answer, What happens next, Your note, Follow-through |
| ✅ Oui, ✏️ À changer, ❌ Non, 🙌 C'est fait | ✅ Yes, ✏️ To change, ❌ No, 🙌 Done |
| Temps, Quand, Statut, Ordre, Lien, Préparée par | Time, When, State, Order, Link, Prepared by |
| Ouverte, Terminée, Annulée | Open, Closed, Cancelled |
| À toi de jouer, L'IA s'en occupe, Terminé, À venir | Your turn, The AI is on it, Finished, Coming up |
| Mes choix, Choix, Actif, Liste, Précision | My choices, Choice, On, List, Detail |
| Villes et pays, Métiers, Contrat, Entreprises à viser, À éviter, Envoi des mails, Travail de l'IA, Jours | Cities and countries, Roles, Contract, Companies to target, To avoid, Sending emails, What the AI does, Days |
| Je cherche, L'IA est active, Où j'en suis, Dernier passage | Looking for, The AI is on, Where I'm at, Last run |
| Moi, depuis ma boîte mail / L'IA, quand je dis Oui / L'IA, toute seule | Me, from my mailbox / The AI, when I say Yes / The AI alone |
| Chercher des offres, Adapter mon CV, Écrire mes lettres, Préparer les relances, Repérer les réponses, Tout mettre en pause | Find openings, Adapt my CV, Write my letters, Prepare follow-ups, Spot replies, Pause everything |
