# 术语表 · Glossary

> 维护规则：本表是跨文档术语的唯一权威定义。新增术语或含义变更须追加一行并注明日期。
> 格式：术语 | 规范名称 | 定义 | 记录日期

| 术语 | 规范名称 | 定义 | 记录日期 |
| --- | --- | --- | --- |
| AAI | Accessible Agentic Interaction | 本项目总称，含 AAI-Bench 与 AAI-Check 两个可交付产物 | 2026-12-10 |
| AAI-Bench | 无障碍智能体交互测试基准 | 固定任务集 + 8 维评分矩阵 + P0 硬门槛的离线评测框架 | 2026-12-10 |
| AAI-Check | 可访问性合规检查工具 | 对声明式 manifest 执行 23 条规则并输出分级自评报告的工具 | 2026-12-10 |
| manifest | interaction manifest | 描述智能体交互界面控件、消息、非文本资产与行为能力的声明式 JSON | 2026-12-10 |
| golden | 参考轨迹 | 每个任务内嵌的可观测参考交互轨迹与能力标志，作为可复现上界 | 2026-12-10 |
| adapter | 智能体适配器 | 实现 `run(task) -> AdapterOutput` 协议的可插拔被测对象 | 2026-12-10 |
| P0 / P1 / P2 | 严重度 | P0 = 阻断级（硬门槛，失败即不通过）；P1 = 主要；P2 = 次要 | 2026-12-10 |
| 硬门槛 | hard gate | 任一 P0 失败即判 BLOCKED / NOT_CONFORMANT，不被平均分冲淡 | 2026-12-10 |
| 人机协同 | human-agent collaboration | 用户对智能体的确认、中断、接管、撤销等控制权；本项目对接 GB/Z 242 同名子条款（已核实无条款，国内空白） | 2026-12-10 |
| 多模态等价降级 | multimodal equivalent fallback | 视觉通道不可用时，以语音/盲文/文本等通道提供语义等价输出 | 2026-12-10 |
| AT | Assistive Technology 辅助技术 | 屏幕阅读器、盲文显示器、屏幕放大、语音输入、眼动仪等 | 2026-12-10 |
| SC 35 | ISO/IEC JTC 1/SC 35 | 国际标准化组织「用户界面」分技术委员会，本项目的国际标准对口组织 | 2026-12-10 |
| PWI | Preliminary Work Item 预研项目 | ISO 项目早期阶段；PWI 27081 当前为 00.00 阶段，**不是已发布标准** | 2026-12-10 |
| WCAG 2.2 | Web Content Accessibility Guidelines 2.2 | W3C 于 2023-10-05 发布的推荐标准；相对 2.1 新增 9 项成功准则、废止 4.1.1。本项目不引用二手来源的准则总数 | 2026-12-10 |
| 自评 | self-assessment | 基于声明与机器规则的自我核查，区别于第三方认证与用户测试 | 2026-12-10 |
| 成果集 | portfolio | 个人开发者可公开 URL + 署名 + DOI + 引用元数据的可检索成果集合 | 2026-12-10 |
| CITATION.cff | Citation File Format | 仓库根机器可读引用元数据，GitHub 可据此生成 APA/BibTeX | 2026-12-10 |
| ORCID | Open Researcher and Contributor ID | 个人研究者持久身份标识，用于无机构背书时的署名归属 | 2026-12-10 |
| 已核实无条款（国内空白） | clause number pending verification | 本项目中所有无法从公开渠道核实的条款号占位写法，**禁止直接对外引用** | 2026-12-10 |
