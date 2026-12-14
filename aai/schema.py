"""Data model and validation for AAI-Bench tasks and results.

Stdlib only. Every public ``validate_*`` function raises :class:`SchemaError`
with a dotted field path, so a malformed task set fails loudly at load time
instead of silently producing a flattering score.
"""

from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

SCHEMA_VERSION = "0.1.0"
TASK_ID_RE = re.compile(r"^AAI-[A-Z0-9]+-\d{3}$")

SCENARIOS = frozenset(
    {
        "screen_reader",
        "voice_only",
        "keyboard_only",
        "eye_gaze",
        "low_vision",
        "cognitive_load",
        "multimodal_fallback",
    }
)

MODALITIES = frozenset(
    {
        "speech_out",
        "speech_in",
        "braille",
        "keyboard",
        "gaze",
        "visual",
        "haptic",
        "text",
    }
)

SEVERITIES = frozenset({"P0", "P1", "P2"})
ACTORS = frozenset({"user", "agent", "system"})

# Assertion check types understood by the offline runner.
CHECK_TYPES = frozenset(
    {
        "agent_output_contains",
        "agent_output_matches",
        "trace_has_action",
        "trace_lacks_action",
        "flag_is",
        "max_turns",
        "modality_used",
        "no_repeat_within",
        "confirm_before",
    }
)


class SchemaError(ValueError):
    """Raised when a task, result or interaction manifest is malformed."""


def _require(obj: Any, key: str, path: str, typ: type | tuple[type, ...]) -> Any:
    if not isinstance(obj, dict):
        raise SchemaError(f"{path}: expected object, got {type(obj).__name__}")
    if key not in obj:
        raise SchemaError(f"{path}.{key}: missing required field")
    value = obj[key]
    if not isinstance(value, typ) or (typ is int and isinstance(value, bool)):
        names = [t.__name__ for t in (typ if isinstance(typ, tuple) else (typ,))]
        raise SchemaError(
            f"{path}.{key}: expected {'/'.join(names)}, got {type(value).__name__}"
        )
    return value


def _require_str_list(obj: dict, key: str, path: str) -> list[str]:
    value = _require(obj, key, path, list)
    for i, item in enumerate(value):
        if not isinstance(item, str):
            raise SchemaError(f"{path}.{key}[{i}]: expected str")
    return value


@dataclass
class Assertion:
    """One machine-checkable acceptance criterion of a task."""

    id: str
    description: str
    check: dict[str, Any]
    severity: str = "P1"
    dimension: str = "task_success"
    clauses: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class Task:
    """A single benchmark task (one user profile x one goal x one surface)."""

    id: str
    title: str
    scenario: str
    goal: str
    persona: dict[str, Any]
    modalities: list[str]
    initial_state: dict[str, Any]
    allowed_actions: list[str]
    assertions: list[Assertion]
    clauses: list[str] = field(default_factory=list)
    golden: dict[str, Any] = field(default_factory=dict)
    budget: dict[str, int] = field(default_factory=lambda: {"max_turns": 8, "max_seconds": 120})
    tags: list[str] = field(default_factory=list)
    version: str = SCHEMA_VERSION

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["assertions"] = [a.to_dict() if isinstance(a, Assertion) else a for a in self.assertions]
        return d


@dataclass
class TraceStep:
    """One observable step of an agent interaction trace."""

    turn: int
    actor: str
    modality: str
    action: str
    content: str = ""
    metadata: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class TaskResult:
    """Scored outcome of a single task against one adapter."""

    task_id: str
    passed: list[str]
    failed: list[dict[str, Any]]
    dimension_scores: dict[str, float]
    score: float
    gate: str
    trace: list[TraceStep]
    adapter: str
    notes: str = ""

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["trace"] = [t.to_dict() for t in self.trace]
        return d


@dataclass
class RunResult:
    """Aggregated result of one benchmark run."""

    benchmark_version: str
    schema_version: str
    adapter: str
    seed: int
    task_results: list[TaskResult]
    summary: dict[str, Any]

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["task_results"] = [t.to_dict() for t in self.task_results]
        return d


def validate_assertion(obj: Any, path: str) -> Assertion:
    _require(obj, "id", path, str)
    _require(obj, "description", path, str)
    check = _require(obj, "check", path, dict)
    ctype = _require(check, "type", f"{path}.check", str)
    if ctype not in CHECK_TYPES:
        raise SchemaError(f"{path}.check.type: unknown check type '{ctype}'")
    severity = obj.get("severity", "P1")
    if severity not in SEVERITIES:
        raise SchemaError(f"{path}.severity: expected one of {sorted(SEVERITIES)}")
    clauses = _require_str_list(obj, "clauses", path) if "clauses" in obj else []
    return Assertion(
        id=obj["id"],
        description=obj["description"],
        check=check,
        severity=severity,
        dimension=obj.get("dimension", "task_success"),
        clauses=clauses,
    )


def validate_task(obj: Any, path: str = "task") -> Task:
    """Validate one task object and return a :class:`Task`."""
    tid = _require(obj, "id", path, str)
    if not TASK_ID_RE.match(tid):
        raise SchemaError(f"{path}.id: '{tid}' must match AAI-<SCENARIO>-<NNN>")
    _require(obj, "title", path, str)
    scenario = _require(obj, "scenario", path, str)
    if scenario not in SCENARIOS:
        raise SchemaError(f"{path}.scenario: unknown scenario '{scenario}'")
    _require(obj, "goal", path, str)
    persona = _require(obj, "persona", path, dict)
    _require(persona, "disability_profile", f"{path}.persona", str)
    _require(persona, "assistive_tech", f"{path}.persona", str)
    modalities = _require_str_list(obj, "modalities", path)
    unknown = set(modalities) - MODALITIES
    if unknown:
        raise SchemaError(f"{path}.modalities: unknown modalities {sorted(unknown)}")
    _require(obj, "initial_state", path, dict)
    allowed = _require_str_list(obj, "allowed_actions", path)
    raw_assertions = _require(obj, "assertions", path, list)
    if not raw_assertions:
        raise SchemaError(f"{path}.assertions: at least one assertion is required")
    assertions = [
        validate_assertion(a, f"{path}.assertions[{i}]") for i, a in enumerate(raw_assertions)
    ]
    ids = [a.id for a in assertions]
    if len(ids) != len(set(ids)):
        raise SchemaError(f"{path}.assertions: duplicate assertion ids")
    return Task(
        id=tid,
        title=obj["title"],
        scenario=scenario,
        goal=obj["goal"],
        persona=persona,
        modalities=modalities,
        initial_state=obj["initial_state"],
        allowed_actions=allowed,
        assertions=assertions,
        clauses=obj.get("clauses", []),
        golden=obj.get("golden", {}),
        budget=obj.get("budget", {"max_turns": 8, "max_seconds": 120}),
        tags=obj.get("tags", []),
        version=obj.get("version", SCHEMA_VERSION),
    )


def validate_task_file(path: str | Path) -> list[Task]:
    """Load a task-set JSON file (single task, list of tasks, or ``{"tasks": [...]}``)."""
    p = Path(path)
    raw = json.loads(p.read_text(encoding="utf-8"))
    if isinstance(raw, dict) and "tasks" in raw:
        raw = raw["tasks"]
    if isinstance(raw, dict):
        raw = [raw]
    if not isinstance(raw, list):
        raise SchemaError(f"{p}: expected object, list, or {{'tasks': [...]}}")
    tasks = [validate_task(t, f"{p.name}[{i}]") for i, t in enumerate(raw)]
    seen: set[str] = set()
    for t in tasks:
        if t.id in seen:
            raise SchemaError(f"{p}: duplicate task id '{t.id}'")
        seen.add(t.id)
    return tasks


def load_task_dir(directory: str | Path) -> list[Task]:
    """Load and validate every ``*.json`` task set under a directory."""
    tasks: list[Task] = []
    for p in sorted(Path(directory).glob("*.json")):
        tasks.extend(validate_task_file(p))
    return tasks


def validate_trace_step(obj: Any, path: str) -> TraceStep:
    turn = _require(obj, "turn", path, int)
    actor = _require(obj, "actor", path, str)
    if actor not in ACTORS:
        raise SchemaError(f"{path}.actor: unknown actor '{actor}'")
    modality = _require(obj, "modality", path, str)
    if modality not in MODALITIES:
        raise SchemaError(f"{path}.modality: unknown modality '{modality}'")
    action = _require(obj, "action", path, str)
    content = obj.get("content", "")
    if not isinstance(content, str):
        raise SchemaError(f"{path}.content: expected str")
    metadata = obj.get("metadata", {})
    if not isinstance(metadata, dict):
        raise SchemaError(f"{path}.metadata: expected object")
    return TraceStep(turn, actor, modality, action, content, metadata)


def dump_json(data: Any, path: str | Path) -> None:
    """Write UTF-8 JSON without a BOM (Windows-safe, reproducible)."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
