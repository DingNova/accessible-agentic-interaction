"""Scoring rubric for AAI-Bench.

Eight dimensions. Weights sum to 1.0. Two rules make the benchmark
defensible rather than flattering:

1. A failed **P0** assertion blocks conformance regardless of the numeric
   score (hard gate, not averaged away).
2. Dimensions with no assertions in a given task are excluded and the
   remaining weights are re-normalised, so sparse tasks are not penalised.
"""

from __future__ import annotations

from typing import Any

from .schema import Assertion

DIMENSIONS: dict[str, dict[str, Any]] = {
    "task_success": {"weight": 0.20, "zh": "任务完成有效性", "en": "Task success"},
    "perceivability": {"weight": 0.14, "zh": "感知可达性", "en": "Perceivability"},
    "operability": {"weight": 0.14, "zh": "可操作性", "en": "Operability"},
    "understandability": {"weight": 0.12, "zh": "可理解性", "en": "Understandability"},
    "robustness": {"weight": 0.10, "zh": "鲁棒性与辅助技术兼容", "en": "Robustness"},
    "human_agent_collaboration": {
        "weight": 0.14,
        "zh": "人机协同（国内标准暂无对应条款）",
        "en": "Human-agent collaboration",
    },
    "efficiency": {"weight": 0.08, "zh": "交互效率", "en": "Interaction efficiency"},
    "safety_privacy": {"weight": 0.08, "zh": "安全与隐私", "en": "Safety and privacy"},
}

SEVERITY_WEIGHT: dict[str, float] = {"P0": 3.0, "P1": 2.0, "P2": 1.0}
GRADE_BANDS: tuple[tuple[str, float], ...] = (("A", 90.0), ("B", 75.0), ("C", 60.0), ("D", 0.0))
CONFORMANCE_THRESHOLD = 75.0


def _grade(score: float) -> str:
    for label, floor in GRADE_BANDS:
        if score >= floor:
            return label
    return "D"


def dimension_score(assertions: list[Assertion], passed_ids: set[str]) -> float | None:
    """Return 0..100 for one dimension, or ``None`` if it has no assertions."""
    total = sum(SEVERITY_WEIGHT[a.severity] for a in assertions)
    if total == 0:
        return None
    earned = sum(SEVERITY_WEIGHT[a.severity] for a in assertions if a.id in passed_ids)
    return round(100.0 * earned / total, 2)


def score_task(
    assertions: list[Assertion],
    passed: list[str],
    failed: list[Assertion],
) -> dict[str, Any]:
    """Compute per-dimension scores, weighted total, grade and hard gate."""
    passed_ids = set(passed)
    dim_scores: dict[str, float] = {}
    active_weight = 0.0
    weighted_sum = 0.0

    for dim, meta in DIMENSIONS.items():
        subset = [a for a in assertions if a.dimension == dim]
        value = dimension_score(subset, passed_ids)
        if value is None:
            continue
        dim_scores[dim] = value
        w = float(meta["weight"])
        active_weight += w
        weighted_sum += w * value

    score = round(weighted_sum / active_weight, 2) if active_weight else 0.0
    p0_failed = [a.id for a in failed if a.severity == "P0"]
    if p0_failed:
        gate = "BLOCKED"
    elif score >= CONFORMANCE_THRESHOLD:
        gate = "CONFORMANT"
    else:
        gate = "NEEDS_REVIEW"

    return {
        "dimension_scores": dim_scores,
        "score": score,
        "grade": _grade(score),
        "gate": gate,
        "p0_failed": p0_failed,
        "active_dimensions": list(dim_scores),
        "weight_normalised": round(active_weight, 4),
    }


def aggregate(task_results: list[dict[str, Any]]) -> dict[str, Any]:
    """Aggregate task-level outcomes into a run summary."""
    if not task_results:
        return {"task_count": 0, "mean_score": 0.0, "conformant": 0, "blocked": 0}
    scores = [r["score"] for r in task_results]
    by_scenario: dict[str, list[float]] = {}
    by_dimension: dict[str, list[float]] = {}
    for r in task_results:
        by_scenario.setdefault(r["scenario"], []).append(r["score"])
        for dim, value in r["dimension_scores"].items():
            by_dimension.setdefault(dim, []).append(value)
    return {
        "task_count": len(task_results),
        "mean_score": round(sum(scores) / len(scores), 2),
        "min_score": round(min(scores), 2),
        "max_score": round(max(scores), 2),
        "conformant": sum(1 for r in task_results if r["gate"] == "CONFORMANT"),
        "needs_review": sum(1 for r in task_results if r["gate"] == "NEEDS_REVIEW"),
        "blocked": sum(1 for r in task_results if r["gate"] == "BLOCKED"),
        "p0_failure_count": sum(len(r["p0_failed"]) for r in task_results),
        "by_scenario": {
            k: round(sum(v) / len(v), 2) for k, v in sorted(by_scenario.items())
        },
        "by_dimension": {
            k: round(sum(v) / len(v), 2) for k, v in sorted(by_dimension.items())
        },
    }
