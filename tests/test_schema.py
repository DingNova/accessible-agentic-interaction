"""Tests for aai.schema (stdlib unittest)."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from aai.schema import (  # noqa: E402
    SCHEMA_VERSION,
    SchemaError,
    dump_json,
    load_task_dir,
    validate_task_file,
    validate_trace_step,
)

ROOT = Path(__file__).resolve().parent.parent
TASKS = ROOT / "benchmark" / "tasks"


def minimal_task(**overrides):
    obj = {
        "id": "AAI-TEST-001",
        "title": "unit test task",
        "scenario": "screen_reader",
        "goal": "verify schema",
        "persona": {"disability_profile": "blind", "assistive_tech": "screen reader"},
        "modalities": ["speech_out", "keyboard"],
        "initial_state": {},
        "allowed_actions": ["announce_progress"],
        "assertions": [
            {
                "id": "A-TEST-01",
                "description": "status announced",
                "check": {"type": "flag_is", "key": "status_announced", "expect": True},
                "severity": "P0",
                "dimension": "perceivability",
                "clauses": ["WCAG 2.2 4.1.3 (AA)"],
            }
        ],
    }
    obj.update(overrides)
    return obj


class TestSchema(unittest.TestCase):
    def test_real_task_set_loads(self):
        tasks = load_task_dir(TASKS)
        self.assertEqual(len(tasks), 14)
        self.assertEqual(len({t.id for t in tasks}), 14)
        self.assertEqual({t.version for t in tasks}, {SCHEMA_VERSION})

    def test_all_real_tasks_have_golden_traces(self):
        for task in load_task_dir(TASKS):
            with self.subTest(task=task.id):
                self.assertTrue(task.golden.get("trace"), "missing golden trace")
                self.assertTrue(task.golden.get("flags"), "missing golden flags")

    def test_validate_task_accepts_three_container_shapes(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "t.json"
            for shape in (
                minimal_task(),
                [minimal_task()],
                {"tasks": [minimal_task()]},
            ):
                p.write_text(json.dumps(shape), encoding="utf-8")
                self.assertEqual(len(validate_task_file(p)), 1)

    def test_invalid_id_rejected(self):
        with self.assertRaisesRegex(SchemaError, "must match"):
            validate_task_file(_write(minimal_task(id="BAD-ID")))

    def test_unknown_scenario_rejected(self):
        with self.assertRaisesRegex(SchemaError, "unknown scenario"):
            validate_task_file(_write(minimal_task(scenario="telepathy")))

    def test_unknown_modality_rejected(self):
        with self.assertRaisesRegex(SchemaError, "unknown modalities"):
            validate_task_file(_write(minimal_task(modalities=["smell"])))

    def test_missing_required_field_rejected(self):
        obj = minimal_task()
        del obj["goal"]
        with self.assertRaisesRegex(SchemaError, "goal"):
            validate_task_file(_write(obj))

    def test_empty_and_duplicate_assertions_rejected(self):
        with self.assertRaisesRegex(SchemaError, "at least one"):
            validate_task_file(_write(minimal_task(assertions=[])))
        obj = minimal_task()
        obj["assertions"].append(dict(obj["assertions"][0]))
        with self.assertRaisesRegex(SchemaError, "duplicate assertion ids"):
            validate_task_file(_write(obj))

    def test_unknown_check_type_rejected(self):
        obj = minimal_task()
        obj["assertions"][0]["check"] = {"type": "does_not_exist"}
        with self.assertRaisesRegex(SchemaError, "unknown check type"):
            validate_task_file(_write(obj))

    def test_trace_step_validation(self):
        good = {"turn": 1, "actor": "agent", "modality": "speech_out", "action": "announce_progress"}
        self.assertEqual(validate_trace_step(good, "s").content, "")
        with self.assertRaises(SchemaError):
            validate_trace_step({**good, "actor": "alien"}, "s")

    def test_dump_json_is_utf8_without_bom(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "x.json"
            dump_json({"中文": "无障碍"}, p)
            raw = p.read_bytes()
            self.assertFalse(raw.startswith(b"\xef\xbb\xbf"))
            self.assertEqual(json.loads(raw.decode("utf-8"))["中文"], "无障碍")


def _write(obj):
    path = Path(tempfile.gettempdir()) / "aai_schema_test.json"
    path.write_text(json.dumps(obj, ensure_ascii=False), encoding="utf-8")
    return path


if __name__ == "__main__":
    unittest.main()
