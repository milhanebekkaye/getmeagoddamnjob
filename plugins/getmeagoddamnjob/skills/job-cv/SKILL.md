---
name: job-cv
description: Adapts the user's CV to one job posting and writes the matching cover letter, as clean one-page PDFs that recruiting software can read, without inventing anything. Use when the user says "adapte mon CV", "tailor my resume", "fais-moi une lettre de motivation", "write a cover letter", "améliore mon CV", gives a posting and wants to apply, says "range mes fichiers" or "tidy my files", or when job-search prepares an application.
---

# CV and cover letter

Read `references/rules.md`. The base is "My CV" in Notion, plus Profile. If the user attaches a newer CV, use it and offer to update My CV.

## 1. Read the posting
List for yourself: what the job really is, the five to eight skills or words that matter, the language, the country. Compare with the profile. Three groups: proven, partly true, missing.

## 2. Adapt, never invent
Allowed: change the title line, reorder, choose which experiences and lines to keep, reword a true line with the posting's own vocabulary, bring back an experience from Profile that the base CV left out, translate.
Forbidden: a skill the user never mentioned, a rounded-up figure, a changed date or job title, "familiar with" for something unknown. A course is labelled as a course.
A useful but uncertain fact: ask. Unattended: leave it out and create a question.

Local habits: France and most of Europe, A4, one page for a junior profile. United States and Canada, Letter size, "resume", no photo, age or marital status. Visa line only if true and useful in that country.

## 3. Make the files
If the user has a Word CV they like and you have it, edit a copy of it so the look stays theirs. Otherwise write the content as JSON following `references/cv-format.md` and run `scripts/make_pdf.py` from this skill's folder:

`python3 scripts/make_pdf.py cv content.json "CV_First_Last_Company.pdf"`
`python3 scripts/make_pdf.py letter letter.json "Letter_First_Last_Company.pdf"`

The script needs reportlab and pypdf (`pip install reportlab pypdf` if missing; add `--break-system-packages` if the system asks for it). It fits one page, then reads the text back and fails when something is missing. If it says the content does not fit, cut the least relevant lines; do not shrink further. If files cannot be created here, put the full text in the Notion row and say so.

Look at the rendered page before delivering when you can. Check: one page, no cut line, accents and € readable, dates right, links right, the company name is the right one everywhere.

## 4. The letter
Half a page to one page, in the user's voice. First paragraph: why this job at this company, with one specific true thing. Middle: two proofs from their experience tied to the job. End: availability and a simple proposal to talk. Do not repeat the CV line by line. Do not mention what is missing.

## 5. Deliver
Give the files in the chat when the user is there. In the row, write "What changed in your CV" in three to five lines, and any requirement they do not meet. Then file the CV and the letter following `references/files.md`: in the Notion row every time, and in the folder on the computer when it is connected. After that, hand over to job-send for the draft.
