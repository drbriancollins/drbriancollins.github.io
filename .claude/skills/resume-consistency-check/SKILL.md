---
name: resume-consistency-check
description: Use before committing or pushing any change to the resume site, and when the user asks whether the site is up to date or consistent with their CV or LinkedIn.
---

# Resume consistency check

## 1. Run the script

```
python .claude/skills/resume-consistency-check/check.py
```

It checks, and prints `PROBLEM:` lines for:

- homepage `stats` (papers, books, presentations, funded projects, students) against the actual list lengths in `data/`
- `grants_summary` / `supervision_summary` counts
- `updated` is a `Month YYYY` string
- the first `career` entry is the current role (`... present`)
- publications: `(link)` without a URL, unescaped `&`, "Under review" outside the under-review section
- the generated HTML matches `data/` (it rebuilds; any change means the HTML was stale)

Fix each problem in `data/*.json`, never in the HTML, then rebuild and rerun until it reports `0 problem(s)`.

## 2. Check by eye (the script cannot)

- **Current role everywhere.** `headline`, the first `about` paragraph and `career[0]` describe the same current position.
- **Citations / h-index** in `stats`: give the date in the sub-line. If it is more than ~6 months old, tell the user to refresh it from Google Scholar. Don't make up numbers.
- **"~20 years" and "AUD" funding figures** still match the grants list and career dates.
- **External profiles.** If the user supplies their LinkedIn text or PDF CV, compare roles, dates and titles, and list the differences. Do not edit to match without asking which one is right.
- **Former name.** Entries before 5 May 2020 keep `Ababaei, B.`; the `note` in `publications.json` explains this.

## 3. Report

One line per problem found and fixed, then anything that needs the user's decision.
