---
name: task-backend
description: "开源/多端任务与提醒后端选型与接入路由（仅用于开源项目跨平台后端配置与 taskbridge CLI 接入）：统一映射到 Markdown/JSON/OmniFocus/Apple 提醒/Todoist。边界：日常本机任务→omnifocus；排程→learning；飞书协作任务→lark；交互式 Apple 日历/通讯录/备忘录/邮件草稿/照片→apple-bridge MCP。"
metadata:
  author: dhammavipassi
  version: "1.2.0"
  category: productivity
---

# task-backend：开源跨平台任务后端路由（纯路由壳）

负责为**开源与跨平台消费项目**提供任务/提醒后端选型路由与私有环境接入合同；本 Skill **不包含可执行代码**，所有 CLI 执行、协议 Schema、退出码与适配器真源均在外部 `taskbridge-cli` 仓（`~/Github_projects/taskbridge-cli`）。

## 输入与输出

- **输入**：开源/消费项目的任务写入需求、目标平台、现有客户端配置与集成场景。
- **输出**：轻量选型与执行回执（仅含 **后端标识 + 操作与回读状态 + 任务 ID/cid + 退出码**），零交接礼仪包装。

## 交接进入协议

受委托进入时按路由直读目标参考（同会话已读免重复读取：私有消费项目环境合同直读 `references/consumer-integration.md`；公开后端矩阵、统一 Schema、幂等与退出码直读 `~/Github_projects/taskbridge-cli/skill/` 及实时 `taskbridge --help` / `taskbridge capabilities`），直出轻量执行回执，免附公文块与已读清单。

## 权威真源与参考路由

- **唯一 CLI 执行真源**：已安装命令 `taskbridge --help`、`taskbridge capabilities`、`taskbridge doctor`（源码仓 `~/Github_projects/taskbridge-cli`）。
- **公开后端与协议真源**：`~/Github_projects/taskbridge-cli/skill/`（`SKILL.md` + `references/{backends,schema,idempotency,failures}.md`），本 Skill 不复制其副本。
- **私有消费项目接入与环境合同**：`references/consumer-integration.md`（`TASK_BACKEND` / `TASKBRIDGE_CONFIG` / `TASKBRIDGE_BIN` 与三项目落地口径）。

## 核心契约与安全约束

1. **多后端可移植**：开源消费项目优先提供免费零依赖默认后端（`markdown`）与跨平台/原生后端（`todoist` / Apple 提醒 `rem` / `remindctl` / `omnifocus` / `dida`）；其余平台（如 CalDAV）可按 `command` 协议自写外部包装。按需选一个主后端即可，不强制一次全上。
2. **接口实用优先**：通过 `taskbridge` 统一 JSON 信封调用；官方 API/CLI、社区 CLI（如 dida-cli）、浏览器 Cookie 会话、UI 自动化均可接入，能稳定完成即可。本 Skill 内不放 `scripts/taskbridge*.py` 或 `scripts/adapters/` 双栈副本（执行真源在 taskbridge-cli 仓）。
3. **写后回读与 `cid` 幂等**：`taskbridge add --cid <key>` 幂等去重；`complete` / `cancel` 重复调用保持幂等；后端不支持的字段显式报 `unsupported`（退出码 `6`），回读不一致报 `conflict`（退出码 `7`）。
4. **凭据不进公开仓库**：环境变量、系统钥匙串或本机 0600 文件（如 `~/.dida-cli/`）均可；不得进入公开仓库、日志或示例配置。
5. **与 `apple-bridge` 零依赖隔离**：无人值守管道/开源任务出口只走 `taskbridge`；禁止通过 `taskbridge` 调用 `apple-bridge`（后者强制真人 TTY 审批，与无人值守模型互斥）。

## 后端选择顺序与标准工作流

1. **选择优先级**：显式指定（`--backend` / `TASK_BACKEND`）→ 平台原生或已认证随包后端（macOS 提醒走 `taskbridge adapter rem` / `remindctl`；跨平台走 `taskbridge adapter todoist`）→ 零依赖 `markdown` → 均不满足时报 `config`（退出码 `3`）。
2. **标准执行流**：`taskbridge doctor` 探活 → `taskbridge capabilities` 核对字段 → `taskbridge add --cid <key>` / `update` / `complete` / `cancel` → `taskbridge get` 或 `list` 核验。

## 边界与回退规则

- **边界**：日常本机个人任务与 OmniFocus 深层项目/重复规则 → `omnifocus`；飞书协作任务/日历 → `lark`；整日排程与学习复盘 → `learning`；开源发布门禁审计 → `open-source-launch`；Agent 交互式访问 Apple 日历（`calendar_*`）、通讯录、备忘录、邮件草稿、照片、语音备忘录 → 直接使用 `apple-bridge` MCP（不走本 Skill，也不建独立路由副本）。
- **错误回退**：后端不可达报 `unavailable(4)`，配置或权限缺失报 `config(3)`，字段不支持报 `unsupported(6)`，回读冲突报 `conflict(7)`；仅在显式配置 `fallback` 时切换写入目标。

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/task-backend`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
