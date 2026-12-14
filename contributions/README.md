# 外部开源贡献包（本地草稿，均未提交）

> 目标：以**被 merge / 被采纳**为目标，向三个"业界公认、国内业界在用/可及"的上游
> 提交可核验贡献。本目录是**可直接提交的素材与提交提示**，不是贡献记录本身。
> **当前状态：全部未发送、未开 issue、未开 PR、未获任何采纳。**
> 事实核实日期 2026-12-15；渠道规则为核实快照，提交前须复核。
> 配套：`docs/18`（公开边界）、`evidence/EVIDENCE-LEDGER.md`（证据回填）、`docs/06` M14。

---

## 一、三个贡献包

| 包 | 目标 | 贡献形态 | 以被 merge 为目标的切入 | 提交提示 |
| --- | --- | --- | --- | --- |
| `agentproto/` | IETF agentproto WG（ART Area） | **邮件列表 Topic 1 投稿**（3 条无障碍用例 + requirement 候选文本） | 对 `draft-ietf-agentproto-usecases-requirements-01` 提出 concrete text，争取进 chairs summary 或 `-02` 致谢 | [`SUBMIT.md`](agentproto/SUBMIT.md) |
| `w3c-act/` | W3C WAI ACT Rules（`w3c/wcag-act`） | **一条 ACT rule proposal** + 3 个 test case fixture | 只投 `AAI-R008` → WCAG 2.2 4.1.3 这一条能干净映射的规则，先开 issue 确认范围 | [`SUBMIT.md`](w3c-act/SUBMIT.md) |
| `androidworld/` | `google-research/android_world` | **文档 PR**（给 `docs/tasks_guide.md` 补 accessibility forwarding 验证章节） | 不改 evaluator、不改 success criteria、不新增 task，范围争议最小 | [`SUBMIT.md`](androidworld/SUBMIT.md) |

**素材清单**

```
contributions/
├── agentproto/email-topic1.md        邮件正文全文（3 用例 / requirement 文本 / 实现经验 / 范围纪律）
├── agentproto/SUBMIT.md              入口、主席流程规则、16 天时间窗、验收
├── w3c-act/rule-agent-status-announcement.md   ACT Rules Format 1.1 结构的规则提案
├── w3c-act/{passed,failed,inapplicable}.html   三个 §4.9 Examples 测试样例
├── w3c-act/SUBMIT.md                 五步发布流程、3 reviewer 硬门槛、`[for review]`
├── androidworld/tasks-guide-accessibility-section.md   文档 PR 补丁正文
└── androidworld/SUBMIT.md           Google CLA、issue 先行、验证命令、范围错配说明
```

---

## 二、外部提交提示（按时间窗与性价比排序）

| 序 | 目标 | 硬截止 | 第一动作 | 前置 | 验收判据 |
| --- | --- | --- | --- | --- | --- |
| **1** | **agentproto** | **2026-12-31 采纳 use cases draft（剩 16 天）** | 订阅 `agentproto@ietf.org`，在 **Topic 1 指定 thread** 回复 `email-topic1.md` 正文 | 替换身份占位符；若 M9 已得 DOI 则附 companion DOI | 邮件存档 URL；进 chairs summary / `-02` 致谢 |
| **2** | W3C ACT | 无固定截止 | 在 `w3c/wcag-act` 提 **rule proposal issue**（§4.13 第 1 条范围问题） | 加入 ACT Rules CG、复核 `contribute.md` 的 CLA/FSA | issue URL + ACT TF 范围反馈；PR 获 **3 位不同组织 reviewer** 批准 → `[for review]` 两周 → facilitator merge |
| **3** | AndroidWorld | 无固定截止 | 在仓库开 **issue 确认文档贡献范围** | **Google CLA**（`cla.developers.google.com`） | issue URL；文档 PR 经 review 合并 |

**为什么这个顺序**：agentproto 是唯一有硬截止且允许"无 I-D 也可参与"的入口，
主席明确要求 "Implementation and deployment experience will help us assess these
contributions"；ACT 的瓶颈是找 3 位独立 reviewer（组织门槛而非技术门槛）；
AndroidWorld 的范围错配最大、且需 CLA 与模拟器环境，故后置。

---

## 三、三条通用的"被 merge"纪律

1. **先范围后代码**：三个包都要求先 issue / thread 确认范围，再动手写 PR 或文本。
2. **用对方格式与术语**：ACT Rules Format 1.1 结构、`[for review]` 邮件、
   AndroidWorld 的 `docs/tasks_guide.md` 风格、agentproto 的 draft 章节引用；
   **不输出"标准簇 / 轴 / 激活判据"这套项目治理语言**。
3. **带可核验证据发帖**：`python -m aai demo` 复现命令、14 任务 / 81 断言 / 38 P0 /
   23 规则、三档离线基线 100.00 / 27.77 / 14.69、待 M9 的 DOI；并把每条记录
   回填 `evidence/EVIDENCE-LEDGER.md` 的贡献记录表。

---

## 四、交互协议与确认词

外部写操作**一律不自动执行**。请按阶段用极短确认词推进，我按信号给下一步命令或文本，
不主动串联：

```
「已订阅」→「已发帖」→「已回填」        （agentproto）
「已开 issue」→「已加入 CG」→「已开 PR」 （W3C ACT）
「已签 CLA」→「已开 issue」→「已开 PR」  （AndroidWorld）
```

每一步完成后，把**可被第三方取回的证据位 URL**（存档 / issue / PR / commit / proposal 页）
填入 `evidence/EVIDENCE-LEDGER.md`；没有证据位不得把状态升为"已采纳"。

---

## 五、必须守住的边界

- **agentproto**：不是 GitHub PR（Datatracker 未列出该草案专属仓库）；不得写
  「IETF 立项 / IETF 标准」；避开 charter out of scope 的 UI/UX/渲染设计；
  RFC 9620 是 IRTF HRPC 产出、非 IETF 标准；PWI 27081 是 00.00 预研、非已发布标准。
- **W3C ACT**：merge 后也只是 **"proposal"**，不是已批准规则或 W3C 标准；
  `aai check` 的 R008 是**声明式自评**，不是 ACT implementation report；
  23 条规则整体不投，只投 `AAI-R008`。
- **AndroidWorld**：项目明确 "not an officially supported Google product"；
  不得写「已通过 Google 评审」；本节只描述验证方法健康检查，**success criteria 不变**。
- **共同**：GB/Z 242—2026 已核实无相关条款；占位符未全部替换；三份草稿均**未提交**。
- **核实缺口**：W3C `contribute.md` 正文、AndroidWorld 新任务 PR 政策、
  任务源码中 `ui_elements` 的确切 API 名称本轮未核实到，提交前须逐项复核。
