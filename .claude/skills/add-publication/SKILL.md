---
name: add-publication
description: Use when adding, moving or correcting a paper, book, preprint, talk or poster on the resume site, including moving a paper from under review to published, and when re-importing the publications Word file.
---

# Add or change a publication

Publications live in `data/publications.json`:
`{"note": ..., "sections": [{"title": ..., "items": ["<html>", ...]}]}`.
Sections, in order: `Books`, `Under-Review | Pre-Prints | in-Progress Papers`, `Peer-Reviewed Papers`, `Talks and Poster Presentations`. Each item is one HTML string.

## The source of truth is the Word file

`tools/import_publications.py "<path>.docx"` **rewrites the whole JSON** from the Word CV (Heading1 = section, style `Papers` = entry). Any hand edit to the JSON that is not also in the Word file is lost on the next import.

- If the user gives a `.docx`: run the import, read every `WARNING:` line it prints and report them (count mismatches, dropped local links, `(link)` with no URL).
- If editing the JSON by hand: do it, then tell the user to make the same change in their Word file.

## Entry format

Match neighbouring entries exactly:

- Authors as `Surname, I.`; the user's name in bold: `<strong>Collins, B.</strong>`. Papers before 5 May 2020 use the former name `<strong>Ababaei, B.</strong>`; never change those.
- Year, title, *journal* in `<em>`, volume(issue): pages, then the DOI as `(<a href="https://doi.org/..." rel="noopener">link</a>)`.
- Under review: `Authors. Title. Under review by Journal.` with no year.
- Newest first within a section, unless the user names a position.
- Escape `&` as `&amp;` inside the HTML strings.

## Moving a paper from under review to published

Remove it from `Under-Review | ...`, add the published version at the top of `Peer-Reviewed Papers` with year, volume, pages and DOI. Check the DOI resolves to that paper.

## After every change

1. Update `data/site.json` → `stats`: the "Peer-reviewed papers" value and its sub-line (`Plus N books and M presentations`) must equal the section counts. Citation and h-index figures come from Google Scholar: change them only with numbers from the user, and update the month in that sub-line.
2. Set `updated` in `data/site.json` to the current month.
3. `python tools/build.py`, then the `resume-consistency-check` skill.
4. Commit, e.g. `Add Sesame APSIM paper under review`. Push only when asked.
