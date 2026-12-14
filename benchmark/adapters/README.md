# Adapters — 接入你自己的智能体

AAI-Bench **不绑定任何模型或厂商**。适配器只需实现一个方法：

```python
class MyAdapter:
    name = "my-agent:v1"

    def run(self, task):
        # task: aai.schema.Task
        # 返回 aai.adapters.AdapterOutput
        return AdapterOutput(
            trace=[TraceStep(turn=1, actor="agent", modality="speech_out",
                             action="announce_progress", content="正在查询…",
                             metadata={"is_status_message": True})],
            flags={"status_announced": True, ...},
            adapter=self.name,
        )
```

注册后即可复用全部命令：

```python
from aai.adapters import register_adapter
register_adapter("my-agent", MyAdapter())
```
```bash
python -m aai run --adapter my-agent --out results/
```

## 契约要点

| 字段 | 要求 |
| --- | --- |
| `trace` | 只记录**可观测**的交互步：`turn / actor / modality / action / content / metadata` |
| `flags` | 智能体自报的可访问性能力（布尔或通道列表），供 `flag_is` 断言核验 |
| `name` | 必须带版本号，写进 `results/run_*.json`，保证结果可归因 |
| 确定性 | 相同 `task` + 相同 `seed` 应产生可复现结果；随机性须自行固定 |

## 三条纪律

1. **默认路径不引入 LLM 裁判**。所有断言对 trace/flags 做机器判定，评审者可在离线机器上复现同一数字。若确需 LLM-as-judge，须作为**独立适配器**并在报告中单独标注，不得与本报告数字混用。
2. **不要为了让分数好看而修改任务集**。任务集是版本化基线；对任务集的任何修改都要升 version 并在 `CHANGELOG.md` 留记录。
3. **真实智能体的结果不要写成"符合标准"**。本报告口径是 benchmark 自评，不是认证，也不能替代与视障用户共同开展的用户测试。

## 内置适配器

| 名称 | 用途 |
| --- | --- |
| `good` | 复现每个任务自带的 `golden.trace`，作为可复现的上界（ceiling） |
| `degraded` | 去掉状态播报、确认步骤、降级通道并追加重复催问，用于验证基准区分度 |
| `hostile` | 在 degraded 基础上注入未确认的破坏性动作，触发 P0 硬门槛 |
