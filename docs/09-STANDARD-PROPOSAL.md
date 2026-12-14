# 09 · 标准提案三套骨架

> 用途：把本项目成果转成**可提交的标准工作输入**。三套骨架对应三条真实可及的路径，
> 按 `docs/11` 的优先级排序：**A 国内团体标准（最可及、最对齐岗位）→ B ISO/IEC NWIP → C IEEE SA IC**。
> 所有标准编号、条款号一律沿用「待核」占位；本文件**不是**已提交的提案，也不代表任何机构立场。

---
---

# A · 国内团体标准立项申请

**官方平台**：全国团体标准信息平台 `https://www.ttbz.org.cn/`
**已核实规则**（见 `docs/11` C6–C8）：个人可联系平台已注册的社会团体，按其《团体标准制定程序》
提交**立项申请书 + 标准初稿**，经社团组织专家论证通过后在平台公示立项；
**个人用户注册不能自行发布**，必须由具法人资格的学会/协会/商会/联合会/产业技术联盟发布。
程序：提案 → 立项 → 起草 → 征求意见 → 技术审查 → 编号 → 发布 → 复审。

## A.1 立项申请书（可直接改写）

| 字段 | 建议内容 |
| --- | --- |
| 项目名称（建议） | 《信息技术 智能体交互 无障碍评测框架与可访问性要求》 |
| 项目类型 | 制定（非修订）；基础通用 / 方法类 |
| 提出单位/个人 | `Tianrong DING 丁田荣`（个人），联系拟合作社团：`CCF中国计算机学会` |
| 制定必要性 | 智能体自主执行带来「静默工具调用、未确认破坏性动作、视觉通道失效、无法中断接管」四类失效；现有 WCAG 2.2 / ISO 9241-171 等针对界面组件，未给出智能体行为的可判定条件；国内尚无公开可复现的评测任务集与规则集，属**填补标准空白** |
| 制定可行性 | 已具备 v0.1.0 参考实现（14 任务 / 81 断言 / 23 规则 / 48 单测 / 离线可复现）、标准映射表、术语表、基准体系文档；可作为标准初稿技术底稿 |
| 范围与主要技术指标 | 规定智能体交互无障碍评测的**术语、场景分类、任务集要求、判定规则、评分与分级、报告与元数据、可复现性要求**；适用于 GUI/语音/眼动/键盘等交互形态的智能体产品与第三方评测 |
| 国内外相关标准情况 | WCAG 2.2（2023-10-05）、ISO/IEC 40500:2012、EN 301 549、ISO 9241-171、ISO/IEC 30071-1、WAI-ARIA 1.2；ISO/IEC JTC 1/SC 35 视障人群 GUI 智能体预研方向（编号待核）；GB/Z 242—2026（无无障碍/适老化条款，国内空白）。**本提案与上述标准不冲突，侧重把原则转化为可执行判定** |
| 与强制性标准关系 | 技术要求不低于强制性标准相关要求（按《团体标准管理规定》与社团程序核对） |
| 实施方案 | 起草组 → 征求意见（含视障用户组织 / AT 厂商 / 智能体厂商）→ 技术审查 → 编号发布 → 复审；配套开源参考实现作为资料性附录 |
| 知识产权说明 | 参考实现代码 Apache-2.0、文档 CC BY 4.0；标准文本版权按社团规定；不嵌入任何受专利限制的实现细节 |
| 起草组建议 | 主编 1 人、执行/副主编 2–3 人、编委 5–12 人，应含院校、科研机构、企业及**个人专家**（按社团办法） |
| 进度建议 | 立项 → 征求意见稿 → 送审稿 → 报批稿 → 发布（具体节点按社团计划） |
| 附件 | `docs/10` 基准体系、`docs/03` 规则目录、`docs/07` 技术报告、参考实现与 `SUMMARY.json` |

## A.2 标准初稿大纲（按标准文本通用结构，版式以目标社团要求为准）

```
1  范围
2  规范性引用文件
3  术语和定义（引用 docs/glossary.md）
4  缩略语
5  总则：评测原则（可复现 / 可核验 / 用户控制 / 不强制暴露残障画像）
6  评测框架
   6.1 分层模型（L0–L5，见 docs/10）
   6.2 场景分类（7 类）
   6.3 用户画像描述要求（禁止记录个人身份）
7  任务集要求
   7.1 任务数据结构与 Schema
   7.2 断言可判定性要求
   7.3 参考轨迹与版本治理
8  可访问性要求（逐条，映射 WCAG 2.2 成功准则）
   8.1 感知可达性（状态消息、文本替代、对比度）
   8.2 可操作性（键盘、目标尺寸、时限、拖拽替代）
   8.3 可理解性（一致性、错误建议、可预测）
   8.4 鲁棒性（语义、AT 兼容、多模态等价降级）
9  人机协同要求（确认 / 中断 / 接管 / 撤销）★对接 GB/Z 242 同名子条款（已核实无条款，国内空白）
10 评分与分级
   10.1 维度与权重
   10.2 P0 硬门槛
   10.3 证据覆盖率与 NOT_ASSESSED
11 报告与元数据（结果字段、rubric 快照、复现命令）
12 可复现性要求（固定种子、零依赖或锁定依赖、版本对应 DOI）
附录 A（资料性）参考实现与任务集示例
附录 B（资料性）标准条款映射矩阵
附录 C（资料性）合规/违规样例
参考文献
```

> **注意**：第 8/9 章若引用 GB/Z 242 或 WCAG 具体条款号，必须在**核实后**填入；
> 未核实前以「参见附录 B 映射表（已核实无条款，国内空白）」表述，禁止猜测。

---

# B · ISO/IEC 新工作项目提案（NWIP）骨架

**目标**：ISO/IEC JTC 1/SC 35 视障人群 GUI 智能体无障碍预研方向
（`ISO/IEC PWI 27081`，stage 00.00，**编号/名称/阶段待秘书处复核**）。
**提交路径**：个人不能直接向 ISO 提交 NWIP，须经**国内技术归口单位 / 国家成员体**转交（见 `docs/05`、`docs/06` M6）。

```markdown
Title: Accessibility requirements and evaluation framework for agentic
       interaction serving persons with visual impairments

1  Scope
   Define accessibility requirements for GUI agents acting on behalf of
   persons with visual impairments, and a reproducible evaluation framework
   covering status announcements, confirmation before destructive actions,
   user interrupt/take-over, and equivalent multimodal fallback.

2  Purpose and justification
   WCAG 2.2 / ISO/IEC 40500 / ISO 9241-171 address user interface components
   but not autonomous agent behaviour. A preliminary work item in this area
   was registered following the July 2026 SC 35 plenary. No publicly
   reproducible task set or rule-based assessment currently exists.

3  Relationship to existing standards
   WCAG 2.2, ISO/IEC 40500, EN 301 549, ISO 9241-171, ISO/IEC 30071-1,
   WAI-ARIA 1.2. This proposal complements them by translating principles
   into machine-checkable agent behaviours; it does not duplicate them.

4  Proposed deliverable structure
   Terms / scenario taxonomy / task-set requirements / conformance rules /
   scoring and grading / reporting metadata / reproducibility requirements /
   informative reference implementation.

5  Work programme and resources
   [To be defined by the national body / project editor.]

6  Liaisons
   W3C WAI, ISO/IEC JTC 1/SC 42 (AI), relevant national committees.
   [To be confirmed.]

7  Intellectual property
   Reference implementation: Apache-2.0 (code) / CC BY 4.0 (documents).
   [To be reviewed against ISO/IEC policies.]

8  Submitter
   Independent contributor, ORCID <to-be-filled>, contacting the national
   technical body for transmittal.
```

> 完整英文技术贡献骨架见 `docs/05-SC35-CONTRIBUTION-TEMPLATE.md`（含随附材料清单）。

---

# C · IEEE SA Industry Connections Activity Proposal 骨架

**已核实规则**（`docs/11` C5）：IC program **对任何个人开放提案**，交 ICCom 审批；
支持 individual-based（个人专家身份、一票）；可产出 white papers / guides / position papers /
proposals for standards / workshops；官方明确 IC「**不能制定标准**」，标准须走正式 IEEE SA 流程。

```markdown
Activity title: Accessible Agentic Interaction — Industry Benchmark and
                Conformance Practices

1  Need and opportunity
   Industry lacks a neutral, reproducible way to assess whether an AI agent
   remains usable when the user relies on screen readers, voice, keyboard,
   gaze or magnification.

2  Proposed deliverables (select)
   - White paper: "Accessible Agentic Interaction: Benchmark Framework and
     Conformance Practices" (draft: docs/08-WHITEPAPER.md)
   - Position paper: "Why WCAG conformance alone does not cover autonomous
     agent behaviour"
   - Proposal for a future standards project (submitted through the formal
     IEEE SA process; NOT developed inside IC)
   - Reference implementation and conformance test vectors (open source)

3  Participation model
   Individual-based IC activity: individual experts (one vote each), plus
   invited organizations. [List of supporters to be assembled by the
   submitter.]

4  Relationship to IEEE SA existing work
   [To be completed after a search of current IEEE SA activities; no claim
   of endorsement is made.]

5  Milestones
   Proposal → ICCom approval → kickoff → draft white paper → public review →
   final deliverable → transition/dissolution.

6  Statement of scope
   This activity will not develop an IEEE standard. Any standards work will
   be proposed through the formal IEEE SA standards development process.

7  Submitter
   Tianrong DING, independent contributor, ORCID 0009-0000-8352-2442.
```

> 提交入口与最新 ICCom 流程须在 `standards.ieee.org` 复核（见 `docs/06` M12）。
> 配套草稿：`drafts/ieee/ic-activity-proposal.md`。

---

## 三套骨架的选用建议

| 情形 | 建议 |
| --- | --- |
| 国内官方编号 + 起草人署名 | **A 团标立项** |
| 已有归口单位渠道、进国际标准输入 | **B NWIP**（经国家成员体转交） |
| 做产业生态协同、无机构渠道 | **C IEEE SA IC**（个人可提案） |
| W3C 域名官方报告 | 见 `drafts/w3c/`，走现存 CG（见 `docs/11` C4） |
| 只一个官方 URL | IETF I-D（范围风险高，见 `drafts/ietf/`） |
