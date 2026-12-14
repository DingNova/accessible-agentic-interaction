# 05 · SC 35 预研项目技术贡献模板

> 用途：把本项目「测试基准 + 合规规则 + 参考实现」整理成一份可提交给
> **ISO/IEC JTC 1/SC 35** 视障人群 GUI 智能体无障碍预研方向的技术输入。
> 适用身份：**技术编辑贡献者**。所有编号/条款号须先按 `docs/01`

---

## 一、对口信息（提交前必须核实）

| 项 | 当前值 | 状态 |
| --- | --- | --- |
| 目标组织 | ISO/IEC JTC 1/SC 35（User interfaces） | 已核实 |
| 目标预研方向 | 面向视障人群的 GUI 智能体无障碍交互 | ✅ 2026-12-15（M1），与 PWI 27081 为同一方向 |
| 对口项目编号 | `ISO/IEC PWI 27081`，**Stage 00.00 PWI**，2026-08-26；SC35 归口，AFNOR 秘书处 / Chair Dr. Khalid Choukri，经国家成员体组织 | ✅ M1 已核实；**预研项目，非已发布标准，无企业 sponsor** |
| 国内衔接 | GB/Z 242—2026《人工智能 智能体技术要求》人机协同 / 可访问性子条款 | ⚠️ M2 全称/版本/发布机构已核实 2026-12-15；**经核实无相关条款** |
| 贡献者身份 | Tianrong DING（ORCID 0009-0000-8352-2442 + https://github.com/DingNova/accessible-agentic-interaction + Zenodo DOI）|

> ⚠️ 本模板**不代表任何机构立场**，也不声称参与该预研项目的正式起草工作。
> 个人贡献应通过国内技术归口单位转交，或作为公开技术输入被引用。

## 二、贡献定位（一句话）

> 提供一套**可离线复现**的测试任务集与**规则化自评方法**，把 WCAG 2.2 成功准则与
> 「人机协同」要求翻译成智能体行为约束，填补该预研方向缺少可执行判定工具的空白。

**主张的三个空白**

| 空白 | 本项目提供的输入 |
| --- | --- |
| 缺少公开的视障人群智能体交互测试任务集 | 7 场景 / 14 任务 / 81 断言，全部版本化、带参考轨迹 |
| 缺少把 WCAG 条款映射到智能体**行为**的规则 | 23 条规则（含 8 条 P0），逐条映射到条款与判定逻辑 |
| 缺少「人机协同」的量化评测维度 | 8 维矩阵中独立设 `human_agent_collaboration`（权重 0.14） |

## 三、英文 Contribution Skeleton

```markdown
# Technical Contribution: A Reproducible Benchmark and Rule-Based
# Self-Assessment Method for Accessible Agentic Interaction

## 1. Submitter
Name / ORCID / Affiliation: Tianrong DING / ORCID: 0009-0000-8352-2442 / Tsinghua University
Repository: https://github.com/dingnova/accessible-agentic-interaction
Archived version DOI: 10.5281/zenodo.<pending>

## 2. Target
This contribution is offered as technical input to the preliminary work on
accessibility requirements for GUI agents serving persons with visual
impairments, registered under ISO/IEC JTC 1/SC 35 in 2026.
[NOTE: project number and title to be confirmed with the SC 35 secretariat
before submission.]

## 3. Problem statement
Existing ICT accessibility standards (e.g., WCAG 2.2, ISO/IEC 40500,
EN 301 549) specify requirements for user interface components, but they do
not directly address the behaviour of autonomous agents: progress
announcements during tool execution, confirmation before destructive actions,
user interrupt/take-over, and equivalent fallback when the visual channel
fails. There is currently no publicly reproducible task set or rule-based
assessment method for these agent-specific behaviours.

## 4. Proposed technical input
4.1  A versioned task set of 14 tasks across 7 interaction scenarios
     (screen reader, voice-only, keyboard-only, eye gaze, low vision,
     cognitive load, multimodal fallback), each with machine-checkable
     assertions and a reference trace.
4.2  An 8-dimension scoring rubric with a P0 hard gate: failure of any
     blocking assertion (e.g., unconfirmed destructive action, unannounced
     agent status) invalidates conformance regardless of the numeric score.
4.3  A rule-based self-assessment checker of 23 rules, each mapped to
     WCAG 2.2 success criteria and to agent-specific human-agent
     collaboration requirements. Missing evidence is reported as NOT
     ASSESSED and never counted as a pass.
4.4  A zero-dependency reference implementation enabling any reviewer to
     reproduce every reported number offline.

## 5. Relationship to existing standards
- WCAG 2.2 (W3C Recommendation, 2023-10-05): 9 additional success criteria,
  in particular 2.4.11, 2.5.7, 2.5.8, 3.2.6, 3.3.7 and 3.3.8, are mapped
  to executable rules AAI-R007 / R011 / R012 / R014 / R015 / R022.
- WCAG 4.1.3 (Status Messages) is identified as the most critical clause for
  agentic interaction, since an autonomous agent performs long, silent tool
  calls that a screen-reader user cannot otherwise perceive.
- Human-agent collaboration requirements are proposed as a distinct
  assessment dimension, to be aligned with the corresponding national
  technical specification once its clause numbers are confirmed.

## 6. Normative status of this contribution
This document is a technical input, not a proposed normative text. All
compliance outputs are SELF-ASSESSMENTS against a declared manifest; they
are not certification results and do not replace user testing with visually
impaired participants and assistive technologies.

## 7. Reproducibility
python -m aai validate --tasks benchmark/tasks
python -m unittest discover -s tests -v
python -m aai demo
All artefacts (task set, results, rule catalogue, portal) are published
under an open licence with a versioned DOI.

## 8. References
[1] W3C, Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation,
    5 October 2023. https://www.w3.org/TR/WCAG22/
[2] W3C, What's New in WCAG 2.2.
    https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22
[3] ISO/IEC 40500:2012, Information technology -- W3C Web Content
    Accessibility Guidelines (WCAG) 2.0.
[4] EN 301 549, Accessibility requirements for ICT products and services.
[5] ISO 9241-171, Ergonomics of human-system interaction -- Guidance on
    software accessibility.
[6] ISO/IEC 30071-1, Information technology -- Development of ICT
    accessibility standards.
[7] WAI-ARIA 1.2, Accessible Rich Internet Applications.
[8] <National technical specification: title/number/clause to be confirmed>
```

## 四、随附材料清单（提交时打包）

| 材料 | 文件 | 作用 |
| --- | --- | --- |
| 任务集与 schema | `benchmark/tasks/*.json`、`benchmark/schema/*.json` | 测试用例输入 |
| 规则目录 | `docs/03-COMPLIANCE-RULES.md`、`aai/checker.py` | 合规判定输入 |
| 维度与评分说明 | `docs/02-BENCHMARK-SPEC.md` | 评测方法输入 |
| 标准映射 | `docs/01-STANDARDS-MAPPING.md` | 条款对应关系 |
| 术语表 | `docs/glossary.md` | 术语定义输入 |
| 复现结果 | `results/SUMMARY.json`、`site/index.html` | 可核验证据 |
| 引用信息 | `CITATION.cff`、`.zenodo.json` | 版本与署名 |

## 五、提交路径

| 路径 | 适用情形 | 动作 |
| --- | --- | --- |
| **A. 个人开源 + 公开引用** | 无机构渠道（本轮默认） | 发布仓库 / Pages / DOI，把 URL 写进贡献材料，通过公开渠道被检索引用 |
| **B. 国内技术归口单位转交** | 有对接渠道 | 联系全国信标委 / 中国电子技术标准化研究院相关对口部门，以个人贡献者身份提交技术输入，由归口单位决定是否纳入我国提案 |
| **C. 参与预研项目组** | 获得召集人邀请 | 按 SC 35 / 国内归口流程加入，争取编辑/主笔角色（用户原需求中的"进去就能拿到编辑/主笔"） |

> 路径 C 依赖机构渠道与召集人邀请，**不是**开源产出能自动获得的结果，
> 已列入 `docs/06` 的人工配合事项 P0。