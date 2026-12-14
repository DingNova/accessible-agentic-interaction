# W3C WAI ACT Rules 外部提交提示（人工执行）

> **性质**：提交的是一条 **ACT rule proposal**，不是已批准规则、不是 W3C 标准。
> 建议第一步只发 **rule-proposal issue 确认范围**，拿到 ACT TF 反馈后再开 PR。

## 一、核实到的入口

| 项 | 值 |
| --- | --- |
| 仓库 | `w3c/wcag-act`（Public，main 分支；66 stars / 33 forks / 57 issues / 1 PR） |
| 格式规范 | [ACT Rules Format 1.1 (editor's draft)](https://w3c.github.io/wcag-act/act-rules-format.html)；[1.0 Recommendation](https://www.w3.org/TR/act-rules-format/) |
| 贡献指南 | 仓库根 `contribute.md`（**本轮未展开正文，提交前须复核**） |
| 发布流程 | [ACT Publication Process](https://w3c.github.io/wcag-act/wcag-ruleset-review-process)；仓库根 `wcag-ruleset-review-process.md` |
| 决策政策 | `ACT-Task-Force-Decision-Policy.md` |
| 社区组 | [ACT Rules Community Group](https://www.w3.org/community/act-r/)（"Join" 入口） |
| 任务组 | ACT Task Force（**AGWG 子组**，AGWG 对 WCAG 解释有最终权威） |
| 规则列表 | https://www.w3.org/WAI/standards-guidelines/act/rules/ |

## 二、"被 merge" 的真实门槛（ACT Publication Process 五步）

| 步 | 内容 | 硬条件 |
| --- | --- | --- |
| 1 | **Draft proposal**：新规则/修改通过 GitHub PR 提交 | PR 需 **3 位独立 reviewer 批准**，**不得同组织**、**不得参与撰写**；PR 描述须写明变更类型与 call for review 阶段安排 |
| 2 | **Call for review** | 作者向 CG 邮件列表发主题含 **`[for review]`** 的邮件，附 PR 链接与时长/截止日；**新规则与影响多规则的重大变更 = 两周**，一般更新一周，编辑性改动可跳过；无异议则由 ACT-TF facilitator **merge** |
| 3 | **Call for implementation** | merge 后在 WAI 网站发布为 **"proposal"** 并发布 metadata；需 **≥1 个 full implementation** 才能进 validation |
| 4 | **Validation** | facilitator 发 survey（≥5 工作日）；需 **5 approvals 且无异议** |
| 5 | **Publication approval** | AGWG 最终决定 |

> 因此本包里的 "被 merge" 目标 = **第 2 步结束**；它只是 "proposal"，不等于正式发布规则。

## 三、执行步骤

1. **先开 issue**：在 `w3c/wcag-act` 提一条 rule proposal issue，附
   `rule-agent-status-announcement.md` 的 §4.13 Issues List 第 1 条（范围问题），
   问 ACT TF：以 "agent-generated status message" 为 applicability 的规则是否属于
   WCAG ruleset 范围，还是应作为既有 `role=status` 规则的补充 test cases。
   **这一步本身就是 W3C 域名下的公开强留痕**，即使后续不 PR 也有价值。
2. 加入 ACT Rules CG，复核 `contribute.md` 的 CLA/FSA 与参与要求（**未核实到具体条款**）。
3. 按反馈把 `rule-agent-status-announcement.md` 转成仓库要求的 rule 文件格式/目录，
   并把 `passed.html` / `failed.html` / `inapplicable.html` 作为 §4.9 Examples 的
   test cases 提交（fixture 需唯一 id 与期望 outcome 数组，与仓库现有 test case 结构对齐）。
4. 开 PR，PR 描述写明 "New rule + two-week call for review"；**提前联系 3 位不同组织的
   reviewer**（这是最大瓶颈，不是技术难度）。
5. 发 `[for review]` 邮件 → 两周 → 处理评论（评论需原评论者 + 至少另 2 位 reviewer 批准才算 resolved）→ facilitator merge。
6. 记录 WAI 网站 proposal 页 URL，回填 `evidence/EVIDENCE-LEDGER.md`。

> **交互协议**：外部动作不自动执行，按极短确认词推进（「已开 issue」「已加入 CG」「已开 PR」…）。

## 四、验收判据

| 级别 | 判据 |
| --- | --- |
| 最低 | issue / PR 在 `w3c/wcag-act` 有公开 URL，且收到 ACT TF 的范围反馈 |
| 目标（被 merge） | PR 获 3 位独立 reviewer 批准、`[for review]` 两周无异议、由 ACT-TF facilitator 合并，WAI 网站出现 "proposal" 规则页 |
| 更高 | 有 ≥1 full implementation report（EARL/JSON-LD），进入 validation |

## 五、纪律与误判后果

- 不得写「W3C 标准 / 已通过 W3C 评审 / 已批准 ACT rule」；merge 后也只是 **proposal**。
- **不要把 23 条 AAI 规则整体提交**：绝大多数是智能体行为级（确认/接管/降级），
  大概率超 WCAG ruleset 范围；本包只投 `AAI-R008` 这一条能干净映射到 WCAG 2.2 4.1.3 的规则。
- `aai check` 的 R008 判定是**声明式自评（SELF_DECLARED）**，不是 ACT implementation report；
  不得把它写成 "full implementation"。
- ACT Rules Format 1.1 §2 主体是 web technologies；"technology agnostic" 只是留了口子，
  不能据此假定行为级规则必被接受。
- 规则标识符是 proposed，须按仓库命名规范复核后再用。
