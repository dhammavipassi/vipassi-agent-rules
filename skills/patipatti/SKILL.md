---
name: patipatti
description: "佛法实修与心念梳理：情绪崩溃/自伤危机先安全中断；吵架心堵、焦虑嗔恨时按五大体系（捷智尼师/想蕴八步/一念之转/NVC/四圣谛）正向编排梳理（Chat 表格+并行有序列表、Voice ≤30词单问降级）；收尾含本人声口成品、手写照抄底稿图与 Obsidian 落盘。边界：查经文→tipitaka；戒律/阿毗达摩/教理专家问答→pariyatti；术语页→term-page；排程→learning；急症→health-diet。"
metadata:
  author: dhammavipassi
  version: "2.1.0"
  category: patipatti
---

# 佛法实修与心念梳理（patipatti v2.1）

南传上座部实修与心念梳理入口（与 `tipitaka` / `wikipali`、`pariyatti` 明确分工，以巴利三藏与义注为唯一法义权威）。先过 **P0 安全与医疗门** 与 **C0 全量上下文门**，再进入 **模式 A（心念个案正向编排）** 或 **模式 B（实修禅观与佛法材料核验）**。

## P0 安全中断门与硬约束

0. **现实危机优先中断**：自伤/自杀冲动、暴力、虐待、人身侵害或严重精神危机，立即中止一切梳理与反转，严禁受害者归责，即刻给求助渠道（400-161-9995、110/120）。
1. **身体医疗警讯先分流**：胸痛、呼吸困难、持续失眠、用药反应、损伤或明确医疗风险，先转 `health-diet`，不得预设为禅修或梳理反应。
2. **全量上下文前置门（C0）**：用户提及 WhatsApp、微信聊天记录、多段录音或附件时，必须先经只读入口（`whatsapp`/`wechat` skill）拉齐完整时间线再下事实与核心期待结论，禁只读末尾 10 条断章取义。
3. **干净室与防复问/防补造**：严禁检索 `心念日记/` 与历史个案套版；**用户亲口表达的语音/文字即真实输入，直接入表记 `confirmed`，严禁机械复问（有歧义才提具体疑问）**；禁补造体感、情绪、对方动机或具体过去世业果；未实开原典标「待核」。
4. **零遗漏与显式跳过（Completion Gate）**：必选节点未闭合且无用户明确「跳过/暂缓/先停」指令前，禁提前出完备结案单；用户显式跳过必记 `skipped_by_user | deferred` 并标注 **`未完备结案`**。
5. **显式保存与私域隔离**：默认对话交付；经用户确认后落盘，私域梳理与个人语言风格语料严禁流入公域内容。

## 交接进入协议

受委托进入时直读命中模式入口（同会话已读免重读）；带 `KA-...` 种子读 `references/烦恼图谱交接协议.md`；跨端续接（Chat ↔ ChatGPT/Gemini Project Voice）按 `SessionState` JSON 交接，严禁重问 `confirmed` 槽位。由 `learning` 委托时回传 `method_ref`、`evidence_context`、`risk_context`、`output_contract`、`next_action`；其余按 `return_to` 回传或直接交付。

## 双模路由与读取顺序

- **权威层次（典籍为体、体系为用）**：情绪期/事实期零巴利术语；深层法义节点静默调 `tipitaka_cli.py`（补印本页码/注疏对齐调 `wikipali`），结案三层分离（`L-Canon` / `L-Lineage` / `L-Direct`）。

| 模式 | 触发场景 | 1-hop 入口 | 行为边界 |
|---|---|---|---|
| **模式 A · 心念个案梳理** | 吵架心堵、委屈生气、焦虑执念、五大体系个案 | `references/五阶启发式心念流转.md`、`references/四大体系作业模板全生命周期交互规范.md`、`references/dag/dag-definitions-v2.json` | Chat 默认**表格总框 + 详细有序列表**一次并行问完 `ready` 层，强依赖串行；Voice 实时语音自动降级 ≤30 词/45 字单问、禁 Markdown |
| **模式 B · 实修禅观与材料核验** | 禅坐/行禅观察、实修体验梳理、外部佛法文章/讲座核验；教理专家辨析转 `pariyatti` | `references/study/dhamma-index.md`、`references/study/signal-router-dhamma-study-v2.0.md` | 走 `references/study/权威典籍框架.md`（优先本地 Markdown + `tipitaka_cli.py`，PDF 回跳用 `../term-page/scripts/`） |
| **离线多视角包（可选）** | 用户明确要求离线多视角拆分文本 | `references/packets/signal-router-mind-shuli-v3.0.md` + `scripts/build_mind_packets.py` | 过程包只落临时目录，绝不写入 Vault |

按需读取模式 A 分支与模块化 Prompt 积木：
- 分支：`references/捷智尼师见解分支作业单.md`（`J0..J20` + legacy `step*`）、`references/四圣谛认知重构作业法.md`、`references/一念之转四问三反转指南.md`、`references/正语五准则与非暴力沟通词库.md`；模板索引见 `references/study/templates/index.md`（想蕴八步与四圣谛两套子表互不混串）。
- Prompt 积木与实时语音精简版：`prompts/README.md`、`prompts/blocks/core-guards.md`、`prompts/blocks/channel-and-closing.md`、`prompts/voice-project-compact.md`。

## 边界分流

- 查经号、巴利词汇与多译本对照 → `tipitaka`（印本页码/注疏对齐 → `wikipali`）；戒律/学处/阿毗达摩/七论教理专家问答 → `pariyatti`；正式三语术语页 → `term-page`
- 常规学习计划、IR/FSRS 与日程排程 → `learning`；身体症状与健康风险 → `health-diet`；术数排盘 → `metaphysics`；聊天记录只读拉取 → `whatsapp` / `wechat`

## 输出契约

- **模式 A 对话期（Chat 端）**：先把已知事实与情绪填入所选体系表格总框（缺口留空标 `#编号`），再以详细有序列表一次问完同层独立缺项；强依赖节点下一轮串行。允许随时推翻前文，直至全部必选格闭合。
- **模式 A 对话期（Voice 实时语音端）**：共享同一 DAG，每轮仅 1 问、≤30 词（中文 ≤45 字）、零 Markdown 与术语黑话。
- **模式 A 结案三环（按需）**：① 结构化结案作业单（三层证据分离 + 未闭合标 `未完备结案`）；② **本人声口成品**（按三层 Context 读私有 `个人语言风格档案.md` + 近期净切片 + 目标对象 30d 语域，过 `AN 5.198`/`AN 5.167` 与 `MN 61`）；③ 可选**手写照抄底稿图**（`imagegen` 生成三色笔白纸草稿，供用户照抄到纸本而非直接截图发送，出图必目检），用户确认后落盘 Vault（`个案/个体梳理/` 与 `5_Attachments/学习卡片/想蕴梳理卡片袋/`）。
- **模式 B 法义/禅修期**：遵循 `governance/contracts/output-contract.md` 输出五要素（问题范围、结果、原典定位与已读上下文、限制/反证与证据状态、下一步），未核原典标「待核」。

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/patipatti`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
