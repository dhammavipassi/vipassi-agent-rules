---
name: weave
description: "Weave 三插件与 PDF++ 底层手册：FSRS 制卡/牌组/题库/挖空、IR 阅读点与计时、EPUB/PDF 摘录高亮深链接与缓存刷新（可由 learning 委托）。边界：学习编排→learning；通用 Vault→obsidian-cli；飞书→lark。"
metadata:
  author: dhammavipassi
  version: 1.4.0
  category: tools
  requires:
    bins: ["obsidian"]
---

# weave — Weave 三插件操作手册

架构图：`architecture.md`。治理、修复或重编排前先读本图，再按插件路径读取细节。

当前版本与 live 命令见 `references/commands.md`；IR/EPUB 可继承 Weave 授权，字段为 `allowInheritedLicenses`。

## 路由

- 制卡、FSRS、牌组、题库与挖空：`references/weave-main.md`
- 阅读点、日历、专题、EPUB 任务与排期：`references/weave-ir.md`
- EPUB 阅读、摘录、高亮与深链接：`references/weave-epub.md`
- PDF++ 阅读、批注、位置链接与学习路由：`references/weave-pdf.md`
- 调度、缓存、数据结构与插件联动：`references/internals.md`
- 命令、CLI、eval、数据目录与运行态归属：`references/commands.md`
- IR/Weave 工具脚本（唯一所有者）：`scripts/`；清单与用法见 `references/commands.md` §工具脚本

## 交接进入协议

经 `learning` 或用户进入时：先读本文件路由与执行契约，再读 `references/workflows.md` 命中的 WF 工作流后执行；输出附已读清单与简洁操作回执（零公文交接块），有 `return_to` 时按其回传。

## 工作流路由（一镜到底入口）

先打开 `references/workflows.md`，按顶部目录定位 WF-01..WF-15，从第一步执行到最后一步；每个 WF 自带前置检查、命令、验收与失败回退。

## 执行契约

0. **硬红线：严禁离线手改或脚本 patch `.irdeck` 文件**。Weave IR 插件为有状态客户端内存模型，手写脚本篡改必将破坏内存投影（如 `userData.isStarred` 缺失导致全域白屏崩溃）与缓存脱节。所有建点必须调用 `import_to_ir.py`，排期与状态变更必须调用 `ir_ops.py`（多点连续改期一律用 `--reschedule-batch` 写前幂等校验并尾端单次级联），写后通过 `ir_post_write.py` 级联（失效派生缓存 + 重启 IR 插件 + 日历渲染验收）及 `verify_irdeck.py --check-runtime-cache` 验收（0 errors/mismatches）；日历渲染以 `check_calendar_render.py` 为准。Git 提交与发布只在用户明确要求时执行。iPad 文件下载与重新扫描按 WF-12 验收。
1. 供移动端使用时，桌面缓存 PASS 后还须按 WF-12 完成 iPad 拉取、文件落地与「重新扫描」验收；需要先获得用户明确的提交与发布授权。
2. 命令使用 `obsidian vault=Obsidian command id="<plugin-id>:<command-id>"`；打开文件使用 `open path="<路径>" newtab`。
3. 阅读点日历标题必须写成 `{来源短名} · {章节}`；语言矩阵写成 `{专题} · {经号} · {语言}`，导入走 WF-07 对读组（`--date` + `--calendar-title` + `--max-points 1`）。通过插件 UI、命令或 eval API 写入，回跳锚点用原章节。
4. 调度 API、EPUB 任务、PDF++ 位置入口和阅读器菜单使用 eval 或 UI 通道，并按 `references/commands.md` 的异步返回模板取回结果。
5. 进入原文亲读时按 WF-10：先授权预检，再**按行锁定标题**启动 IR 计时（对读组 TARGET=`{经号} · 汉译`），禁止盲点第一枚 timer；授权不可用时回退 Just Focus-only 并回传真实计时状态。
6. EPUB/PDF 的高亮、批注、书签、摘录、位置链接和关联双链保留在来源层；只有用户明确表达或执行对应插件命令时，才按 learning 的唯一主链创建卡片、摘录、IR 点或术语页。

## 输出契约

日常制卡与改期直出简洁事实回执，零公文交接块：
- **制卡回执**：`牌组 · 新增卡数/UUID · 源定位 · .wdeck/主视图复核结果`。
- **IR 写入/改期回执**：`updated / skipped · cascade_ok · verify_irdeck --check-runtime-cache 结果`（EPUB/PDF 附 `metadata` 持久化确认）。
- **阅读计时回执**：`channel · point 标题 · ir_timer(active/paused/unavailable) · Just Focus 状态`，禁止只凭点击动作宣称已启动。

## 边界

- 通用 Vault 操作归 `obsidian-cli`，飞书操作归 `lark`。
- 本包持有 IR/Weave 工具脚本与插件契约；`learning` 只保留学习编排策略，调用本包 `scripts/`。

## 执行原则

- 插件 API 或 UI 写入 `.irdeck` 后，以运行态缓存与日历显示复核作为完成信号。
- 文件打开使用 `newtab`；后端写入后等待插件扫描。
- EPUB 任务字段使用 `metadata`；调度 API 的异步结果用第二次 eval 读取。
- 卡片中的普通挖空使用 `==关键词==`；原文中的同样语法只是视觉高亮，只有明确制卡/挖空并保存后才进入 FSRS。渐进式挖空使用 `{{cN::内容}}`，仅在用户明确要求分层揭示时选择。
- 用户的原始高亮、批注、书签、摘录、位置链接和双链留在来源层；只有用户明确表达或执行插件命令时才派生对象，并携带来源定位。

## 验收与读取顺序

本文件 → `references/workflows.md` 命中 WF → 按需 `commands.md` 与插件手册；触发边界见 `evals/trigger_cases.json`。

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/weave`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
