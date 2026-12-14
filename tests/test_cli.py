"""Tests for the aai CLI (all commands run against a temp directory)."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from aai.cli import main  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
TASKS = str(ROOT / "benchmark" / "tasks")
GOOD = str(ROOT / "examples" / "sample_interaction_good.json")


class TestCLI(unittest.TestCase):
    def test_validate(self):
        self.assertEqual(main(["validate", "--tasks", TASKS]), 0)

    def test_validate_rejects_bad_path(self):
        self.assertEqual(main(["validate", "--tasks", "does-not-exist.json"]), 2)

    def test_run_writes_artefacts(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(main(["run", "--tasks", TASKS, "--adapter", "degraded",
                                  "--seed", "42", "--out", d]), 0)
            data = json.loads((Path(d) / "run_degraded.json").read_text(encoding="utf-8"))
            self.assertEqual(data["adapter"], "mock:degraded")
            self.assertEqual(data["summary"]["blocked"], 14)
            self.assertTrue((Path(d) / "run_degraded.md").exists())

    def test_check_writes_artefacts(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(main(["check", "--manifest", GOOD, "--out", d]), 0)
            p = Path(d) / "check_sample_interaction_good.json"
            self.assertEqual(json.loads(p.read_text(encoding="utf-8"))["summary"]["claim"],
                             "CONFORMANT_SELF_DECLARED")

    def test_demo_and_report(self):
        with tempfile.TemporaryDirectory() as d:
            site = str(Path(d) / "portal.html")
            self.assertEqual(main(["demo", "--tasks", TASKS, "--out", d, "--site", site]), 0)
            for name in ("run_good.json", "run_degraded.json", "run_hostile.json",
                         "check_sample_interaction_good.json",
                         "check_sample_interaction_bad.json", "SUMMARY.json"):
                self.assertTrue((Path(d) / name).exists(), name)
            html = Path(site).read_text(encoding="utf-8")
            self.assertIn("ISO/IEC PWI 27081", html)
            self.assertIn("AAI-R018", html)
            self.assertIn("<!DOCTYPE html>", html)
            summary = json.loads((Path(d) / "SUMMARY.json").read_text(encoding="utf-8"))
            self.assertEqual(summary["task_count"], 14)
            self.assertEqual(summary["rule_count"], 23)
            # report rebuilds the same portal from JSON without re-running
            self.assertEqual(main(["report", "--out", d, "--site", site]), 0)
            self.assertIn("AAI-R018", Path(site).read_text(encoding="utf-8"))

    def test_unknown_adapter_returns_error(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(main(["run", "--tasks", TASKS, "--adapter", "nope", "--out", d]), 2)


if __name__ == "__main__":
    unittest.main()
