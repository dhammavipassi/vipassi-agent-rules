---
name: patipatti
description: "佛法实修与心念梳理：情绪崩溃/自伤危机先安全中断；吵架心堵、焦虑嗔恨时一步一问梳理（想蕴八步/一念之转/NVC）；禅坐观察、实修体验梳理与佛法材料核验。边界：查经文→tipitaka；戒律/阿毗达摩/教理专家问答→pariyatti；术语页→term-page；排程→learning；急症→health-diet。"
metadata:
  author: dhammavipassi
  version: "2.0.0"
  category: patipatti
---

# 佛法实修与心念梳理（patipatti）

南传上座部实修与心念梳理入口（与三藏检索 `tipitaka`、教理专家问答 `pariyatti` 明确分工，以巴利三藏与义注为唯一法义权威），双模分流：先过 **P0 安全与医疗门**，再按意图进入 **模式 A（心念个案梳理）** 或 **模式 B（实修禅观与佛法材料核验）**。

## P0 安全中断门与硬约束

0. **现实危机优先中断**：自伤/自杀冲动、暴力、虐待、人身侵害或严重精神危机，立即停止一切梳理与反转，严禁受害者归责，即刻给求助渠道（400-161-9995、110/120）。
1. **身体医疗警讯先分流**：胸痛、呼吸困难、持续失眠、用药反应、损伤或明确医疗风险，先转 `health-diet`，不得把不适预设为禅修或梳理反应。
2. **干净室推理铁律**：严禁检索或读取 `2_Areas/Dhamma-Practice/修行实践/修行记录/心念日记/` 与历史个案记录套版模仿，仅以当场输入与巴利三藏/权威典籍独立推导。
3. **不虚构出处与师承**：经文引用必核本地原典定位（`[[书名#定位]]`），未实开原典标「待核」；作业体系只标包内实载来源（帕奥禅法·古源尊者、捷智尼师、拜伦·凯蒂、NVC）。
4. **显式保存与私域隔离**：默认对话交付；仅经用户明确确认后才调 `scripts/save_citta_entry.py` / `scripts/save_daily_shuli.py` 落盘，私域梳理与禅修体验严禁流入公域内容。

## 交接进入协议

受委托进入时直读命中模式入口（同会话已读免重复读取），P0 安全门与单轮一问优先；带 `KA-...` 烦恼图谱种子时读 `references/烦恼图谱交接协议.md`。由 `learning` 委托咨询法义或方法时，按交接块回传 `method_ref`、`evidence_context`、`risk_context`、`output_contract` 与 `next_action`，控制权立即回到 `learning`；其他场景有 `return_to` 按挂起锚点回传状态（不带入私域原文），否则直接交付结果。

## 双模路由与读取顺序

- **权威层次（典籍为体、体系为用）**：未显式选定作业体系时默认典籍优先；经文与术语出处检索委托 `tipitaka`，回传坐标与置信状态后控制权回到本次梳理，不另起个案。

| 模式 | 触发场景 | 1-hop 入口 | 行为边界 |
|---|---|---|---|
| **模式 A · 心念个案梳理** | 吵架心堵、委屈生气、焦虑执念、想蕴八步/一念之转/NVC 个案 | `references/五阶启发式心念流转.md`、`references/四大体系作业模板全生命周期交互规范.md` | 温和口语、单轮严格一问、无事实锚点不进情绪、严禁倾倒答案与教理黑话；H0–H4 最低有效提示 |
| **模式 B · 实修禅观与材料核验** | 禅坐/行禅观察、实修体验梳理、外部佛法文章/讲座核验、打印记录表；戒律/阿毗达摩/经藏教理专家辨析转 `pariyatti` | `references/study/dhamma-index.md`、`references/study/signal-router-dhamma-study-v2.0.md` | 实修材料核验走 `references/study/权威典籍框架.md`（工具位于 `../term-page/scripts/`：`canon_lookup.py` / `pdf_search_toolkit.py` / `verify_batch.py`）；凡涉及三藏坐标与巴利原文事实一律以 `tipitaka/canon_core` 为准 |
| **离线多视角包（可选）** | 用户明确要求离线多视角拆分文本 | `references/packets/signal-router-mind-shuli-v3.0.md` + `scripts/build_mind_packets.py` | 过程包只落临时目录，绝不写入 Vault |

按需读取模式 A 细化分支：`references/捷智尼师见解分支作业单.md`、`references/四圣谛认知重构作业法.md`、`references/一念之转四问三反转指南.md`、`references/正语五准则与非暴力沟通词库.md`；模板索引见 `references/study/templates/index.md`。用户显式点名「古源想蕴八步」或「四圣谛八步重构」时，分别按 `references/四大体系作业模板全生命周期交互规范.md` §想蕴八步梳理法 与 `references/四圣谛认知重构作业法.md` 推进，两套子表互不混串；单步练习与结案落盘见同文件 §单步练习与结案落盘。

## 边界分流

- 查经号、巴利词汇与多译本对照 → `tipitaka`；戒律/学处/阿毗达摩/七论等教理专家问答 → `pariyatti`；新建/修复正式三语术语页 → `term-page`
- 常规学习计划、IR/FSRS 与日程排程 → `learning`；身体症状与健康风险 → `health-diet`；术数排盘 → `metaphysics`

## 输出契约

- **模式 A 对话期**：1–3 句温和共情 + 单个开放式提问，无表单腔与 Markdown 表格；用户确认结案后按所选模板输出 Markdown 作业单（第 0 步事实原点 → 情绪拆包 → 浅层等式 → 证成性挑战 → 深层邪见 → 因果重构 → 受转变 → 结案）。
- **模式 B 法义/禅修期**：遵循 `governance/contracts/output-contract.md` 输出五要素（问题范围、结果、原典定位与已读上下文、限制/反证与证据状态、下一步），未核原典标「待核」。

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/patipatti`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
