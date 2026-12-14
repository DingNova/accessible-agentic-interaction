# AX-1 · 智能体（agentic） — `active`

> 短期唯一激活轴。规范见 `docs/02`，规则见 `docs/03`，实测见 `docs/07`。
> 状态 `active` 只表示**本开源参考簇**通过激活判据，不代表任何标准组织的项目状态。

## 1. 范围与非目标

- **范围**：自主智能体在多步执行中的无障碍交互——状态播报、破坏性动作确认、中断/接管、多模态等价降级、认证与冗余输入。
- **非目标**：不评测模型智力/推理能力；不发认证；不替代视障用户实证。

## 2. 标准锚点

| 状态 | 锚点 |
| --- | --- |
| 已发布 | WCAG 2.2 (2023-10-05)、ISO/IEC 40500:2025、EN 301 549 V4.1.1 (2026-09)、ISO/IEC 30071-1:2019、WAI-ARIA 1.2、RFC 9620 §4.18、ITU-T F.748.93、ISO/IEC 5259-4:2024 |
| 在研 | IETF agentproto WG（2026-10-08 chartered）+ `draft-ietf-agentproto-usecases-requirements-01`、DAWN、WCAG 3.0 (2026-09-10 WD)、ETSI DTS/NET-00104336、IEEE P7022/P7023、ISO/IEC DTS 25568 |
| 预研 | **ISO/IEC PWI 27081**（00.00，2026-08-26）、SC35 深圳全会「面向视障人群 GUI 智能体无障碍交互」PWI |
| 社区 | W3C AI Agent Protocol CG、Web & AI IG；IEEE SA IC26-012/013、IC25-003；IETF 127 `ai-in-standards` |
| 待核 | GB/Z 242—2026 无相关条款（国内空白）；PWI 27081 最终编号/名称/阶段 |

## 3. 已交付（激活证据）

| 项 | 值 |
| --- | --- |
| 场景 / 任务 | 7 / **14** |
| 断言 / P0 | **81** / **38** |
| 合规规则 | **23**（8 条 P0） |
| 维度 | 8（含 `human_agent_collaboration` 0.14） |
| 单测 | **48**，全绿 |
| 区分度 | good 100.00 / degraded 27.77 / hostile 14.69；P0 失败 0<26<38 |
| 自评 | good `CONFORMANT_SELF_DECLARED` 100.0；bad `NOT_CONFORMANT` 0.0 |

## 4. 待补（升级到 M2/M3）

1. **agentproto WG 用例贡献**（M15）：把 status/confirmation/fallback 三类用例提交到 `draft-ietf-agentproto-usecases-requirements`。
2. **真实智能体评测**（M8）：实现生产 adapter，单独发报告，不与 golden 上界混用。
3. **视障用户实证**（M7）：伦理审批 + AT 设备 + 任务完成率，补齐效度威胁。
4. 多 DOI 归档（M9）、生态第三方复现（M14）。

## 5. 空白（对应 `docs/12` ★1/★2/★3）

智能体行为级可执行判定规则、视障用户监督/接管 parity、多模态等价降级的协议化表示。

## 6. 激活判据自查（全部满足）

≥3 任务 ✅｜≥10 断言且 ≥3 P0 ✅｜条款可反向追溯 ✅｜good/degraded 区分度 ✅｜单测+ruff+demo ✅｜文档同步 ✅｜AX-4/AX-5 横切检查（非视觉等价路径、不暴露残障画像、破坏性动作确认）✅
