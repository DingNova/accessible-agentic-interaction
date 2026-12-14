# AndroidWorld 外部提交提示（人工执行）

> **策略**：先做**文档 PR**（范围争议小、CLA 门槛低），**不**先提新 task PR。
> 新 task 与"无障碍交互评测"在 AndroidWorld 里存在实质范围错配，见第四节。

## 一、核实到的入口与硬门槛

| 项 | 值 |
| --- | --- |
| 仓库 | `google-research/android_world`（Public，Apache-2.0，约 1k stars / 208 forks / 18 PR / 46 issues） |
| 声明 | "_This is not an officially supported Google product._" |
| **CLA** | `CONTRIBUTING.md`：**所有贡献必须附 CLA**；入口 https://cla.developers.google.com/ （一般只需签一次，其他 Google 项目签过可复用） |
| Review | "All submissions, including submissions by project members, require review"，经 GitHub PR |
| 社区准则 | Google's Open Source Community Guidelines |
| 添加任务指南 | `docs/tasks_guide.md`（README 的 "Adding new tasks" 指向它） |
| 测试要求 | CONTRIBUTING 未提及；任务指南要求 **manually test the validation logic**，未给出自动测试命令或显式 registry |
| 任务规模 | 116 hand-crafted tasks / 20 apps，随机参数动态实例化 |
| 运行入口 | `python run.py --suite_family=android_world --tasks=<TaskClass>`；`python minimal_task_runner.py --task=<TaskClass>` |
| 关键接口 | `-grpc 8554`（README: "needed communication with accessibility forwarding app"）；`AndroidEnv` 提供 screenshot + `UI elements`；MiniWoB++ 用 native Android widgets |

## 二、执行步骤

1. **签 Google CLA**（若此前未签）：https://cla.developers.google.com/ 。
2. **先开 issue**：说明想在 `docs/tasks_guide.md` 增加 "validation with accessibility
   forwarding / non-visual channels" 一节，明确 **不改 evaluator、不改 success criteria、
   不新增 task**，请维护者确认是否欢迎文档贡献。等回复再动手，避免白做。
3. Fork 仓库 → 建 topic branch → 把
   `tasks-guide-accessibility-section.md` 的正文（**不含本文件的说明与补丁头**）
   作为第 5 节追加到 `docs/tasks_guide.md`，按仓库的 Markdown 风格微调标题层级。
4. 本地核对文档里的命令与现有 README / `tasks_guide.md` 一致（`-grpc 8554`、
   `minimal_task_runner.py`、`run.py --tasks=`、`ui_elements` 访问方式须与当前源码对齐——
   本轮**未核实** `get_state()` 的确切 API，提交前须复核，不要照抄示例函数名）。
5. 提交 PR，PR 描述写明 "Docs only, no evaluator changes"，引用第 2 步的 issue。
6. 记录 PR 与 merge 后的 commit URL，回填 `evidence/EVIDENCE-LEDGER.md`。

> **交互协议**：外部动作不自动执行，按极短确认词推进（「已签 CLA」「已开 issue」「已开 PR」…）。

## 三、验收判据

| 级别 | 判据 |
| --- | --- |
| 最低 | issue 有公开 URL 且维护者给出范围反馈 |
| 目标（被 merge） | 文档 PR 经 review 合并，`docs/tasks_guide.md` 出现新增章节，commit 历史含本人署名 |
| 更高 | 后续按 `docs/tasks_guide.md` 新增一个 `TaskEval` 子类任务并被合并（**本轮不做**） |

## 四、为什么不建议直接提"无障碍任务" PR（范围错配）

- AndroidWorld 的 `is_successful` 判定是**应用数据状态**：SQLite 行
  (`validate_rows_addition_integrity`) 或文件创建 (`file_validators.CreateFile`)。
  它不评估状态播报、破坏性动作确认、中断/接管、多模态等价降级——正是本项目 23 条
  规则的核心。把 14 个 AAI 任务直接倒进去会被判定为不同性质的 benchmark。
- 任务指南未给出显式 registry、自动化测试命令或 PR 政策；`CONTRIBUTING.md`
  也未明确外部新任务 PR 是否欢迎。
- 因此**最小可行贡献单元 = 文档补丁**，锚定在真实存在的 `accessibility forwarding app`
  接口上；如需更进一步，应在 issue 里先谈清楚评测语义，而不是直接写代码。

## 五、纪律

- 不得写「已通过 Google 评审 / 官方支持」；项目明确不是 officially supported Google product。
- 不得把本节说成"AndroidWorld 已支持无障碍评测"——它只描述**验证方法的健康检查**，
  success criteria 不变。
- 示例中的 Python API 名称需与实际源码核对后再提交。
- 本轮未核实：CONTRIBUTING 测试要求、新任务 PR 政策、`docs/tasks_guide.md` 当前正文是否有
  同名章节；提交前逐项复核。
