# 贡献指南 · CONTRIBUTING

欢迎贡献，尤其是**新增无障碍交互场景任务**与**补充标准条款映射**。
本项目由个人开发者维护，所以流程刻意做得轻，但有三条不可让渡的纪律。

## 三条纪律（违反会被打回）

1. **不编造标准编号**。任何无法从公开一手来源核实的条款号，一律写「已核实无条款（国内空白）」。
   已核实的一手来源见 `docs/01` 第一节。
2. **不为了迁就某个模型而下调 golden 或放宽断言**。基线是版本化的；
   真实模型跑不过，就如实发布该模型的评测报告。
3. **不自动执行外部发布动作**。GitHub push / Release / Zenodo 归档 / 标准投稿
   都由维护者人工确认，PR 里不要携带这类操作。

## 开发流程

```bash
python -m aai validate --tasks benchmark/tasks     # 1. 校验任务集
python -m unittest discover -s tests -v           # 2. 全量单测（当前 48 用例）
python -m aai demo                                 # 3. 重跑全部产物与门户
git diff --stat                                   # 4. 检查改动范围
```

四步全绿再提交，并在 `CHANGELOG.md` 追加条目。

## 贡献类型与验收

| 类型 | 改动位置 | 验收判据 |
| --- | --- | --- |
| 新增任务 | `benchmark/tasks/*.json` | `validate` 通过；`mock:good` 全通过；填齐 `clauses` 与 golden；更新任务统计 |
| 新增断言类型 | `aai/runner.py::_check` + `aai/schema.py::CHECK_TYPES` + JSON Schema | 补单测覆盖正常/异常路径；更新 `docs/02` |
| 新增合规规则 | `aai/checker.py::RULES` | 补单测（合规/违规/缺字段三态）；更新 `docs/03` 规则表；严重度需说明理由 |
| 修正标准映射 | `docs/01`、`tasks`、`checker` | **必须给出可核验的一手来源 URL 与核对日期** |
| 文档/门户 | `docs/`、`site/index.html`（由 `aai demo` 生成，勿手改） | 链接可达；不引入过度声称 |
| Bug 修复 | 任意 | 先补一个复现失败的测试，再修复，回归全绿 |

## 提交前 Checklist

- [ ] 没有把 `good=100` 描述成真实模型成绩
- [ ] 没有写「符合 WCAG / 符合 GB/Z 242 / 已认证 / 已完成用户实验」
- [ ] 新增的 GB/Z 条款号已核实，或明确标注「已核实无条款（国内空白）」
- [ ] `results/SUMMARY.json` 已随 `aai demo` 更新
- [ ] `CHANGELOG.md` 已追加
- [ ] 未提交任何真实个人信息、密钥、token

## 署名规则

- 代码贡献：commit 保留真实作者信息，可用 `Co-authored-by:` 标注协作。
- 任务集/规则/标准映射等实质贡献：在 Release notes 与 `CITATION.cff`（若为合著者）中署名。
- 个人开发者请使用 ORCID，避免同名混淆。

## 首次贡献者

从 `good first issue` 开始即可。若你想接真实智能体，先读
`benchmark/adapters/README.md`；adapter 协议只有 `run(task) -> AdapterOutput` 一个方法。

## 行为准则

见 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。安全问题请走 [SECURITY.md](SECURITY.md)，
不要在公开 issue 里贴细节。
