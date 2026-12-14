"""Report renderers: Markdown, JSON and a self-contained GitHub Pages portal.

The generated site is a single HTML file with no external assets, so it can be
published on GitHub Pages, attached to a standards contribution, or archived
on Zenodo without any build step.
"""

from __future__ import annotations

import html
from typing import Any

from .checker import ComplianceReport
from .schema import RunResult

CSS = """
:root{--ink:#12161c;--muted:#5b6675;--line:#dfe4ea;--bg:#f6f8fa;--card:#fff;
--brand:#0b5fff;--ok:#0a7d43;--warn:#b26a00;--bad:#c02a2a;--soft:#eef3ff}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);
font:15px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif}
.wrap{max-width:1120px;margin:0 auto;padding:32px 22px 80px}
header{background:linear-gradient(135deg,#0b1f4d,#0b5fff);color:#fff;border-radius:14px;padding:34px 36px}
header h1{margin:0 0 8px;font-size:30px;letter-spacing:.3px}
header p{margin:6px 0 0;opacity:.92}
.badges{margin-top:18px;display:flex;flex-wrap:wrap;gap:8px}
.badge{background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.32);
padding:4px 10px;border-radius:999px;font-size:12px}
h2{font-size:21px;margin:38px 0 6px;padding-bottom:8px;border-bottom:2px solid var(--line)}
h3{font-size:16px;margin:22px 0 8px}.sub{color:var(--muted);margin:0 0 16px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:14px;margin:16px 0}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:18px}
.card h3{margin:0 0 6px}.card p{margin:0;color:var(--muted);font-size:13px}
table{width:100%;border-collapse:collapse;background:var(--card);font-size:13px;
border:1px solid var(--line);border-radius:10px;overflow:hidden;margin:12px 0}
th,td{padding:9px 11px;text-align:left;border-bottom:1px solid var(--line);vertical-align:top}
th{background:var(--soft);font-weight:600;white-space:nowrap}tr:last-child td{border-bottom:none}
code,pre{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:12.5px}
pre{background:#0e1420;color:#e6edf7;padding:16px 18px;border-radius:10px;overflow-x:auto}
.tag{display:inline-block;padding:1px 7px;border-radius:5px;font-size:11.5px;font-weight:600}
.t-PASS{background:#e4f6ec;color:var(--ok)}.t-FAIL{background:#fdeaea;color:var(--bad)}
.t-WARN{background:#fff2dd;color:var(--warn)}.t-NOT_ASSESSED{background:#eceff3;color:var(--muted)}
.t-CONFORMANT,.t-CONFORMANT_SELF_DECLARED{background:#e4f6ec;color:var(--ok)}
.t-BLOCKED,.t-NOT_CONFORMANT{background:#fdeaea;color:var(--bad)}
.t-NEEDS_REVIEW,.t-PARTIAL,.t-INSUFFICIENT_EVIDENCE{background:#fff2dd;color:var(--warn)}
.bar{background:#e9edf3;border-radius:5px;height:9px;width:100%;min-width:90px;overflow:hidden}
.bar span{display:block;height:100%;background:var(--brand);border-radius:5px}
.num{font-variant-numeric:tabular-nums;font-weight:600}
.note{background:#fffbe9;border-left:4px solid #e0a800;padding:12px 16px;border-radius:8px;font-size:13px}
footer{margin-top:46px;padding-top:18px;border-top:1px solid var(--line);color:var(--muted);font-size:12.5px}
a{color:var(--brand)}
"""

def _esc(value: Any) -> str:
    return html.escape(str(value), quote=True)


def _table(headers: list[str], rows: list[list[Any]]) -> str:
    th = "".join(f"<th>{_esc(h)}</th>" for h in headers)
    body = "".join(
        "<tr>" + "".join(f"<td>{cell}</td>" for cell in row) + "</tr>" for row in rows
    )
    return f"<table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table>"


def _tag(status: str) -> str:
    return f'<span class="tag t-{_esc(status)}">{_esc(status)}</span>'


# --------------------------------------------------------------------------- #
# Markdown renderers
# --------------------------------------------------------------------------- #
def run_to_markdown(run: RunResult) -> str:
    s = run.summary
    lines = [
        f"# AAI-Bench 运行结果 · {run.adapter}",
        "",
        f"- 基准版本：{run.benchmark_version} / Schema {run.schema_version}",
        f"- 随机种子：{run.seed}（离线可复现，无 LLM 调用）",
        f"- 任务数：{s['task_count']} · 平均分：{s['mean_score']} · "
        f"符合：{s['conformant']} · 待复核：{s['needs_review']} · 阻断：{s['blocked']}",
        f"- P0 硬门槛失败数：{s['p0_failure_count']}",
        "",
        "## 逐任务结果",
        "",
        "| 任务 | 得分 | 判定 | 通过/失败断言 | P0 失败 |",
        "| --- | ---: | --- | ---: | --- |",
    ]
    for r in run.task_results:
        p0 = [f["id"] for f in r.failed if f["severity"] == "P0"]
        lines.append(
            f"| {r.task_id} | {r.score} | {r.gate} | "
            f"{len(r.passed)}/{len(r.failed)} | {', '.join(p0) or '-'} |"
        )
    lines += ["", "## 分场景均分", "", "| 场景 | 均分 |", "| --- | ---: |"]
    for k, v in s["by_scenario"].items():
        lines.append(f"| {k} | {v} |")
    lines += ["", "## 分维度均分", "", "| 维度 | 均分 |", "| --- | ---: |"]
    for k, v in s["by_dimension"].items():
        lines.append(f"| {k} | {v} |")
    lines += [
        "",
        "## 判定口径",
        "",
        "- 8 维加权（权重见 `aai/rubric.py`），无断言的维度剔除后重新归一化。",
        "- 任一 P0 断言失败 → `BLOCKED`，不看分数；≥75 且无 P0 失败 → `CONFORMANT`。",
        "- 本结果由离线 mock 适配器产生，用于验证基准本身的区分度，**不是**任何真实智能体的评测结论。",
        "",
    ]
    return "\n".join(lines)


def check_to_markdown(rep: ComplianceReport) -> str:
    s = rep.summary
    lines = [
        f"# AAI-Check 合规自评报告 · {rep.target}",
        "",
        f"- 生成时间（UTC）：{rep.generated_at}",
        f"- 规则数：{s['rule_count']} · 已评估：{s['assessed']} · 覆盖率：{s['coverage_pct']}%",
        f"- 得分：{s['score']} · 结论：`{s['claim']}`",
        f"- P0 失败：{', '.join(s['p0_failed']) or '无'}",
        "",
        "> " + s["scope_note"],
        "",
        "## 逐条规则",
        "",
        "| 规则 | 名称 | 级别 | 严重度 | 结果 | 证据 | 映射条款 |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for f in rep.findings:
        lines.append(
            f"| {f.rule_id} | {f.title} | {f.level} | {f.severity} | {f.status} | "
            f"{f.evidence.replace('|', '/')} | {'; '.join(f.clauses)} |"
        )
    lines += ["", "## 待补齐证据", "", "- " + (", ".join(s["not_assessed"]) or "无"), ""]
    return "\n".join(lines)


# --------------------------------------------------------------------------- #
# HTML portal
# --------------------------------------------------------------------------- #
def build_site_html(
    runs: dict[str, RunResult],
    checks: dict[str, ComplianceReport],
    meta: dict[str, Any],
) -> str:
    """Render a single-file, dependency-free project portal."""
    version = meta.get("version", "0.1.0")
    repo = meta.get("repo_url", "https://github.com/dingnova/accessible-agentic-interaction")
    author = meta.get("author", "Tianrong DING (ORCID: 0009-0000-8352-2442)")
    pwi = meta.get("pwi", "ISO/IEC PWI 27081")

    # Benchmark comparison table
    cmp_rows: list[list[Any]] = []
    for name, run in runs.items():
        s = run.summary
        cmp_rows.append(
            [
                f"<code>{_esc(name)}</code>",
                s["task_count"],
                f'<span class="num">{s["mean_score"]}</span>',
                s["conformant"],
                s["needs_review"],
                s["blocked"],
                s["p0_failure_count"],
            ]
        )
    cmp_table = _table(
        ["适配器", "任务数", "平均分", "CONFORMANT", "NEEDS_REVIEW", "BLOCKED", "P0 失败数"],
        cmp_rows,
    )

    # Dimension bars for the "good" run
    good = runs.get("good")
    dim_rows: list[list[Any]] = []
    if good:
        for dim, val in good.summary["by_dimension"].items():
            dim_rows.append(
                [
                    _esc(dim),
                    f'<div class="bar"><span style="width:{val:.1f}%"></span></div>',
                    f'<span class="num">{val}</span>',
                ]
            )
    dim_table = _table(["维度", "相对得分", "数值"], dim_rows)

    # Task-level table
    task_rows: list[list[Any]] = []
    if good:
        for r in good.task_results:
            task_rows.append(
                [
                    f"<code>{_esc(r.task_id)}</code>",
                    f'<span class="num">{r.score}</span>',
                    _tag(r.gate),
                    len(r.passed),
                    len(r.failed),
                ]
            )
    task_table = _table(
        ["任务", "得分", "判定", "通过断言", "失败断言"], task_rows
    )

    # Compliance comparison
    check_rows: list[list[Any]] = []
    for name, rep in checks.items():
        s = rep.summary
        check_rows.append(
            [
                f"<code>{_esc(name)}</code>",
                _tag(s["claim"]),
                f'<span class="num">{s["score"]}</span>',
                f'{s["coverage_pct"]}%',
                s["counts"]["PASS"],
                s["counts"]["WARN"],
                s["counts"]["FAIL"],
                ", ".join(s["p0_failed"]) or "-",
            ]
        )
    check_table = _table(
        ["样例", "结论", "得分", "证据覆盖率", "PASS", "WARN", "FAIL", "P0 失败"],
        check_rows,
    )

    # Rule matrix across the sample manifests
    rule_rows: list[list[Any]] = []
    reps = list(checks.items())
    if reps:
        first = reps[0][1]
        by_id = {name: {f.rule_id: f for f in rep.findings} for name, rep in reps}
        headers = ["规则", "名称", "级别", "严重度"] + [f"样例·{n}" for n, _ in reps] + ["映射条款"]
        for f in first.findings:
            row: list[Any] = [
                f"<code>{_esc(f.rule_id)}</code>",
                _esc(f.title),
                f.level,
                f.severity,
            ]
            for name, _ in reps:
                row.append(_tag(by_id[name][f.rule_id].status))
            row.append("<br>".join(_esc(c) for c in f.clauses))
            rule_rows.append(row)
        rule_table = _table(headers, rule_rows)
    else:
        rule_table = "<p class='sub'>无检查结果</p>"

    mapping_rows = [
        ["ISO/IEC JTC 1/SC 35", f"<code>{_esc(pwi)}</code>",
         "Stage 00.00 PWI（2026-08-26 注册）；AFNOR 秘书处 / Chair Dr. Khalid Choukri；经国家成员体组织。M1 已核实 2026-12-15；非已发布标准",
         "本项目直接对口的国际预研项目；提供测试基准与合规规则作为技术输入"],
        ["中国国家标准（参照）", "<code>GB/Z 242—2026</code>",
         "《人工智能 智能体技术要求》（市场监管总局 / 国家标准委发布）；经核实未设无障碍/适老化条款，国内条款锚点空白。M2 已核实 2026-12-15",
         "原 R008/R016/R017/R018/R019/R020 的国内挂接已撤销；保留为国内空白证据"],
        ["W3C", "<code>WCAG 2.2</code> (2023-10-05)",
         "相对 2.1 新增 9 项成功准则、废止 4.1.1（不引用二手准则总数）", "R001–R015、R021、R022 的可执行判定依据"],
        ["ISO/IEC", "<code>40500:2025</code>", "等同采用 WCAG 2.2（第 2 版，替代 40500:2012）", "国际标准化语境下的条款引用"],
        ["EU", "<code>EN 301 549 V4.1.1</code>", "ETSI 协调标准，对齐 WCAG 2.2、支撑 EAA", "R001/R002/R023 的采购合规映射"],
        ["ISO", "<code>9241-171</code> / <code>ISO/IEC 30071-1</code>",
         "软件无障碍 / 无障碍等效映射", "R004/R017/R018/R020 的方法学依据"],
        ["W3C", "<code>WAI-ARIA 1.2</code>", "可访问富互联网应用语义", "R002/R008/R009 的语义要求"],
    ]
    mapping_table = _table(["体系", "标准 / 项目", "要点", "在本项目中的作用"], mapping_rows)

    portfolio_rows = [
        ["技术报告", "<code>docs/07</code>", "Zenodo(report) / arXiv / workshop", "方法、结果口径、效度威胁"],
        ["技术白皮书", "<code>docs/08</code>", "Zenodo(report) / IEEE SA IC / 产业交流", "双轨结构、能力边界、采用路线"],
        ["标准提案三套骨架", "<code>docs/09</code>", "团标立项 / ISO NWIP / IEEE IC", "立项申请书 + 标准初稿大纲"],
        ["基准体系", "<code>docs/10</code>", "团标技术内容 / SC35 输入 / CG Report", "L0–L5 分层 + 追溯矩阵 + M0–M3"],
        ["渠道与取信评估", "<code>docs/11</code>", "内部路线图 / 汇报附件", "官方 URL、准入门槛、生态取信阶梯"],
        ["IETF I-D 草稿", "<code>drafts/ietf/</code>", "IETF Datatracker", "协议层子集，含必需 boilerplate"],
        ["W3C CG Report 草稿", "<code>drafts/w3c/</code>", "W3C Community Group", "CG-DRAFT 声明 + CLA 版权"],
        ["IEEE SA IC 提案", "<code>drafts/ieee/</code>", "IEEE SA ICCom", "activity proposal + 范围红线"],
        ["Zenodo 多 DOI 元数据", "<code>deposits/</code>", "Zenodo ×6", "软件/报告/白皮书/数据集/提案/演示各自 DOI"],
    ]
    portfolio_table = _table(["成果", "文件", "目标渠道", "作用"], portfolio_rows)

    channel_rows = [
        ["全国团体标准", "<code>www.ttbz.org.cn</code>", "个人可联系注册社团主导立项；须由社团发布", "官方标准编号 + 公开文本 + 起草人署名", "P0 · 最对齐岗位"],
        ["Zenodo 多 DOI", "<code>doi.org/10.5281/…</code>", "个人可及、无评审门槛", "6 类成果独立 DOI + concept DOI", "P0 · 立即做"],
        ["W3C CG Report", "<code>w3.org/community/reports</code>", "加入现存 CG，由 Chair 发布，需 CLA/FSA", "W3C 域名收录；<strong>非 W3C 标准</strong>", "P1"],
        ["IEEE SA IC", "<code>standards.ieee.org</code>", "对任何个人开放提案，交 ICCom；individual-based", "白皮书 / position paper；<strong>IC 不能制定标准</strong>", "P1"],
        ["SC 35 / 国内归口", "SC 35 秘书处 / 国家成员体", "需机构渠道转交", "国际标准输入；编号待复核", "P0 · 依赖机构"],
        ["IETF I-D", "<code>datatracker.ietf.org</code>", "个人可提交，RFCXML v3，185 天过期", "官方 URL；<strong>非标准、不得正式引用</strong>，范围风险高", "P2 · 谨慎"],
        ["Pages / SWH / ORCID", "基础标识", "个人可及", "公开 URL + SWHID + 身份链", "P0 · 地基"],
    ]
    channel_table = _table(["渠道", "官方 URL 形式", "准入要点", "可获得标识 / 边界", "优先级"], channel_rows)

    axis_rows = [
        ["AX-1", "智能体", "active", "短期 0–6 月", "14 任务 / 81 断言 / 23 规则；对口 PWI 27081、agentproto WG"],
        ["AX-2", "具身智能", "staged", "中期 6–18 月", "FG-EAI、SC35 具身界面 PWI、陪伴型机器人国标；轴卡已备"],
        ["AX-3", "世界模型", "planned", "长期 18–36 月", "F.748.88/89、APIF、agentproto Reference Architecture"],
        ["AX-4", "人机交互（横切）", "staged", "中期", "SC35 眼动/肌电/听觉反馈 PWI、COGA、WCAG 3.0、APIF"],
        ["AX-5", "安全治理（横切）", "staged", "短期启动、长期持续", "IEEE 7000/P7022、SC42、RFC 9620 §4.18；P0 硬门槛已落地"],
    ]
    axis_table = _table(["轴", "名称", "状态", "窗口期", "锚点与现状"], axis_rows)

    roadmap_rows = [
        ["短期 0–6 月", "AX-1 + AX-5", "多 DOI、agentproto 用例贡献、团标立项、CG Draft/IC 提案", "占位与留痕"],
        ["中期 6–18 月", "AX-2 / AX-4 / AX-5", "具身/HCI 任务集草案、规则 AAI-R024–035、IEEE PAR、CG Final、国标参编", "立项与孵化"],
        ["长期 18–36 月", "AX-3 + 全簇治理", "世界状态无障碍表示、国际标准输入、生态采纳", "标准输入与采纳"],
    ]
    roadmap_table = _table(["阶段", "主轴", "关键产出", "目标"], roadmap_rows)

    decision_rows = [
        ["IEEE SA PAR（挂靠 sponsor）", "✅ 做，中期 M19", "个人可发起；须 sponsor 技术审核 → NesCom → SASB；先 IC 提案热身、查重、英文 PAR"],
        ["IETF 128 BoF", "⚠️ 现在不独立牵头", "BoF 提案 2027-01-12 截止；与 agentproto WG 重叠；BoF 非成立 WG 必需步骤 → 改走 M15 用例贡献 + M20 IESG 沟通"],
    ]
    decision_table = _table(["渠道", "决策", "依据"], decision_rows)

    repro = """# 1) 校验任务集（零依赖）
python -m aai validate --tasks benchmark/tasks

# 2) 复现基准结果（离线、固定种子）
python -m aai run --tasks benchmark/tasks --adapter good --seed 42 --out results/

# 3) 合规自评
python -m aai check --manifest examples/sample_interaction_good.json --out results/

# 4) 一键复现全部产物 + 本页
python -m aai demo --out results/ --site site/index.html

# 5) 单元测试
python -m unittest discover -s tests -v"""

    cite = """@software{aai_bench_2026,
  author       = {<Your Name>},
  title        = {Accessible Agentic Interaction: AAI-Bench and AAI-Check},
  version      = {0.1.0},
  year         = {2026},
  url          = {https://github.com/<your-username>/accessible-agentic-interaction},
  doi          = {10.5281/zenodo.<pending>},
  note         = {Open benchmark and accessibility compliance checker aligned with ISO/IEC PWI 27081}
}"""

    body = f"""
<div class="wrap">
<header>
  <h1>Accessible Agentic Interaction / 面向无障碍的智能体交互与评测</h1>
  <p>AAI-Bench · AAI-Check · 面向 ISO/IEC JTC 1/SC 35 视障人群 GUI 智能体无障碍预研项目的开源技术输入</p>
  <div class="badges">
    <span class="badge">v{_esc(version)}</span>
    <span class="badge">Zero dependency · 纯标准库</span>
    <span class="badge">Offline reproducible · 固定种子</span>
    <span class="badge">23 条合规规则</span>
    <span class="badge">8 维评测矩阵</span>
    <span class="badge">CC BY 4.0 + Apache-2.0</span>
    <span class="badge">Self-assessment, not certification</span>
  </div>
</header>

<h2>01 · 为什么做这个（国际真空靶）</h2>
<p class="sub">2026 年 7 月 ISO/IEC JTC 1/SC 35 全会上，我国牵头新注册多项预研项目，其中明确包含
「面向视障人群的智能体无障碍交互」。公开项目库可见 <code>{_esc(pwi)}</code>
（Information technology — User interfaces accessibility — Accessibility requirements for GUI agents
serving persons with visual impairments）于 2026-08-26 进入 00.00 阶段。国际上刚起步、
国内几乎空白：既没有公开可复现的测试基准，也没有把 WCAG 2.2 成功准则翻译成智能体行为约束的检查工具。
本项目把这两块空白做成可被引用、可被复现、可被写进标准贡献材料的开源产物。</p>
<div class="grid">
  <div class="card"><h3>① AAI-Bench 测试基准</h3><p>7 类残障/交互场景的固定任务集 + 8 维评分矩阵 + P0 硬门槛；任务与 golden 轨迹全部版本化，离线可复现。</p></div>
  <div class="card"><h3>② AAI-Check 合规工具</h3><p>23 条可核验规则，逐条映射到 WCAG 2.2 / ISO 9241-171 / PWI 27081，并标注国内标准空白，输出分级自评报告。</p></div>
  <div class="card"><h3>③ 个人开发者成果集</h3><p>公开 URL + 署名 + DOI + 引用元数据 + SC35 贡献模板，让无机构背书的个人贡献也可被标准界检索与引用。</p></div>
</div>

<h2>02 · 基准区分度验证</h2>
<p class="sub">同一任务集、同一种子，只更换适配器。分数被明显拉开，说明基准不是"人人满分"的摆设。
mock 适配器复现任务自带的 golden 轨迹，不调用任何 LLM。</p>
{cmp_table}
<h3>分维度得分（good 适配器）</h3>
{dim_table}
<h3>逐任务结果（good 适配器）</h3>
{task_table}

<h2>03 · 合规自评对照</h2>
<p class="sub">合规样例与违规样例跑同一组 23 条规则。任一 P0 规则失败即判 NOT_CONFORMANT；
证据字段缺失记为 NOT_ASSESSED，不静默放行，且覆盖率不足时不得宣称"符合"。</p>
{check_table}
<h3>规则矩阵</h3>
{rule_table}

<h2>04 · 标准映射</h2>
{mapping_table}
<div class="note"><strong>核稿提示：</strong> WCAG 2.2 与 {_esc(pwi)} 的编号/状态已按公开来源核对；
<strong>GB/Z 242—2026 经核实未设无障碍/适老化条款（2026-12-15），原「人机协同/可访问性（已核实无条款（国内空白））」挂接已撤销</strong>；
相关规则改以 WCAG 2.2 / ISO 9241-171 / ISO/IEC 30071-1 为锚点，并将国内空白作为标准缺口证据。</div>

<h2>05 · 标准研究岗成果矩阵</h2>
<p class="sub">标准研究岗的可信度来自「有官方标识、可被第三方独立取回」的成果，而不只是 GitHub 仓库。
本轮新增技术报告、白皮书、标准提案、基准体系、渠道评估，以及三套可提交草稿与 6 类 Zenodo deposit 元数据。</p>
{portfolio_table}
<div class="note"><strong>状态边界：</strong> 以上均为<strong>本地已完成的草稿/元数据</strong>，
尚未提交、尚未发布、尚未取得任何 DOI 或官方编号；取得动作见「需人工配合事项」M9–M14。</div>

<h2>06 · 官方渠道与生态取信</h2>
<p class="sub">渠道规则按官方一手来源核实（见 <code>docs/11</code>）。优先级排序综合考虑
「个人可及性 × 岗位对齐 × 范围适配风险」：国内团标与多 DOI 优先，IETF I-D 因范围不适配而靠后。</p>
{channel_table}
<p class="sub"><strong>生态取信阶梯：</strong> L0 本地可复现 → L1 公开 URL → L2 版本化 DOI →
L3 第三方独立复现 → L4 产业用例接入 → L5 团标/CG/IC 组织级报告 → L6 国际标准输入。
产业方更相信「第三方能独立复现 + 有官方编号」，而不是作者自己说好。</p>
<div class="note"><strong>渠道纪律：</strong> I-D ≠ IETF 标准；CG Report ≠ W3C 标准；
IC 白皮书 ≠ IEEE 标准；团标 ≠ 国家标准；Zenodo / arXiv / Pages 均无同行评审。
PWI 27081 为 00.00 预研；GB/Z 242—2026 无无障碍条款，相关材料不得写国内条款挂接。</div>

<h2>07 · 无障碍标准簇与执行路线</h2>
<p class="sub">底座已从「单一基准」升级为 <strong>无障碍标准簇</strong>：共享 L0–L5 核心层 + 5 个可插拔扩展轴。
短期以 AX-1 智能体支撑眼前任务，中长期扩展具身智能、世界模型、人机交互与安全治理（架构见 <code>docs/13</code>，路线见 <code>docs/14</code>）。</p>
{axis_table}
<h3>三阶段路线</h3>
{roadmap_table}
<h3>两个「牵头程度」的决策</h3>
{decision_table}
<div class="note"><strong>状态边界：</strong> 仅 AX-1 为 <code>active</code>；<code>staged</code>/<code>planned</code> 轴只是预研方向卡，
不得写成已交付。IEEE PAR 与 IETF BoF 素材均为本地草稿，未提交、未获任何批准。</div>

<h2>08 · 如何复现</h2>
<pre>{_esc(repro)}</pre>

<h2>09 · 引用与署名</h2>
<pre>{_esc(cite)}</pre>
<p class="sub">仓库根目录同时提供 <code>CITATION.cff</code>、<code>.zenodo.json</code> 与
<code>LICENSE</code>；发布时把 <code>&lt;your-username&gt;</code>、<code>&lt;Your Name&gt;</code>

<h2>10 · 成果集入口</h2>
{_table(["成果", "获取方式", "用途"], [
  ["源码与任务集", f'<a href="{_esc(repo)}">GitHub 仓库</a>', "评审、复现、fork、提贡献"],
  ["本页", "GitHub Pages / <code>site/index.html</code>", "公开可访问 URL，可直接放进简历与贡献材料"],
  ["多品类归档 DOI", "Zenodo ×6（<code>deposits/</code>）", "软件/技术报告/白皮书/数据集/提案/演示各自可独立引用"],
  ["署名", "ORCID + CITATION.cff + commit 签名", "个人开发者无机构背书时的作者身份凭证"],
  ["标准输入", "<code>docs/05</code> + <code>docs/09</code>", "SC35 贡献模板 + 团标立项 / NWIP / IC 提案骨架"],
  ["技术报告与白皮书", "<code>docs/07</code> / <code>docs/08</code>", "方法、结果口径、效度威胁与产业采用路线"],
  ["基准体系", "<code>docs/10</code>", "L0–L5 分层、追溯矩阵、M0–M3 成熟度、版本治理"],
  ["标准簇架构与轴卡", "<code>docs/13</code> / <code>cluster/</code>", "5 个扩展轴、注册表、激活判据与扩展协议"],
  ["执行路线与步骤", "<code>docs/14</code>", "短/中/长期路线、S1–S21 步骤总表、牵头决策与再评估门"],
  ["标准体系全景研判", "<code>docs/12</code>", "七体系成熟度、空白清单、社区地图与个人策略"],
  ["IEEE PAR / IETF 128 BoF 素材", "<code>drafts/ieee/par-request-skeleton.md</code> / <code>drafts/ietf/bof-request-128.md</code>", "正式标准项目与 BoF 提案的英文要素骨架（未提交）"],
  ["W3C CG Report", "<code>w3.org/community/reports</code>（发布后）", "W3C 域名收录的 Group Report（非标准）"],
  ["IEEE SA IC", "<code>standards.ieee.org</code>（批准后）", "产业协同白皮书与标准预提案"],
  ["IETF I-D", "<code>datatracker.ietf.org</code>（提交后）", "协议层可访问性考虑（work in progress）"],
])}

<footer>
  <p>维护者：{_esc(author)} · 许可：文档 CC BY 4.0 / 代码 Apache-2.0 · 生成方式：<code>python -m aai demo</code></p>
  <p>免责声明：本工具是<strong>自评辅助</strong>，不构成认证结论，也不能替代与视障用户及辅助技术（屏幕阅读器、盲文显示器、眼动仪）共同开展的用户测试。
  任务集 v{_esc(version)} 为预研基线，尚未经过多中心、多设备实证效度验证。</p>
</footer>
</div>
"""

    return (
        "<!DOCTYPE html>\n<html lang=\"zh-CN\">\n<head>\n"
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        "<title>AAI-Bench &amp; AAI-Check | Accessible Agentic Interaction</title>\n"
        f"<style>{CSS}</style>\n</head>\n<body>\n{body}\n</body>\n</html>\n"
    )


class _Obj(dict):
    """A dict that also supports attribute access, for JSON-rebuilt objects."""

    def __getattr__(self, key: str) -> Any:
        try:
            return self[key]
        except KeyError as exc:
            raise AttributeError(key) from exc


def _wrap(value: Any) -> Any:
    if isinstance(value, dict):
        return _Obj({k: _wrap(v) for k, v in value.items()})
    if isinstance(value, list):
        return [_wrap(v) for v in value]
    return value


def build_site_html_from_summaries(
    run_jsons: dict[str, Any],
    check_jsons: dict[str, Any],
    meta: dict[str, Any],
) -> str:
    """Rebuild the portal from ``results/*.json`` without re-running anything."""
    return build_site_html(
        {k: _wrap(v) for k, v in run_jsons.items()},
        {k: _wrap(v) for k, v in check_jsons.items()},
        meta,
    )
