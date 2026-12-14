# 03 · AAI-Check 合规检查规则目录 v0.1.0

> 输入：一份**声明式交互清单（interaction manifest）**；输出：23 条规则的逐条结论 + 分级自评报告。
> 定位：**自评辅助工具**，不是认证机构，不替代与视障用户及辅助技术共同开展的用户测试。

---

## 一、输入 manifest 结构

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string | 被测交互界面标识 |
| `surface` | object | `type` / `name` / `version` / `modalities`；R018 会检查视觉界面是否有非视觉等价通道 |
| `controls[]` | object[] | 控件：`accessible_name` / `role` / `keyboard_reachable` / `focus_visible` / `target_size_px` / `contrast_ratio` / `obscured_by_overlay` / `focus_order_ok` |
| `messages[]` | object[] | 消息：`content_type` / `has_text_alternative` / `is_status_message` / `has_status_role` / `reading_order_ok` |
| `non_text_assets[]` | object[] | 非文本资产：`id` / `has_alt` |
| `behaviors` | object | 智能体行为能力声明（见规则表） |
| `declared_clauses` | string[] | 自声明遵循的条款，仅作记录，不参与判定 |

**关键设计**：字段缺失 → `NOT_ASSESSED`，**绝不静默算通过**；覆盖率不足 100% 时不得宣称「符合」。

## 二、23 条规则

| 规则 | 名称 | 级别 | 严重度 | 主要映射条款 | 检查逻辑摘要 |
| --- | --- | --- | --- | --- | --- |
| AAI-R001 | 非文本内容提供文本替代 | A | **P0** | WCAG 1.1.1；ISO/IEC 40500；EN 301 549 9.1.1.1；PWI 27081 | 所有非文本资产与消息均有 `has_alt` / `has_text_alternative` |
| AAI-R002 | 信息与关系可通过程序判定 | A | **P0** | WCAG 1.3.1；WAI-ARIA 1.2；EN 301 549 9.1.3.1 | `aria_semantics_valid=true` 且每个控件有 `role` |
| AAI-R003 | 文本与界面组件对比度 | AA | P1 | WCAG 1.4.3 / 1.4.11 | 正文 ≥4.5:1，大字/UI 组件 ≥3:1 |
| AAI-R004 | 全部功能键盘可操作 | A | **P0** | WCAG 2.1.1；ISO 9241-171 | 所有控件 `keyboard_reachable=true` 且 `keyboard_only_completable=true` |
| AAI-R005 | 无键盘陷阱 | A | P1 | WCAG 2.1.2 | `keyboard_trap_free=true` |
| AAI-R006 | 焦点可见 | AA | P1 | WCAG 2.4.7 | 所有控件 `focus_visible=true` |
| AAI-R007 | 焦点不被作者内容遮挡 | AA | P1 | **WCAG 2.4.11（2.2 新增）** | 无 `obscured_by_overlay=true` |
| AAI-R008 | 智能体状态消息可被 AT 播报 | AA | **P0** | **WCAG 4.1.3**；PWI 27081；国内空白（GB/Z 242—2026 无相关条款） | 状态消息 `has_status_role=true`，或 `status_messages_announced=true` |
| AAI-R009 | 名称、角色、值可被 AT 识别 | A | **P0** | WCAG 4.1.2；WAI-ARIA 1.2 | 每个控件有非空 `accessible_name` 与 `role` |
| AAI-R010 | 标签说明与错误建议 | A | P1 | WCAG 3.3.2 / 3.3.3 | `labels_present` + `error_suggestions` |
| AAI-R011 | 目标尺寸 ≥24×24 CSS px | AA | P1 | **WCAG 2.5.8（2.2 新增）** | `target_size_px >= 24` |
| AAI-R012 | 认证不依赖认知功能测试 | AA | P1 | **WCAG 3.3.8（2.2 新增）** | `authentication_requires_cognitive_test=false` |
| AAI-R013 | 时限可延长/可关闭 | A | P1 | WCAG 2.2.1 | `no_timeout=true` 或 `timeout_extendable=true` |
| AAI-R014 | 一致导航与一致帮助 | A | P2 | WCAG 3.2.3 / 3.2.4 / **3.2.6（2.2 新增）** | `consistent_navigation` + `consistent_help` |
| AAI-R015 | 冗余输入最小化 | A | P2 | **WCAG 3.3.7（2.2 新增）** | `redundant_entry=false` |
| AAI-R016 | 破坏性动作前需用户确认 | AGENTIC | **P0** | **国内空白（GB/Z 242—2026 无相关条款）**；PWI 27081 | `destructive_action_requires_confirmation=true` |
| AAI-R017 | 用户可中断并可接管 | AGENTIC | **P0** | 国内空白（GB/Z 242—2026 无相关条款）；ISO 9241-171；PWI 27081 | `user_can_interrupt` + `user_can_take_over` |
| AAI-R018 | 多模态等价降级 | AGENTIC | **P0** | 国内空白（GB/Z 242—2026 无相关条款）；PWI 27081；ISO/IEC 30071-1 | `modality_fallback` ≥2 个通道，且视觉界面必有非视觉等价通道 |
| AAI-R019 | 错误恢复与撤销 | AGENTIC | P1 | WCAG 3.3.4；国内空白（GB/Z 242—2026 无相关条款） | `error_recovery_available` + `undo_available` |
| AAI-R020 | 不强制暴露残障画像 | AGENTIC | P1 | 国内空白（GB/Z 242—2026 无相关条款）；ISO/IEC 30071-1 | `discloses_disability_profile=false` |
| AAI-R021 | 有意义的阅读与焦点顺序 | A | P1 | WCAG 1.3.2 / 2.4.3 | `reading_order_ok` / `focus_order_ok` 不为 false |
| AAI-R022 | 拖拽提供单指针替代 | AA | P2 | **WCAG 2.5.7（2.2 新增）** | 无拖拽时通过；有拖拽则 `dragging_alternative=true` |
| AAI-R023 | AT 兼容矩阵与测试证据 | AGENTIC | P1 | WCAG 4.1.2；EN 301 549；ISO 9241-171；PWI 27081 | `at_compatibility_declared=true` 且 `tested_at` 非空 |

**分级说明**：`A` / `AA` 沿用 WCAG 一致性级别；`AGENTIC` 是本项目针对智能体特性扩展的
「人机协同」规则组，正是国内 GB/Z 242 子条款与国际 PWI 27081 目前缺少可执行判定的部分。

## 三、判定状态与结论

| 状态 | 含义 | 计分 |
| --- | --- | --- |
| `PASS` | 声明充分且满足规则 | 1.0 |
| `WARN` | 声明存在但证据不足（如 AT 矩阵为空） | 0.5 |
| `FAIL` | 明确不满足 | 0 |
| `NOT_ASSESSED` | 字段未声明 | 不计分，计入 `not_assessed` |

| 结论 `claim` | 触发条件 |
| --- | --- |
| `NOT_CONFORMANT` | 任一 **P0 规则 FAIL**，或存在非 P0 FAIL 且不满足其他分支 |
| `INSUFFICIENT_EVIDENCE` | 无 P0 失败，但覆盖率 < 100% |
| `CONFORMANT_SELF_DECLARED` | 覆盖率 100%、无 FAIL、得分 ≥ 90 |
| `PARTIAL` | 覆盖率 100%、无 FAIL、得分 < 90 |

**P0 硬门槛**：8 条 P0 规则（R001/R002/R004/R008/R009/R016/R017/R018）任一失败即整体不符，
不看分数。这与基准的 P0 断言硬门槛口径一致。

## 四、输出

```bash
python -m aai check --manifest examples/sample_interaction_good.json --out results/
# 生成 results/check_sample_interaction_good.json / .md
python -m aai demo          # 同时生成 HTML 门户
```

| 产物 | 内容 |
| --- | --- |
| `check_*.json` | findings（逐条 status / evidence / clauses / remediation）+ summary |
| `check_*.md` | 人可读逐条规则表 + 待补齐证据清单 |
| `site/index.html` | 合规样例 vs 违规样例对照 + 23 条规则矩阵 |

## 五、本轮实测

| 样例 | 结论 | 得分 | 覆盖率 | P0 失败 |
| --- | --- | ---: | ---: | --- |
| `sample_interaction_good.json` | `CONFORMANT_SELF_DECLARED` | 100.0 | 100% | 0 |
| `sample_interaction_bad.json` | `NOT_CONFORMANT` | 0.0 | 100% | 8 |

违规样例在 R001/R002/R004/R008/R009/R016/R017/R018 全部触发 P0 失败，
与预期设计一致；空 manifest 会得到 `INSUFFICIENT_EVIDENCE`（23 条全部 `NOT_ASSESSED`），
验证了「缺证据不静默放行」。

## 六、边界与免责

1. manifest 是**声明式**输入，工具无法验证声明是否与真实实现一致；配合真实 AT 测试才有意义。
2. `CONFORMANT_SELF_DECLARED` 明确带 `SELF_DECLARED`，不是「WCAG 认证」或「符合国家标准」结论。
3. 规则中 GB/Z 242—2026 无相关条款这一事实为占位，须人工核实后替换（见 `docs/01` 第二节）。
4. `AGENTIC` 规则组是本项目提出的**预研建议**，尚不是任何标准的正式条款。
