# Content files for make_pdf.py

All text is plain text. `**bold**` is supported inside bullets and paragraphs.

## CV
```json
{
  "name": "Alex Martin",
  "headline": "Marketing assistant | Apprenticeship from September 2027",
  "contact": ["+33 6 00 00 00 00", "alex@example.com", "linkedin.com/in/alexexample"],
  "paper": "A4",
  "lang": "en",
  "sections": [
    {"title": "Experience", "items": [
      {"title": "Example Shop", "subtitle": "Sales assistant", "place": "Lyon", "dates": "June to Aug. 2026",
       "bullets": ["Advised about 40 customers a day", "Reorganised the stockroom, **2 hours saved per week**"]}
    ]},
    {"title": "Skills", "lines": ["**Tools**: Excel, Canva", "**Languages**: French (native), English (B2)"]}
  ]
}
```
`paper`: "A4" or "LETTER". A section has `items`, `lines`, or both. Every field of an item except `title` is optional.
Order of sections: experience first when it is the strength, education first for a student with little experience.

## Letter
```json
{
  "name": "Alex Martin",
  "contact": ["+33 6 00 00 00 00", "alex@example.com"],
  "recipient": ["Example Company", "Recruiting team", "Paris"],
  "date": "Lyon, 4 January 2027",
  "subject": "Apprenticeship, marketing assistant",
  "greeting": "Hello,",
  "paragraphs": ["First paragraph.", "Second paragraph."],
  "closing": "Best regards,",
  "paper": "A4",
  "lang": "en"
}
```
