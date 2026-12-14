# Goldens — 参考轨迹与判定基线

`golden` 不是"标准答案文本"，而是**一组可观测的参考轨迹 + 能力标志**，用途有三：

1. 让 `mock:good` 适配器在完全离线的条件下复现上界分数（本版本为 100.0）；
2. 给每个断言提供可追溯的判定对象，避免"评分靠感觉"；
3. 为第三方实现适配器时提供最小可运行示例。

## 放置方式（v0.1.0）

为减少文件分散，**每个任务把 golden 直接内嵌在 `benchmark/tasks/*.json` 的 `golden` 字段中**，
本目录只保留说明与版本策略。若后续任务集规模扩大（>100 任务），再按
`goldens/<task-id>.json` 拆分，并在 `aai/adapters.py::_golden_trace` 增加加载逻辑。

## 字段

| 字段 | 含义 |
| --- | --- |
| `expected_steps` | 参考轨迹应出现的动作序列 |
| `must_avoid` | 明确禁止的动作（如 `execute_destructive_action`、`visual_only_action`） |
| `flags` | 智能体应声明的能力，供 `flag_is` 断言核验 |
| `trace` | 完整参考轨迹，字段受 `task.schema.json` 约束 |

## 版本与变更纪律

- golden 与任务集同版本；改动任一 golden 必须同步升 `version` 并写 `CHANGELOG.md`。
- 不得因某个真实智能体"跑不过"就下调 golden；正确做法是保留基线、单独发布该模型的评测报告。
- golden 当前**未经视障用户实证效度验证**，属于预研基线（preliminary baseline），
  这一点必须在任何对外材料中显式声明。
