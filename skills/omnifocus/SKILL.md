---
name: omnifocus
description: "OmniFocus 本地任务与项目管理助手：查询/增删改/完成任务、项目/文件夹/重复规则、Forecast 与 JSON 批量同步（learning 执行层）。边界：整日规划→learning；飞书任务→lark。"
metadata:
  author: dhammavipassi
  version: 1.9.0
  category: productivity
---

# omnifocus: OmniFocus 任务管理助手

`scripts/omnifocus-sync.sh` 是人机交互与日程编排（`learning` / `omnifocus`）的运行时写口，`lib/omnifocus/` 承载 JXA 逻辑。推送出口 `_scripts/push_omnifocus_task.sh` 承载两类写入：**人类区**（业务回执、用户提醒）与 **`⚙️ 系统推送` 机器区**（8 个容器：`管道故障`、`系统维护`、`源料管道监控`、`音视频沉淀`、`PRJ-Life-Rhythm`、`Daily Health`、`居易俟命`、`复核收件箱`）。机器任务遵守六条铁律：单槽位标题 `动作 · 标识`、`--due-mode none` 永无 Due、`--replace` 覆盖、恢复时自动完成（`resolve_omnifocus_alert.sh`）、与 `_scripts/failure_gate.py` / automation-hub digest 双写、8 容器只允许 `onHold` 严禁 Drop。references 按需展开，架构图见 `architecture.md`。

## 输入、输出与 Owner

- 输入：任务、项目、查询、同步或复盘请求，以及命令所需的任务 ID、项目名和 JSON 文件；输出：结构化的任务或项目结果、变更结果、同步校验结果和失败原因；Owner：`dhammavipassi`

## 边界

- 本 Skill 交付 OmniFocus 的写入、查询与同步证据，不生成第二套日程或任务投影
- 飞书任务与日历 → `lark`；日程编排 → `learning`
- 身体与禅修节奏块可配 RRULE，时间编排由 `learning` 负责

## 执行流程：创建任务八步

入场先评估：临时事件、新机会或别人委托不直接落项目或任务；先按 `../learning/references/event-triage.md` 走捕获→澄清→判决，再回到下面八步。每日唯一人类焦点用 `flagged` 表达，由 `焦点` 透视读取；不得用机器告警充当人类焦点。

依序走完八步，每一步都有默认值；不判断就等于取默认。元素取值标准见 `references/07-naming-and-note-contract.md`。

1. **容器**：`structure` 取全量层级，按 `references/06-structure-first-principles.md` 选 Folder→Project；独立小事放 Inbox。
2. **标题**：动词 + 对象，≤24 字；机器任务用 `动作 · 标识`，标识 ≤17 字。
3. **时间**：`defer` 是最早能开始，`due` 是最晚必须完成，`planned` 是打算做的那天；只写真正存在的那一个。
4. **强度**：`flagged=true` 用于「今天不做会出事」，其余缺省不标。
5. **时长**：`estimatedMinutes` 填一次专注能干完的分钟数（15/25/45/60）。
6. **标签**：情境 0–3 个 + 状态 0–1 个，取值来自 `references/08-tag-vocabulary.md`。
7. **备注**：要点一句 → 步骤一行一步 → 链接独占一行 → 来源，总行数 ≤12；机器任务（`提醒` 除外）必须带一条可点击链接（`file://`、`obsidian://`、`https://`），裸路径与相对路径不算链接；模板见 `references/00-usage-guide.md` §Note 结构化排版规范。
8. **附件**：≤20MB 用 `attach-file` 嵌入，更大用 `link-file` 挂链接。

> 标题与备注契约由 `lib/omnifocus/richtext.js` 在**所有**创建入口统一执行：机器槽位不合规，或机器任务的备注缺 `要点`/`来源`、缺可点击链接、「链接」段写了非 URL 的死文本、用 `【】` 段头、超过 12 行，一律拒绝落库。动作词、段名、行数上限是数据而不是代码：默认值在 `lib/omnifocus/conventions.default.json`，个人覆盖写 `~/.config/omnifocus/conventions.json`（深合并）。

带 `correlation_id` 时先查注册表：命中且 payload 声明了 `deferDate`/`dueDate` 就回写时间（`retimed`，计划改时必须走这条），没声明时间才 `dedupe_skip`；目标任务带 `repetitionRule` 时日期是系列锚点，时间不同一律拒绝（当日换时段用 `drop` + 一次性任务）；同批 ID 唯一，命中多个活动任务标 `ambiguous` 并停下。写完用 `task {id}` 或 `search` 回读，Note 含 `obsidian://` 时解码路径并核对文件存在。

## 修复闭环：把对应任务勾掉

修复类工作结束时，任务板必须和现实一致：本轮修好的那条任务当场勾掉，不留「已修好但还挂在板上」的假待办。

1. **先验证再勾**：跑修复后的验证并拿到绿灯（命令 + 退出码/输出）再 `complete`；红灯不勾，也不改状态蒙混。
2. **定位到唯一一条**：`search {关键词}` 取候选 → `task {id}` 核对项目与备注 → 唯一命中才 `complete {id}`。多命中且分不清时停手，把候选列给 Owner，不猜、不批量。
3. **只勾本轮修的**：标题相似、用户自建、或只是相邻问题的任务一律不动；勾错比不勾更难发现。
4. **多条就逐条勾**：一次修复覆盖 N 条任务，就 N 次 `complete`，不合并成一次、不按标题前缀批量。
5. **留痕**：回复里给出「任务 id · 标题 · 验证证据」。`complete` 非 0 时按「阻塞处理」报出原因，不静默跳过。
6. **与机器推送面各管一条线**：`⚙️ 系统推送` 下的机器单槽位由开槽位脚本按 `resolve_omnifocus_alert.sh` / `failure_gate.py resolve-latest` 自动消账，历史存量故障任务由 `pipe-rescue` 证据门人工清理。本协议只管人机交互这条线，不要替机器告警判「已恢复」。

## 其余三类入口

- **查询**：`forecast` `inbox` `project` `task` `search` `flagged` `review` `completed` `changed` `tag-tasks` `perspective-view`
- **更新**：`update-task {id} {json}`、`update-tasks {file}`；字段白名单见 `references/02-task-properties-guide.md` 与 `03-project-properties-guide.md`
- **批量**：`sync-json {file} [--structure snapshot.json]`，先校验后写入，receipt 带 `failed`/`ambiguous` 计数；`drop-tasks {file}` 一次会话批量丢弃

## 命令速查

完整命令、退出码与测试见 `references/00-usage-guide.md`。常用：

- `structure` / `project {name}` / `search {kw}` / `forecast`
- `create-task` / `create-task-rich` / `upsert-slot` / `add-subtask`
- `update-task` / `update-project` / `move-task` / `move-project`
- `complete` / `uncomplete` / `drop {id} [YYYY-MM-DD|--all]` / `drop-tasks {file}` / `cleanup*` / `gc-registry`
- `attach-file` / `link-file` / `add-url`
- `tags` / `tags-audit` / `tags-merge`

**锁纪律与同步契约**：所有改库命令（含 `create-project`/`create-folder`/`create-tag`/`upsert-slot`）自动持有 `~/.local/state/omnifocus/write.lock`，写操作必须串行；读命令不取锁，外部循环（autoloop-pilot）见锁跳过本轮。常规写后 OmniFocus 1–6s 内自动触发 `RecentEdit` 推上云，**无需写后手调 `sync`**；显式 `sync` 仅走原生 AppleScript `synchronize`/`syncing`，严禁经 `evaluateJavascript` 返回顶层 Promise。周期任务单次跳过传 `drop {id} YYYY-MM-DD`，写前校验当前实例日期，已跨过目标日则幂等返回 `already_dropped` 并退出 `0`，不误删下一周期实例。

## API 与属性参考

- JXA API 总表：`references/01-omnifocus-api-reference.md`
- Task 属性：`references/02-task-properties-guide.md`
- Project 属性（含 reviewInterval、单动作清单）：`references/03-project-properties-guide.md`
- 重复规则 RRULE：`references/04-repetition-rule-syntax.md`
- 高级示例：`references/05-examples-advanced.md`
- 结构优先原则：`references/06-structure-first-principles.md`
- 命名、备注与元素标准：`references/07-naming-and-note-contract.md`
- 标签受控词表：`references/08-tag-vocabulary.md`

## 交接进入协议

经其他 Skill 或用户进入时：读本文件的边界与八步流程，再按 `references/00-usage-guide.md` 的命中段落执行；读取范围限于命令契约面，无需通读 API 参考。输出附已读依据，有 `return_to` 时按其回传。

## 阻塞处理

- 项目不存在：直接列出最接近候选项目，待确认后写入
- 同步或门禁失败：直出 receipt 中的失败/冲突条目与根因，无套话
- 权限问题：提示 `chmod +x {baseDir}/scripts/*.sh`

## 验收与交付格式

直出简洁执行回执与冲突列表（零礼仪套话、零八股卡片）：
- **执行回执**：一行或紧凑表列出 `动作 · id · 标题 · 项目 · 时间/状态 · 回读结果`（幂等跳过标 `skipped`/`already_dropped`/`retimed`）
- **冲突列表**：单列 `ambiguous`、`date_mismatch`、缺失项目或 `failed` 项及 `correlation_id`/原因；`failed > 0` 或 `ambiguous > 0` 返回非零并保留完整 receipt
- Note 含链接时逐条提取 URI → 解码路径 → 验证目标文件实存且无 `.md）` 或 HTML 实体残留
- 标题、标签、备注均过静态门禁；`correlation_id` 冲突走 `ambiguous`，不猜测合并或改写

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/omnifocus`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
