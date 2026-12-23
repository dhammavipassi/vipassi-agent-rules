# 模块选择与冲突矩阵

## 真相源

模块唯一真源：`~/Github_projects/Skill-Studio/Agent-Assets/Modules/`。本 Skill 不复制模块正文，只用 `scripts/prompt_assets.py inventory` 动态扫描，按 `id/path/status/execution/applicable-to` 选。

当前机器快照（2026-12-08，Phase 2 后）：

- 37 个内容模块；24 active / 13 draft；0 个缺 `execution`。
- 13 个有 Production/Workbench 引用：12 个 E1 + 1 个 E3（绝对纯净输出，单 fixture JSON purity A/B）；不把 E3 外推到其他场景。
- 归档区：`Modules/_Retired/2026-12-08/`，默认不扫描。

## 证据分级

| 级别 | 含义 | 是否可默认 |
|---|---|---|
| E0 | 无外部引用、无测试、无回执 | 否，不加载 |
| E1 | 被 Production/Workbench/live prompt 引用 | 仅 `provisional`，按任务命中 |
| E2 | 有同 fixture 的 A/B 行为回执，差异可观察 | 可进入默认池 |
| E3 | E2 且被 2+ 成品复用 | 优先默认 |

静态引用只能证明「被用过」，不能证明「有效」。没有 E2 时，账本必须写 `E1-provisional`，不得写「已验证」。

## 三层模块池

### Tier A：契约不变量（由本 Skill 直接执行，不复制模块正文）

| 不变量 | 对应模块（来源仍在 Agent-Assets） | 执行方式 |
|---|---|---|
| 不虚构、缺证标未知 | `Constraints/防幻觉质量控制.md` | 写成输出契约硬规则 |
| 安全边界、敏感信息不外泄 | `Constraints/安全护栏.md` | 风险场景显式检查 |
| JSON 可解析 | `Formats/JSON输出.md` | 机读场景强制 schema |
| Markdown 层级与结构 | `Formats/结构化Markdown.md` | 文本场景默认 |
| 纯净输出仅机读 | `Constraints/绝对纯净输出.md` | 仅 API/JSON 管道显式开启 |

这 5 个契约模块中仍有 3 个是 `draft`；本 Skill 用契约实现其行为，不把它们当作「已验证模块」。账本标 `invariant/contract`。

### Tier B：E1-provisional（任务命中才用，最多 3/6 个）

- 角色：南传上座部学者、叙事编织者。
- 认知：第一性原理、隐性知识与默会判断、多模型选择器、多角度思维流程、深度思维引擎、费曼学习法、认知分析输出骨架。
- 技能：信息质量审计、审计级分类、条件化内容提取、零阻力示例。
- 使用条件：任务与 `applicable-to` 命中；账本写 `E1-provisional`；不得宣称有效性。

### Tier C：E0 / draft 未验证

- 其余 E0 模块默认不加载；用户明确点名时，可以读取并在账本标 `E0/用户指定`，仍不得虚构效果。
- 格式/背景/目标类模块（JSON、Markdown、视觉输出、Mermaid、XML、通用背景、通用目标等）按输出契约或母版段直接选取，不当作「已验证方法」。
- 合并/退役记录见 `reports/phase2-module-governance.md`。

## 选择算法

1. 先判断输出契约（机读 JSON、Markdown、纯文本、可视化）。
2. 从 Tier A 取与输出契约相关的 0–2 条不变量。
3. 从 Tier B 按任务类型取 1–3 个模块；Fast 总数 ≤3，Full ≤6。
4. 若两个模块冲突，按下方矩阵裁决；裁决结果写进账本。
5. 若没有合适模块，用母版骨架 + 契约不变量，不硬塞模块。

## 冲突矩阵

| 冲突 | 表现 | 裁决 |
|---|---|---|
| 防偷懒 vs 长度契约 | 「完整执行」vs「最小字数」 | 以输出契约的长度/深度为准；防偷懒只保证不省略，不等于注水或最大 token |
| 绝对纯净 vs 审核机制 | 纯净输出要求无过程，审核要求给报告 | 机读管道用纯净；对话/评审用审核块，二选一 |
| 显式思维链 vs 隐性推理 | `<thinking>` 可见 vs 内部完成 | 两者都在 `深度思维引擎` 内；默认隐性，用户要可审计才显式 |
| 多视角 vs 单角色 | 多角度流程 vs 单一角色 | 只有任务真需要多视角/双角色对话时才启用；否则单角色 |
| 多模态格式 vs 纯文本 | 视觉输出/Mermaid vs Markdown | 按输出契约；对话场景默认 Markdown |

## 模块账本格式

每个被选模块在 Prompt 围栏块外记一行：

```
id@version → 作用 → 落点（角色/约束/输出/步骤）→ 证据级
```

例：

```
first-principles@2.1 → 第一性原理拆解 → 执行步骤 1 → E1-provisional
json-output@1.0 → JSON 可解析 → 输出契约 → invariant/contract
```

## 相关文件

- 模块目录：`Agent-Assets/Modules/Modules-Index.md`（脚本生成）
- 动态清单：`python3 scripts/prompt_assets.py inventory --top 12`
- 审计报告：`reports/module-audit.json`
- 治理记录：`reports/phase2-module-governance.md`
