# 无障碍标准簇 · 轴目录

> 架构规范：[`docs/13-STANDARD-CLUSTER.md`](../docs/13-STANDARD-CLUSTER.md)
> 机器可读事实源：[`axis-registry.json`](axis-registry.json)
> 执行路线：[`docs/14-EXECUTION-ROADMAP.md`](../docs/14-EXECUTION-ROADMAP.md)

## 目录结构

```
cluster/
├── README.md                 本文件
├── axis-registry.json        簇注册表（唯一机器可读事实源）
└── axes/
    ├── agent.md                  AX-1 智能体（active）
    ├── embodied.md               AX-2 具身智能（staged）
    ├── world-model.md            AX-3 世界模型（planned）
    ├── hci.md                    AX-4 人机交互（staged，横切）
    └── safety-governance.md     AX-5 安全治理（staged，横切）
```

## 状态含义

| `status` | 含义 | 可否对外声称「已交付」 |
| --- | --- | --- |
| `active` | 通过 `docs/13` 第六节全部激活判据 | 可以（当前仅 AX-1） |
| `staged` | 已有轴卡与标准锚点，任务集/规则待补 | **不可**，只能说「预研方向卡」 |
| `planned` | 仅登记窗口期与依赖 | **不可** |

## 轴卡统一格式

每张轴卡包含：范围与非目标 → 标准锚点（分**已发布 / 在研 / 预研 / 社区**四类）→
任务集草案 → 规则草案 → 空白 → 激活判据自查 → 人工配合事项编号。

## 新增轴的流程

按 `docs/13` 第五节 8 步执行；核心层（`aai/` 的 rubric 权重、P0 语义、4 态判定）**不得修改**。
新增轴只需：注册表加一项 → 写轴卡 → `benchmark/tasks/<axis>/` 加任务集 →
必要时追加 `aai/checker.py::RULES` 与三态单测 → 更新 `docs/01/03/glossary` → 重跑 `aai demo` → 升版本。

## 纪律

- 轴卡引用的标准号须区分状态；未核实项写「已核实无条款（国内空白）」/「未核实到」，禁止编造。
- 轴状态只描述**本开源参考簇**，不代表任何外部标准组织的项目状态。
- `active` 不等于「符合标准」；全部输出为**声明式自评**，无认证含义。
