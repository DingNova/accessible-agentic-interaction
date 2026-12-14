# agentproto 外部提交提示（人工执行，不自动执行）

> **时间窗**：charter 里程碑 **2026-12-31 "Adopt an informational use cases draft"**；
> 今天 2026-12-15，剩 **16 天**。`draft-ietf-agentproto-usecases-requirements-01`
> 日期 2026-12-09，**Expires 2027-06-12**。这是三个目标里唯一有硬截止的。

## 一、核实到的入口（一手来源）

| 项 | 值 |
| --- | --- |
| WG | Agent Communication Protocols (agentproto)，ART Area，Charter `charter-ietf-agentproto-01`，State Active |
| Chairs | Leslie Daigle、Orie Steele；Responsible AD Charles Eckel |
| 邮件列表 | `agentproto@ietf.org`；订阅 https://www.ietf.org/mailman/listinfo/agentproto |
| 存档 | https://mailarchive.ietf.org/arch/browse/agentproto |
| Zulip | https://zulip.ietf.org/#narrow/stream/agentproto |
| 草案 | `draft-ietf-agentproto-usecases-requirements-01`（2026-12-08/09，WG Document，Informational） |
| 作者邮箱 | `draft-ietf-agentproto-usecases-requirements@ietf.org` |
| 作者 | Tirumaleswar Reddy (Nokia)、Zaheduzzaman Sarker (Nokia)、**Kehan Yao (China Mobile)** |
| 流程依据 | 主席 2026-10-02 邮件 "[Agentproto] Proposed work sequence and call for Internet-Draft contributions" |
| GitHub | **Datatracker 未列出该草案的专属仓库**；正确渠道是邮件列表，不是 GitHub PR |

## 二、主席规定的贡献规则（必须遵守）

1. **一次一个话题**，由主席开带 tag 的 thread，标明当前话题、具体问题、预期产出与贡献期；后续话题不要提前发。
2. **从具体 I-D 出发**：指出相关 draft 与章节、说明它如何回答问题、指出 gap；**鼓励提出 concrete text 或修订**。
3. 评审要落在贡献上，说明 draft/章节/提案与理由；**实现与部署经验特别有用**。
4. **保持可追溯**：在指定 thread 内回复；另起讨论要保留 topic tag 并链接原讨论。
5. 主席会总结贡献、共识、未决问题与后续动作；**I-D 不是参与的前置条件**。
6. Topic 1（Existing practice, use cases, deployment models）预期产出：**Use Cases and Requirements 的候选用例/部署模型/支撑参考**，以及 Reference Architecture 的部署假设。

## 三、执行步骤（按顺序，等确认词推进）

1. 订阅 `agentproto@ietf.org`，在存档中找到 Topic 1 的指定 thread（2026-10-02 序列邮件之后）。
2. 替换 `email-topic1.md` 的 `<Your Name>` / `<you@example.com>` / ORCID 占位；若 M9 已拿到 DOI，加入 companion DOI。
3. **以纯文本回复该 thread**，保留 topic tag；正文用 `email-topic1.md` 的「正文」段（不含本文件的说明与自检清单）。
4. 复制存档 URL，回填 `evidence/EVIDENCE-LEDGER.md` 的贡献记录表（新增一行，类型 C）。
5. 关注主席的 topic summary；若被要求补充具体草案文本，按同一 tag 继续回复。
6. 若文本进入 `-02` 或致谢，把记录升级为"已采纳"。

> **交互协议**：以上均为外部写操作，一律不自动执行。请按阶段用极短确认词回复
> （「已订阅」「已发帖」「已回填」），我按信号推进下一步，不主动串联。

## 四、验收判据

| 级别 | 判据 |
| --- | --- |
| 最低（已留痕） | 邮件列表存档有可公开 URL，含 3 条用例与 requirement 候选文本 |
| 目标（被采纳） | 贡献被 chairs 纳入 topic summary，或文本/致谢出现在后续草案修订 |
| 岗位价值 | 组织级国际标准工作组的公开贡献记录，可写进标准研究岗材料 |

## 五、纪律与误判后果

- **不得**写成「IETF 立项 / IETF 标准 / 已通过评审」；I-D 与 WG 草案都是 work in progress。
- **避开 charter out of scope**：human-to-agent UI 设计、客户端 UX、终端呈现。本文三条用例都锚定 dialog context / lifecycle / failure recovery。
- RFC 9620 是 **IRTF HRPC 产出，非 IETF 标准**；PWI 27081 是 **00.00 预研，非已发布标准**；GB/Z 242—2026 无相关条款已经核实（2026-12-15）。
- 一次性发完三个话题或与话题无关的 general announcement 会被主席要求重发，浪费 16 天窗口。
- 若 Topic 1 thread 尚未开启，先只发流程反馈，不要把贡献正文提前发到别的 thread。
