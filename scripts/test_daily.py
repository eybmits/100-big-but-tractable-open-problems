"""Offline checks for the timer and daily state transitions. No real sessions are started."""

import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import daily
import sessions
from index import read_data


class DailyTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        state = self.root / ".daily"
        state.mkdir()
        patches = [patch.multiple(daily, ROOT=self.root, STATE=state, CURRENT=state / "current.json"),
                   patch.object(sessions, "ROOT", self.root)]
        for p in patches:
            p.start()
            self.addCleanup(p.stop)
        self.t = datetime(2026, 12, 12, 10, tzinfo=timezone.utc)
        self.rows = read_data()
        self.info = daily.status(self.rows, {}, self.t, True)
        self.folder = self.root / self.info["folder"]
        self.s = daily.load(daily.CURRENT)
        daily.log(self.s, self.t+timedelta(minutes=1), "Method", "Evidence")
        (self.folder / "notes.md").write_text("Test notebook")
        self.draft = daily.load(self.folder / "summary.json")
        self.draft.update({k: "Test" for k in sessions.FIELDS})
        self.save()

    def save(self):
        daily.write_json(self.folder / "summary.json", self.draft)

    def test_deadline_and_restart(self):
        later = self.t + timedelta(hours=2)
        resumed = daily.status(self.rows, {}, later, True)
        self.assertEqual(resumed["deadline"], self.info["deadline"])
        self.assertEqual(resumed["remaining_seconds"], 3600)
        self.assertEqual(resumed["checkpoints"], 1)
        self.assertEqual(daily.status(self.rows, {}, self.t + sessions.BUDGET)["phase"], "REPORT")
        with self.assertRaises(SystemExit):
            daily.log(self.s, self.t + sessions.BUDGET, "Too late", "Invalid")
        with self.assertRaises(SystemExit):
            daily.finish(self.s, self.rows[0], later)
        with patch("daily.time.time", return_value=(self.t+sessions.BUDGET).timestamp()):
            with self.assertRaises(SystemExit):
                daily.execute(self.s, ["unused"])

    def test_deadline_applies_to_running_process(self):
        with patch("daily.time.time", return_value=(self.t+sessions.BUDGET).timestamp() - 0.1):
            self.assertEqual(daily.execute(self.s, [daily.sys.executable, "-c", "import time; time.sleep(8)"]), 124)

    def test_unverified_solution_blocked(self):
        self.draft.update(outcome="Solved")
        self.save()
        (self.folder / "proof.md").write_text("Example proof")
        with self.assertRaises(SystemExit):
            daily.finish(self.s, self.rows[0], self.t+timedelta(minutes=7))
        self.draft.update(independent_pass=True, review="Independent check")
        self.save()
        end = self.t + timedelta(minutes=10)
        daily.finish(self.s, self.rows[0], end)
        self.assertEqual(daily.load(daily.CURRENT)["ended"], end.isoformat())
        self.assertEqual(daily.status(self.rows, {}, end)["phase"], "REPORT")

    def test_next_day_and_stop(self):
        t = self.t + timedelta(hours=5)
        daily.finish(self.s, self.rows[0], t)
        folder, r = daily.session(self.s, t)
        self.assertEqual(sessions.duration(r), "3:00:00")
        out = self.root / "research/001"
        out.mkdir(parents=True)
        (out / "notes.md").write_text("Test")
        (out / "report.pdf").write_bytes(b"%PDF-1.4\n%%EOF\n")
        (out / "session.json").write_text(json.dumps(r))
        entries = sessions.archive(self.rows)
        self.assertEqual(daily.status(self.rows, entries, t, True)["phase"], "DONE_TODAY")
        tomorrow = datetime(2026, 12, 12, 23, tzinfo=timezone.utc)
        self.assertEqual(daily.status(self.rows, entries, tomorrow)["id"], "002")
        self.assertEqual(daily.status(self.rows, dict.fromkeys([r["id"] for r in self.rows]), tomorrow)["phase"],
                         "COMPLETE")

    def test_early_start_keeps_the_clock_and_consumes_one_slot(self):
        entries = {"001": {"date": "2026-12-12"}}
        with self.assertRaises(SystemExit):
            daily.status(self.rows, entries, self.t+timedelta(hours=4), True, True)
        night = self.t + timedelta(hours=11)
        self.assertEqual(daily.status(self.rows, entries, night, True)["phase"], "DONE_TODAY")
        info = daily.status(self.rows, entries, night, True, True)
        self.assertEqual(info["date"], "2026-12-13")
        self.assertEqual(info["started"], night.isoformat())
        self.assertEqual(info["deadline"], (night+sessions.BUDGET).isoformat())
        self.assertEqual(daily.status(self.rows, entries, night+timedelta(hours=2), True)["deadline"],
                         info["deadline"])
        entries["002"] = daily.load(daily.CURRENT)
        tomorrow = self.t + timedelta(days=1)
        self.assertEqual(daily.status(self.rows, entries, tomorrow, True)["phase"], "DONE_TODAY")
        self.assertEqual(daily.status(self.rows, entries, tomorrow+timedelta(days=1))["id"], "003")

    def test_interruption_needs_explanation_and_does_not_reset_deadline(self):
        self.draft.update(outcome="Interrupted")
        self.save()
        with self.assertRaises(SystemExit):
            daily.finish(self.s, self.rows[0], self.t + timedelta(minutes=5))
        self.draft.update(interruption="Execution stopped by a technical failure")
        self.save()
        daily.finish(self.s, self.rows[0], self.t + timedelta(minutes=5))
        resumed = daily.status(self.rows, {}, self.t + timedelta(days=1), True)
        self.assertEqual(resumed["phase"], "REPORT")
        self.assertEqual(resumed["id"], "001")


if __name__ == "__main__":
    unittest.main()
