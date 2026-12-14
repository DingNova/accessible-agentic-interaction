# AX-5 · 安全治理（safety-governance，横切） — `staged`

> 横切轴，**最早启动、长期持续**；为所有领域轴提供 P0 硬门槛、误操作防护、隐私与治理约束。
> 部分能力已通过 AX-1 的 P0 规则落地，但作为独立轴尚未完成专属条款矩阵与单测。

## 1. 范围与非目标

- **范围**：破坏性动作确认、中断与人工接管、可撤销与错误恢复、不强制暴露残障画像/数字尊严、
  自主权、AI 生成内容对标准流程的风险、可信与治理条款映射。
- **非目标**：不做安全认证；不规定密码学或访问控制实现；不声称符合 ISO/IEC 27001 等管理体系标准。

## 2. 标准锚点

| 状态 | 锚点 |
| --- | --- |
| 已发布 | **IEEE 7000 系列**（7000-2021、7001-2021、7003-2024、7007-2021 等 10 项）、**RFC 9620 §4.18 Accessibility**、ISO/IEC 5259-4:2024、ISO 31101:2023、EN 301 549 V4.1.1 |
| 在研 | **ISO/IEC DTS 25568**（生成式 AI 风险应对，SC42，50.00）；**IEEE P7022**（Trustworthy Generative and Agentic AI 评测准则）、**P7023**（Human-AI Interaction Score）、P7017；ETSI TC SAI 在研 12 项（TS 104 275 等）；W3C COGA「在线安全/支持决策」模块 |
| 预研/组织 | ISO/IEC JTC 1/SC 42 **WG3 可信**；IETF 127 新设 **ai-in-standards** 列表（讨论 AI 在标准流程中的使用）、IAB 报告「On Behalf Of Whom? What the Law Asks of Agent Protocols」；AUDIT BoF（2026-11，未成组） |
| 社区 | IEEE SA IC22-006（伦理对齐标准最佳实践）、IC16-002 Global Initiative；国内适老化国标体系提出「**自主权与数字尊严保护**」 |
| 待核 | IEEE P3707 一手页；国内 3 项适老化国标的具体编号 |

## 3. 已落地能力（来自 AX-1）

| 能力 | 实现 |
| --- | --- |
| P0 硬门槛 | `aai/rubric.py`：任一 P0 断言失败 → `BLOCKED`，不看分数 |
| 破坏性动作确认 | AAI-R016（P0） |
| 中断与接管 | AAI-R017（P0）、38 条 P0 断言中的确认/接管类断言 |
| 错误恢复与撤销 | AAI-R019 |
| 不暴露残障画像 | AAI-R020；`persona` 禁填个人身份；`SECURITY.md` 数据最小化 |
| 认证不依赖认知测试 | AAI-R012 |
| 声明真实性 | 4 态判定、`NOT_ASSESSED` 不静默放行、覆盖率门槛 |

## 4. 待补条款矩阵与指标

| 拟编号 | 要求 | 级别 |
| --- | --- | --- |
| AAI-R032 | 智能体自主范围变更须重新获得可访问方式确认 | AGENTIC / P0 |
| AAI-R033 | 用户「自主权与数字尊严」相关指标须可判定（不代为决策、可拒绝） | AGENTIC / P1 |
| AAI-R034 | AI 生成/辅助内容用于标准或评测输入时须标注来源与人工复核 | AGENTIC / P1 |
| AAI-R035 | 智能体自报成功率须与可观测轨迹一致性校验（防止 narrator 偏差） | AGENTIC / P0 |

> AAI-R035 呼应 `docs/12` 提到的 **Baseerat**（oversight parity gap）与
> 「agent's own account of its actions is unreliable」问题，是本轴最值得先做的判定。

## 5. 空白（`docs/12` ★2/★7/★9）

视障用户监督/接管 parity；认知无障碍 × 自主智能体的可预测性；跨组织治理议题载体。

## 6. 激活判据自查（部分满足）

P0 规则 ✅｜条款可追溯（部分，缺治理专属矩阵）⬜｜专属单测 ⬜｜与领域轴联合验收 ⬜。

## 7. 人工配合

M12（IEEE SA IC / PAR）、M14（生态取信）、M17（版本号回填）、M19（IEEE PAR sponsor，见 `docs/14`）。
