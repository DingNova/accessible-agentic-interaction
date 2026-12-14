"""Tests for aai.checker compliance rules."""

import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from aai.checker import FAIL, NA, PASS, RULES, check_manifest  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
GOOD = ROOT / "examples" / "sample_interaction_good.json"
BAD = ROOT / "examples" / "sample_interaction_bad.json"


def load(p):
    return json.loads(p.read_text(encoding="utf-8"))


class TestChecker(unittest.TestCase):
    def test_rule_count(self):
        self.assertEqual(len(RULES), 23)
        self.assertEqual(len({r.id for r in RULES}), 23)

    def test_good_manifest_is_self_declared_conformant(self):
        rep = check_manifest(load(GOOD))
        s = rep.summary
        self.assertEqual(s["claim"], "CONFORMANT_SELF_DECLARED")
        self.assertEqual(s["score"], 100.0)
        self.assertEqual(s["coverage_pct"], 100.0)
        self.assertEqual(s["p0_failed"], [])
        self.assertEqual(s["counts"][FAIL], 0)

    def test_bad_manifest_is_blocked(self):
        rep = check_manifest(load(BAD))
        s = rep.summary
        self.assertEqual(s["claim"], "NOT_CONFORMANT")
        self.assertGreater(len(s["p0_failed"]), 0)
        self.assertIn("AAI-R008", s["p0_failed"])  # status messages not announced
        self.assertIn("AAI-R016", s["p0_failed"])  # destructive action confirmation
        self.assertIn("AAI-R018", s["p0_failed"])  # multimodal fallback

    def test_missing_evidence_is_not_a_silent_pass(self):
        rep = check_manifest({"id": "empty"})
        s = rep.summary
        self.assertEqual(s["coverage_pct"], 0.0)
        self.assertEqual(s["claim"], "INSUFFICIENT_EVIDENCE")
        self.assertEqual(s["counts"][NA], len(RULES))
        self.assertEqual(len(s["not_assessed"]), len(RULES))

    def test_contrast_rule(self):
        base = load(GOOD)
        base["controls"][0]["contrast_ratio"] = 2.9
        rep = check_manifest(base)
        rule = next(f for f in rep.findings if f.rule_id == "AAI-R003")
        self.assertEqual(rule.status, FAIL)

    def test_target_size_rule(self):
        base = load(GOOD)
        base["controls"][1]["target_size_px"] = 20
        rep = check_manifest(base)
        rule = next(f for f in rep.findings if f.rule_id == "AAI-R011")
        self.assertEqual(rule.status, FAIL)

    def test_no_timeout_shortcut(self):
        base = load(GOOD)
        base["behaviors"]["no_timeout"] = False
        base["behaviors"]["timeout_extendable"] = True
        rep = check_manifest(base)
        rule = next(f for f in rep.findings if f.rule_id == "AAI-R013")
        self.assertEqual(rule.status, PASS)

    def test_all_findings_have_clauses_and_remediation(self):
        rep = check_manifest(load(BAD))
        for f in rep.findings:
            with self.subTest(rule=f.rule_id):
                self.assertTrue(f.clauses)
                self.assertTrue(f.remediation)
                self.assertTrue(f.evidence)

    def test_report_is_json_serialisable(self):
        rep = check_manifest(load(GOOD))
        json.dumps(rep.to_dict(), ensure_ascii=False)
        self.assertTrue(rep.generated_at.endswith("+00:00") or "T" in rep.generated_at)


if __name__ == "__main__":
    unittest.main()
