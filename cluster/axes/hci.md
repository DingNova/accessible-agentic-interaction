# AX-4 · 人机交互（hci，横切） — `staged`

> 横切轴，为所有领域轴提供交互与通道约束。窗口期 6–18 月。
> **`staged` 不是已交付**；AX-1 中已有的 7 类场景是此轴的**先行样本**，不等于本轴已激活。

## 1. 范围与非目标

- **范围**：多模态交互通道（视觉/语音/盲文/触觉/键盘/眼动/肌电/BCI）的
  无障碍等价、可用性评估、认知负荷、个性化与偏好互操作。
- **非目标**：不规定具体交互器件硬件；不把 BCI/情感计算等前沿方向写成已成熟要求；
  不替代 ISO 9241-171/WCAG 等既有标准。

## 2. 标准锚点

| 状态 | 锚点 |
| --- | --- |
| 已发布 | WCAG 2.2、ISO/IEC 40500:2025、**EN 301 549 V4.1.1 (2026-09)**、ISO 9241-171、ISO/IEC 30071-1:2019、ISO/IEC 20071-11:2019、WAI-ARIA 1.2、ACT Rules Format 1.1 (2026-02-05)、ETSI ES 202 746（用户画像偏好） |
| 在研 | **WCAG 3.0**（AG WG，2026-09-10 WD，一致性模型重构）；W3C **Personalization Semantics Content Module 1.0**（WD）；**ETSI APIF**（DTR/HF-00301580，2026-07-29）；IEEE P7017/P7023；SC35 AUI 第 21/22 部分（情感计算，FDIS） |
| 预研 | **SC35 深圳全会 PWI 簇**：眼动交互、基于表面肌电的交互系统可用性评估框架、多模态用户界面中生成式听觉反馈的评价要求与方法；ITU-T **FSTR-BCI**（非侵入脑机接口）、**FSTR.FR-AcIn-VW**、**FSTP-ACC-AI** |
| 社区 | W3C **COGA / Cognitive Accessibility Research Modules**（APA WG，2026-02-05 Group Note 草案，含 Voice Systems and Conversational Interfaces）、Accessibility at the Edge CG、a11y-discov-vocab CG |
| 待核 | SC35 各新 PWI 的 ISO 编号；GB/Z 242—2026 无相关条款（国内空白） |

## 3. 已有先行样本（来自 AX-1）

`screen_reader` / `voice_only` / `keyboard_only` / `eye_gaze` / `low_vision` / `cognitive_load` / `multimodal_fallback`
共 7 场景；断言类型含 `modality_used`、`no_repeat_within`、`confirm_before`；规则含
AAI-R003（对比度）、R007（焦点遮挡）、R011（目标尺寸）、R012（可访问认证）、R015（冗余输入）、R021（阅读/焦点顺序）、R022（拖拽替代）。

## 4. 待补断言/规则草案

| 拟编号 | 要求 | 级别 |
| --- | --- | --- |
| AAI-R028 | 眼动/注视交互须提供非注视的等价触发路径 | AGENTIC / P1 |
| AAI-R029 | 肌电/BCI 通道的输入置信度须可播报且可拒绝误触发 | AGENTIC / P1 |
| AAI-R030 | 生成式听觉反馈须有结构化文本等价与可关闭机制 | AGENTIC / P1 |
| AAI-R031 | 无障碍偏好跨通道/跨设备同步须一致且不泄露残障画像 | AGENTIC / P0 |
| 断言类型 | `channel_equivalence`、`preference_consistency`、`dwell_alternative` | — |

## 5. 空白（`docs/12` ★4/★6/★7）

眼动/表面肌电/BCI 可用性评估、无障碍偏好互操作 × 智能体、认知无障碍 × 自主智能体的可预测性/可撤销。

## 6. 激活判据自查（未满足）

横切轴需与至少一个领域轴联合验收；当前仅有 AX-1 的先行样本，专属断言/规则与单测未补。

## 7. 人工配合

M11（W3C CG / COGA 相关）、M16（ITU-T FSTP-ACC-AI / FSTR-BCI 输入）、M17（版本号回填）。
