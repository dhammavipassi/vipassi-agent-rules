---
name: ljg
description: "认知加工路由器：对概念、文本、领域或项目做深度解剖、白话重写、降秩、母题、追本、拆书、论文解读、伴读、X 光、盲区、投资、古文与铸卡。边界：公域写稿发布→content；生图设计→media；学习→learning；飞书→lark。"
metadata:
  author: dhammavipassi
  version: 1.1.0
  category: cognition
---

# ljg — 认知加工路由器

ljg 家族 27 个认知加工 Skill 的统一入口，按意图路由到对应 Skill。

架构图：`architecture.md`。治理、修复或重编排前先读本图，再按意图读取细节。

## 路由

按意图读对应 reference（完整路由表见 `references/00-router-guide.md`）：

| 意图 | reference | 家族 Skill |
|---|---|---|
| 概念深钻（解剖/白话/降秩/结构/追本/约束/本质） | `concept.md` | learn / plain / rank / structure / think / constraint / is |
| 读与拆（论文/书/文章/伴读/问答/卡片流） | `reading.md` | paper / paper-flow / book / xray-article / xray-book / read / qa |
| 写作与舞台（观点文章/圆桌/演讲/旅行） | `writing.md` | writes / roundtable / present / travel |
| 铸卡与词卡（内容转图/单词深析） | `card.md` | card / word / word-flow |
| 古文精读（逐字注解/章节解读） | `classic.md` | classic |
| 应用分析（投资/关系/盲区） | `applied.md` | invest / relationship / blind |
| 元运维（技能地图/推送） | `meta.md` | skill-map / push |

## 核心契约

- **路由优先**：先按意图识别具体 Skill，再读对应 reference。
- **交叉消歧**：认知加工归 ljg 系；内容生成/发布（生图、海报、设计）→ `media` / `content`。
- **canonical 源**：本地平台按 reference 标注的源路径读社区源 SKILL.md 原文；远端平台依赖 reference 精华执行。
- **输出契约**：每个具体 Skill 的输出格式与保存位置以对应 reference 为准；org 笔记默认保存到 `~/Documents/notes/`（Denote 命名）。
- **认知加工干净室原则**：概念解剖、降秩拆书、论文解读、精读与盲区扫描，必须以当前输入文本和原典材料为唯一源头；**严禁检索或调阅用户过往沉淀的读书笔记、历史卡片进行拼接套用**；独立发挥模型的深度解构与思辨推演能力。
- **去 AI 味契约**：清零「不是 A，而是 B」对立排比金句、脱离语境的格言拔高，以及「灵魂/赋能/底层逻辑/认知升级/闭环」等空泛大词与自夸元修辞；用具体名词、可见动作与可检验因果表达判断。
- **评测契约**：`evals/trigger_cases.json` 验证触发边界，`evals/evals.json` 验证路由选择、交叉消歧和输出契约。
- **失败回退**：reference 精华不足时读 canonical 源原文；仍不足则按输出契约输出部分结果并注明缺口。

## 交接进入协议

受委托进入时直读命中路由参考（同会话已读免重复读取），直出真实结果与路径，免附已读文件清单与公文块；源侧交接块含 `return_to` 时按其回传。

## Out of scope

- 普通摘要、事实查询和代码生成使用通用能力。
- 生图、海报设计和视觉物生产进入 `media`（文案与多平台发稿进入 `content`）。
- 飞书操作进入 `lark`，学习生命周期进入 `learning`。

## Reading Order

1. `references/00-router-guide.md` 确定 reference
2. 读对应意图的 reference（精华 + 源路径）
3. 需要时读 canonical 源 SKILL.md 原文；flow 类（word-flow/paper-flow）按 reference 内联步骤执行，不深读
4. 根据任务运行 `evals/trigger_cases.json` 与 `evals/evals.json` 中的验收场景

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/ljg`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
