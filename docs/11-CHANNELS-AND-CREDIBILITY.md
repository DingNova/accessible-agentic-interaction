# 11 · 官方渠道评估与生态取信路径

> 本文回答一个问题：**个人开发者如何让这套成果被产业界与标准界「取信」**，
> 而不只是「在 GitHub 上能打开」。
> 所有渠道规则均按官方一手来源核实（见第一节），并明确标注
> **我能直接完成什么 / 必须由人工做什么 / 范围适配风险**。

---

## 〇、结论先行

| 判断 | 内容 |
| --- | --- |
| 最容易拿到官方标识 | **Zenodo 多 DOI**（个人可及、无审核门槛）、**GitHub Pages** |
| 与岗位最对齐、国内最可及 | **全国团体标准立项**（`www.ttbz.org.cn`，个人可联系注册社团主导，有官方编号与公开文本） |
| 国际语境最可及 | **W3C 现有 Community Group 报告**、**IEEE SA Industry Connections 白皮书**（后者明确对任何个人开放提案） |
| **范围适配风险最高** | **IETF Internet-Draft** —— 个人提交门槛最低，但 IETF 处理互联网协议/架构，评测基准本身不在传统范围。**2026-12-14 修订**：IETF 已于 2026-10-08 成立 **agentproto WG**（含 Use Cases and Requirements 交付物），且已有 **RFC 9620 §4.18 Accessibility** 通用条款 → 协议层可访问性考虑具备明确落点，最优路径改为**向 WG 用例草案贡献**（见 `docs/12` 2.5 / 7.2） |
| 最容易犯的错 | 把 I-D / CG Draft / IC 白皮书说成「IETF 标准 / W3C 标准 / IEEE 标准」——三者官方都明确否认 |

**推荐组合（按优先级）**：
`多 DOI 归档` → `国内团标立项` → `加入现有 W3C CG` → `IEEE SA IC 提案` → `SC35 归口转交` → `IETF I-D（谨慎）`

---

## 一、已核实的官方来源（2026-12-10 核对）

| # | 事实 | 一手来源 |
| --- | --- | --- |
| C1 | I-D 通过 Datatracker 提交工具提交，**无需登录亦可提交**（登录后且列为作者可跳过邮箱验证）；优先 RFCXML v3；提交工具用 `xml2rfc` / `id2xml` / `idnits` 校验 | [authors.ietf.org/submitting-your-internet-draft](https://authors.ietf.org/submitting-your-internet-draft) |
| C2 | I-D **185 天后过期**；**不是档案系列**，不得作为正式引用，只能作为 "work in progress"；标题不得暗示标准状态（避免 Standard / Proposed / Recommended 等词）；必须含规定的 verbatim 声明 | [IETF 1id-guidelines](https://www.ietf.org/ietf-ftp/ietf/1id-guidelines.html)、[authors.ietf.org](https://authors.ietf.org/submitting-your-internet-draft) |
| C3 | W3C CG/BG Reports 列表页 `w3.org/community/reports`；报告要求页明确：**不是 W3C Standard、不在 Standards Track**；ReSpec `specStatus = CG-DRAFT`；draft 用 **W3C Community Contributor License Agreement (CLA)**，final 用 **Final Specification Agreement (FSA)**；不得使用 W3C 组织 logo，须用 CG logo；由 Group Chair 发布；final 报告须有英文版且内容快照不变；贡献历史须永久存档 | [w3.org/community/reports](https://www.w3.org/community/reports/)、[Report Requirements](https://www.w3.org/community/reports/reqs) |
| C4 | W3C 现存方向相近的 CG（来自 CG Reports 列表，含 AI Agent Protocol CG、Accessibility at the Edge CG、Accessibility Discoverability Vocabulary for Schema.org CG 等）；**具体组的当前状态、charter 与参与方式需人工复核** | [w3.org/community/reports](https://www.w3.org/community/reports/) |
| C5 | IEEE SA **Industry Connections (IC)** 明确「**对任何个人开放提案**」；提案交 ICCom 审批；支持 **individual-based**（个人以专家身份参与、一票）；可产出 white papers / guides / position papers / **proposals for standards** / workshops；官方引述「participants can do anything **except standards**」，标准须走正式 IEEE SA 流程 | [IEEE SA IC Program](https://standards-qa21.ieee.org/?p=19789)（IEEE SA 官网文章） |
| C6 | 全国团体标准信息平台 `www.ttbz.org.cn`，由国家标准化管理委员会委托**中国标准化研究院**建设；《标准化法》第二十七条确立团体标准自我声明公开制度 | [中国标准化研究院·平台介绍](https://www.cnis.ac.cn/zt/kjzy/kpwz/xkt/202206/t20220610_53375.html)、[团体标准走近我们的生活](https://www.cnis.ac.cn/zt/kjzy/kpwz/202305/t20230524_55341.html) |
| C7 | **个人可参与甚至主导团标**：「相关企事业单位或**个人**可以联系在平台已经注册通过的社会团体…提交立项申请材料，由该社会团体审批通过后，就可以**主导**制定团体标准」；但「**个人用户注册不能发布相关内容**」，必须由具法人资格的学会/协会/商会/联合会/产业技术联盟发布 | 同 C6 |
| C8 | 团标程序：**提案→立项→起草→征求意见→技术审查→编号→发布→复审**；立项需**立项申请书 + 标准初稿**；鼓励填补标准空白、新技术新业态；标准编号形式 `T/XXX …—YYYY` | [江苏省团体标准管理办法](https://amr.nanjing.gov.cn/ztzl/bzhzl/zcfg/202007/P020200709560982492002.pdf)、[某研究会团标管理办法](https://www.ttbz.org.cn/UploadFiles/OrganFile/wm_20221129092734789.PDF) |

> ⚠️ C5 的 IEEE SA 页面为 `standards-qa21.ieee.org` 域名下的 IEEE SA 官方内容页；
> 正式提交入口与最新 ICCom 流程须由人工在 `standards.ieee.org` 复核。

---

## 二、渠道逐项评估

> 「可信度权重」是**本项目基于岗位场景的评估**，不是任何组织的官方评级。

### 2.1 Zenodo 多 DOI（**我能完成 90%**）

| 项 | 内容 |
| --- | --- |
| 官方 URL 形式 | `https://doi.org/10.5281/zenodo.<id>`；`https://zenodo.org/records/<id>` |
| 可获得的标识 | 每份成果独立 DOI + **concept DOI**（指向最新版）+ 版本化归档 |
| 准入门槛 | Zenodo 账号（可用 GitHub 登录）；无同行评审 |
| 个人可及性 | ★★★★★ 立即可做 |
| 审核周期 | 分钟级 |
| 可信度权重 | 中高（可引用、带时间戳、第三方可独立取回；但**无背书**） |
| 我已直接完成 | `deposits/` 下 5 份 deposit 元数据（technical-report / whitepaper / benchmark-dataset / standard-proposal / presentation）+ `.zenodo.json`（software） |
| 需人工 | 登录授权、上传文件、发布、把 DOI 回填到 `CITATION.cff` / 门户 / 简历 |
| 反模式 | 把 Zenodo DOI 说成「同行评审发表」；只发一个总 DOI 而不给各文档独立 DOI |

**多 DOI 策略的价值**：把「软件 / 技术报告 / 白皮书 / 基准数据集 / 标准提案」拆成 5 个可独立引用的对象，
第三方可以只引用基准数据集而不引用白皮书，这在标准贡献与产业合作中比一个总链接专业得多。

### 2.2 全国团体标准（**国内最对齐岗位**）

| 项 | 内容 |
| --- | --- |
| 官方 URL | `https://www.ttbz.org.cn/`；立项公告、标准文本、起草单位/起草人名单均可公开检索 |
| 可获得的标识 | 团体标准编号 `T/XXX …—YYYY` + 平台公开文本 + **起草人署名** |
| 准入门槛 | 联系**已注册的社会团体**（法人），按其《团体标准制定程序》提交立项申请书 + 标准初稿；社团组织专家立项论证 |
| 个人可及性 | ★★★★☆ **个人可联系社团主导或参与**，但不能自行在平台发布 |
| 周期 | 提案→立项→起草→征求意见→技术审查→编号→发布→复审，通常数月 |
| 可信度权重 | **高**（有官方编号、公开文本、可查起草人、可被国标采信的通道） |
| 我已直接完成 | `docs/09` 中的**团标立项申请书 + 标准初稿大纲**；`docs/10` 基准体系可直接作为标准技术内容底稿 |
| 需人工 | 选定对口的注册社团（如电子信息/人工智能/无障碍相关学会协会）、提交申请、参与起草与答辩 |
| 反模式 | 个人在平台注册后自行发布（官方明确不允许）；把团标说成「国家标准」 |

> **为什么优先级最高**：它同时满足「官方 URL + 官方编号 + 个人署名 + 国内标准体系内 + 填补空白」，
> 且与「电子标准院国际标准岗」的工作内容（标准立项、起草、技术审查）**同一套语言**。

### 2.3 W3C Community Group Report

| 项 | 内容 |
| --- | --- |
| 官方 URL | `https://www.w3.org/community/reports/`（报告列表）；CG 主页 `https://www.w3.org/community/<cg>/` |
| 可获得的标识 | CG Draft / Final Report 官方收录 + 贡献历史存档 |
| 准入门槛 | 报告须由一个 CG 的 **Chair** 发布；新建 CG 需 W3C 账号、提案与支持者并经 W3C 团队批准 |
| 个人可及性 | ★★★☆☆ **加入现存相近 CG 远比新建可及**（见 C4） |
| 周期 | 数周至数月（取决于 CG 节奏与 CLA/FSA 签署） |
| 可信度权重 | 中高（W3C 域名收录、流程规范）；**但不是 W3C 标准** |
| 我已直接完成 | `drafts/w3c/cg-report-draft.md`：含 CG-DRAFT boilerplate、CLA 版权声明、非标准声明、ReSpec 配置说明 |
| 需人工 | 核实 C4 中相关 CG 的当前状态 → 加入 → 签署 CLA → 由 Chair 发布 |
| 反模式 | 使用 W3C 组织 logo；写「W3C 标准 / W3C Recommendation」；未签 CLA 就发布 final report |

### 2.4 IEEE SA Industry Connections

| 项 | 内容 |
| --- | --- |
| 官方 URL | `https://standards.ieee.org/`（IC program / IC activity 页面） |
| 可获得的标识 | IEEE SA 收录的 IC 白皮书 / position paper / 标准提案；活动页面与参与名单 |
| 准入门槛 | 向 **ICCom** 提交 activity proposal；可 **individual-based**（个人专家身份，一票） |
| 个人可及性 | ★★★★☆ 官方明确「open to anyone to submit a proposal」 |
| 周期 | 提案审批 + 活动周期（数月至一年） |
| 可信度权重 | 中高（IEEE SA 品牌 + 产业参与）；**IC 不能制定标准** |
| 我已直接完成 | `drafts/ieee/ic-activity-proposal.md`：activity 目标、deliverables、参与方、与 IEEE SA 现有工作关系、里程碑 |
| 需人工 | 在 `standards.ieee.org` 复核提交入口 → 提交 proposal → 组织支持者 → 推进 deliverable |
| 反模式 | 把 IC 白皮书说成「IEEE 标准」；忽略官方「anything except standards」的边界 |

### 2.4b IEEE SA PAR（正式标准项目路径，2026-12-14 修订新增）

> 用户指出并经一手来源核实：**个人可以发起挂靠 sponsor 的 PAR**，此前把「IEEE 正式标准 PAR」列为
> 「个人不能牵头」的判断已修订。与 IC activity 是**两条不同路径**：PAR = 正式标准项目；IC = 孵化，不制定标准。

| 项 | 内容 |
| --- | --- |
| 官方标识 | PAR 在 IEEE SA 网站公开可查；批准后为正式标准项目 |
| 准入（已核实） | 提交人准备**英文 PAR** → **必须找到 sponsor 标准技术委员会**做技术审核（可直接邮件委员会主席或经 IEEE 中国代表处辅助）→ **NesCom 评审 → SASB 批准**；通过 myProject 提交；提交前须查重；按 NesCom 日历；study group ≤6 个月 |
| 个人可及性 | ★★★☆☆ **可发起，但不可独立完成**（依赖 sponsor 与 SASB） |
| 一手来源 | [cn.ieee.org 立项步骤简介 2026](https://cn.ieee.org/wp-content/uploads/IEEE%E6%A0%87%E5%87%86%E7%AB%8B%E9%A1%B9%E6%AD%A5%E9%AA%A4%E7%AE%80%E4%BB%8B2026.pdf)、[IEEE-SA PAR Process](https://mentor.ieee.org/etools_documentation/dcn/11/etools_documentation-11-0008-01-MYPR-nescom-par-submittal.pdf) |
| 我已直接完成 | `drafts/ieee/par-request-skeleton.md`（英文 PAR 要素骨架、查重表、sponsor 待核提示、随附素材） |
| 需人工 | **M19**：核实 sponsor 委员会名称/主席、查重、组 study group、英文提交、跟进评审 |
| 决策 | ✅ 做，排**中期**（先 IC 提案热身 → 找 sponsor → PAR），见 `docs/14` 2.2 |
| 反模式 | 把 PAR 骨架写成「IEEE 标准已立项」；编造 sponsor 名称或 NesCom 日期；用中文提交；与 IC26-012/P7022 重复 |

### 2.5 IETF Internet-Draft（**门槛最低；范围判断 2026-12-14 已修订**）

| 项 | 内容 |
| --- | --- |
| 官方 URL 形式 | `https://www.ietf.org/archive/id/draft-<author>-<topic>-00.txt`；`https://datatracker.ietf.org/doc/draft-<author>-<topic>-00/` |
| 可获得的标识 | I-D 编号 + Datatracker 页面 + 永久 Archive（过期后仍在档案中） |
| 准入门槛 | Datatracker 提交工具，RFCXML v3（或 plaintext）；个人 individual submission 无需 WG 采纳 |
| 个人可及性 | ★★★★★ 最容易发布 |
| 周期 | 即时；**185 天过期** |
| 范围适配风险 | ⚠️ **中高（修订）**。评测基准本身仍不在 IETF 范围；但 **agentproto WG（2026-10-08 chartered，含 `draft-ietf-agentproto-usecases-requirements-01`, 2026-12-08）** 与 **RFC 9620 §4.18 Accessibility** 使「协议层可访问性考虑」具备明确落点；独立 accessibility BCP 仍未核实到 |
| 必需的改编 | 把主题重写为**协议层可访问性要求**：智能体交互消息的状态播报字段、通道降级协商、可访问性元数据格式（见 `drafts/ietf/`） |
| 可信度权重 | 中（官方域名）；**不是标准、不是档案系列、不得正式引用** |
| 我已直接完成 | `drafts/ietf/draft-aai-agent-accessibility-00.md`：已按 C2 加 verbatim 声明、避免标题暗示标准状态、主题改写为协议层 |
| 需人工 | 判断范围是否值得投、生成 RFCXML v3、登录 Datatracker 提交、邮箱验证 |
| 反模式 | 在简历写「IETF 标准草案」；把 I-D 当作可正式引用的出版物；忽略 185 天过期 |

> **诚实建议（2026-12-14 修订）**：如果目标是「拿一个官方 URL」，I-D 最快；如果目标是「取信产业/标准界」，
> 团标与 W3C CG 的性价比更高。**新出现的最优入口**是向 **agentproto WG 的 Use Cases and Requirements 草案**
> 贡献无障碍用例/需求（邮件列表 + GitHub PR，天级留痕），比独立投 I-D 更快也更容易被采纳；
> I-D 建议作为**协议层补充**，而非主渠道。详见 `docs/12` 7.2。

### 2.6 辅助渠道（低门槛、弱背书）

| 渠道 | 官方标识 | 可及性 | 我的产出 | 备注 |
| --- | --- | --- | --- | --- |
| GitHub Pages | `https://<user>.github.io/<repo>/` | ★★★★★ | `site/index.html` 已生成 | 无背书，但是所有渠道的落地页 |
| Software Heritage | SWHID（软件永久归档标识） | ★★★★☆ | 建议写入发布 SOP | 第三方可独立验证代码存在；需人工触发 "Save code now" |
| arXiv / OSF Preprints | arXiv ID / OSF DOI | ★★★☆☆ | `docs/07` 技术报告可改投 | arXiv 新作者在某些分类需 endorser；**需人工核实当前规则** |
| ORCID works | 把各 DOI 挂到 ORCID | ★★★★★ | `docs/04` 已列 | 身份链收口，不等于背书 |
| SC 35 / 国内归口 | 提案纳入 / 参与名单 | ★★☆☆☆ | `docs/05` 已备 | 依赖机构渠道，见 M6 |

---

## 三、生态取信阶梯（从「能打开」到「被采用」）

```
L0 本地可复现        python -m aai demo（已达成）
L1 公开 URL          GitHub Pages（人工 M4）
L2 版本化 DOI        Zenodo 多 DOI（人工 M5 + 新增 M9）
L3 第三方独立复现    他人在自己环境跑通并引用（需生态参与）
L4 产业用例 / 接入    真实智能体接 adapter、CI 接入 AAI-Check（人工 M8/M14）
L5 组织级报告        团标发布 / W3C CG Final / IEEE SA IC 白皮书（人工 M10–M12）
L6 国际标准输入      SC35 预研项目技术输入被纳入（人工 M6）
```

> **产业取信的关键不是「发得多」，而是 L3/L4**：一份可被第三方独立复现的失败案例，
> 比十个官方链接更能让产业方相信这套规则是中立且可执行的。
> 因此建议把 `aai check` 做成 CI 可接入的检查（已有 `.github/workflows/ci.yml` 雏形），
> 并公开一份「已知不通过样例 + 修复前后对比」。

## 四、优先级矩阵

| 渠道 | 官方标识 | 个人可及 | 岗位对齐 | 范围风险 | 综合建议 |
| --- | --- | --- | --- | --- | --- |
| 团标立项 | 官方编号 + 公开文本 | 高 | **最高** | 低 | **P0 优先** |
| Zenodo 多 DOI | DOI ×5 | 最高 | 中高 | 无 | **P0 立即做** |
| W3C 现存 CG Report | W3C 域名收录 | 中 | 高 | 低 | P1 |
| IEEE SA IC 白皮书 | IEEE SA 页面 | 高 | 高 | 低 | P1 |
| SC35 归口转交 | 提案纳入 | 低 | 最高 | 低 | P0（依赖机构） |
| IETF individual I-D | IETF 域名 | 最高 | 中 | **高** | P2（谨慎、需改主题） |
| GitHub Pages / SWH / ORCID | 基础标识 | 最高 | 中 | 无 | P0（地基，已备） |

## 五、跨渠道纪律（写进所有对外材料）

1. **不冒称标准身份**：I-D ≠ IETF 标准；CG Report ≠ W3C 标准；IC 白皮书 ≠ IEEE 标准；团标 ≠ 国家标准。
2. **不冒称评审**：Zenodo / arXiv / Pages 均无同行评审，不得写「已发表 / 已通过评审」。
3. **不重复投稿不声明**：同一技术内容投多渠道时，须在每份材料中注明「本内容是 X 版本，亦提交至 Y」及版本对应关系。
4. **先核编号后发布**：PWI 27081 与 GB/Z 242—2026 无相关条款这一事实未核实前，所有渠道的材料都保留占位（见 `docs/01`）。
5. **版本可追溯**：每个渠道的提交版本必须对应一个 Git tag / Zenodo DOI，便于追溯与撤稿。
6. **许可一致**：W3C CG 有 CLA/FSA、IEEE SA 有自身政策、团标有知识产权要求；投稿前须确认与本项目
   「代码 Apache-2.0 / 文档 CC BY 4.0」是否兼容，**必要时人工调整许可或取得贡献者同意**。

## 六、本轮新增交付物索引

| 类别 | 文件 | 对应渠道 |
| --- | --- | --- |
| 技术报告 | `docs/07-TECHNICAL-REPORT.md` | Zenodo(report) / arXiv / 会议 workshop |
| 白皮书 | `docs/08-WHITEPAPER.md` | Zenodo(report) / IEEE SA IC / 产业交流 |
| 标准提案 | `docs/09-STANDARD-PROPOSAL.md` | 团标立项 / ISO NWIP / IEEE IC proposal |
| 基准体系 | `docs/10-BENCHMARK-FRAMEWORK.md` | 团标技术内容 / SC35 技术输入 / W3C CG Report |
| I-D 草稿 | `drafts/ietf/` | IETF Datatracker |
| CG Report 草稿 | `drafts/w3c/` | W3C Community Group |
| IC 提案骨架 | `drafts/ieee/` | IEEE SA ICCom |
| 多 DOI 元数据 | `deposits/` | Zenodo |
| 本文 | `docs/11` | 内部路线图 / 汇报附件 |

## 七、需人工配合事项（新增 M9–M14，详见 `docs/06` 第三节）

| 编号 | 事项 | 优先级 |
| --- | --- | --- |
| M9 | Zenodo 多 DOI 归档（5 份 deposit 发布 + DOI 回填） | P0 |
| M10 | 国内团体标准立项（选社团、提交申请书 + 初稿） | **P0** |
| M11 | W3C 加入现存 CG → 签署 CLA → Chair 发布 CG Report | P1 |
| M12 | IEEE SA IC activity proposal 提交 ICCom | P1 |
| M13 | IETF I-D 范围判断 → RFCXML v3 生成 → Datatracker 提交 | P2 |
| M14 | 生态取信：第三方复现、产业用例接入、CI 检查对外提供 | P1 |
