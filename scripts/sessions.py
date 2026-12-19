"""Shared validation and Markdown views for the daily research archive."""

import json
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
BERLIN = ZoneInfo("Europe/Berlin")
BUDGET = timedelta(hours=3)
MODEL = "gpt-6.3-astra"
SOLVED = {"Proved", "Disproved", "Solved"}
OUTCOMES = SOLVED | {"Open", "Partial", "Candidate", "Interrupted"}
FIELDS = ("question", "finding", "methods", "checks", "next_step")
TITLES = ("The question", "Result", "What we tried", "Independent checks", "What remains")


def ensure(ok, message):
    if not ok:
        raise SystemExit(message)


def stamp(text):
    t = datetime.fromisoformat(text)
    ensure(t.tzinfo is not None, "A session timestamp must include its UTC offset")
    return t


def duration(r):
    seconds = int((stamp(r["ended"]) - stamp(r["started"])).total_seconds())
    return f"{seconds // 3600}:{seconds // 60 % 60:02d}:{seconds % 60:02d}"


def validate(r, row, folder):
    ident = row["id"]
    outcome = r["outcome"]
    ensure(ident == r["id"] and outcome in OUTCOMES, f"Bad ID or outcome for {ident}")
    start, end = stamp(r["started"]), stamp(r["ended"])
    slot = start.astimezone(BERLIN).date()
    if r.get("early_start"):
        slot += timedelta(days=1)
        ensure((start + BUDGET).astimezone(BERLIN).date() == slot, "Window must cross midnight")
    ensure(r["date"] == slot.isoformat(), f"Wrong date for {ident}")
    ensure(start <= end <= start + BUDGET, f"Outside time budget for {ident}")
    ensure(r["model"] == MODEL, "Use GPT-6.3 Astra for the research pass")
    ensure(r["attempts"] or outcome == "Interrupted", f"No research log for {ident}")
    last = start
    for attempt in r["attempts"]:
        at = stamp(attempt["at"])
        ensure(last <= at <= end, "Checkpoint outside session or out of order")
        ensure(attempt["approach"].strip() and attempt["result"].strip(), "Incomplete attempt")
        last = at
    for k in FIELDS:
        ensure(isinstance(r[k], str) and r[k].strip(), f"Missing {k} in {ident}")
    ensure(r["origin"] in {"Project", "Literature", "Both"}, "Record the source of the result")
    ensure(r["sources"], "Add primary references")
    for item in r["sources"]:
        ensure(item["title"].strip() and item["url"].startswith("https://")
               and not any(c.isspace() for c in item["url"]), "Invalid reference")
    ensure((folder / "notes.md").read_text(encoding="utf-8").strip(), "Missing detailed notes")
    if outcome in SOLVED or outcome == "Candidate":
        ensure((folder / "proof.md").read_text(encoding="utf-8").strip(), "Include the argument")
    if outcome in SOLVED:
        ensure(r.get("independent_pass") is True and r["review"].strip(),
               "A resolution needs a separate successful review")
    elif outcome == "Interrupted":
        ensure(r.get("interruption", "").strip(), "Explain the interruption")
    else:
        ensure(end == start + BUDGET, "Continue until the deadline unless solved or interrupted")


def archive(rows):
    folders = sorted((ROOT / "research").glob("[0-9][0-9][0-9]/session.json"))
    ensure(len(folders) <= len(rows), "Too many sessions")
    entries = {}
    last_date = ""
    last_end = None
    for path, row in zip(folders, rows):
        r = json.loads(path.read_text(encoding="utf-8"))
        folder = path.parent
        ensure(folder.name == row["id"], "The research archive has a gap")
        validate(r, row, folder)
        start = stamp(r["started"])
        ensure(last_end is None or start >= last_end, "Overlapping research sessions")
        if r.get("early_start"):
            ensure(last_date == start.astimezone(BERLIN).date().isoformat(),
                   "An early start needs a completed session that day")
        last_end = stamp(r["ended"])
        if r.get("after_early"):
            previous = next(reversed(entries.values()), {})
            ensure(r["after_early"] is True and not r.get("early_start")
                   and previous.get("early_start") is True and last_date == r["date"],
                   "An extra start requires a session brought forward from the same slot")
        else:
            ensure(last_date < r["date"], "At most one scheduled problem per Berlin calendar day")
        last_date = r["date"]
        pdf = (folder / "report.pdf").read_bytes()
        ensure(pdf.startswith(b"%PDF-") and b"%%EOF" in pdf[-1024:], "Invalid PDF")
        entries[r["id"]] = r
    return entries


def section_titles(r):
    if r["outcome"] in SOLVED:
        return ("The question", "Resolution", "Proof outline", "Independent checks", "Lean handoff")
    return TITLES


def page(r, row):
    i = r["id"]
    result = r["outcome"]
    origin = "Project and literature" if r["origin"] == "Both" else r["origin"]
    links = [f"[Problem {i}](../../problems/{i}.md)", "[All sessions](../README.md)",
             "[Summary PDF](report.pdf)", "[Detailed notes](notes.md)"]
    if result in SOLVED or result == "Candidate":
        links.append("[Full argument](proof.md)")
    lines = [" · ".join(links), "", f"# {i} · {row['problem']}", "",
             f"**{result}** · {r['date']} · GPT-6.3 Astra · {duration(r)} elapsed · {origin}", ""]
    if r.get("early_start"):
        begin, end = (stamp(r[key]).astimezone(BERLIN) for key in ("started", "ended"))
        lines += [f"Early start for the {r['date']} session. Actual window "
                  f"{begin:%Y-%m-%d %H:%M:%S %Z} to {end:%Y-%m-%d %H:%M:%S %Z}.", ""]
    if r.get("after_early"):
        lines += ["Requested start after the previous session began the evening before. "
                  "The daily schedule continues tomorrow.", ""]
    if result == "Interrupted":
        lines += ["**Session interrupted**", "", r["interruption"], ""]
    if result in SOLVED:
        lines += ["This is a research assessment. See the review and attribution below for its scope.", ""]
    for title, key in zip(section_titles(r), FIELDS):
        lines += [f"## {title}", "", r[key], ""]
    if r.get("review"):
        lines += ["## Review record", "", r["review"], ""]
    lines += ["## Research log", ""]
    if not r["attempts"]:
        lines += ["The session stopped before the first research checkpoint.", ""]
    for n, a in enumerate(r["attempts"], 1):
        clock = stamp(a["at"]).astimezone(BERLIN).strftime("%H:%M:%S %Z")
        lines += [f"### {n:02d} · {clock}", "", a["approach"], "", a["result"], ""]
    lines.extend(["## Sources", ""])
    lines.extend(f"- [{s['title']}]({s['url']})" for s in r["sources"])
    return "\n".join(lines) + "\n"


def directory(rows, entries):
    total = len(entries)
    solved = [k for k, r in entries.items() if r["outcome"] in SOLVED]
    lines = ["[All 100 problems](../README.md) · [Session protocol](PROTOCOL.md) · "
             "[Research methods](../RESEARCH.md)", "", "# Daily research reports", "",
             "One scheduled problem per day, in order from 001 to 100. GPT-6.3 Astra has up to three hours "
             "to find and independently check a solution. Each report links the evidence and the "
             "specific question left for the next investigation.", "",
             f"**{total} of {len(rows)} sessions recorded** · **{len(solved)} full resolutions recorded during this pass**", ""]
    if total < len(rows):
        r = rows[total]
        lines += [f"Up next · [{r['id']} · {r['problem']}](../problems/{r['id']}.md)", ""]
    if entries:
        lines += ["| Date | Problem | Outcome | Elapsed | Evidence |", "| --- | --- | --- | ---: | --- |"]
        for i, r in reversed(list(entries.items())):
            title = rows[int(i)-1]["problem"]
            lines.append(f"| {r['date']} | [{i} · {title}]({i}/README.md) | {r['outcome']} | "
                         f"{duration(r)} | [PDF]({i}/report.pdf) · [Notes]({i}/notes.md) |")
        lines.append("")
    lines += ["## Later Lean pass", "",
              "Full resolutions go here for a separate formalization pass. Partial results and "
              "candidates stay in the research log until the complete argument has passed review.", ""]
    for i in solved:
        lines += [f"- [{i} · {rows[int(i)-1]['problem']}]({i}/proof.md) · [Review]({i}/README.md#review-record)"]
    if not solved:
        lines.append("No full resolution has entered the queue yet.")
    return "\n".join(lines) + "\n"
