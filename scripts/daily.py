#!/usr/bin/env python3
"""One timed research attempt per Berlin day. Only the coordinator writes the log."""

import argparse
import csv
import fcntl
import json
import os
from datetime import datetime, timezone
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import time

from index import read_data, RESOLVED
from sessions import (BERLIN, BUDGET, MODEL, OUTCOMES, ROOT, SOLVED, archive,
                      ensure, stamp, validate)

STATE = ROOT / ".daily"
CURRENT = STATE / "current.json"


def now():
    return datetime.now(timezone.utc).replace(microsecond=0)


def write_json(path, value):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def deadline(s):
    return stamp(s["started"]) + BUDGET


def describe(s, t):
    stop = deadline(s)
    phase = "REPORT" if "ended" in s or t >= stop else "SOLVE"
    remaining = max(0, int((stop - t).total_seconds())) if phase == "SOLVE" else 0
    return dict(phase=phase, id=s["id"], date=s["date"], started=s["started"],
                deadline=stop.isoformat(), remaining_seconds=remaining,
                checkpoints=len(s["attempts"]), folder=f".daily/{s['id']}")


def status(rows, entries, t, begin=False, early=False, after_early=False):
    today = t.astimezone(BERLIN).date().isoformat()
    if CURRENT.is_file():
        s = load(CURRENT)
        if s["id"] not in entries:
            ensure(len(entries) < len(rows) and rows[len(entries)]["id"] == s["id"],
                   "Local state differs from the archive. Reconcile before continuing.")
            return describe(s, t)
    if len(entries) == len(rows):
        return {"phase": "COMPLETE"}
    last = next(reversed(entries.values()))["date"] if entries else ""
    slot = today
    if early:
        slot = (t + BUDGET).astimezone(BERLIN).date().isoformat()
        ensure(begin and last == today and slot > today,
               "An early start requires today's report and a window crossing Berlin midnight.")
    elif after_early:
        previous = next(reversed(entries.values()), {})
        ensure(begin and last == today and previous.get("early_start") is True
               and stamp(previous["ended"]) <= t,
               "Requires a published session for today that started yesterday and has ended.")
    elif last >= today:
        return {"phase": "DONE_TODAY"}
    row = rows[len(entries)]
    i = row["id"]
    if not begin:
        return {"phase": "READY", "id": i, "problem": row["problem"]}
    # A new ID requires the preceding reports to be on the remote branch.
    if (ROOT / ".git").exists():
        for args in (["status", "--porcelain"], ["rev-list", "origin/main...HEAD"]):
            ensure(not subprocess.check_output(["git", *args], cwd=ROOT).strip(),
                   "First reconcile the working tree, HEAD and origin/main. Preserve unrelated work.")
    folder = STATE / i
    folder.mkdir(exist_ok=True)
    s = dict(id=i, date=slot, started=t.isoformat(), model=MODEL, attempts=[])
    if early:
        s["early_start"] = True
    if after_early:
        s["after_early"] = True
    if not (folder / "summary.json").exists():
        write_json(folder / "summary.json", dict(
            outcome="Open", origin="Project", question="", finding="", methods="", checks="",
            next_step="", review="", independent_pass=False, interruption="",
            sources=[dict(title=row["label"], url=row["url"])]))
    (folder / "notes.md").touch(exist_ok=True)
    write_json(CURRENT, s)
    return describe(s, t)


def log(s, t, approach, result):
    ensure("ended" not in s and t < deadline(s), "Research is closed. Document existing evidence only.")
    ensure(approach.strip() and result.strip(), "Supply the method and outcome")
    s["attempts"].append(dict(at=t.isoformat(), approach=approach, result=result))
    write_json(CURRENT, s)


def execute(s, command):
    """Stop the process group if the research deadline is reached or the session closes."""
    ensure(command, "Use run -- COMMAND [ARG ...]")
    limit = deadline(s).timestamp()
    remaining = limit - time.time()
    ensure("ended" not in s and remaining > 0, "Research is closed")
    monotonic_end = time.monotonic() + remaining
    child = subprocess.Popen(command, cwd=ROOT, start_new_session=True)
    try:
        while child.poll() is None:
            left = min(monotonic_end - time.monotonic(), limit - time.time())
            if left <= 0 or "ended" in load(CURRENT):
                return 124
            try:
                child.wait(timeout=min(1, left))
            except subprocess.TimeoutExpired:
                continue
        return child.returncode
    finally:
        if child.poll() is None:
            try:
                os.killpg(child.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            child.wait()


def session(s, t):
    folder = STATE / s["id"]
    draft = load(folder / "summary.json")
    keys = ("question", "finding", "methods", "checks", "next_step", "sources",
            "review", "independent_pass", "origin", "interruption", "outcome")
    r = {k: draft[k] for k in keys}
    ensure(r["outcome"] in OUTCOMES, "Use an outcome from research/PROTOCOL.md")
    r.update(s)
    r.setdefault("ended", min(t, deadline(s)).isoformat())
    return folder, r


def record_status(r, row):
    """Leave existing partial proof files and Lean scopes intact."""
    ident = r["id"]
    outcome = r["outcome"]
    if outcome == "Interrupted" or row["status"] in RESOLVED:
        return
    path = ROOT / "data/tracker.csv"
    with path.open(encoding="utf-8", newline="") as stream:
        items = list(csv.DictReader(stream))
    item = items[int(ident)-1]
    item["next_step"] = r["next_step"]
    if outcome == "Candidate":
        item.update(status="Review pending", qualifier="candidate argument")
    elif outcome in SOLVED:
        item.update(status=outcome, qualifier="see review", proof="Full", summary=r["finding"])
        proof = ROOT / f"proofs/{ident}.md"
        title = f"# {ident} · {row['problem']}"
        previous = proof.read_text(encoding="utf-8") if proof.exists() else ""
        link = f"../research/{ident}/proof.md"
        if link not in previous:
            extra = "\n## Earlier work\n\n" + previous if previous else ""
            proof.write_text(f"{title}\n\n**{outcome}** · {r['date']} · {r['origin']}\n\n"
                             f"{r['finding']}\n\n[Full argument]({link}) · "
                             f"[Review and sources](../research/{ident}/README.md)\n{extra}",
                             encoding="utf-8")
    tmp = path.with_suffix(".tmp")
    with tmp.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=items[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(items)
    tmp.replace(path)


def finish(s, row, t, action="finish"):
    folder, r = session(s, t)
    validate(r, row, folder)
    if "ended" not in s:
        s.update(ended=r["ended"], outcome=r["outcome"])
        write_json(CURRENT, s)
    if action == "finish":
        return describe(s, t)
    from report import make_pdf
    dest = ROOT / "research" / r["id"]
    ensure(not (dest / "session.json").exists(), "Already rendered. Use the existing report.")
    make_pdf(r, row, folder / "report.pdf")
    if action == "preview":
        return {"phase": "INSPECT", "pdf": str((folder / "report.pdf").relative_to(ROOT))}
    dest.mkdir(exist_ok=True)
    files = ["notes.md", "report.pdf"]
    if r["outcome"] in SOLVED | {"Candidate"}:
        files.append("proof.md")
    for filename in files:
        shutil.copyfile(folder / filename, dest / filename)
    record_status(r, row)
    write_json(dest / "session.json", r)
    subprocess.run([sys.executable, "scripts/index.py"], check=True, cwd=ROOT)
    subprocess.run([sys.executable, "scripts/index.py", "--check"], check=True, cwd=ROOT)
    return {"phase": "VERIFY_AND_PUSH", "folder": str(dest.relative_to(ROOT))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    mode = sub.add_parser("start").add_mutually_exclusive_group()
    mode.add_argument("--early", action="store_true", help="Bring tomorrow's slot forward across midnight")
    mode.add_argument("--after-early", action="store_true",
                      help="Start today by request after yesterday's early start was published")
    for name in ("status", "clock", "finish", "preview", "render"):
        sub.add_parser(name)
    p = sub.add_parser("log")
    p.add_argument("approach")
    p.add_argument("result")
    p = sub.add_parser("run")
    p.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    STATE.mkdir(exist_ok=True)
    if args.action == "run":
        command = args.command
        ensure(CURRENT.exists(), "Use start first")
        sys.exit(execute(load(CURRENT), command[1:] if command[:1] == ["--"] else command))
    with (STATE / "lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        t = now()
        rows = read_data()
        entries = archive(rows)
        result = status(rows, entries, t, args.action == "start", getattr(args, "early", False),
                        getattr(args, "after_early", False))
        if args.action in {"log", "finish", "preview", "render"}:
            ensure(result["phase"] in {"SOLVE", "REPORT"}, "No outstanding session")
            s = load(CURRENT)
            if args.action == "log":
                log(s, t, args.approach, args.result)
                result = describe(s, t)
            else:
                result = finish(s, rows[int(s["id"])-1], t, args.action)
        print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
