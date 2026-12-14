# Zenodo 多 DOI 归档策略

> 目标：把「软件 / 技术报告 / 白皮书 / 基准数据集 / 标准提案 / 演示材料」拆成
> **可独立引用的对象**，而不是只发一个总链接。标准贡献与产业合作中，
> 第三方可以只引用数据集而不引用白皮书，这比一个仓库链接专业得多。

---

## 1. 六类 deposit

| 文件 | 对象 | `upload_type` | 建议 `publication_type` | 对应本项目文件 |
| --- | --- | --- | --- | --- |
| `.zenodo.json`（仓库根） | 软件 | `software` | — | `aai/`、`benchmark/`、`tests/` |
| `zenodo-technical-report.json` | 技术报告 | `publication` | `report` | `docs/07-TECHNICAL-REPORT.md` |
| `zenodo-whitepaper.json` | 白皮书 | `publication` | `report` | `docs/08-WHITEPAPER.md` |
| `zenodo-benchmark-dataset.json` | 基准数据集 | `dataset` | — | `benchmark/tasks/`、`examples/`、`results/` |
| `zenodo-standard-proposal.json` | 标准提案骨架 | `publication` | `report` | `docs/09`、`docs/10`、`drafts/` |
| `zenodo-presentation.json` | 演示材料 | `presentation` | — | `site/index.html`（可导出 PDF 后上传） |

> ⚠️ **提交前须复核**：`upload_type` / `publication_type` 的合法取值以
> Zenodo 当前表单与 API schema 为准；本目录文件是**待提交元数据草案**，
> 不是已发布记录，也不代表任何 DOI 已生成。

## 2. 版本与 DOI 机制

| 概念 | 说明 |
| --- | --- |
| Version DOI | 每个具体版本一个 DOI，内容不可变，适合正式引用 |
| Concept DOI | 指向「最新版」的父 DOI，适合放在 README 与门户页脚 |
| 回填位置 | `CITATION.cff` 的 `doi`、`site/index.html` 引用块、README、简历、ORCID works |

**规则**：每次升版本（见 `docs/10` 第五节）→ 打 Git tag → 生成 Release →
Zenodo 自动产生新 version DOI → 回填。旧 DOI **保留**，不要删除或覆盖。


## 3. 与其他渠道的版本对应关系

| 渠道 | 应引用哪个 DOI |
| --- | --- |
| 团标立项申请书 | 基准体系 + 技术报告 DOI |
| W3C CG Report | 技术报告 + 基准数据集 DOI |
| IEEE SA IC 白皮书 | 白皮书 DOI |
| ISO/IEC NWIP / SC35 输入 | 技术报告 + 标准提案 DOI |
| IETF I-D | 技术报告 DOI（仅作 companion reference） |

> 跨渠道投稿时须注明「本内容对应仓库 `v0.1.0` / 上述 DOI 版本」，保证可追溯。
