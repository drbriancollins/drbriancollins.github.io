---
name: update-resume
description: Use when adding or changing anything on the resume site other than publications — a new role, grant, certificate, training course, student, media item, committee, skill, link or profile text — so the JSON data, generated HTML and headline numbers stay in step.
---

# Update the resume site

The site is static HTML **generated** from `data/*.json` by `tools/build.py`. Never edit `index.html` or any `*/index.html`, `404.html`, `sitemap.xml` or `robots.txt` by hand: the next build overwrites them.

## Where each kind of change goes

| Change | File and key |
|---|---|
| Headline, location, about text | `data/site.json` → `headline`, `location`, `about` |
| New or changed role | `data/site.json` → `career` (newest first; `dates` uses an en dash, e.g. `Dec 2025 – present`) |
| Grant | `data/site.json` → `grants` (newest first); role in brackets, e.g. `(Project Co-Lead)`. Only the roles in `ROLE_RE` in `build.py` are bolded |
| Student | `data/site.json` → `supervision`, format `Name. Title. Status. Program, University. Role.` (the first `. ` splits the bold name) |
| Certificate | `data/site.json` → `certification` (`name`, `issuer`) |
| Training course | `data/site.json` → `training[].groups[].courses` |
| Media, committees, peer review | `data/site.json` → `media` (`text`, `url` or `""`), `committees`, `peer_review` |
| Profile links | `data/site.json` → `links` (keep the `Google Scholar` label: the publications page looks it up) |
| Technical skills | `data/skills.json` → `categories[].levels[]` (Advanced / Working proficiency / Familiarity) |
| Publications | Use the `add-publication` skill instead |

## Steps

1. Edit the JSON with UTF-8 kept intact (`®`, `–`, `’` and non-ASCII names must survive). Put new items at the **top** of their list unless told otherwise.
2. Update the numbers that depend on the change: the matching `stats` entry and the `*_summary` line (e.g. adding a grant → `stats` "Funded projects" and `grants_summary`; a new role may change "Years of experience" or `headline`).
3. Set `updated` to the current month and year, e.g. `November 2026`.
4. Run `python tools/build.py`; it must print `Built 7 pages + 404`.
5. Run the `resume-consistency-check` skill.
6. Check `git diff --stat`: expect the JSON file(s) plus only the HTML pages that show the changed data.
7. Commit with a message saying what changed, e.g. `Add REMET-Rice grant`. Push only when the user asks.

## Writing style

Australian English, plain and factual, no marketing adjectives. Match the punctuation of neighbouring entries exactly.
