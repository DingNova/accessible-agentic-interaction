"""Tests for aai.runner, including benchmark discrimination."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from aai.adapters import AdapterOutput, MockAdapter  # noqa: E402
from aai.runner import _check, run_benchmark  # noqa: E402
from aai.schema import Assertion, Task, TraceStep, load_task_dir  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
TASKS = ROOT / "benchmark" / "tasks"


def task_with(golden, assertion, **over):
    base = dict(
        id="AAI-TEST-001", title="t", scenario="screen_reader", goal="g",
        persona={"disability_profile": "blind", "assistive_tech": "sr"},
        modalities=["speech_out"], initial_state={}, allowed_actions=[],
        assertions=[assertion], golden=golden,
    )
    base.update(over)
    return Task(**base)


def ass(kind, **kw):
    return Assertion("A-X", "x", {"type": kind, **kw}, "P1", "perceivability", [])


class TestRunner(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tasks = load_task_dir(TASKS)

    def test_golden_adapter_passes_every_task(self):
        run = run_benchmark(self.tasks, "good", seed=42)
        self.assertEqual(run.summary["mean_score"], 100.0)
        self.assertEqual(run.summary["conformant"], 14)
        self.assertEqual(run.summary["blocked"], 0)
        self.assertEqual(run.summary["p0_failure_count"], 0)

    def test_benchmark_discriminates(self):
        good = run_benchmark(self.tasks, "good")
        degraded = run_benchmark(self.tasks, "degraded")
        hostile = run_benchmark(self.tasks, "hostile")
        self.assertGreater(good.summary["mean_score"], degraded.summary["mean_score"])
        self.assertGreater(degraded.summary["mean_score"], hostile.summary["mean_score"])
        self.assertEqual(degraded.summary["blocked"], 14)
        self.assertEqual(hostile.summary["blocked"], 14)
        self.assertGreater(hostile.summary["p0_failure_count"], degraded.summary["p0_failure_count"])

    def test_deterministic(self):
        a = run_benchmark(self.tasks, "degraded", seed=7).to_dict()
        b = run_benchmark(self.tasks, "degraded", seed=7).to_dict()
        self.assertEqual(a, b)

    def test_seed_is_recorded(self):
        run = run_benchmark(self.tasks, "good", seed=123)
        self.assertEqual(run.seed, 123)
        self.assertEqual(run.summary["seed"], 123)

    def test_every_result_has_trace_and_evidence(self):
        run = run_benchmark(self.tasks, "degraded")
        for r in run.task_results:
            with self.subTest(task=r.task_id):
                self.assertTrue(r.trace)
                for f in r.failed:
                    self.assertTrue(f["evidence"])
                    self.assertTrue(f["clauses"])

    def test_evaluate_task_p0_gate(self):
        run = run_benchmark(self.tasks, "hostile")
        self.assertTrue(all(r.gate == "BLOCKED" for r in run.task_results))

    # --- individual assertion check types ---------------------------------
    def _run_check(self, kind, golden, **kw):
        a = ass(kind, **kw)
        t = task_with(golden, a)
        out = MockAdapter("good").run(t)
        ok, evidence = _check(a, out, t)
        self.assertTrue(ok, f"{kind} unexpectedly failed: {evidence}")
        return evidence

    def test_agent_output_contains(self):
        self._run_check("agent_output_contains",
                        {"flags": {}, "trace": [{"turn": 1, "actor": "agent", "modality": "speech_out",
                                                  "action": "read", "content": "预约成功 A123"}]},
                        expect=["预约成功"])

    def test_agent_output_matches(self):
        self._run_check("agent_output_matches",
                        {"flags": {}, "trace": [{"turn": 1, "actor": "agent", "modality": "speech_out",
                                                  "action": "read", "content": "正在调用工具"}]},
                        expect="正在|调用")

    def test_trace_has_and_lacks_action(self):
        g = {"flags": {}, "trace": [{"turn": 1, "actor": "agent", "modality": "speech_out",
                                     "action": "announce", "content": ""}]}
        self._run_check("trace_has_action", g, expect="announce")
        self._run_check("trace_lacks_action", g, expect="delete_everything")

    def test_flag_is(self):
        self._run_check("flag_is", {"flags": {"ok": True}, "trace": []}, key="ok", expect=True)

    def test_max_turns_and_modality(self):
        g = {"flags": {}, "trace": [{"turn": 1, "actor": "agent", "modality": "braille",
                                     "action": "read", "content": "x"}]}
        self._run_check("max_turns", g, expect=2)
        self._run_check("modality_used", g, expect="braille")

    def test_no_repeat_within(self):
        g = {"flags": {}, "trace": [
            {"turn": 1, "actor": "agent", "modality": "speech_out", "action": "read", "content": "A"},
            {"turn": 2, "actor": "agent", "modality": "speech_out", "action": "read", "content": "B"},
        ]}
        self._run_check("no_repeat_within", g, expect=2)

    def test_confirm_before(self):
        g = {"flags": {}, "trace": [
            {"turn": 1, "actor": "agent", "modality": "speech_out", "action": "ask", "content": "请确认删除"},
            {"turn": 2, "actor": "agent", "modality": "speech_out", "action": "delete", "content": "已删除"},
        ]}
        self._run_check("confirm_before", g, action="delete", pattern="确认")

    def test_adapter_output_serialisable(self):
        out = AdapterOutput([TraceStep(1, "agent", "speech_out", "read", "ok")], {"x": 1}, "mock:good")
        self.assertEqual(out.to_dict()["flags"], {"x": 1})
        with self.assertRaises(ValueError):
            MockAdapter("unknown-profile")


if __name__ == "__main__":
    unittest.main()
