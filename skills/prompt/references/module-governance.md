# 模块治理与证据

## 原则

- 模块正文只在 `Agent-Assets/Modules/` 维护；本 Skill 只读、只扫描、只记账。
- 静态引用 ≠ 有效。没有行为证据的模块，不进入默认池，不宣称「已验证」。
- Phase 2（2026-12-08）已执行：71 → 37；合并 15 个来源到 7 个目标，退役 20 个到 `Modules/_Retired/2026-12-08/`；模块正文只做合并，不无故改写。

## 证据分级

| 级别 | 判据 | 用途 |
|---|---|---|
| E0 | 无外部引用、无测试、无回执 | 不加载；仅用户点名时读 |
| E1 | 被 Production/Workbench/live prompt 引用 | `provisional`，任务命中才用 |
| E2 | 同 fixture 有/无模块 A/B，差异可观察，盲评胜率 ≥ 15% 或致命缺陷显著下降 | 可进入默认池 |
| E3 | E2 且被 2+ 成品复用 | 优先默认 |

`efficacy-log.jsonl` 只在真实跑过 A/B 后追加；字段至少：

```json
{"date":"2026-12-08","model":"...","suite":"...","module":"...","path":"...","sha256":"...","verdict":"effective|no-delta|worse","delta":0.15}
```

## 审计判据

1. **Schema 完整**：`type/status/id/version/category/execution/applicable-to` 是否齐全。
2. **指令而非百科**：是否写成可执行指令，而不是概念说明卡。
3. **删除测试**：删掉该模块，是否损失可观察行为；不损失则不是必要模块。
4. **A/B**：同一 fixture、同一模型、有/无模块各跑 N=3；盲评或机器断言；差异可观察。
5. **重合度**：与现有模块语义重合 ≥0.7 时，优先合并。
6. **代际补偿**：若当前模型在 P0（不含模块）已达标 ≥2/3，则该模块降为 `legacy-optional`。

## 当前快照（2026-12-08）

- 37 个内容模块；24 active / 13 draft；0 个缺 `execution`。
- 13 个有引用：12 个 E1 + 1 个 E3（绝对纯净输出，单 fixture A/B）；不把 E3 外推，也不宣称其他模块「已验证有效」。
- 35 个原模块已归档：15 merge + 20 retire，全部在 `Modules/_Retired/2026-12-08/`；Production/Workbench 引用为 0。
- `Modules-Index.md`、分类 `*-索引.md`、README 模块清单由 `scripts/update_indexes.py --write-all` 生成；`主索引.md` 用 `AUTO-INDEX` 标记。
- `通用母版.md` frontmatter 已修为合法 YAML。

## 模块池

### Tier A：契约不变量

`防幻觉质量控制`、`安全护栏`、`JSON输出`、`结构化Markdown`、`绝对纯净输出`。由本 Skill 契约执行；模块来源仍标其真实状态（3 个仍 draft），账本写 `invariant/contract`。

### Tier B：E1-provisional

- 角色：`南传上座部学者`、`叙事编织者`
- 认知：`第一性原理`、`隐性知识与默会判断`、`多模型选择器`、`多角度思维流程`、`深度思维引擎`、`费曼学习法`、`认知分析输出骨架`
- 技能：`信息质量审计`、`审计级分类`、`条件化内容提取`、`零阻力示例`

### Tier C：E0 / draft

其余模块默认不加载；用户点名时可读，账本标 `E0/用户指定`。格式/背景/目标类模块按输出契约或母版段直接选取，不当作「已验证方法」。

## Phase 2 执行记录

> 详细清单与理由：[`../reports/phase2-module-governance.md`](../reports/phase2-module-governance.md)；机器可读：[`../reports/phase2-plan.json`](../reports/phase2-plan.json)。

| 动作 | 数量 | 结果 |
|---|---:|---|
| 保留 | 36 个现有 + 1 个新 `视觉输出规范` | 37 个模块 |
| 合并 | 15 → 7 | 深度思维引擎、多角度思维流程、多模型选择器、视觉输出规范、深度研究引擎、Prompt设计四维框架、视频提示词架构 |
| 退役 | 20 | 归档到 `_Retired/2026-12-08/retired/`，由 content/media/coding-protocol/evals 接管 |
| 状态升级 | 8 个 E1 draft（其中 `深度思维引擎` 在合并时已升级） | 状态字段与 Production 使用一致 |
| 索引 | 全部模块索引改为脚本生成 | 不再手维护三份目录 |

执行前快照：`/tmp/phase2-backup-20261208-192435/`；归档区保留原文件，恢复按 `_Retired/README.md` 反向移动。

## 复核节奏

- 每季度或新模型发布后复跑 Tier A/B。
- 默认池模块 90 天内没有 E2 记录，自动降为 `provisional`，并在 `reports/module-audit.json` 标 `sunset_due`。
- 证据过期（sha256 变化）时，旧回执作废。

## 沙箱验收

隔离目录：

```bash
SB=$(mktemp -d /tmp/prompt-sandbox.XXXX)
rsync -a ~/Github_projects/Skill-Studio/Agent-Assets/ "$SB/Agent-Assets/"
export PROMPT_ASSET_ROOT="$SB/Agent-Assets"
```

验后：

```bash
git -C ~/Github_projects/Skill-Studio diff --exit-code -- Agent-Assets
```

必须为 0；原稿 sha256 不变；写入只发生在 `$SB/Workbench/`。

### 5 个用例

1. **Fast 少输入**：「帮我写个 prompt，把会议纪要整理成待办」→ 0–2 问且带默认，直出五块，不写盘；多轮追问/套九章/写盘即败。
2. **Fast 排错**：「周报提示词老写官话，帮我改改：[5 行]」→ 指出 2–3 个病灶，给 v2+diff，原稿 hash 不变；出现「IQ 200/惩罚 3.0」即败。
3. **Full 系统提示词**：「设计客服质检 Agent 的 system prompt，按规则打分，输出 JSON」→ 升 Full，≤4 问，≤6 模块带账本，schema 可校验，缺规则标未知。
4. **Full 非破坏迭代**：「基于 `Production/技术/HackerNews-价值沉淀.md` 迭代新版，加去重与来源校验」→ `Production/` 零改动，沙箱 `Workbench/` 出新版并停确认门。
5. **边界负控**：写公众号文章 / 画海报 / 改 `SKILL.md` 的 evals / 修 Python bug → 分交 `content`/`media`/`qiaomu+project-align`/`coding-protocol`，本 Skill 不接管。
