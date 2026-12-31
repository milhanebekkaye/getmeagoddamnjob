# The Notion page

Built and checked once in a real workspace, in French. Text below is French; use the English table at the end for English, or translate for another language. Use one language everywhere. Adapt columns and cards to what the user said they care about.

Sub-pages of "Get Me a Goddamn Job": Mon profil, Mon CV, Réglages, Mode d'emploi, Avancé.
Before writing page content, read Notion's own formatting guide if the connection offers one (`notion://docs/notion-flavored-markdown-spec`).

## Order of work
1. Home page (icon 🎯, full width, cover `https://app.notion.com/images/page-cover/gradients_8.png`) and the five sub-pages.
2. The five databases, created inside Avancé, in this order: Passages, Entreprises, Candidatures, Contacts, Prochaines actions. Replace `<...>` with the data source just created.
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
Columns of coloured cards with one box each. The box sits under the text with an invisible character as its label (a zero-width space, U+200B): Notion removes a box with no label, and strikes the label through once ticked.

```
<callout icon="⚙️" color="blue_bg">
Coche ou décoche, ou dis-le à l'IA. Le prochain passage en tient compte. Quel que soit ton choix, chaque mail est d'abord un brouillon dans ta boîte.
</callout>
## ✉️ Qui envoie les mails ?
Un seul choix.
<columns>
<column>
<callout icon="✍️" color="green_bg">
<b>Moi, depuis ma boîte mail</b>

Je relis le brouillon et je clique sur Envoyer.

- [x] [U+200B]
</callout>
</column>
<column> 👍 yellow_bg: "L'IA, quand je dis Oui" / "Elle envoie le brouillon au prochain passage." / box </column>
<column> ⚡ red_bg: "L'IA, toute seule" / "Elle envoie sans me demander, dans ma limite." / box </column>
</columns>
## 🤖 Ce que l'IA fait pour moi
```
Three columns of two gray cards, same shape: 🔎 Chercher des offres, 🔁 Préparer les relances | 📄 Adapter mon CV, 🔔 Repérer les réponses | ✏️ Écrire mes lettres, 🛑 Tout mettre en pause (red, unticked).
When reading, each box belongs to the card it is in.

Then "📏 Mes limites", a two-column table: Jours de recherche; Nouvelles entreprises par passage (4); Mails envoyés par l'IA, maximum par jour (5); Relance sans réponse (après 7 jours, une seule fois); Langue des messages (celle de l'entreprise).
End with a purple callout 🎨: "**Cette page ne te convient pas ?** Demande à l'IA : « enlève les contacts », « ajoute le salaire ». Elle change la page pour toi."

## Mode d'emploi
Half a page: every day (open the page, answer the rows), what each answer does, how to talk to the AI (five example sentences), how to pause.

## Avancé
One line: "Tu n'as pas besoin d'ouvrir cette page." Then the five databases, then a closed toggle "Pour l'IA / For the AI" with: links to each database, language, time zone, names of columns and answers in use, scheduled task yes or no, folder on the computer (its path, or none), AIs in use.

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
| Je cherche, L'IA est active, Où j'en suis, Dernier passage | Looking for, The AI is on, Where I'm at, Last run |
| Moi, depuis ma boîte mail / L'IA, quand je dis Oui / L'IA, toute seule | Me, from my mailbox / The AI, when I say Yes / The AI alone |
| Chercher des offres, Adapter mon CV, Écrire mes lettres, Préparer les relances, Repérer les réponses, Tout mettre en pause | Find openings, Adapt my CV, Write my letters, Prepare follow-ups, Spot replies, Pause everything |
