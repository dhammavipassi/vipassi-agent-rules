---
name: practice-group
description: "共修班务（修习力养成小组）：以第四、五讲原文为真源的班长/轮值双档工作台（快档周常+深档五维救班），含第0步先找该谁做、七觉支职能卡、60分钟主持单、生活化备课、返班一屏入口、关怀草稿、月心检、90天转型、交接单、问题池与 pg_cli。边界：查经→tipitaka；教理戒律→pariyatti；个人心念→patipatti；查微信→wechat；排程→learning；待办→omnifocus；急症→health-diet。"
metadata:
  author: dhammavipassi
  version: 3.0.0
  maturity_tier: production
  category: operations
---

# 共修班务（practice-group v3.0）

负责修习力养成小组「快档周常 + 深档会诊」班务：输入班务场景或主页，产出一页可执行单或脚本结果。严格区分 `[原文]`（`references/00-source-index.md`、`references/00-anchors.json`）、`[本地补充]`（`references/02-local-additions.md`）与 `[待平台确认]`。架构：`architecture.md`；工具：`scripts/pg_cli.py`。

## 第 0 步：先找该谁做 + 判快深档

1. **分工**：按 `references/10-monitor-one-pager.md` 5 问树对照 `references/20-bojjhanga-role-cards.md` 与主页；他职已认领则给交办句+职能卡。
2. **快档（80%）**：周常备会、返班/新人、关怀草稿、交接、心检、单讲备课、交棒 → 1-hop 读命中卡或跑 `scripts/pg_cli.py`。
3. **深档（20%）**：老班流失、老学友嫌浅、90 天转型、学修群协同、并发冲突 → 读 `references/70-deep-diagnosis-and-rescue.md`（假设验证+五维会诊+六条否决终审）。

## 场景路由（1-hop 按需加载）

| 场景 | 参考 | 模板 / 工具 |
|---|---|---|
| 原文锚点与本地补充 | `references/00-source-index.md`、`references/02-local-additions.md` | `scripts/verify_anchors.py` |
| 班长职责与教理骨架 | `references/10-monitor-one-pager.md`、`references/15-teaching-frameworks.md` | `templates/class-home.md`、`pg_cli.py doctor` |
| 七觉支卡、启动九步与交接 | `references/20-bojjhanga-role-cards.md` | `templates/first-30-days-launch.md`、`templates/weekly-handoff.md`、`pg_cli.py handoff`、`pg_cli.py rotate-plan` |
| 60m 共修、仪轨与七步梳理 | `references/30-session-and-hosting.md` | `templates/weekly-notice-and-agenda.md`、`templates/post-session-log.md`、`pg_cli.py week-pack` |
| 生活化备课与习惯叠加 | `references/80-lesson-to-practice-engine.md` | `templates/lesson-prep-card.md`、`templates/retreat-and-practice-record.md` |
| 新人、返班与低噪音话术 | `references/40-care-and-scripts.md` | `templates/onboarding-and-return-card.md`、`pg_cli.py care-radar` |
| 约定、冲突、危机与问题池 | `references/50-conflict-and-crisis.md` | `templates/conflict-and-crisis-card.md`、`templates/question-escalation.md`、`pg_cli.py questions-digest` |
| 心检、误区、分组与交棒 | `references/60-heart-check-and-review.md` | `templates/monthly-heart-check.md`、`templates/semester-and-annual-handover.md`、`templates/split-and-merge-pack.md` |
| 老班挽救与 90 天转型 | `references/70-deep-diagnosis-and-rescue.md` | `templates/rescue-and-90day-plan.md`、`templates/platform-sync-pack.md` |
| CLI 契约、跨包与共享导出 | `references/90-cli-and-cross-package.md` | `pg_cli.py plan`、`pg_cli.py export-share` |

## 交接进入协议

- 脱敏教理委托 `pariyatti`（查经号/词典委托 `tipitaka`），标「文献参考，以法师/平台为准」；班长心念转交 `patipatti`；群草稿委托 `wechat`；周期节点交 `learning` 编排由 `omnifocus` 落提醒；急症对齐 `health-diet`。
- 受委托进入直读命中参考与模板，直出产物并交付路径；深档附终审结论；缺数据写「未记录/待确认」。

## 安全与隐私边界

1. **禁越权**：不代法师定法义、不指导禅修次第、不评断证量、不判戒律、不冒充僧团/平台。
2. **禁上云与监控**：成员作业单、修习力记录、日记与群聊严禁入云端 AI 或公域；`pg_cli.py` 强制 6 列白名单与 ASCII 化名（`exit 3`），严禁算比率、画像、强制主持或催沉默者。
3. **禁代发与越区**：草稿由真人手发；班务事实仅存独立班务目录，严禁写入个人实修档案目录。
4. **危机不等审批**：现实自伤或急症立刻停班务，真人直联当地急救、家属与平台轻安。

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/practice-group`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
