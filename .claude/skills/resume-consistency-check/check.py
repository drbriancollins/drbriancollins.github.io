"""Consistency checks for the resume site. Standard library only.

Usage (from the repo root):
    python .claude/skills/resume-consistency-check/check.py

Prints one line per problem and exits 1 if any were found.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
problems = []


def load(name):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


site, pubs = load("site.json"), load("publications.json")
load("skills.json")  # must at least parse


def stat(label):
    return next((s for s in site["stats"] if s["label"] == label), None)


def first_int(text):
    m = re.search(r"\d[\d,]*", text)
    return int(m.group().replace(",", "")) if m else None


counts = {s["title"]: len(s["items"]) for s in pubs["sections"]}
papers = counts.get("Peer-Reviewed Papers", 0)
books = counts.get("Books", 0)
talks = counts.get("Talks and Poster Presentations", 0)

s = stat("Peer-reviewed papers")
if s:
    if first_int(s["value"]) != papers:
        problems.append(f"stats 'Peer-reviewed papers' says {s['value']}, publications.json has {papers}")
    want = f"Plus {books} books and {talks} presentations"
    if s.get("sub") != want:
        problems.append(f"stats sub-line says '{s.get('sub')}', expected '{want}'")

for label, key, summary in [
    ("Funded projects", "grants", "grants_summary"),
    ("Research students", "supervision", "supervision_summary"),
]:
    n = len(site[key])
    st = stat(label)
    if st and first_int(st["value"]) != n:
        problems.append(f"stats '{label}' says {st['value']}, {key} has {n}")
    for line in site.get(summary, []):
        m = re.match(r"(\d+) ", line)  # only lines that open with a count, e.g. "14 funded projects"
        if m and int(m.group(1)) != n:
            problems.append(f"{summary} says '{line}', {key} has {n}")

if not re.fullmatch(r"(January|February|March|April|May|June|July|August|September|October|November|December) \d{4}", site["updated"]):
    problems.append(f"'updated' is '{site['updated']}', expected e.g. 'November 2026'")

if not site["career"] or "present" not in site["career"][0]["dates"]:
    problems.append("career[0] is not the current role (dates should end in 'present')")

for sec in pubs["sections"]:
    for item in sec["items"]:
        plain = re.sub(r"<[^>]+>", "", item)
        if "(link)" in plain and "<a " not in item:
            problems.append(f"'(link)' with no URL: {plain[:80]}")
        if re.search(r"&(?!amp;|lt;|gt;|quot;|#\d+;)", item):
            problems.append(f"unescaped '&': {plain[:80]}")
        if sec["title"] != "Under-Review | Pre-Prints | in-Progress Papers" and "Under review" in plain:
            problems.append(f"'Under review' outside the under-review section: {plain[:80]}")

# Generated files must match the data: rebuild and compare content (ignoring CRLF/LF).
GENERATED = ["index.html", "404.html", "sitemap.xml", "robots.txt"] + [
    f"{slug}/index.html" for slug in ("publications", "grants", "student-supervision", "technical-skills", "certificates", "other")
]
old = {f: (ROOT / f).read_bytes() if (ROOT / f).exists() else b"" for f in GENERATED}
subprocess.run([sys.executable, "tools/build.py"], cwd=ROOT, check=True, capture_output=True)
stale = [f for f in GENERATED if old[f].replace(b"\r\n", b"\n") != (ROOT / f).read_bytes()]
for f in GENERATED:
    if f not in stale:
        (ROOT / f).write_bytes(old[f])  # keep the original bytes so git shows no line-ending noise
if stale:
    problems.append(f"HTML was out of date with data/, now regenerated: {', '.join(stale)} (review and commit)")

index = (ROOT / "index.html").read_text(encoding="utf-8")
if site["headline"].replace("&", "&amp;") not in index:
    problems.append("index.html does not contain the current headline")

for p in problems:
    print("PROBLEM:", p)
print(f"{len(problems)} problem(s); {books} books, {papers} papers, {talks} talks, "
      f"{len(site['grants'])} grants, {len(site['supervision'])} students")
sys.exit(1 if problems else 0)
