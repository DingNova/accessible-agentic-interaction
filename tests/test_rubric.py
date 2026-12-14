"""Tests for aai.rubric scoring rules."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from aai.rubric import DIMENSIONS, aggregate, dimension_score, score_task  # noqa: E402
from aai.schema import Assertion  # noqa: E402


def a(id, severity="P1", dimension="perceivability"):
    return Assertion(id, id, {"type": "flag_is", "key": id, "expect": True}, severity, dimension, [])


class TestRubric(unittest.TestCase):
    def test_weights_sum_to_one(self):
        self.assertAlmostEqual(sum(m["weight"] for m in DIMENSIONS.values()), 1.0)

    def test_dimension_score(self):
        aa = [a("x", "P0"), a("y", "P2")]
        self.assertEqual(dimension_score(aa, {"x", "y"}), 100.0)
        self.assertEqual(dimension_score(aa, {"y"}), 25.0)  # 1 / (3+1)
        self.assertIsNone(dimension_score([], set()))

    def test_all_passed_is_conformant(self):
        aa = [a("x", "P0", "task_success"), a("y", "P1", "operability")]
        out = score_task(aa, ["x", "y"], [])
        self.assertEqual(out["score"], 100.0)
        self.assertEqual(out["grade"], "A")
        self.assertEqual(out["gate"], "CONFORMANT")
        self.assertEqual(out["p0_failed"], [])

    def test_p0_failure_blocks_even_with_high_score(self):
        # Every dimension is fully satisfied except one P0 assertion, so the
        # numeric score still clears the 75-point conformance threshold.
        aa = [a("p0", "P0", "task_success")]
        for dim in DIMENSIONS:
            if dim != "task_success":
                aa.append(a(f"p_{dim}", "P1", dim))
        passed = [x.id for x in aa if x.id != "p0"]
        out = score_task(aa, passed, [aa[0]])
        self.assertGreaterEqual(out["score"], 75.0)
        self.assertEqual(out["gate"], "BLOCKED")
        self.assertEqual(out["p0_failed"], ["p0"])

    def test_weights_renormalised_for_sparse_dimensions(self):
        aa = [a("x", "P1", "efficiency")]
        out = score_task(aa, ["x"], [])
        self.assertAlmostEqual(out["weight_normalised"], DIMENSIONS["efficiency"]["weight"])
        self.assertEqual(out["score"], 100.0)
        self.assertEqual(out["active_dimensions"], ["efficiency"])

    def test_partial_score_and_grade(self):
        aa = [a("x", "P1", "task_success"), a("y", "P1", "task_success")]
        out = score_task(aa, ["x"], [aa[1]])
        self.assertEqual(out["score"], 50.0)
        self.assertEqual(out["grade"], "D")

    def test_aggregate(self):
        rows = [
            {"task_id": "1", "scenario": "screen_reader", "score": 100.0, "gate": "CONFORMANT",
             "dimension_scores": {"perceivability": 100.0}, "p0_failed": []},
            {"task_id": "2", "scenario": "voice_only", "score": 40.0, "gate": "BLOCKED",
             "dimension_scores": {"perceivability": 40.0}, "p0_failed": ["p0"]},
        ]
        out = aggregate(rows)
        self.assertEqual(out["task_count"], 2)
        self.assertEqual(out["mean_score"], 70.0)
        self.assertEqual(out["blocked"], 1)
        self.assertEqual(out["p0_failure_count"], 1)
        self.assertEqual(out["by_dimension"]["perceivability"], 70.0)

    def test_aggregate_empty(self):
        self.assertEqual(aggregate([])["task_count"], 0)


if __name__ == "__main__":
    unittest.main()
