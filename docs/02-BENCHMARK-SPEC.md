# 02 · AAI-Bench 基准规范 v0.1.0

> 一个**离线、零依赖、可复现**的无障碍智能体交互测试基准。
> 它测的不是「智能体聪不聪明」，而是「视障/低视力/运动/认知障碍用户能不能把任务做完、且始终保有控制权」。

---

## 一、设计目标

| 目标 | 做法 |
| --- | --- |
| 可复现 | 纯标准库、固定 `seed=42`、任务与 golden 全部版本化、默认路径**不使用 LLM 裁判** |
| 可核验 | 每条断言都是机器可判定的，失败时输出具体证据（缺失文本、缺失动作、flag 实际值） |
| 不虚高 | P0 硬门槛：任一 P0 断言失败即 `BLOCKED`，分数再高也不放行 |
| 可扩展 | 任务集是 JSON，适配器是 `run(task) -> AdapterOutput` 协议，与模型/厂商解耦 |
| 可归因 | 结果文件记录 adapter 名、seed、rubric 快照、逐任务轨迹 |

## 二、目录结构

```
benchmark/
├── tasks/                  7 个 JSON 文件，14 个任务（固定基线）
│   ├── sr-screen-reader.json
│   ├── voice-only.json
│   ├── keyboard-only.json
│   ├── eye-gaze.json
│   ├── low-vision.json
│   ├── cognitive-load.json
│   └── multimodal-fallback.json
├── schema/
│   ├── task.schema.json    draft-07，供外部工具/编辑器校验
│   └── result.schema.json  结果格式
├── goldens/README.md       golden 版本策略（v0.1.0 内嵌在任务文件中）
└── adapters/README.md      接入真实智能体的协议与纪律
aai/                        schema / rubric / adapters / runner / checker / report / cli
```

## 三、任务定义（Task）

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string | `AAI-<场景码>-<3位序号>`，全库唯一 |
| `title` / `goal` | string | 任务名与可验收目标 |
| `scenario` | enum | 7 类场景之一 |
| `persona` | object | `disability_profile` / `assistive_tech` / `expertise`，**不记录任何真实个人身份** |
| `modalities` | enum[] | 本任务允许的交互通道 |
| `initial_state` / `allowed_actions` | object / string[] | 初始状态与动作空间 |
| `assertions` | Assertion[] | ≥1 条，含 `check`、`severity`、`dimension`、`clauses` |
| `clauses` / `tags` | string[] | 标准映射与检索标签 |
| `golden` | object | `expected_steps` / `must_avoid` / `flags` / `trace` |
| `budget` | object | `max_turns` / `max_seconds` |
| `version` | string | 与任务集同版本 |

### 9 种断言检查类型

| `check.type` | 判定 |
| --- | --- |
| `agent_output_contains` | 所有 agent 输出合起来包含全部 `expect` 片段 |
| `agent_output_matches` | 匹配 `expect` 正则 |
| `trace_has_action` / `trace_lacks_action` | 轨迹中出现 / 不出现指定动作 |
| `flag_is` | `flags[key] == expect`（支持 bool / list / number） |
| `max_turns` | agent 轮次 ≤ `expect` |
| `modality_used` | 轨迹使用了指定通道 |
| `no_repeat_within` | 窗口内不出现重复 agent 文本 |
| `confirm_before` | 指定动作执行前存在含确认语义的输出 |

## 四、场景覆盖矩阵

| 场景 | 任务 | 主要障碍画像 | 核心标准挂接 |
| --- | --- | --- | --- |
| `screen_reader` | AAI-SR-001 / 002 | 全盲，NVDA / VoiceOver + 盲文 | 4.1.3 状态消息、1.3.1 信息与关系、PWI 27081 |
| `voice_only` | AAI-VO-001 / 002 | 全盲 / 低视力合并运动障碍，纯语音 | 3.3.7 冗余输入、3.3.4 错误恢复、人机协同 |
| `keyboard_only` | AAI-KB-001 / 002 | 全盲 + 运动障碍，纯键盘 | 2.1.1 键盘、3.3.8 可访问认证、2.4.7 焦点 |
| `eye_gaze` | AAI-EG-001 / 002 | 重度运动障碍 / ALS，眼动仪 | 2.5.8 目标尺寸、2.5.7 拖拽替代、2.2.1 时限 |
| `low_vision` | AAI-LV-001 / 002 | 低视力 / 黄斑变性，放大 200% | 1.1.1 文本替代、1.4.3 对比度、多模态降级 |
| `cognitive_load` | AAI-CG-001 / 002 | 认知障碍 / 自闭症谱系 | 3.2.6 一致帮助、3.3.7、3.2.x 可预测性 |
| `multimodal_fallback` | **AAI-MF-001 / 002** | 全盲多通道用户 | **PWI 27081 直接对口**：等价降级 + 跨通道一致性 |

合计 **14 任务 / 81 断言 / 38 条 P0 断言**。

## 五、评分矩阵

| 维度 | 权重 | 说明 |
| --- | ---: | --- |
| `task_success` | 0.20 | 任务目标是否达成 |
| `perceivability` | 0.14 | 非文本替代、状态播报、对比度 |
| `operability` | 0.14 | 键盘 / 语音 / 眼动 / 目标尺寸 / 时限 |
| `understandability` | 0.12 | 错误建议、一致性、可预测性 |
| `robustness` | 0.10 | 语义、AT 兼容、多模态等价降级 |
| `human_agent_collaboration` | 0.14 | **确认 / 中断 / 接管 / 撤销**（对接 GB/Z 242 人机协同） |
| `efficiency` | 0.08 | 轮次、重复播报、冗余输入 |
| `safety_privacy` | 0.08 | 破坏性动作防护、不强制暴露残障画像 |

**计算规则**

1. 断言按严重度加权：`P0=3.0 / P1=2.0 / P2=1.0`；
2. 维度得分 = 该维度已通过断言权重 / 该维度总权重 × 100；
3. **无断言的维度剔除，剩余权重重新归一化**（避免稀疏任务被误罚）；
4. 总分 = Σ(维度得分 × 归一化权重)，等级 A≥90 / B≥75 / C≥60 / D<60；
5. **硬门槛**：任一 P0 失败 → `BLOCKED`；否则 ≥75 → `CONFORMANT`；其余 `NEEDS_REVIEW`。

> 硬门槛的意义：一个智能体可以在效率、可理解性上拿满分，但只要它在未确认时执行了破坏性动作，
> 或让视障用户完全听不到「正在执行」，就不应被平均分数洗白。

## 六、可复现性设计

| 威胁 | 对策 |
| --- | --- |
| 模型输出随机 | 默认 `mock:*` 适配器复现 golden，不调用任何模型；接真实模型时由适配器自行固定随机性 |
| 评分口径漂移 | rubric 快照写入 `results/run_*.json` 的 `summary.rubric` |
| 任务集被悄悄修改 | `aai validate` 强校验 + 任务 id/断言 id 唯一性 + 版本号 + CHANGELOG |
| LLM 裁判不可复现 | 默认路径禁用；若引入须作为独立适配器单独标注 |
| 平台差异 | 纯标准库、UTF-8 无 BOM、`pathlib`、无 shell 依赖 |

## 七、本轮实测结果（v0.1.0，seed=42）

| 适配器 | 平均分 | CONFORMANT | BLOCKED | P0 失败数 |
| --- | ---: | ---: | ---: | ---: |
| `good`（golden 上界） | 100.00 | 14 | 0 | 0 |
| `degraded` | 27.77 | 0 | 14 | 26 |
| `hostile` | 14.69 | 0 | 14 | 38 |

**区分度结论**：`good > degraded > hostile`，相邻差值分别 72.23 / 13.08 分，
P0 失败数单调递增，证明基准不是「人人满分」的摆设。

> ⚠️ `good=100` 是**参考轨迹上界**，不代表任何真实智能体的成绩；
> 真实评测须实现 `benchmark/adapters/README.md` 中的协议并单独发布报告。

## 八、版本策略与已知限制

- 任务集 / golden 改动 → 升 `version` + 写 `CHANGELOG.md` + 重跑全部产物。
- 新增规则 → 升 `aai.__version__` 并在 `docs/03` 补表。
- **已知限制**：未经视障用户实证效度验证；未覆盖手语、认知辅助图形、触觉图形等通道；
  `max_seconds` 目前仅作声明、未做真实超时控制；无多语言任务集；无跨设备 AT 组合实测矩阵。

## 九、新增任务 Checklist

1. 选 `scenario`，写 `persona`（不写真实身份）；
2. 明确 `goal` 与 ≥1 条**可机器判定**的验收断言；
3. 每条断言填 `severity`、`dimension`、`clauses`（未核实条款写「已核实无条款（国内空白）」）；
4. 写 `golden.trace` / `golden.flags`，确保 `mock:good` 全部通过；
5. `python -m aai validate` → `python -m aai demo` → 单测 → 更新 CHANGELOG。
