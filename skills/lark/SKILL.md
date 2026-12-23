---
name: lark
description: "飞书/Lark 统一入口：操作飞书或处理飞书/doubao.com URL/token，覆盖消息、文档、云盘、表格、日历、邮件、飞书协作任务、知识库、会议与审批。边界：个人待办→omnifocus/learning；非飞书→对应 Skill；桌面操作→cua-driver。"
metadata:
  author: dhammavipassi
  version: 1.1.0
  category: lark
  requires:
    bins: ["lark-cli"]
---

# lark — 飞书/Lark 统一入口

负责把用户飞书相关请求路由到正确的 lark-cli 命令域，并管理认证、权限和高风险操作审批。官方 `lark-*` Skill 已降级为 Skill Studio 内的 Reference Project，不再作为独立运行时入口。

架构图：`architecture.md`。治理、修复或重编排前先读本图，再按领域读取命令细节。

## 前置：认证与配置

- `lark-cli auth login` / `auth status` / `auth logout`
- user vs bot 身份选择
- `--domain` 按业务域授权
- 权限不足处理流程
- 高风险操作审批协议（exit 10）
- JSON 输出契约（`ok == true`）

完整认证与共享规则见 `references/shared.md`。底层执行器 `lark-cli` 保留，不卸载。

## 交接进入协议

受委托进入时直读命中路由参考（同会话已读免重复读取），直出真实结果与路径，免附已读文件清单与公文块；源侧交接块含 `return_to` 时按其回传。

## 领域路由

按用户意图读取对应 reference 获取详细命令。完整路由表见 `references/00-router-guide.md`；官方深度资料位于 `community-skills-sources/lark-cli/skills/`，不再读取或安装 `~/.agents/skills/lark-*`。

常见领域：

- 消息/群聊：`im.md` → `lark-cli im`
- 文档/知识库：`doc.md` / `wiki.md` → `lark-cli docs`
- 云盘：`drive.md` → `lark-cli drive`
- 表格/多维表：`sheets.md` / `base.md` → `lark-cli sheets` / `base`
- 日历：`calendar.md` → `lark-cli calendar`
- 任务：`task.md` → `lark-cli task`
- 会议/妙记/纪要：`meeting.md` → `lark-cli vc` / `minutes`；`note.md` → `lark-cli note`
- 审批：`approval.md` → `lark-cli approval`

## 输入

- 用户明确要操作飞书，或提供飞书/doubao.com URL/token
- 上下文已确认目标是当前飞书账号

## 输出

- 对应领域的 lark-cli 命令执行结果
- 失败/阻塞原因与修复建议
- 跨域/嵌入对象时的 token 提取与路由决策

## 外部副作用契约

- **个人待办真源铁律（绝不抢占 OmniFocus）**：`lark-cli task +create` **仅用于飞书群内团队协作任务**；凡用户说「转成我今天的待办 / 记到我的任务 / 排进今天」，**严禁建到飞书任务**，一律提取标题、需求要点、截止时间与飞书原文链接，转交 `learning`（当日排期）或 `omnifocus`（单条落库）。
- **跨包交接桥（只读提取后出站）**：读取飞书文档/纪要/消息后，若用户要求转个人排期→交 `learning`、转对外分享稿→交 `content`、研判文中外部链接/项目→交 `signal`，统一携带 `source_url`、提取正文/需求/截止与 `return_to: lark#<doc_token>`。
- 查询类操作先验证认证状态，再读取目标对象并返回稳定 JSON。
- 创建、更新、发送、上传、移动、删除和授权变更都属于外部副作用，执行前确认目标、范围和用户意图。
- `high-risk-write` 操作：lark-cli 返回 exit 10 与 `error.type == "confirmation"` 时，先向用户展示操作摘要与风险；仅在用户明确确认后才追加 `--yes`。
- 凭证、device code 和 scope 只用于认证流程，不进入输出、报告或持久化文本。

## 执行流程

1. 确认飞书对象证据
2. 检查认证状态：`lark-cli auth status --json --verify`
3. 读取对应 reference
4. 跨域或嵌入对象时切换对应 reference
5. 执行命令；高风险操作等待用户审批
6. 验证 `ok == true`

## 阻塞处理

- 认证过期：列出权限清单，等待登录
- 高风险操作：列出摘要和风险点，等待审批
- 权限不足：列出缺失权限，等待授权

## 验收

- JSON 输出 `ok == true`
- 跨域/嵌入 reference 已读取
- 高风险操作已完成审批

## Out of scope

- 非飞书平台进入对应平台路由，例如微信（`wechat`）和公域检索（`search`）。
- 个人待办与日排期归 `omnifocus` / `learning`；飞书账号注册和应用创建在飞书开发者后台完成。
- 飞书桌面客户端本地操作进入 `cua-driver`。

路由回归用例和运行证据见 `evals/`、`reports/`；reference 数量以 `~/Github_projects/community-skills-sources/lark-cli/skills/` 和路由摘要实时对齐结果为准，`00-router-guide.md` 负责总路由。`evals/trigger_cases.json` 验证触发边界，`evals/evals.json` 验证跨域和审批流程。

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/lark`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
