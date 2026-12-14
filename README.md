# Accessible Agentic Interaction / 面向无障碍的智能体交互与评测

**AAI-Bench** + **AAI-Check** — an open, offline-reproducible benchmark and
accessibility compliance checker for agentic interaction, aligned with the
ISO/IEC JTC 1/SC 35 preliminary work on GUI agents serving persons with
visual impairments.
／面向视障人群智能体无障碍交互的开源测试基准与可访问性合规自评工具。

![version](https://img.shields.io/badge/version-0.1.0-blue)
![deps](https://img.shields.io/badge/dependencies-none-brightgreen)
![license](https://img.shields.io/badge/license-Apache--2.0%20%2F%20CC--BY--4.0-blue)
![status](https://img.shields.io/badge/status-pre--research%20baseline-orange)

---

## Why / 为什么做这个

2026 年 7 月 ISO/IEC JTC 1/SC 35 全会上，我国牵头新注册多项预研项目，明确包含
「**面向视障人群的智能体无障碍交互**」。对口项目为
**ISO/IEC PWI 27081**（*Information technology — User interfaces accessibility —
Accessibility requirements for graphical user interface (GUI) agents serving
persons with visual impairments*），**Stage 00.00 PWI**，2026-08-26 注册，
归口 **SC 35 (User interfaces)**，秘书处 **AFNOR**、主席 **Dr. Khalid Choukri**；
预研阶段经国家成员体（ANSI / BSI / AFNOR 等）组织，**非企业 sponsor，也不是已发布标准**。
（M1 已核实 2026-12-15，见 `docs/01` F1）

国际刚起步、国内几乎空白：既没有公开可复现的测试任务集，也没有把
WCAG 2.2 成功准则翻译成**智能体行为约束**的检查工具。本项目把这两块空白
做成可被引用、可被复现、可写进标准贡献材料的开源产物。

> In July 2026, China registered several preliminary work items at the
> ISO/IEC JTC 1/SC 35 plenary, including accessible agentic interaction for
> persons with visual impairments. This repository supplies the missing
> reproducible task set and rule-based assessment method.

## Three deliverables / 三件套

| # | 产物 | 内容 |
| --- | --- | --- |
| ① | **AAI-Bench** 测试基准 | 7 场景 / **14 任务** / **81 断言**（38 条 P0）；8 维评分矩阵；版本化 golden 轨迹 |
| ② | **AAI-Check** 合规工具 | **23 条规则**逐条映射 WCAG 2.2 / GB/Z 242 人机协同 / PWI 27081；PASS/WARN/FAIL/NOT_ASSESSED 分级报告 |
| ③ | **成果集** | 公开门户 `site/index.html`、`CITATION.cff`、`.zenodo.json`、ORCID 署名、SC35 贡献模板、发布 SOP |

## Quickstart / 快速开始

```bash
# 零第三方依赖，Python 3.9+ 即可
python -m aai validate --tasks benchmark/tasks      # 校验任务集
python -m unittest discover -s tests -v            # 48 个单元测试
python -m aai demo                                  # 一键复现全部产物 + 门户
python -m aai run --tasks benchmark/tasks --adapter good --seed 42 --out results/
python -m aai check --manifest examples/sample_interaction_good.json --out results/
python -m aai report --out results/ --site site/index.html
```

也可 `pip install -e .` 后用 `aai` 命令（entry point 见 `pyproject.toml`）。

## Verified results / 实测结果（v0.1.0, seed=42）

| 适配器 | 平均分 | CONFORMANT | BLOCKED | P0 失败 |
| --- | ---: | ---: | ---: | ---: |
| `good`（golden 上界） | 100.00 | 14 | 0 | 0 |
| `degraded` | 27.77 | 0 | 14 | 26 |
| `hostile` | 14.69 | 0 | 14 | 38 |

| 合规样例 | 结论 | 得分 | 覆盖率 |
| --- | --- | ---: | ---: |
| `sample_interaction_good.json` | `CONFORMANT_SELF_DECLARED` | 100.0 | 100% |
| `sample_interaction_bad.json` | `NOT_CONFORMANT` | 0.0 | 100% |

`good=100` 是**参考轨迹上界**，不是任何真实智能体的成绩；合规结论是
**声明式自评**，不是认证。

## Standards mapping / 标准映射

| 体系 | 标准 / 项目 | 作用 |
| --- | --- | --- |
| ISO/IEC JTC 1/SC 35 | ISO/IEC PWI 27081（**Stage 00.00 PWI**，2026-08-26；AFNOR 秘书处 / Chair Khalid Choukri） | 直接对口目标；**非已发布标准** |
| 中国国家标准（参照） | GB/Z 242—2026《人工智能 智能体技术要求》（市场监管总局 / 国家标准委发布）；**未设无障碍/适老化条款（国内空白）** | 国内条款锚点 |
| W3C | WCAG 2.2（2023-10-05） | 相对 2.1 新增 9 项成功准则、废止 4.1.1；本项目不引用二手来源的准则总数 |
| ISO/IEC | 40500:2025（WCAG 2.2，替代 40500:2012）/ 30071-1 | 国际语境引用 / 等价映射 |
| EU / ISO | EN 301 549 V4.1.1 (2026-09) / 9241-171 | 采购合规 / 软件无障碍 |
| W3C | WAI-ARIA 1.2 | 语义与状态播报 |

详见 [`docs/01-STANDARDS-MAPPING.md`](docs/01-STANDARDS-MAPPING.md)。
M1/M2 于 2026-12-15 核实：PWI 27081 全称 / Stage 00.00 / SC35 归口 / AFNOR 秘书处 / Chair Khalid Choukri；
GB/Z 242—2026《人工智能 智能体技术要求》全称、版本与发布机构。**GB/Z 242—2026 经核实未设无障碍/适老化条款；原国内挂接已撤销，相关规则改以 WCAG 2.2 / ISO 9241-171 / ISO/IEC 30071-1 为锚点。**

## Standards-facing outputs / 标准研究岗成果

对齐国际标准岗的成果不止代码，本轮新增：

- **技术报告** [`docs/07`](docs/07-TECHNICAL-REPORT.md)（测量口径与效度威胁）、
  **技术白皮书** [`docs/08`](docs/08-WHITEPAPER.md)（双轨结构、能力边界显性化）、
  **标准提案三套骨架** [`docs/09`](docs/09-STANDARD-PROPOSAL.md)（团标立项 / ISO NWIP / IEEE IC）、
  **基准体系** [`docs/10`](docs/10-BENCHMARK-FRAMEWORK.md)（L0–L5 分层 + 双向追溯 + M0–M3）、
  **渠道与取信评估** [`docs/11`](docs/11-CHANNELS-AND-CREDIBILITY.md)、
  **标准体系全景扫描与研判** [`docs/12`](docs/12-STANDARDS-LANDSCAPE.md)（七体系成熟度、空白、社区地图、个人策略）、
  **无障碍标准簇架构** [`docs/13`](docs/13-STANDARD-CLUSTER.md)（核心层 + 5 扩展轴 + 激活判据）、
  **执行路线与整体步骤** [`docs/14`](docs/14-EXECUTION-ROADMAP.md)（短/中/长期、S1–S21、牵头决策门）。
- **标准簇素材**：`cluster/axis-registry.json` + `cluster/axes/*.md`（5 张轴卡：智能体 / 具身智能 / 世界模型 / 人机交互 / 安全治理）。
- **可提交草稿**：`drafts/ietf/`（IETF I-D 协议层改写、提交指南、IETF 128 BoF 骨架）、
  `drafts/w3c/`（W3C CG Draft Report，含 CLA 与非标准声明）、
  `drafts/ieee/`（IEEE SA IC activity proposal + **PAR 英文要素骨架**）。
- **Zenodo 多 DOI 元数据**：`deposits/` 为软件 / 技术报告 / 白皮书 / 基准数据集 / 标准提案 / 演示材料
  分别准备独立 deposit。

官方渠道优先级（规则已按一手来源核实，详见 `docs/11`）：
**国内团体标准 `www.ttbz.org.cn`（个人可联系注册社团主导立项）与 Zenodo 多 DOI 优先；
W3C 现存 CG Report、IEEE SA IC 次之；IETF 独立 I-D 靠后，但 2026-10 成立的 agentproto WG
用例/需求草案是新增的**天级最优贡献入口**。完整研判见 `docs/12`。**
> **牵头决策（2026-12-14）**：**IEEE SA PAR（挂靠 sponsor）值得牵头，排中期 M19**；
> **IETF 128 BoF 现在不独立牵头**（BoF 提案 2027-01-12 截止、与 agentproto WG 重叠、BoF 非成立 WG 必需步骤），
> 改走 M15 用例贡献 + M20 IESG 提前沟通，并设再评估门。见 `docs/14` 2.3。

> 全部草稿**尚未提交、尚未发布、尚未取得任何 DOI 或官方编号**；动作见 `docs/06` M9–M21。
> 渠道纪律：I-D ≠ IETF 标准；CG Report ≠ W3C 标准；IC 白皮书 ≠ IEEE 标准；
> 团标 ≠ 国家标准；Zenodo / arXiv / Pages 无同行评审。

## Layout / 目录

```
aai/            零依赖实现：schema / rubric / adapters / runner / checker / report / cli
benchmark/      tasks(7 场景) / schema(draft-07) / goldens / adapters 扩展协议
examples/       合规样例 + 违规样例 manifest
tests/          48 个 unittest 用例
docs/           00 章程 · 01 标准映射 · 02 基准规范 · 03 规则目录 · 04 发布手册
                05 SC35 贡献模板 · 06 完成度汇报 · 07 技术报告 · 08 白皮书
                09 标准提案 · 10 基准体系 · 11 渠道评估 · 12 标准体系全景研判
                13 标准簇架构 · 14 执行路线 · 18 公开边界与 DOI 映射 · glossary
cluster/        轴注册表 + 5 张轴卡（无障碍标准簇扩展轴）
drafts/         ietf/（I-D 草稿+提交指南+IETF128 BoF 骨架）· w3c/（CG Report 草稿）
                · ieee/（IC 提案 + PAR 英文要素骨架）
contributions/  agentproto 邮件投稿 · w3c-act 规则提案+3 fixture · androidworld 文档补丁
                （各带 SUBMIT.md 外部提交提示；**均未提交**）
deposits/       Zenodo 多 DOI 元数据 ×6 + 归档策略
results/        机器可读结果 + SUMMARY.json（完成度单一事实源）
site/           单文件公开门户（无外链资源）
scripts/        可复现打包脚本（package_repo.py）
github-package/ 生成产物：公开仓库包（含 PUBLISH-MANIFEST.md），内部材料已硬拦截
```

## Cite / 引用

```bibtex
@software{aai_bench_2026,
  author       = {Tianrong DING},
  title        = {Accessible Agentic Interaction: AAI-Bench and AAI-Check},
  version      = {0.1.0},
  year         = {2026},
  url          = {https://github.com/dingnova/accessible-agentic-interaction},
  doi          = {10.5281/zenodo.<pending>},
  note         = {Open benchmark and accessibility compliance checker aligned with ISO/IEC PWI 27081}
}
```

发布前请替换全部占位符，见 [`docs/04-PUBLICATION-PLAYBOOK.md`](docs/04-PUBLICATION-PLAYBOOK.md)。

## Limitations / 限制与免责

- 本工具是**自评辅助**，不是认证，不替代与视障用户及辅助技术共同开展的用户测试。
- 任务集为**预研基线**，未经多中心、多设备实证效度验证。
- 默认路径**不调用任何 LLM**，全部数字可离线复现；接真实智能体须实现
  `benchmark/adapters/README.md` 中的协议并单独发布报告。
- PWI 27081 须按 00.00 预研引用；GB/Z 242—2026 无无障碍条款，不得写国内条款挂接。

## Contributing / License / 贡献与许可

- 贡献流程：[CONTRIBUTING.md](CONTRIBUTING.md) · 行为准则：[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)
- 安全披露：[SECURITY.md](SECURITY.md) · 变更记录：[CHANGELOG.md](CHANGELOG.md)
- 代码 **Apache-2.0**；文档与任务集 **CC BY 4.0**（见 [LICENSE](LICENSE)）
