# Proposed ACT Rule: Agent status message is exposed to assistive technology

> **Status**: **Draft proposal, not an approved ACT rule, not a W3C standard, not a
> W3C Recommendation.** Written in the structure of
> [ACT Rules Format 1.1](https://w3c.github.io/wcag-act/act-rules-format.html).
> Intended first step: a **rule-proposal issue** in `w3c/wcag-act` asking the
> ACT Task Force to confirm scope; see `SUBMIT.md`.
>
> Derived from `AAI-R008` in `aai/checker.py` and the compliance/违规 manifests in
> `examples/`. Rule identifier below is **proposed** and must be checked against
> the repository's naming conventions before a PR is opened.

## 4.1 Rule Identifier

`aai-r008-agent-status-announcement` *(proposed; to be confirmed by ACT TF)*

## 4.2 Rule Description

This rule checks that a status message produced by an automated agent during an
interaction is exposed through a mechanism that assistive technology can consume,
without requiring the user to move focus or rely on a visual rendering of the
content.

## 4.3 Rule Type

**Atomic rule** (ACT Rules Format 1.1 §3, §4.7.1).

## 4.4 Accessibility Requirements Mapping

### 4.4.1 Outcome Mapping

| Outcome | Mapping |
| --- | --- |
| `failed` | Does not satisfy **WCAG 2.2 Success Criterion 4.1.3 Status Messages (Level AA)** |
| `passed` | Satisfies the specific condition tested by this rule for 4.1.3; **does not** by itself establish conformance to WCAG 2.2 or to any conformance level |
| `inapplicable` | No agent status message is produced (§4.6) |

#### 4.4.1.1 Conformance Requirements

- W3C WCAG 2.2, Success Criterion 4.1.3 "Status Messages" (Level AA).
- WAI-ARIA 1.2 `role="status"` and `aria-live` semantics, used as the exposure mechanism.

#### 4.4.1.2 Secondary Requirements

None proposed. This rule does not test WCAG 2.2 3.3.4 (Error Prevention), 2.4.11
(Focus Not Obscured), or any agent-behaviour requirement.

### 4.4.2 Mapping Outside WCAG

The input aspects are informed by ISO/IEC 40500:2025 (the international
transposition of WCAG 2.2) and EN 301 549 V4.1.1, but the **outcome mapping is to
WCAG 2.2 4.1.3 only**. ISO/IEC PWI 27081 is a Stage 00.00 preliminary work item,
not a published standard, and is cited only as motivation.

## 4.5 Rule Input

### 4.5.1 Input Aspects (atomic rule)

- DOM Tree
- Accessibility Tree (as exposed by the user agent)
- CSS Styling (only to determine visibility of the status container)

The rule does **not** take screenshots, model outputs, or a declared interaction
manifest as input; those are inputs to the companion `aai check` implementation,
not to this ACT rule.

## 4.6 Applicability

This rule applies to each element in the test subject that **both**:

1. is generated or updated as a result of an automated agent's progress, tool
   call, or state change during an interaction; and
2. is visible or otherwise exposed to the user (not `display:none`,
   `aria-hidden="true"`, or removed from the accessibility tree).

## 4.7 Expectations

For each applicable element, **at least one** of the following must be true:

1. the element has an explicit `role="status"`, `role="alert"`, `role="log"`,
   or an equivalent live-region role; or
2. the element, or an ancestor in the accessibility tree, carries
   `aria-live="polite"` or `aria-live="assertive"`; or
3. the element is exposed through an equivalent platform accessibility
   notification mechanism, with an accessible name or value that conveys the
   state change.

The condition must hold **without** a change of focus. A status conveyed only
through a CSS class name, a visual indicator, or unstructured log text does not
meet any expectation.

## 4.8 Background

### 4.8.1 Assumptions

- The user agent exposes live-region semantics to assistive technology.
- The status message is produced during, not before or after, the interaction.
- No manual user-testing result is asserted here; ACT rules describe how to test
  content, not how users experience it.

### 4.8.2 Accessibility Support

Consistent with the ACT Rules Format's handling of accessibility support, a
technology/browser/AT combination is relevant to this rule only where live-region
semantics are actually supported. Where `role="status"` is not supported by the AT
in use, the rule's expectations cannot be evaluated with that combination; this
should be recorded as an assumption or an issue rather than reported as `failed`.

### 4.8.3 Related Rules (optional)

WCAG ACT rules covering `role="status"` / `aria-live` exposure for non-agent
status messages may overlap; the ACT TF should determine whether this proposal
is a new rule or a set of additional test cases for an existing rule.

### 4.8.4 Other Resources (optional)

- W3C WAI, "Status Messages" understanding document (WCAG 2.2).
- `docs/03-COMPLIANCE-RULES.md` in this project: `AAI-R008` and its clause mapping.
- Appendix 1 of ACT Rules Format 1.1: expressing results with JSON-LD and EARL.

## 4.9 Examples

| File | Expected outcome | Rationale |
| --- | --- | --- |
| `passed.html` | `passed` | Status container uses `role="status"` with `aria-live="polite"`; no focus change |
| `failed.html` | `failed` | Status update is a `<div class="m-status">` with no live-region semantics (mirrors `examples/sample_interaction_bad.json`, `AAI-R008` FAIL) |
| `inapplicable.html` | `inapplicable` | No agent status message is produced |

## 4.10 Rule Versions

1. 2026-12-15 — initial draft proposal.

## 4.11 ACT Rules Format Version

**1.1** (Latest editor's draft; 1.0 is the W3C Recommendation).

## 4.12 Glossary

- **Agent status message**: information about an automated agent's progress,
  tool call, or state change, presented to the user during an interaction.
- **Live region**: a DOM subtree whose changes are announced by assistive
  technology without a focus change.

## 4.13 Issues List (optional)

1. **Scope question for ACT TF**: ACT Rules Format 1.1 §2 is designed for rules
   testing content created using web technologies and is "technology agnostic,
   meaning that it can conceivably be used to describe test rules for other
   technologies". Confirm whether a rule whose *applicability* is scoped to
   agent-generated status messages is in scope for the WCAG ruleset, or should
   instead be recorded as test cases for an existing rule.
2. Confirm the rule identifier against `w3c/wcag-act` naming conventions.
3. Confirm whether to add a CSS-only visibility test case.

## 4.14 Implementations (optional)

A companion reference implementation exists as `AAI-R008` in
`aai/checker.py` (`PASS` / `WARN` / `FAIL` / `NOT_ASSESSED` four-state
self-assessment over a declared interaction manifest). It is **not** an ACT
implementation report: it evaluates a manifest, not web content. Producing an
EARL/JSON-LD implementation report for this rule (Appendix 1 of the format)
requires running the rule against the three example files with a conforming
ACT-rule implementation; that work is **not done here** and must not be claimed.

## 4.15 Acknowledgments

Drafted from the AAI-Bench / AAI-Check rule set. Submitted as an individual
contribution; no institutional endorsement is claimed.

---

## 5–9 Additional sections

- **Rule Accuracy**: the rule adheres to the "zero false positives" principle in
  spirit by requiring an explicit, detectable exposure mechanism; ambiguous AT
  support is recorded as an assumption, not a failure.
- **Harmonization**: outcome mapping limited to WCAG 2.2 4.1.3 to avoid divergent
  interpretations across ACT implementations.
- **Privacy / Security Considerations**: the rule does not require disclosure of
  a user's disability profile; status messages must not include assistive-
  technology identifiers.
- **Definitions**: as in §4.12 and the ACT Rules Format 1.1 glossary.

---

## Scope discipline (must survive review)

1. This is a **proposal**, not an approved rule, not a certification, not a
   substitute for testing with assistive-technology users.
2. The 23-rule AAI rule set is **not** submitted as a whole: most of those rules
   concern agent behaviour (confirmation, interruption, fallback negotiation),
   which is likely outside the WCAG ruleset's scope. Only `AAI-R008` maps cleanly
   to a WCAG 2.2 success criterion.
3. PWI 27081 is a Stage 00.00 PWI, GB/Z 242-2026 clause numbers are pending
   verification; neither is written as a normative requirement here.
