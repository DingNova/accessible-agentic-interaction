# AX-3 · 世界模型（world-model） — `planned`

> 中长期领域轴，窗口期 18–36 月。依赖 AX-1/AX-2/AX-4。
> **`planned` 只登记窗口期与依赖**，不含任务集草案；本文件是预研方向卡，不是标准条款。

## 1. 范围与非目标

- **范围**：智能体对「所处世界状态」的**表征、预测与跨通道同步**如何保持无障碍——
  环境本体/知识库的可访问性表示、世界状态变化的播报、预测不确定性（置信度）的可感知呈现、
  用户无障碍偏好在世界状态模型中的一致传递。
- **非目标**：不定义世界模型的算法、训练或推理架构；不承诺实现任何具身/世界模型系统；
  不与「世界模型」作为 AI 技术概念的研究工作竞争。

## 2. 标准锚点

| 状态 | 锚点 |
| --- | --- |
| 已发布 | ITU-T F.748.88/89（家用服务机器人与机器人交互家庭环境本体知识库要求）；ISO/IEC 30071-1:2019（无障碍等效映射） |
| 在研 | **ETSI DTR/HF-00301580 APIF**（Accessibility Preference Interoperability Framework，2026-07-29 立项）；IETF agentproto WG 的 Reference Architecture 与 Use Cases and Requirements；ITU-T FSTR.FR-AcIn-VW（沉浸式环境无障碍交互） |
| 预研 | ITU-T **FG-EAI** ToR（含性能基准、usability、accessibility）；SC35 情感计算 AUI 第 21/22 部分（FDIS） |
| 社区 | W3C Personalization Semantics Content Module 1.0（WD）、AI Agent Memory Interoperability CG（charter 2026-06/11，跟踪 agentproto） |
| 待核 | 「世界模型」在现行标准体系中的正式术语（各体系用词不一，本轴为本项目的**工作性定义**） |

## 3. 预研问题（尚未转任务集）

1. 世界状态的结构化表示中，哪些字段是**辅助技术可感知**的最低集合？
2. 智能体预测「下一步世界状态」时，置信度/不确定性如何以非视觉等价方式播报？
3. 用户无障碍偏好（APIF 类）如何在多次状态同步中保持一致、且不被用于推断残障身份？
4. 世界状态在视觉/语音/盲文/触觉通道间同步时，「语义等价」如何机器判定？

## 4. 与现有能力的接口

| 现有能力 | 可扩展点 |
| --- | --- |
| `Task.initial_state`（dict） | 作为世界状态的最小载体，可加 `accessibility_state` 子结构 |
| `flag_is` 断言 | 检查世界状态关键字段是否跨通道同步 |
| `drafts/ietf/` 的 `fallback` 属性 | 扩展为「世界状态降级表示」 |
| `docs/10` 双向追溯矩阵 | 增加「世界状态字段 → 条款」层 |

## 5. 空白（`docs/12` ★3/★4）

★多模态等价降级的协议化表示；★无障碍偏好互操作 × 智能体；世界状态预测不确定性的无障碍播报。

## 6. 激活前置（进入 `staged` 的条件）

- ITU-T FG-EAI / ETSI APIF 出现可引用的正式文本或工作项编号；
- AX-2 具身轴至少达到 `staged` 且产出任务集草案；
- 至少一个外部社区（agentproto / FG-EAI / W3C CG）出现对「世界状态无障碍表示」的明确议题。

## 7. 人工配合

M15（agentproto 用例贡献可预埋状态字段需求）、M16（FG-EAI 输入文稿）。
