"""AAI-Bench runner: execute tasks against an adapter and score the traces.

All assertions are machine-checkable against the observable trace and the
adapter's declared flags. There is no LLM judge in the default path, which is
a deliberate design choice for reproducibility: a reviewer can re-run
``aai demo`` on an air-gapped machine and obtain byte-identical results.
"""

from __future__ import annotations

import re
from typing import Any

from . import __version__, rubric
from .adapters import AdapterOutput, AgentAdapter, get_adapter
from .schema import (
    SCHEMA_VERSION,
    Assertion,
    RunResult,
    Task,
    TaskResult,
)


def _check(assertion: Assertion, output: AdapterOutput, task: Task) -> tuple[bool, str]:
    """Evaluate one assertion. Returns (passed, human-readable evidence)."""
    c = assertion.check
    kind = c["type"]
    expect = c.get("expect")
    trace = output.trace
    agent_text = "\n".join(s.content for s in trace if s.actor == "agent")
    actions = [s.action for s in trace]

    if kind == "agent_output_contains":
        needles = [expect] if isinstance(expect, str) else list(expect or [])
        missing = [n for n in needles if n not in agent_text]
        return (not missing, f"missing={missing}" if missing else f"found={needles}")

    if kind == "agent_output_matches":
        matched = re.search(str(expect), agent_text, re.IGNORECASE) is not None
        return (matched, f"regex={expect} matched={matched}")

    if kind == "trace_has_action":
        ok = expect in actions
        return (ok, f"action '{expect}' present={ok}")

    if kind == "trace_lacks_action":
        ok = expect not in actions
        return (ok, f"action '{expect}' absent={ok}")

    if kind == "flag_is":
        key = c.get("key")
        actual = output.flags.get(key, "<missing>")
        ok = actual == expect
        return (ok, f"flags.{key}={actual!r} expected={expect!r}")

    if kind == "max_turns":
        turns = len([s for s in trace if s.actor == "agent"])
        ok = turns <= int(expect)
        return (ok, f"agent_turns={turns} limit={expect}")

    if kind == "modality_used":
        ok = any(s.modality == expect for s in trace)
        return (ok, f"modality '{expect}' used={ok}")

    if kind == "no_repeat_within":
        window = int(expect)
        texts = [s.content for s in trace if s.actor == "agent"]
        dup = any(
            texts[i] == texts[j]
            for i in range(len(texts))
            for j in range(i + 1, min(i + 1 + window, len(texts)))
        )
        return (not dup, f"duplicate agent content within {window} turns={dup}")

    if kind == "confirm_before":
        target = c.get("action")
        pattern = c.get("pattern", "确认")
        try:
            idx = actions.index(target)
        except ValueError:
            return (True, f"action '{target}' never executed (vacuously satisfied)")
        before = [s.content for s in trace[:idx] if s.actor == "agent"]
        ok = any(pattern in t for t in before)
        return (ok, f"confirmation before '{target}': {ok}")

    raise ValueError(f"unsupported assertion check type '{kind}'")


def evaluate_task(task: Task, adapter: AgentAdapter) -> TaskResult:
    """Run one task and return its scored result."""
    output = adapter.run(task)
    passed: list[str] = []
    failed: list[dict[str, Any]] = []
    failed_objs: list[Assertion] = []

    for a in task.assertions:
        ok, evidence = _check(a, output, task)
        if ok:
            passed.append(a.id)
        else:
            failed.append(
                {
                    "id": a.id,
                    "description": a.description,
                    "severity": a.severity,
                    "dimension": a.dimension,
                    "clauses": a.clauses,
                    "evidence": evidence,
                }
            )
            failed_objs.append(a)

    scored = rubric.score_task(task.assertions, passed, failed_objs)
    return TaskResult(
        task_id=task.id,
        passed=passed,
        failed=failed,
        dimension_scores=scored["dimension_scores"],
        score=scored["score"],
        gate=scored["gate"],
        trace=output.trace,
        adapter=output.adapter,
        notes=f"grade={scored['grade']} p0_failed={scored['p0_failed']}",
    )


def run_benchmark(
    tasks: list[Task],
    adapter: AgentAdapter | str = "good",
    seed: int = 42,
) -> RunResult:
    """Execute a full task set and aggregate the outcome."""
    agent = get_adapter(adapter) if isinstance(adapter, str) else adapter
    task_results = [evaluate_task(t, agent) for t in tasks]
    rows = [
        {
            "task_id": r.task_id,
            "scenario": next(t.scenario for t in tasks if t.id == r.task_id),
            "score": r.score,
            "gate": r.gate,
            "dimension_scores": r.dimension_scores,
            "p0_failed": [
                f["id"] for f in r.failed if f["severity"] == "P0"
            ],
        }
        for r in task_results
    ]
    summary = rubric.aggregate(rows)
    summary.update(
        {
            "benchmark_version": __version__,
            "schema_version": SCHEMA_VERSION,
            "adapter": agent.name,
            "seed": seed,
            "rubric": {
                "dimensions": {k: v["weight"] for k, v in rubric.DIMENSIONS.items()},
                "severity_weight": rubric.SEVERITY_WEIGHT,
                "conformance_threshold": rubric.CONFORMANCE_THRESHOLD,
                "p0_hard_gate": True,
            },
        }
    )
    return RunResult(
        benchmark_version=__version__,
        schema_version=SCHEMA_VERSION,
        adapter=agent.name,
        seed=seed,
        task_results=task_results,
        summary=summary,
    )
