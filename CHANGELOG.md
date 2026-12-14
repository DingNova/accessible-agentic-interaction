# Changelog

All notable changes to this project are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Versioning rule: any change to the task set, golden traces, rubric or rule
catalogue **must** bump the version and re-run `python -m aai demo`.

## [Unreleased] — 标准研究岗成果集扩展

> 本段只新增**文档与草稿**，不改变基准任务集、评分矩阵、规则目录或代码版本；
> `aai.__version__` / `pyproject.toml` / `CITATION.cff` 仍为 `0.1.0`。

### Added
- `docs/07` 技术报告（英文主体，含测量口径五要素、效度威胁、复现说明）
- `docs/08` 技术白皮书（双轨结构、能力边界显性化、采用成本模型、自检清单）
- `docs/09` 标准提案三套骨架（团标立项申请书 + 标准初稿大纲 / ISO NWIP / IEEE SA IC）
- `docs/10` 基准体系（L0–L5 分层、双向追溯矩阵、M0–M3 成熟度、版本治理、评测伦理）
- `docs/11` 官方渠道评估与生态取信路径（含已核实一手来源表）
- `drafts/ietf/`（IETF I-D 源草稿，主题改写为协议层 + 提交指南）
- `drafts/w3c/`（W3C CG Draft Report 草稿，含 CLA 版权与非标准声明 + 参与指南）
- `drafts/ieee/`（IEEE SA Industry Connections activity proposal 草稿）
- `deposits/`（Zenodo ×6 deposit 元数据 + 多 DOI 归档策略）
- 门户 `site/index.html` 新增「05 标准研究岗成果矩阵」「06 官方渠道与生态取信」，
  并把「成果集入口」扩展为 11 项；`docs/04`、`docs/06`、`README.md` 同步更新
- `docs/12` **标准体系全景扫描与研判**（ISO/IEC / ITU-T / IEEE SA / ETSI / IETF / W3C / 国内七体系，
  含阶段模型、空白清单、社区地图、个人开发者策略与推测）
- `docs/13` **无障碍标准簇架构**（核心层 L0–L5 + 5 扩展轴 + 注册表 + 激活判据 + 扩展协议）
- `docs/14` **执行路线与整体执行步骤**（短/中/长期、S1–S21 步骤总表、牵头必要性评估与决策门、素材索引）
- `cluster/`：`axis-registry.json` + `axes/` 下 5 张轴卡（AX-1 智能体 active；AX-2/4/5 staged；AX-3 planned）
- `drafts/ieee/par-request-skeleton.md`（**IEEE SA PAR 英文要素骨架**，sponsor / NesCom / 查重 / study group ≤6 个月）
- `drafts/ietf/bof-request-128.md`（**IETF 128 BoF proposal 骨架** + 不推荐立即提交的评估与再评估门）
- 门户 `site/index.html` 新增「07 无障碍标准簇与执行路线」区块（轴表 / 路线表 / 决策表），
  并把「成果集入口」扩展为 16 项；原 07/08/09 顺移为 08/09/10
- `docs/15` **终局简历口径**（体制内 / 工信 / 国央企 / 部委智库语境；九脉络要点式、口径对照表、三版本描述、追问钩子与弱点主动暴露、证据映射与逐条替换规则）
- `docs/16` **述职汇报理想版本**（六方面成效、存在问题与不足、下一步工作打算、3 张附表）
- `docs/17` **以终为始自查与摸底列表**（终局主张 × 执行件反查、G1–G13 缺口清单、A–E 组可勾选摸底列表、6 条结构性发现）
- `briefings/policy-brief-skeleton.md`（政策专报 / 要报文体骨架，**不公开**）
- `evidence/EVIDENCE-LEDGER.md`（证据链台账模板：贡献 / 立项 / 事实校正 / 量化成效对照 + 证据位验收门槛）
- `docs/18` **公开边界、DOI 映射与 GitHub 仓库包说明**（三色清单 + 6 类 Zenodo deposit 对应 + 发布流程）
- `scripts/package_repo.py`（**可复现打包脚本**：白名单复制 / 黑名单硬拦截 / 占位符扫描 / sha256 manifest）
- `github-package/`（生成产物：**87 文件的公开仓库包**，含 `PUBLISH-MANIFEST.md`，可直接 `git init`）

### 2026-12-15（第三轮）M2 否定性结论：撤销国内条款挂接
- **用户提供的新事实**：GB/Z 242—2026《人工智能 智能体技术要求》**目前未设无障碍 / 适老化相关条款**。
  原「人机协同 / 可访问性（待核条款号）」挂接**前提不成立**——不是"条款号待填"，而是"标准里没有这条"。
- **代码与数据**：撤销 `aai/checker.py` 中 6 条规则（R008/R016–R020）与 7 个任务 JSON 的国内条款挂接；
  `clauses` 改为「GB/Z 242—2026 无无障碍/适老化条款，国内空白」作为**缺口证据**（clauses 仍非空，
  48 单测不受影响）；`aai/cli.py`、`aai/__init__.py`、`aai/rubric.py`、`aai/report.py` 同步；重跑 `aai demo`
  刷新 `results/*` 与 `site/index.html`。
- **文档同步（40+ 处）**：`docs/01`（F5/U2/清单/矩阵）、`docs/00`（H2/风险声明）、`docs/03`、
  `docs/06`（M2 已闭环/限制 5）、`docs/12`（新增 ★10「国内通用智能体标准本身无无障碍条款」）、
  `docs/18`、README、`CITATION.cff`、`evidence/EVIDENCE-LEDGER.md`（F2 已闭环 + 验收判据）、
  `contributions/`、`deposits/`、`briefings/`、`drafts/`、`cluster/` 轴卡等。
- **评分与判定不变**：`clauses` 只是追溯元数据，三档 100.00 / 27.77 / 14.69 与两类合规结论不变，
  P0 失败数 0 < 26 < 38 不变。
- **纪律**：不得再写「GB/Z 242 第 x.y 条」；「国内空白」作为缺口证据，**不作为判定依据**；
  若未来版本新增相关条款，再重新评估挂接。

### 2026-12-15 M1/M2 核实回填（用户核实）
- **M1 已闭环**：ISO/IEC PWI 27081 全称 / Stage 00.00 PWI / 2026-08-26 注册 / SC35 归口 /
  AFNOR 秘书处 / Chair Dr. Khalid Choukri / 国家成员体机制（非企业 sponsor、非已发布标准）。
  回填 `docs/01`（F1 + U1 + 清单）、`docs/00`（H1 + 风险声明）、`docs/05`、`docs/06`（M1 + 限制 4）、
  README、`aai/report.py`（门户映射表）、`CITATION.cff` notes、`evidence/EVIDENCE-LEDGER.md`（F1）、
  `briefings/`、`drafts/ieee/`、`drafts/ietf/`。
- **M2 部分闭环**：GB/Z 242—2026《人工智能 智能体技术要求》全称 / 版本 / 发布机构
  （国家市场监督管理总局、国家标准化管理委员会）已核实；**「人机协同 / 可访问性」已核实无相关条款**，
  全文保留「已核实无条款（国内空白）」占位（新增 `docs/01` F5、U2 改写、H2 部分核实）。
- 顺带校正 `aai/report.py` 门户映射表的旧版标准号：`40500:2012` → `40500:2025`、
  `EN 301 549` → `V4.1.1`（M17 的一部分）。
- M4 已建仓 `https://github.com/DingNova/accessible-agentic-interaction`（用户确认）；M3 身份占位符待替换。

### 2026-12-15（第二轮）三个开源贡献包与外部提交提示
- `contributions/agentproto/`：`email-topic1.md`（Topic 1 邮件正文：3 条无障碍用例 + requirement
  候选文本 + implementation experience + 范围纪律）与 `SUBMIT.md`（入口、主席流程规则、
  **2026-12-31 采纳 use cases draft 的 16 天窗口**、验收）。
- `contributions/w3c-act/`：按 **ACT Rules Format 1.1** 结构写的 `AAI-R008` → WCAG 2.2 4.1.3
  规则提案 + `passed/failed/inapplicable` 三个 §4.9 test cases + `SUBMIT.md`（五步发布流程、
  **3 位不同组织 reviewer**、`[for review]` 两周、merge 后仅标 proposal）。
- `contributions/androidworld/`：给 `docs/tasks_guide.md` 补 accessibility forwarding 验证章节的
  文档 PR 补丁 + `SUBMIT.md`（**Google CLA**、issue 先行、验证命令、范围错配说明）。
- `contributions/README.md`：三包索引、外部提交提示总表（按时间窗与性价比排序）、
  交互协议确认词、纪律与核实缺口。
- **核实到的关键事实**：agentproto 草案**无专属 GitHub 仓库**，正确渠道是邮件列表
  （`agentproto@ietf.org`；Chairs Leslie Daigle / Orie Steele；作者含 China Mobile 的 Kehan Yao）；
  charter out of scope 明确排除 UI/UX/渲染；ACT Publication Process 五步门槛；
  AndroidWorld `CONTRIBUTING.md` 强制 Google CLA、任务判定为 SQLite/文件状态。
- **公开边界同步**：`scripts/package_repo.py` 白名单新增 `contributions`；`docs/18` 新增 G9 组；
  README Layout 与 Publishing package 段、CHANGELOG、`evidence/EVIDENCE-LEDGER.md` 贡献表同步。
- **状态**：全部为**本地草稿**，未发送、未开 issue、未开 PR、未获任何采纳；外部动作不自动执行。

### 2026-12-14（第四轮）公开边界与仓库打包
- **公开 / 不公开拆分**：公开 = 治理文件 + `aai/` + `benchmark/` + `examples/` + `tests/` +
  `results/*.json` + `site/` + `docs/00`–`14`/`18`/glossary + `drafts/` + `deposits/` + `cluster/` + `.github/` + `scripts/`；
  **硬拦截** = `docs/15`–`17`（简历口径/述职/摸底列表）、`briefings/`（专报）、`evidence/`（证据台账）、缓存与凭据。
  `docs/04`/`06` 仍公开（属发布 SOP 与完成度交底，与组织汇报材料不是一类）。
- **公开 README 变换**：打包脚本自动移除源 README 的「Planning & internal-facing materials」段
  及 Layout 中 `briefings/`、`evidence/`、`docs/15`–`17` 的引用，避免公开仓库出现悬空链接与内部材料痕迹。
- **校验通过**：包内 `aai validate` / 48 单测 / `aai demo` 全绿；JSON 全可解析、Markdown 链接 0 失效；
  黑名单 0 命中；占位符 8 类共 114 处命中为**预期**（M3 前），manifest 已逐文件列明 sha256。
- **DOI 映射**：6 类 deposit（软件 / 技术报告 / 白皮书 / 基准数据集 / 标准提案 / 演示材料）与包内文件一一对应；
  `upload_type` 取值须 M9 提交前按 Zenodo 当前 schema 复核。
- 代码版本不变（0.1.0）；包为**生成产物**，重跑 `python scripts/package_repo.py` 覆盖。

### 2026-12-14（第三轮）终局形态、口径与查漏补缺
- **性质**：`docs/15`/`16` 为**条件式终局推演（as-if）**，假设 S1–S21 与 M1–M21 全部按锚点执行完毕；
  仅用于反向规划与口径设计，**不得直接用于投递或述职**，不进入门户成果集入口、不上传 Zenodo。
- **口径成果**：建立开源语境 → 体制内语境术语对照、角色动词分级（承担/参与/牵头/主导）、
  证据位机制（无证据不结项）、体制内禁止表述九条红线；明确「公开成果集」与「对组织汇报」两套话术不互相复制。
- **以终为始自查**：G1–G13 共 13 项缺口，**本轮已补齐 8 项**、部分补齐 3 项、依赖机构或人工 2 项；
  最大隐性台阶为 **G6 条文级标准文本** 与 **G3 用户实证**（后者无法用文档补）。
- **补齐执行件**：`briefings/` 政策专报骨架（补 G8）、`evidence/` 证据链台账（补 G4/G5/G11）。
- **代码版本纪律不变**：本轮只加文档与骨架，`aai.__version__` / pyproject / CITATION.cff 仍为 `0.1.0`，
  未改动任务集、评分矩阵、规则目录；门户区块编号未变。

### Verified（渠道规则，2026-12-10 联网核实）
- IETF：individual submission 可、RFCXML v3 优先、185 天过期、非档案系列、不得正式引用
- W3C：CG Report 非 W3C Standard / 非 standards track；CLA（draft）/ FSA（final）；Chair 发布
- IEEE SA IC：官方明确「对任何个人开放提案」、individual-based、「anything except standards」
- 国内团标：`www.ttbz.org.cn`，个人可联系注册社团主导/参与，须由社团法人发布

### 2026-12-14 标准体系扫描后的事实校正（见 `docs/12`）
- **IETF 判断修订**：2026-10-08 已成立 **agentproto WG**（含 Use Cases and Requirements 交付物、
  `draft-ietf-agentproto-usecases-requirements-01`），并有 **RFC 9620 §4.18 Accessibility**；
  「独立 I-D 为唯一路径」改为「**优先向 WG 用例草案贡献**」。评测基准本身不在 IETF 范围的判断不变。
- **版本校正**：`ISO/IEC 40500:2025`（WCAG 2.2 第 2 版）替代 40500:2012；`EN 301 549 V4.1.1 (2026-09)`
  对齐 WCAG 2.2 并支撑 EAA；`ISO/IEC 24786:2009` 已撤销。已更新 `docs/01`、`docs/07`、`docs/11`、
  `drafts/ietf/README.md`、README；其余文档待 M17 人工核对。
- **新增人工配合 M15–M18**：agentproto WG 用例贡献 / ITU-T FG-EAI 输入 / 版本号回填 /
  《功能障碍者陪伴型机器人技术要求》参编（须法人单位挂靠），执行方案见 `docs/06` 第 3.5 节。
- **术语**：需求中的「ESTI」按 **ETSI** 检索。

### 2026-12-14（第二轮）标准簇升级与牵头程度评估
- **底座升级**：从「单一基准」升级为**无障碍标准簇**（`docs/13` + `cluster/`）：共享核心层 + 5 扩展轴，
  短期 AX-1 智能体 `active`，中期 AX-2 具身智能 / AX-4 人机交互 / AX-5 安全治理，长期 AX-3 世界模型。
  核心层（`aai/` rubric 权重 / P0 语义 / 4 态判定）保持不可变。
- **IEEE SA 判断修订**：用户指出且经一手来源核实，**个人可发起挂靠 sponsor 的 PAR**
  （英文 PAR → sponsor 技术委员会审核 → NesCom 评审 → SASB 批准；study group ≤6 个月；须查重）。
  `docs/12` 7.1 中「IEEE 正式标准 PAR 个人不能牵头」已修订；`docs/11` 新增 2.4b 节。
- **IETF 128 BoF 评估结论**：现在**不独立牵头**（2027-01-12 提案截止、与 agentproto WG 重叠、
  BoF 非成立 WG 必需步骤），改走 M15 用例贡献 + M20 `iesg@ietf.org` 提前沟通，设 4 条再评估门（M21）。
- **新增人工配合 M19–M21**：IEEE PAR / IESG 提前沟通 / IETF 128 BoF 再评估；执行方案见 `docs/06` 3.6 节。
- **整体执行步骤**：`docs/14` 第四节 S1–S21 总表，最短关键路径 S6→S7→S8→S9→S10→S11。
- 以上新增素材均为**本地草稿/预研卡**：未提交、未发布、未获任何批准或官方编号。

### 状态与纪律
- 以上全部为**本地草稿/元数据**：未提交、未发布、未取得任何 DOI 或官方编号。
- I-D ≠ IETF 标准；CG Report ≠ W3C 标准；IC 白皮书 ≠ IEEE 标准；团标 ≠ 国家标准；
  Zenodo / arXiv / Pages 无同行评审。
- PWI 27081 与 GB/Z 242—2026 无相关条款这一事实未核实前，所有渠道材料保留占位。
- 新增人工配合事项 **M9–M14**（多 DOI / 团标 / W3C CG / IEEE IC / IETF I-D / 生态取信），
  执行方案见 `docs/06` 第 3.4 节。

## [0.1.0] - 2026-12-10

First public pre-research baseline. Target: ISO/IEC JTC 1/SC 35 preliminary
work on accessible agentic interaction for persons with visual impairments.

### Added — AAI-Bench
- 7 interaction scenarios / **14 tasks** / **81 machine-checkable assertions**
  (**38 P0**) in `benchmark/tasks/`.
- draft-07 JSON Schemas for tasks and results (`benchmark/schema/`).
- Versioned golden traces and ability flags embedded in each task.
- 8-dimension scoring rubric (weights sum to 1.0) with severity weighting
  (`P0=3.0 / P1=2.0 / P2=1.0`), weight re-normalisation for sparse
  dimensions, and a **P0 hard gate**.
- Pluggable adapter protocol plus three offline mock profiles
  (`good` / `degraded` / `hostile`) demonstrating benchmark discrimination.

### Added — AAI-Check
- 23 rules (`AAI-R001`–`AAI-R023`) mapped to WCAG 2.2 success criteria,
  WAI-ARIA, EN 301 549, ISO 9241-171, ISO/IEC 30071-1, ISO/IEC PWI 27081 and
  the human-agent collaboration / accessibility sub-clauses of GB/Z 242
  (**verified 2026-12-15: no accessibility clauses**).
- Four-state findings (`PASS` / `WARN` / `FAIL` / `NOT_ASSESSED`); missing
  evidence is never a silent pass; coverage < 100% blocks a conformance claim.
- Compliant and non-compliant example manifests in `examples/`.

### Added — CLI, reports and portfolio
- `aai validate | run | check | report | demo` CLI, stdlib only.
- Markdown / JSON / self-contained HTML reports; single-file portal at
  `site/index.html` (no external assets).
- Machine-readable `results/SUMMARY.json` as the single source of truth for
  completion status.
- `CITATION.cff`, `.zenodo.json`, dual licence, contributing / conduct /
  security / changelog documents, CI workflow and issue templates.
- Publication playbook (`docs/04`) and SC 35 contribution template (`docs/05`).

### Verification
- `python -m aai validate` → 14 tasks, 81 assertions, 38 P0.
- `python -m unittest discover -s tests -v` → **48 tests, all passing**.
- `python -m aai demo` → good 100.00 / degraded 27.77 / hostile 14.69;
  compliance good `CONFORMANT_SELF_DECLARED` (100.0, 100% coverage),
  bad `NOT_CONFORMANT` (0.0, 8 P0 failures).

### Known limitations
- Golden traces are a preliminary baseline; **no user study** with visually
  impaired participants has been conducted.
- `good=100` is a reference ceiling, not a score for any real agent.
- Compliance outputs are **self-assessments**, not certification.
- `ISO/IEC PWI 27081` identifier/stage and all `GB/Z 242` clause numbers
  require human verification before external citation.
- `max_seconds` is declarative only; no real timeout enforcement yet.
- No sign-language, tactile-graphics or multilingual task coverage.
