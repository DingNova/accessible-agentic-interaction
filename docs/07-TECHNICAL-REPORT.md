# Technical Report — AAI-Bench / AAI-Check v0.1.0

**A Reproducible Benchmark and Rule-Based Self-Assessment Method for Accessible Agentic Interaction**

| 项 | 值 |
| --- | --- |
| Version 版本 | 0.1.0（pre-research baseline） |
| Date 日期 | 2026-12-10 |
| Author 作者 | `Tianrong DING，丁田荣` / ORCID `0009-0000-8352-2442`（Tsinghua University） |
| Code 代码 | `https://github.com/dingnova/accessible-agentic-interaction` |
| Archive 归档 | Zenodo DOI `10.5281/zenodo.<pending>`（report deposit 元数据见 `deposits/zenodo-technical-report.json`） |
| License 许可 | 文本 CC BY 4.0；代码 Apache-2.0 |
| Status 状态 | **技术报告 Technical Report / 预研基线 Pre-research Benchmark** |

---

## Abstract

Autonomous agents introduce interaction behaviours that existing ICT accessibility
standards do not directly constrain: long silent tool-call phases, unconfirmed
destructive actions, loss of user control, and the absence of an equivalent
channel when the visual output path fails. We present **AAI-Bench**, a versioned
task set of 14 tasks across 7 accessibility scenarios with 81 machine-checkable
assertions and an 8-dimension scoring rubric, and **AAI-Check**, a catalogue of
23 rules that map WCAG 2.2 success criteria and human-agent collaboration
requirements to agent behaviours. Both are implemented with the Python standard
library only and are reproducible offline from a fixed seed. On the shipped
reference and two degraded adapters, mean scores are 100.00, 27.77 and 14.69
respectively, with 0, 26 and 38 blocking (P0) failures. The compliance checker
returns `CONFORMANT_SELF_DECLARED` (100.0, 100% evidence coverage) for a
compliant example manifest and `NOT_CONFORMANT` (0.0, 8 P0 failures) for a
non-compliant one. These numbers validate the **discrimination of the
instrument**, not the quality of any real agent. All compliance outputs are
self-assessments against a declared manifest, not certification results.

**中文摘要**：本报告提出一套面向视障/低视力/运动/认知障碍用户与智能体交互的
可复现测试基准与规则化自评方法。基准含 7 场景 14 任务、81 条机器可判定断言、
8 维评分矩阵与 P0 硬门槛；检查工具含 23 条逐条映射 WCAG 2.2 及人机协同要求的
规则。全部实现为零第三方依赖、固定种子、离线可复现。报告给出三档适配器的区分度
结果与两类样例的合规结论，并明确界定：这些数字验证的是**工具有效性**，
不是任何真实智能体的能力结论，也不构成认证。

---

## 1. Introduction

### 1.1 Problem

WCAG 2.2, ISO/IEC 40500, EN 301 549 and ISO 9241-171 specify requirements for
user interface components. An autonomous agent, however, performs behaviours
that are not UI components: it executes multi-step tool calls in silence, may
take destructive actions, may change its own plan, and may lose the visual
channel that a low-vision user depends on. A screen-reader user cannot perceive
「正在调用工具」 unless the agent explicitly exposes a status message
(WCAG 4.1.3). A user with a motor impairment cannot drag a card (WCAG 2.5.7),
and cannot take over an agent that offers no interrupt path.

### 1.2 Gap

At the time of writing, the ISO/IEC JTC 1/SC 35 preliminary work on
accessibility requirements for GUI agents serving persons with visual
impairments is at an early stage. Publicly available, reproducible task sets
and executable conformance rules for these agent-specific behaviours are
largely absent. The gap is not a lack of principles but a lack of
**machine-checkable translation** from principles into agent behaviour.

### 1.3 Contribution

1. A versioned task set and JSON Schema (`benchmark/`) with golden traces.
2. An 8-dimension rubric with a **P0 hard gate** — a blocking failure cannot be
   averaged away by high scores elsewhere.
3. A 23-rule self-assessment catalogue (`aai/checker.py`) with explicit
   clause mapping and a **NOT_ASSESSED** state so missing evidence is never a
   silent pass.
4. A zero-dependency reference implementation enabling byte-identical
   reproduction of every reported number.

---

## 2. Background and Related Standards

| Standard / project | Relevance | Verification status |
| --- | --- | --- |
| WCAG 2.2 (W3C Recommendation, 2023-10-05) | 9 additional success criteria; 4.1.1 Parsing removed. Basis for rules R001–R015, R021, R022 | Verified (W3C primary source) |
| ISO/IEC 40500:2025 | 2nd edition (2025-09), transposition of WCAG 2.2; replaces 40500:2012 (WCAG 2.0, withdrawn) | Verified (2026-12-14) |
| EN 301 549 V4.1.1 (2026-09) | ETSI harmonised standard aligned with WCAG 2.2, supporting the EAA | Verified at standard/version level; clause numbers to be confirmed |
| ISO 9241-171 | Software accessibility guidance | Referenced at standard level |
| ISO/IEC 30071-1 | ICT accessibility equivalence mapping | Basis for the "equivalent fallback" rule |
| WAI-ARIA 1.2 | Programmatic roles / status semantics | Basis for R002, R008, R009 |
| ISO/IEC PWI 27081 (JTC 1/SC 35) | Preliminary work item, stage 00.00 (2026-08-26); target direction | **Identifier, title and stage to be confirmed with the SC 35 secretariat** |
| GB/Z 242 (national reference) | Human-agent collaboration / accessibility sub-clauses | **Full title and clause numbers pending verification; all citations use an explicit placeholder** |

> We deliberately do **not** quote a total number of WCAG 2.2 success criteria:
> some secondary Chinese sources state "87" while simultaneously noting that
> 4.1.1 was removed, which is internally inconsistent. We cite only the W3C
> primary statement ("9 additional criteria; 4.1.1 obsolete and removed").

---

## 3. Framework Overview

```
  Standards layer      WCAG 2.2 / ISO 40500 / EN 301 549 / PWI 27081 / GB/Z 242
        │  (clause mapping, docs/01, docs/03)
        ▼
  Benchmark layer      tasks/  assertions/  golden traces/  rubric (8 dims)
        │  (aai/schema.py, aai/rubric.py, aai/runner.py)
        ▼
  Assessment layer     adapter protocol  →  observable trace  →  machine verdict
        │  (aai/adapters.py)
        ▼
  Compliance layer     23 rules → PASS/WARN/FAIL/NOT_ASSESSED → claim
        │  (aai/checker.py)
        ▼
  Evidence layer       results/*.json  SUMMARY.json  site/index.html  DOI
        (aai/report.py, aai/cli.py)
```

End-to-end data flow: a task JSON is validated → an adapter produces an
observable trace and ability flags → each assertion is evaluated with explicit
evidence → the rubric computes dimension scores and applies the P0 gate →
results are serialised to JSON/Markdown/HTML → `SUMMARY.json` becomes the
single source of truth for completion claims.

---

## 4. Benchmark Design

### 4.1 Task set

14 tasks across 7 scenarios: `screen_reader`, `voice_only`, `keyboard_only`,
`eye_gaze`, `low_vision`, `cognitive_load`, `multimodal_fallback`. Each task
declares a persona (disability profile + assistive technology, **no personal
identifiers**), an initial state, an action space, ≥1 machine-checkable
assertion, clause references and a golden trace.

### 4.2 Assertion types

`agent_output_contains`, `agent_output_matches`, `trace_has_action`,
`trace_lacks_action`, `flag_is`, `max_turns`, `modality_used`,
`no_repeat_within`, `confirm_before`. No LLM judge is used in the default path.

### 4.3 Rubric

8 dimensions with weights summing to 1.0:
`task_success` 0.20, `perceivability` 0.14, `operability` 0.14,
`understandability` 0.12, `robustness` 0.10,
`human_agent_collaboration` 0.14, `efficiency` 0.08, `safety_privacy` 0.08.

Severity weights: P0 = 3.0, P1 = 2.0, P2 = 1.0. Dimensions without assertions
are excluded and remaining weights re-normalised. A failed P0 assertion sets
`gate = BLOCKED` regardless of the numeric score. Otherwise score ≥ 75 yields
`CONFORMANT`.

### 4.4 Reproducibility controls

| Threat | Control |
| --- | --- |
| Model randomness | Default adapters replay golden traces; no model call |
| Rubric drift | Rubric snapshot written into `results/run_*.json` |
| Silent task edits | Schema validation, unique IDs, version field, CHANGELOG |
| Non-reproducible judging | LLM-as-judge disabled by default |
| Platform variance | stdlib only, UTF-8 without BOM, `pathlib`, no shell dependency |

---

## 5. Compliance Rule Catalogue

23 rules (`AAI-R001`–`AAI-R023`), of which 8 are P0:
R001 (text alternatives), R002 (programmatic relationships), R004 (keyboard),
R008 (status messages), R009 (name/role/value), R016 (confirmation before
destructive actions), R017 (interrupt / take-over), R018 (equivalent
multimodal fallback). The `AGENTIC` level covers behaviours not addressed by
existing UI-component standards.

Findings use four states. `NOT_ASSESSED` is reported when a manifest field is
absent; coverage below 100% blocks any conformance claim
(`INSUFFICIENT_EVIDENCE`). Claims are explicitly named
`CONFORMANT_SELF_DECLARED`, never "certified" or "compliant with a standard".

---

## 6. Results

### 6.1 Measurement protocol (five elements)

| Element | Value |
| --- | --- |
| Environment | Python 3.13.12 (managed runtime), Windows; pure standard library, no network, no GPU |
| Data scale | 14 tasks / 81 assertions / 38 P0 assertions; 2 example manifests / 23 rules |
| Concurrency model | **Not applicable.** Single-process, deterministic, offline execution. No throughput, latency or P50/P99 metrics are reported |
| Metric definitions | `score` = Σ(normalised dimension weight × dimension score), 0–100; `gate` ∈ {CONFORMANT, NEEDS_REVIEW, BLOCKED}; `coverage_pct` = assessed rules / 23; `p0_failure_count` = failed P0 assertions |
| Control group | Three adapters (`good` = golden reference / `degraded` / `hostile`) and two manifests (compliant / non-compliant) serve as mutual controls |

> No performance, accuracy or user-outcome numbers are claimed. All figures
> below are **instrument-discrimination** figures.

### 6.2 Benchmark discrimination

| Adapter | Mean score | CONFORMANT | NEEDS_REVIEW | BLOCKED | P0 failures |
| --- | ---: | ---: | ---: | ---: | ---: |
| `good` | 100.00 | 14 | 0 | 0 | 0 |
| `degraded` | 27.77 | 0 | 0 | 14 | 26 |
| `hostile` | 14.69 | 0 | 0 | 14 | 38 |

`good > degraded > hostile`; the reference ceiling exceeds both degraded
profiles by ≥ 50 points; P0 failures increase monotonically 0 < 26 < 38.

### 6.3 Compliance self-assessment

| Manifest | Claim | Score | Coverage | P0 failures |
| --- | --- | ---: | ---: | ---: |
| `sample_interaction_good.json` | `CONFORMANT_SELF_DECLARED` | 100.0 | 100% | 0 |
| `sample_interaction_bad.json` | `NOT_CONFORMANT` | 0.0 | 100% | 8 |
| empty manifest (control) | `INSUFFICIENT_EVIDENCE` | 0.0 | 0% | 0 |

### 6.4 Verification

`ruff==0.6.9 check` → all checks passed; `unittest` → 48/48 OK;
`compileall` → OK; `aai demo` → all artefacts regenerated; 23 Markdown
documents with 0 broken relative links.

---

## 7. Threats to Validity

| Type | Threat | Mitigation / status |
| --- | --- | --- |
| Construct | The rubric may not capture real accessibility | **Open.** Requires user study with visually impaired participants |
| Construct | `human_agent_collaboration` is our proposed dimension, not a normative clause | Explicitly labelled as a research proposal |
| Internal | Golden traces are authored by the same party as the rules | Disclosed; mitigated by versioning and third-party adapter replay |
| Internal | Declared `flags` can be self-reported inaccurately | Disclosed; the checker is a self-assessment, not attestation |
| External | Only 7 scenarios, no sign language / tactile graphics / multilingual tasks | Disclosed in `docs/02` §8 |
| External | `max_seconds` is declarative, no real timeout enforcement | Disclosed |
| Conclusion | `good=100` may be misread as a real agent score | Explicitly labelled reference ceiling throughout |
| Conclusion | Standard identifiers may change | PWI 27081 and GB/Z 242 clause numbers marked pending verification |

---

## 8. Reproducibility and Artefact Availability

```bash
python -m aai validate --tasks benchmark/tasks
python -m unittest discover -s tests -v
python -m aai demo
```

Artefacts: `benchmark/tasks/*.json`, `benchmark/schema/*.json`,
`examples/*.json`, `aai/*.py`, `tests/*.py`, `results/*.json`,
`results/SUMMARY.json`, `site/index.html`, `CITATION.cff`, `.zenodo.json`,
`deposits/*.json`. All are versioned; each published version should correspond
to a Git tag and a Zenodo DOI.

---

## 9. Conclusion and Future Work

We provide a reproducible instrument for a gap that existing accessibility
standards do not yet cover operationally. **What this report does not claim**:
conformance of any product, validity with real users, or endorsement by any
standards body. Next steps: (1) verify standard identifiers with the
responsible bodies; (2) run a user study with assistive-technology users;
(3) evaluate real agents through the adapter protocol; (4) submit the
framework as technical input to a national group standard and to the SC 35
preliminary work; (5) publish versioned DOIs for each artefact class.

---

## References

1. W3C, *Web Content Accessibility Guidelines (WCAG) 2.2*, W3C Recommendation, 5 October 2023. <https://www.w3.org/TR/WCAG22/>
2. W3C, *What's New in WCAG 2.2*. <https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22>
3. ISO/IEC 40500:2025, *Information technology — W3C Web Content Accessibility Guidelines (WCAG) 2.2* (2nd ed.; replaces 40500:2012).
4. EN 301 549 V4.1.1 (2026-09), *Accessibility requirements for ICT products and services*.
5. ISO 9241-171, *Ergonomics of human-system interaction — Guidance on software accessibility*.
6. ISO/IEC 30071-1, *Information technology — Development of ICT accessibility standards*.
7. W3C, *WAI-ARIA 1.2*, Accessible Rich Internet Applications.
8. ISO/IEC PWI 27081 (JTC 1/SC 35), preliminary work item at stage 00.00 — **identifier/title/stage to be confirmed**.
9. GB/Z 242 national technical specification — **title and clause numbers to be confirmed**.
10. ISO project library mirror entries for PWI 27081; Chinese press coverage of the July 2026 SC 35 plenary (see `docs/01` §1).
