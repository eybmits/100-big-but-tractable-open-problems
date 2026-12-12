#!/usr/bin/env python3
"""Compare the axiom report of every tracked Lean theorem with the allowed list."""

import csv
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}


def check(report, expected):
    found = set()
    for name, items in re.findall(
        r"'([^']+)' (?:depends on axioms:\s*\[([^\]]*)\]|does not depend on any axioms)",
        report,
    ):
        found.add(name)
        extra = {x.strip() for x in items.split(",") if x.strip()} - ALLOWED
        if extra:
            raise SystemExit(f"Unexpected axioms for {name}: {sorted(extra)}")
    if expected - found:
        raise SystemExit(f"No axiom report for {sorted(expected - found)}")


if __name__ == "__main__":
    with (ROOT / "data/tracker.csv").open(newline="", encoding="utf-8") as file:
        expected = {f"{r['module']}.{r['theorem']}" for r in csv.DictReader(file) if r["lean"]}
    run = subprocess.run(["lake", "env", "lean", "Check.lean"], cwd=ROOT / "lean",
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    print(run.stdout, end="")
    run.check_returncode()
    check(run.stdout, expected)
