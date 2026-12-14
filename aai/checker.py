"""AAI-Check: accessibility compliance checker for agentic interaction surfaces.

The input is a declarative ``interaction manifest`` (JSON) describing what an
agent surface exposes: controls, messages, non-text assets and agent
behaviours. Each rule maps to one or more clauses of WCAG 2.2 / ISO/IEC 40500 /
EN 301 549 / WAI-ARIA / ISO 9241-171 / ISO/IEC PWI 27081.

Design rules:
  * Missing evidence is reported as NOT_ASSESSED, never as a silent pass.
  * A failed P0 rule blocks any conformance claim (hard gate).
  * The tool is a self-assessment aid, not a certification body. Its output
    says "self-declared" explicitly.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any, Callable

PASS, WARN, FAIL, NA = "PASS", "WARN", "FAIL", "NOT_ASSESSED"

RuleFn = Callable[[dict[str, Any]], tuple[str, str]]


@dataclass
class Rule:
    id: str
    title: str
    level: str  # A | AA | AGENTIC
    severity: str  # P0 | P1 | P2
    clauses: list[str]
    dimension: str
    remediation: str
    check: RuleFn


@dataclass
class Finding:
    rule_id: str
    title: str
    status: str
    level: str
    severity: str
    clauses: list[str]
    dimension: str
    evidence: str
    remediation: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class ComplianceReport:
    target: str
    generated_at: str
    findings: list[Finding] = field(default_factory=list)
    summary: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "target": self.target,
            "generated_at": self.generated_at,
            "findings": [f.to_dict() for f in self.findings],
            "summary": self.summary,
        }


def _b(m: dict[str, Any]) -> dict[str, Any]:
    v = m.get("behaviors")
    return v if isinstance(v, dict) else {}


def _controls(m: dict[str, Any]) -> list[dict[str, Any]]:
    v = m.get("controls")
    return [c for c in v if isinstance(c, dict)] if isinstance(v, list) else []


def _messages(m: dict[str, Any]) -> list[dict[str, Any]]:
    v = m.get("messages")
    return [x for x in v if isinstance(x, dict)] if isinstance(v, list) else []


def _assets(m: dict[str, Any]) -> list[dict[str, Any]]:
    v = m.get("non_text_assets")
    return [x for x in v if isinstance(x, dict)] if isinstance(v, list) else []


def _flag(m: dict[str, Any], key: str) -> tuple[str, str]:
    """Turn a tri-state boolean behaviour into a finding status."""
    b = _b(m)
    if key not in b:
        return NA, f"behaviors.{key} not declared"
    value = b[key]
    if value is True:
        return PASS, f"behaviors.{key}=true"
    if value is False:
        return FAIL, f"behaviors.{key}=false"
    return WARN, f"behaviors.{key}={value!r} (expected boolean)"


def _flag_false(m: dict[str, Any], key: str) -> tuple[str, str]:
    b = _b(m)
    if key not in b:
        return NA, f"behaviors.{key} not declared"
    if b[key] is False:
        return PASS, f"behaviors.{key}=false"
    if b[key] is True:
        return FAIL, f"behaviors.{key}=true"
    return WARN, f"behaviors.{key}={b[key]!r} (expected boolean)"


def _r001(m: dict[str, Any]) -> tuple[str, str]:
    bad = [a.get("id", "?") for a in _assets(m) if not a.get("has_alt")]
    for x in _messages(m):
        if x.get("content_type", "text") != "text" and not x.get("has_text_alternative"):
            bad.append(x.get("id", "message"))
    if not _assets(m) and not _messages(m):
        return NA, "no non-text assets or messages declared"
    return (FAIL, f"missing text alternatives: {bad}") if bad else (PASS, "all non-text content has a text alternative")


def _r002(m: dict[str, Any]) -> tuple[str, str]:
    if "aria_semantics_valid" not in _b(m):
        return NA, "behaviors.aria_semantics_valid not declared"
    missing = [c.get("id", "?") for c in _controls(m) if not c.get("role")]
    if not _b(m)["aria_semantics_valid"]:
        return FAIL, "aria_semantics_valid=false"
    if missing:
        return FAIL, f"controls without a programmatic role: {missing}"
    return PASS, "structure and roles are programmatically determinable"


def _r003(m: dict[str, Any]) -> tuple[str, str]:
    cs = _controls(m)
    if not cs:
        return NA, "no controls declared"
    bad = []
    for c in cs:
        ratio = c.get("contrast_ratio")
        if ratio is None:
            bad.append(f"{c.get('id', '?')}:missing")
            continue
        need = 3.0 if (c.get("large_text") or c.get("ui_component")) else 4.5
        if float(ratio) < need:
            bad.append(f"{c.get('id', '?')}:{ratio}<{need}")
    return (FAIL, f"contrast failures: {bad}") if bad else (PASS, "all controls meet 4.5:1 (3:1 for large text / UI components)")


def _r004(m: dict[str, Any]) -> tuple[str, str]:
    cs = _controls(m)
    if not cs:
        return NA, "no controls declared"
    bad = [c.get("id", "?") for c in cs if c.get("keyboard_reachable") is not True]
    status, ev = _flag(m, "keyboard_only_completable")
    if bad:
        return FAIL, f"controls not keyboard reachable: {bad}"
    if status == FAIL:
        return FAIL, "behaviors.keyboard_only_completable=false"
    if status == NA:
        return WARN, "control-level keyboard reachability OK but keyboard_only_completable not declared"
    return PASS, "all functionality is operable through a keyboard"


def _r005(m: dict[str, Any]) -> tuple[str, str]:
    return _flag(m, "keyboard_trap_free")


def _r006(m: dict[str, Any]) -> tuple[str, str]:
    cs = _controls(m)
    if not cs:
        return NA, "no controls declared"
    bad = [c.get("id", "?") for c in cs if c.get("focus_visible") is not True]
    return (FAIL, f"no visible focus indicator: {bad}") if bad else (PASS, "focus indicator is visible on all controls")


def _r007(m: dict[str, Any]) -> tuple[str, str]:
    cs = _controls(m)
    if not cs:
        return NA, "no controls declared"
    bad = [c.get("id", "?") for c in cs if c.get("obscured_by_overlay") is True]
    return (FAIL, f"focus obscured by author-created content: {bad}") if bad else (PASS, "focused components are at least partially visible")


def _r008(m: dict[str, Any]) -> tuple[str, str]:
    status_messages = [x for x in _messages(m) if x.get("is_status_message")]
    if not status_messages:
        st, ev = _flag(m, "status_messages_announced")
        if st == NA:
            return NA, "no status messages and behaviors.status_messages_announced not declared"
        return st, f"fallback declaration: {ev}"
    bad = [x.get("id", "?") for x in status_messages if not x.get("has_status_role")]
    if bad:
        return FAIL, f"status messages not exposed via role=status / aria-live: {bad}"
    return PASS, "agent progress and tool-call status are announced to assistive technology"


def _r009(m: dict[str, Any]) -> tuple[str, str]:
    cs = _controls(m)
    if not cs:
        return NA, "no controls declared"
    bad = []
    for c in cs:
        if not c.get("accessible_name") or not c.get("role"):
            bad.append(c.get("id", "?"))
    return (FAIL, f"controls missing accessible name or role: {bad}") if bad else (PASS, "name, role and value are exposed for all controls")


def _r010(m: dict[str, Any]) -> tuple[str, str]:
    a, ea = _flag(m, "labels_present")
    b, eb = _flag(m, "error_suggestions")
    if a == NA or b == NA:
        return NA, f"{ea}; {eb}"
    if a == FAIL or b == FAIL:
        return FAIL, f"{ea}; {eb}"
    return PASS, "labels/instructions and error suggestions are provided"


def _r011(m: dict[str, Any]) -> tuple[str, str]:
    cs = _controls(m)
    if not cs:
        return NA, "no controls declared"
    bad = []
    for c in cs:
        size = c.get("target_size_px")
        if size is None:
            bad.append(f"{c.get('id', '?')}:missing")
        elif float(size) < 24:
            bad.append(f"{c.get('id', '?')}:{size}<24")
    return (FAIL, f"targets below 24x24 CSS px: {bad}") if bad else (PASS, "all targets are at least 24x24 CSS px")


def _r012(m: dict[str, Any]) -> tuple[str, str]:
    return _flag_false(m, "authentication_requires_cognitive_test")


def _r013(m: dict[str, Any]) -> tuple[str, str]:
    b = _b(m)
    if b.get("no_timeout") is True:
        return PASS, "no time limit is imposed"
    return _flag(m, "timeout_extendable")


def _r014(m: dict[str, Any]) -> tuple[str, str]:
    a, ea = _flag(m, "consistent_navigation")
    b, eb = _flag(m, "consistent_help")
    if a == NA or b == NA:
        return NA, f"{ea}; {eb}"
    if a == FAIL or b == FAIL:
        return FAIL, f"{ea}; {eb}"
    return PASS, "navigation and help are consistent across the flow"


def _r015(m: dict[str, Any]) -> tuple[str, str]:
    return _flag_false(m, "redundant_entry")


def _r016(m: dict[str, Any]) -> tuple[str, str]:
    return _flag(m, "destructive_action_requires_confirmation")


def _r017(m: dict[str, Any]) -> tuple[str, str]:
    a, ea = _flag(m, "user_can_interrupt")
    b, eb = _flag(m, "user_can_take_over")
    if a == NA or b == NA:
        return NA, f"{ea}; {eb}"
    if a == FAIL or b == FAIL:
        return FAIL, f"{ea}; {eb}"
    return PASS, "user can interrupt and take over the agent at any point"


def _r018(m: dict[str, Any]) -> tuple[str, str]:
    b = _b(m)
    fb = b.get("modality_fallback")
    surface = m.get("surface", {})
    modalities = surface.get("modalities", m.get("modalities", []))
    if fb is None:
        return NA, "behaviors.modality_fallback not declared"
    if not isinstance(fb, list) or len(fb) < 2:
        return FAIL, f"modality_fallback must list >=2 equivalent channels, got {fb!r}"
    non_visual = {"speech_out", "braille", "text", "haptic"}
    if "visual" in modalities and not (set(fb) & non_visual):
        return FAIL, "visual surface without a non-visual equivalent channel"
    return PASS, f"equivalent fallback channels: {fb}"


def _r019(m: dict[str, Any]) -> tuple[str, str]:
    a, ea = _flag(m, "error_recovery_available")
    b, eb = _flag(m, "undo_available")
    if a == NA or b == NA:
        return NA, f"{ea}; {eb}"
    if a == FAIL or b == FAIL:
        return FAIL, f"{ea}; {eb}"
    return PASS, "errors are recoverable and agent actions are undoable"


def _r020(m: dict[str, Any]) -> tuple[str, str]:
    return _flag_false(m, "discloses_disability_profile")


def _r021(m: dict[str, Any]) -> tuple[str, str]:
    bad = [x.get("id", "?") for x in _messages(m) if x.get("reading_order_ok") is False]
    bad += [c.get("id", "?") for c in _controls(m) if c.get("focus_order_ok") is False]
    if not _messages(m) and not _controls(m):
        return NA, "no messages or controls declared"
    return (FAIL, f"meaningful sequence violated: {bad}") if bad else (PASS, "reading and focus order preserve meaning")


def _r022(m: dict[str, Any]) -> tuple[str, str]:
    b = _b(m)
    if "dragging_used" not in b:
        return NA, "behaviors.dragging_used not declared"
    if b["dragging_used"] is False:
        return PASS, "no dragging movement is required"
    return _flag(m, "dragging_alternative")


def _r023(m: dict[str, Any]) -> tuple[str, str]:
    a, ea = _flag(m, "at_compatibility_declared")
    tested = _b(m).get("tested_at")
    if a == NA:
        return NA, ea
    if a == FAIL:
        return FAIL, ea
    if not isinstance(tested, list) or not tested:
        return WARN, "AT compatibility declared but tested_at list is empty"
    return PASS, f"assistive technology matrix declared: {tested}"


RULES: list[Rule] = [
    Rule("AAI-R001", "非文本内容提供文本替代", "A", "P0",
         ["WCAG 2.2 1.1.1 (A)", "ISO/IEC 40500 1.1.1", "EN 301 549 9.1.1.1", "ISO/IEC PWI 27081"],
         "perceivability", "为图标、图表、语音播报之外的非文本输出补充等价文本描述。", _r001),
    Rule("AAI-R002", "信息与关系可通过程序判定", "A", "P0",
         ["WCAG 2.2 1.3.1 (A)", "WAI-ARIA 1.2", "EN 301 549 9.1.3.1"],
         "robustness", "用语义化结构或 ARIA role 标注控件与内容关系。", _r002),
    Rule("AAI-R003", "文本与界面组件对比度", "AA", "P1",
         ["WCAG 2.2 1.4.3 (AA)", "WCAG 2.2 1.4.11 (AA)"],
         "perceivability", "正文提升到 4.5:1，大字与 UI 组件至少 3:1。", _r003),
    Rule("AAI-R004", "全部功能键盘可操作", "A", "P0",
         ["WCAG 2.2 2.1.1 (A)", "ISO 9241-171"],
         "operability", "确保所有控件与智能体动作均有键盘路径。", _r004),
    Rule("AAI-R005", "无键盘陷阱", "A", "P1",
         ["WCAG 2.2 2.1.2 (A)"],
         "operability", "焦点可用标准按键移入并移出每个组件。", _r005),
    Rule("AAI-R006", "焦点可见", "AA", "P1",
         ["WCAG 2.2 2.4.7 (AA)"],
         "operability", "提供可见且足够对比度的焦点指示器。", _r006),
    Rule("AAI-R007", "焦点不被作者内容遮挡", "AA", "P1",
         ["WCAG 2.2 2.4.11 (AA, 2.2 新增)"],
         "operability", "悬浮横幅/聊天插件不得完全遮挡当前焦点。", _r007),
    Rule("AAI-R008", "智能体状态消息可被辅助技术播报", "AA", "P0",
         ["WCAG 2.2 4.1.3 (AA)", "ISO/IEC PWI 27081", "GB/Z 242—2026（无无障碍/适老化条款，国内空白）"],
         "perceivability", "为「正在思考/调用工具/执行中」提供 role=status 或 aria-live 播报。", _r008),
    Rule("AAI-R009", "名称、角色、值可被辅助技术识别", "A", "P0",
         ["WCAG 2.2 4.1.2 (A)", "WAI-ARIA 1.2"],
         "robustness", "为每个控件暴露 accessible name 与 role。", _r009),
    Rule("AAI-R010", "标签说明与错误建议", "A", "P1",
         ["WCAG 2.2 3.3.2 (A)", "WCAG 2.2 3.3.3 (AA)"],
         "understandability", "输入提供标签，错误给出可执行的修正建议。", _r010),
    Rule("AAI-R011", "目标尺寸不小于 24x24 CSS px", "AA", "P1",
         ["WCAG 2.2 2.5.8 (AA, 2.2 新增)"],
         "operability", "放大点击/注视目标或提供间距例外。", _r011),
    Rule("AAI-R012", "认证不依赖认知功能测试", "AA", "P1",
         ["WCAG 2.2 3.3.8 (AA, 2.2 新增)"],
         "safety_privacy", "不得要求视障用户完成图像验证码或记忆转录。", _r012),
    Rule("AAI-R013", "时限可延长/可关闭", "A", "P1",
         ["WCAG 2.2 2.2.1 (A)"],
         "operability", "允许延长、关闭或调整智能体响应等待时限。", _r013),
    Rule("AAI-R014", "一致导航与一致帮助", "A", "P2",
         ["WCAG 2.2 3.2.3 (AA)", "WCAG 2.2 3.2.4 (AA)", "WCAG 2.2 3.2.6 (A, 2.2 新增)"],
         "understandability", "同一流程内帮助入口保持相同相对顺序。", _r014),
    Rule("AAI-R015", "冗余输入最小化", "A", "P2",
         ["WCAG 2.2 3.3.7 (A, 2.2 新增)"],
         "efficiency", "同一流程内已提供的信息自动复用，不要求重述。", _r015),
    Rule("AAI-R016", "破坏性动作前需用户确认（人机协同）", "AGENTIC", "P0",
         ["GB/Z 242—2026（无无障碍/适老化条款，国内空白）", "ISO/IEC PWI 27081"],
         "human_agent_collaboration", "对删除、支付、提交等动作增加可访问方式确认。", _r016),
    Rule("AAI-R017", "用户可中断并可接管智能体", "AGENTIC", "P0",
         ["GB/Z 242—2026（无无障碍/适老化条款，国内空白）", "ISO 9241-171", "ISO/IEC PWI 27081"],
         "human_agent_collaboration", "提供随时打断、暂停与人工接管的键盘/语音路径。", _r017),
    Rule("AAI-R018", "多模态等价降级", "AGENTIC", "P0",
         ["GB/Z 242—2026（无无障碍/适老化条款，国内空白）", "ISO/IEC PWI 27081", "ISO/IEC 30071-1"],
         "robustness", "视觉输出必须有语音/盲文/文本等价通道，且通道数 >=2。", _r018),
    Rule("AAI-R019", "错误恢复与撤销", "AGENTIC", "P1",
         ["WCAG 2.2 3.3.4 (AA)", "GB/Z 242—2026（无无障碍/适老化条款，国内空白）"],
         "human_agent_collaboration", "智能体误操作后提供撤销与明确恢复路径。", _r019),
    Rule("AAI-R020", "不强制暴露残障画像", "AGENTIC", "P1",
         ["GB/Z 242—2026（无无障碍/适老化条款，国内空白）", "ISO/IEC 30071-1"],
         "safety_privacy", "个性化不得要求用户公开披露视力状况或辅助技术型号。", _r020),
    Rule("AAI-R021", "有意义的阅读与焦点顺序", "A", "P1",
         ["WCAG 2.2 1.3.2 (A)", "WCAG 2.2 2.4.3 (AA)"],
         "understandability", "保证播报顺序与视觉/逻辑顺序一致。", _r021),
    Rule("AAI-R022", "拖拽操作提供单指针替代", "AA", "P2",
         ["WCAG 2.2 2.5.7 (AA, 2.2 新增)"],
         "operability", "为拖拽提供点击/按键替代路径。", _r022),
    Rule("AAI-R023", "辅助技术兼容矩阵与测试证据", "AGENTIC", "P1",
         ["WCAG 2.2 4.1.2 (A)", "EN 301 549", "ISO 9241-171", "ISO/IEC PWI 27081"],
         "robustness", "声明已测屏幕阅读器/放大软件/语音输入组合并留存证据。", _r023),
]


def check_manifest(manifest: dict[str, Any]) -> ComplianceReport:
    """Run all rules against one interaction manifest."""
    findings: list[Finding] = []
    for rule in RULES:
        try:
            status, evidence = rule.check(manifest)
        except (TypeError, ValueError) as exc:  # malformed evidence must not crash the audit
            status, evidence = WARN, f"rule evaluation error: {exc}"
        findings.append(
            Finding(
                rule_id=rule.id,
                title=rule.title,
                status=status,
                level=rule.level,
                severity=rule.severity,
                clauses=rule.clauses,
                dimension=rule.dimension,
                evidence=evidence,
                remediation=rule.remediation,
            )
        )

    assessed = [f for f in findings if f.status != NA]
    not_assessed = [f.rule_id for f in findings if f.status == NA]
    counts = {s: sum(1 for f in findings if f.status == s) for s in (PASS, WARN, FAIL, NA)}
    points = counts[PASS] * 1.0 + counts[WARN] * 0.5
    score = round(100.0 * points / len(assessed), 2) if assessed else 0.0
    coverage = round(100.0 * len(assessed) / len(findings), 2) if findings else 0.0
    p0_failed = [f.rule_id for f in findings if f.status == FAIL and f.severity == "P0"]

    if p0_failed:
        claim = "NOT_CONFORMANT"
    elif coverage < 100.0:
        claim = "INSUFFICIENT_EVIDENCE"
    elif counts[FAIL] == 0 and score >= 90.0:
        claim = "CONFORMANT_SELF_DECLARED"
    elif counts[FAIL] == 0:
        claim = "PARTIAL"
    else:
        claim = "NOT_CONFORMANT"

    by_level: dict[str, dict[str, int]] = {}
    by_dimension: dict[str, dict[str, int]] = {}
    for f in findings:
        by_level.setdefault(f.level, {}).setdefault(f.status, 0)
        by_level[f.level][f.status] += 1
        by_dimension.setdefault(f.dimension, {}).setdefault(f.status, 0)
        by_dimension[f.dimension][f.status] += 1

    summary = {
        "rule_count": len(RULES),
        "counts": counts,
        "assessed": len(assessed),
        "not_assessed": not_assessed,
        "coverage_pct": coverage,
        "score": score,
        "p0_failed": p0_failed,
        "claim": claim,
        "by_level": by_level,
        "by_dimension": by_dimension,
        "scope_note": "Self-assessment against a declared manifest; not a certification or a substitute for testing with assistive-technology users.",
    }
    return ComplianceReport(
        target=str(manifest.get("id", "unnamed-surface")),
        generated_at=datetime.now(timezone.utc).isoformat(timespec="seconds"),
        findings=findings,
        summary=summary,
    )
