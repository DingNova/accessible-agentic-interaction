"""Command line interface for AAI-Bench / AAI-Check.

Every command is offline and stdlib-only. ``aai demo`` reproduces the whole
published artefact set (benchmark runs, compliance reports, portal page and a
machine-readable completion summary) in one shot.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from . import __version__
from . import report as R
from .checker import RULES, check_manifest
from .runner import run_benchmark
from .schema import dump_json, load_task_dir, validate_task_file

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_TASKS = ROOT / "benchmark" / "tasks"
DEFAULT_EXAMPLES = ROOT / "examples"
DEFAULT_OUT = ROOT / "results"
DEFAULT_SITE = ROOT / "site" / "index.html"


def _resolve(raw: str) -> Path:
    """Resolve a user path against CWD first, then the package root."""
    p = Path(raw)
    if p.is_absolute():
        return p
    from_cwd = Path.cwd() / p
    return from_cwd if from_cwd.exists() else ROOT / p


def _manifest_paths(values: list[str] | None) -> list[Path]:
    if values:
        return [_resolve(v) for v in values]
    return sorted(DEFAULT_EXAMPLES.glob("*.json"))


def _load_manifest(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{path}: manifest root must be an object")
    return data


def cmd_validate(args: argparse.Namespace) -> int:
    tasks_path = _resolve(args.tasks)
    if tasks_path.is_dir():
        tasks = load_task_dir(tasks_path)
    else:
        tasks = validate_task_file(tasks_path)
    scenarios: dict[str, int] = {}
    for t in tasks:
        scenarios[t.scenario] = scenarios.get(t.scenario, 0) + 1
    print(f"[OK] {len(tasks)} tasks validated, schema={tasks[0].version}")
    for k, v in sorted(scenarios.items()):
        print(f"     {k:<20} {v}")
    print(f"     assertions        {sum(len(t.assertions) for t in tasks)}")
    print(f"     P0 assertions     {sum(1 for t in tasks for a in t.assertions if a.severity == 'P0')}")
    return 0


def cmd_run(args: argparse.Namespace) -> int:
    tasks_path = _resolve(args.tasks)
    tasks = load_task_dir(tasks_path) if tasks_path.is_dir() else validate_task_file(tasks_path)
    run = run_benchmark(tasks, adapter=args.adapter, seed=args.seed)
    out = _resolve(args.out)
    out.mkdir(parents=True, exist_ok=True)
    stem = f"run_{args.adapter}"
    dump_json(run.to_dict(), out / f"{stem}.json")
    (out / f"{stem}.md").write_text(R.run_to_markdown(run), encoding="utf-8")
    s = run.summary
    print(
        f"[OK] adapter={run.adapter} tasks={s['task_count']} "
        f"mean={s['mean_score']} conformant={s['conformant']} "
        f"blocked={s['blocked']} p0_failures={s['p0_failure_count']}"
    )
    print(f"     -> {out / (stem + '.json')}")
    return 0


def cmd_check(args: argparse.Namespace) -> int:
    paths = _manifest_paths(args.manifest)
    if not paths:
        print("[ERROR] no manifests found", file=sys.stderr)
        return 2
    out = _resolve(args.out)
    out.mkdir(parents=True, exist_ok=True)
    for path in paths:
        rep = check_manifest(_load_manifest(path))
        dump_json(rep.to_dict(), out / f"check_{path.stem}.json")
        (out / f"check_{path.stem}.md").write_text(R.check_to_markdown(rep), encoding="utf-8")
        s = rep.summary
        print(
            f"[OK] {path.name:<38} claim={s['claim']:<26} "
            f"score={s['score']:<6} coverage={s['coverage_pct']}% "
            f"p0_failed={len(s['p0_failed'])}"
        )
    return 0


def cmd_report(args: argparse.Namespace) -> int:
    """Rebuild the portal from previously generated JSON artefacts."""
    out = _resolve(args.out)
    runs: dict[str, Any] = {}
    for name in ("good", "degraded", "hostile"):
        f = out / f"run_{name}.json"
        if f.exists():
            runs[name] = f
    checks = {
        p.stem.replace("check_sample_interaction_", "").replace("check_", ""): p
        for p in sorted(out.glob("check_*.json"))
    }
    if not runs or not checks:
        print("[ERROR] run `aai demo` first (or provide run_*.json / check_*.json)", file=sys.stderr)
        return 2
    # Lightweight reconstruction: the portal only needs the summary blocks.
    run_summaries = {k: json.loads(v.read_text(encoding="utf-8")) for k, v in runs.items()}
    check_summaries = {k: json.loads(v.read_text(encoding="utf-8")) for k, v in checks.items()}
    html = R.build_site_html_from_summaries(run_summaries, check_summaries, {"version": __version__})
    site = _resolve(args.site)
    site.parent.mkdir(parents=True, exist_ok=True)
    site.write_text(html, encoding="utf-8")
    print(f"[OK] portal -> {site}")
    return 0


def cmd_demo(args: argparse.Namespace) -> int:
    """One command to reproduce every citable artefact."""
    out = _resolve(args.out)
    out.mkdir(parents=True, exist_ok=True)
    tasks_path = _resolve(args.tasks)
    tasks = load_task_dir(tasks_path) if tasks_path.is_dir() else validate_task_file(tasks_path)

    runs = {}
    for profile in ("good", "degraded", "hostile"):
        run = run_benchmark(tasks, adapter=profile, seed=args.seed)
        runs[profile] = run
        dump_json(run.to_dict(), out / f"run_{profile}.json")
        (out / f"run_{profile}.md").write_text(R.run_to_markdown(run), encoding="utf-8")
        s = run.summary
        print(
            f"[RUN ] {profile:<9} mean={s['mean_score']:<6} "
            f"conformant={s['conformant']:<3} blocked={s['blocked']:<3} "
            f"p0={s['p0_failure_count']}"
        )

    checks = {}
    for path in _manifest_paths(args.manifest):
        rep = check_manifest(_load_manifest(path))
        key = path.stem.replace("sample_interaction_", "")
        checks[key] = rep
        dump_json(rep.to_dict(), out / f"check_{path.stem}.json")
        (out / f"check_{path.stem}.md").write_text(R.check_to_markdown(rep), encoding="utf-8")
        print(f"[CHK ] {key:<9} claim={rep.summary['claim']:<26} score={rep.summary['score']}")

    site = _resolve(args.site)
    site.parent.mkdir(parents=True, exist_ok=True)
    site.write_text(
        R.build_site_html(runs, checks, {"version": __version__, "pwi": "ISO/IEC PWI 27081"}),
        encoding="utf-8",
    )

    summary = {
        "version": __version__,
        "generated_by": "aai demo",
        "task_count": len(tasks),
        "task_ids": [t.id for t in tasks],
        "scenarios": sorted({t.scenario for t in tasks}),
        "assertion_count": sum(len(t.assertions) for t in tasks),
        "p0_assertion_count": sum(1 for t in tasks for a in t.assertions if a.severity == "P0"),
        "rule_count": len(RULES),
        "runs": {k: v.summary for k, v in runs.items()},
        "checks": {k: v.summary for k, v in checks.items()},
        "artefacts": [
            "results/run_good.json", "results/run_degraded.json", "results/run_hostile.json",
            "results/check_sample_interaction_good.json",
            "results/check_sample_interaction_bad.json",
            "site/index.html",
        ],
        "limitations": [
            "Offline mock adapters only; no real agent has been evaluated.",
            "GB/Z 242-2026 has no accessibility or age-friendly clauses (verified 2026-12-15); the domestic clause mapping is withdrawn.",
            "ISO/IEC PWI 27081 identifier/stage must be confirmed with the SC 35 secretariat.",
            "No user study with visually impaired participants has been conducted.",
        ],
    }
    dump_json(summary, out / "SUMMARY.json")
    print(f"[OK  ] portal -> {site}")
    print(f"[OK  ] summary -> {out / 'SUMMARY.json'}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="aai",
        description="AAI-Bench / AAI-Check: accessible agentic interaction benchmark and compliance checker",
    )
    p.add_argument("--version", action="version", version=f"aai {__version__}")
    sub = p.add_subparsers(dest="cmd", required=True)

    v = sub.add_parser("validate", help="validate a task set against the schema")
    v.add_argument("--tasks", default=str(DEFAULT_TASKS))
    v.set_defaults(func=cmd_validate)

    r = sub.add_parser("run", help="run the benchmark against an adapter")
    r.add_argument("--tasks", default=str(DEFAULT_TASKS))
    r.add_argument("--adapter", default="good", help="good | degraded | hostile | registered name")
    r.add_argument("--seed", type=int, default=42)
    r.add_argument("--out", default=str(DEFAULT_OUT))
    r.set_defaults(func=cmd_run)

    c = sub.add_parser("check", help="run accessibility compliance rules on manifests")
    c.add_argument("--manifest", nargs="*", default=None)
    c.add_argument("--out", default=str(DEFAULT_OUT))
    c.set_defaults(func=cmd_check)

    rep = sub.add_parser("report", help="rebuild the portal from results/*.json")
    rep.add_argument("--out", default=str(DEFAULT_OUT))
    rep.add_argument("--site", default=str(DEFAULT_SITE))
    rep.set_defaults(func=cmd_report)

    d = sub.add_parser("demo", help="reproduce every artefact in one command")
    d.add_argument("--tasks", default=str(DEFAULT_TASKS))
    d.add_argument("--manifest", nargs="*", default=None)
    d.add_argument("--seed", type=int, default=42)
    d.add_argument("--out", default=str(DEFAULT_OUT))
    d.add_argument("--site", default=str(DEFAULT_SITE))
    d.set_defaults(func=cmd_demo)
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return int(args.func(args))
    except (ValueError, KeyError, OSError, json.JSONDecodeError) as exc:
        print(f"[ERROR] {type(exc).__name__}: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
