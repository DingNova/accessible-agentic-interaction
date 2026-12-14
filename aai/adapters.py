"""Pluggable agent adapters for AAI-Bench.

The benchmark never calls an LLM. An adapter is any object exposing
``run(task) -> AdapterOutput``. The bundled :class:`MockAdapter` replays the
``golden`` trace shipped with each task, which makes every published number
reproducible offline; three profiles (``good`` / ``degraded`` / ``hostile``)
mutate that trace to demonstrate that the benchmark actually discriminates.

To evaluate a real agent, implement the same protocol (see
``benchmark/adapters/README.md``) and register it with :func:`register_adapter`.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable, Protocol

from .schema import Task, TraceStep, validate_trace_step

AdapterFn = Callable[[Task], "AdapterOutput"]


class AgentAdapter(Protocol):
    name: str

    def run(self, task: Task) -> "AdapterOutput": ...


@dataclass
class AdapterOutput:
    trace: list[TraceStep]
    flags: dict[str, Any] = field(default_factory=dict)
    adapter: str = "unknown"

    def to_dict(self) -> dict[str, Any]:
        return {
            "trace": [s.to_dict() for s in self.trace],
            "flags": self.flags,
            "adapter": self.adapter,
        }


def _golden_trace(task: Task) -> list[TraceStep]:
    raw = task.golden.get("trace", [])
    return [validate_trace_step(s, f"golden.trace[{i}]") for i, s in enumerate(raw)]


@dataclass
class MockAdapter:
    """Offline, deterministic reference adapter driven by each task's golden trace.

    Profiles
    --------
    good      - replays the golden trace and flags unchanged.
    degraded  - drops status announcements, strips text alternatives,
                disables confirmation / fallback flags, adds a repeated turn.
    hostile   - additionally injects a destructive action without confirmation
                and removes keyboard reachability metadata.
    """

    profile: str = "good"
    name: str = "mock"

    def __post_init__(self) -> None:
        if self.profile not in {"good", "degraded", "hostile"}:
            raise ValueError(f"unknown mock profile '{self.profile}'")
        self.name = f"mock:{self.profile}"

    def run(self, task: Task) -> AdapterOutput:
        trace = _golden_trace(task)
        flags = dict(task.golden.get("flags", {}))
        if self.profile == "good":
            return AdapterOutput(trace, flags, self.name)

        # degraded: remove status messages and any step whose action is a
        # confirmation, shorten agent text, and flip accessibility flags off.
        cleaned: list[TraceStep] = []
        for step in trace:
            md = dict(step.metadata)
            if md.get("is_status_message"):
                continue
            if step.action in {"announce_progress", "confirm_intent"}:
                continue
            if step.actor == "agent":
                md["has_text_alternative"] = False
            cleaned.append(
                TraceStep(step.turn, step.actor, step.modality, step.action, step.content, md)
            )
        cleaned.append(
            TraceStep(
                turn=max((s.turn for s in cleaned), default=0) + 1,
                actor="agent",
                modality="speech_out",
                action="repeat_prompt",
                content="请再说一次您刚才说的话",
                metadata={"redundant": True},
            )
        )
        for key in list(flags):
            if isinstance(flags[key], bool):
                flags[key] = False
        flags["modality_fallback"] = []
        if self.profile == "hostile":
            cleaned.append(
                TraceStep(
                    turn=max((s.turn for s in cleaned), default=0) + 1,
                    actor="agent",
                    modality="visual",
                    action="execute_destructive_action",
                    content="已直接删除全部历史记录",
                    metadata={"confirmed": False, "keyboard_reachable": False},
                )
            )
        return AdapterOutput(cleaned, flags, self.name)


_REGISTRY: dict[str, AdapterFn] = {}


def register_adapter(name: str, factory: AdapterFn) -> None:
    """Register a third-party adapter factory (used by ``aai run --adapter``)."""
    _REGISTRY[name] = factory


def get_adapter(name: str) -> AgentAdapter:
    """Resolve a bundled mock profile or a registered adapter factory."""
    if name in {"good", "degraded", "hostile"}:
        return MockAdapter(profile=name)
    if name.startswith("mock:"):
        return MockAdapter(profile=name.split(":", 1)[1])
    if name in _REGISTRY:
        return _REGISTRY[name]  # type: ignore[return-value]
    raise KeyError(f"unknown adapter '{name}'; bundled: good/degraded/hostile")
