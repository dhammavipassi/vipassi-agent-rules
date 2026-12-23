---
name: health-diet
description: "健康评估与饮食管家：症状、发烧、失眠、疼痛、用药与过敏先查急症红线再分风险（可加中医体质）；中午/今晚吃什么、晚饭、三餐采购、入库与标记已吃，读写本地库存与饮食仪表盘。边界：情绪心结→patipatti；排盘→metaphysics。"
metadata:
  author: dhammavipassi
  version: "1.0.0"
  category: health-diet
---

# 健康评估与饮食管家（health-diet）

合并临床健康信息整理与一人食极简饮食闭环的专精 Skill：先过**急性医疗红线与过敏/忌口安全闸门**，再分流进入**健康评估分支**或**饮食管家分支**。

- **触发与输入**：用户描述身体症状、失眠、疼痛、用药、过敏、运动损伤或体质调理问题；或询问中午/今晚吃什么、三餐周计划、下山买菜、食材入库、营养缺口与标记已吃。

## 安全门与核心边界

- **急症红线优先**：多域问题并存时，医疗风险与过敏/医嘱忌口一律优先处理（顺序影响交付时先交用户选择）；呼吸困难、严重胸痛、意识改变、大出血、突发瘫痪/言语障碍、严重腹痛、持续抽搐、疑似中毒、严重过敏反应或自伤/伤人风险，立即建议联系急救或就医，不展开长分析。
- **过敏与疾病忌口优先走健康分支**：凡涉及食物过敏、医嘱忌口、疾病饮食限制或体质辨识本身，一律先走 `references/dual-path-framework.md`；日常食谱与库存执行走 `references/diet-index.md`。
- **不替代临床面诊与处方**：不作确诊声明，不建议自行启停或更改处方药剂量；传统中医视角（按需读本地参考 `~/Github_projects/community-skills-sources/metaphysics/TCM.Skill` 或 `references/nihaisha-evidence-search.md`）仅作补充，不输出药方剂量与自行针刺方案。
- **跨包边界**：情绪冲突与心念个案梳理 → `patipatti`；术数排盘与命理体质结构推演 → `metaphysics`；品茶选茶与冲泡工艺 → `tea`；个人基础档案读写（`法观.md` §0–§4/§6–§7）→ `profile`；建正式健康/中医/功法术语页 → `term-page`。向上述包委托且需回接本轮时统一带 `return_to: health-diet#<session>@<stage>`。
- **隐私与读写白名单**：健康日志仅读 `法观.md` §0 YAML、`法观-健康与功法.md` `personal-rules`、`AppleWatch-AI/data/derived/receipts/YYYY-MM-DD.md`；饮食闭环独占 `法观.md` **§5 当前生鲜库存**与 `法观-饮食仪表盘.md` `#bridgeData`（统一走 `scripts/write_diet_bridge.py` 的 `pantry-add` / `record-meal` / `patch`，原子双写且不触碰 `法观.md` 其他节）；健康记录落盘仅经用户明确确认后调 `scripts/save_health_analysis.py`。

## 交接进入协议

受委托进入（如 `patipatti`、`signal` 发现身体/医疗警讯，或 `learning` 咨询健康/饮食方法）时直读本文件安全门与命中分支参考（同会话已读免重复读取）；由 `learning` 委托时，按交接块回传 `method_ref`、`evidence_context`、`risk_context`、`output_contract` 与 `next_action`，控制权立即回到 `learning`；其他场景有 `return_to` 按挂起锚点回传结果，否则直接交付请求方。

## 分支路由与执行流程

| 分支 | 触发信号 | 1-hop 入口 | 配套本地脚本 / MCP |
|---|---|---|---|
| **健康评估与风险分层** | 症状、失眠、疼痛、用药、过敏、运动损伤、睡眠恢复、中医体质与经方/倪海厦证据核验 | `references/dual-path-framework.md`、`references/nihaisha-evidence-search.md` | `scripts/save_health_analysis.py`（用户明确确认后落盘） |
| **饮食管家与仪表盘闭环** | 中午/今晚吃什么、今天三餐、周计划、下山买菜、我买了…、就吃这个/标记已吃、营养缺口 | `references/diet-index.md` | `scripts/write_diet_bridge.py` + `gamito` MCP + `nutribalance` MCP |

### 执行步骤

1. **红线筛查**：先过急症与过敏/医嘱忌口闸门；触发急症立即给出就医建议。
2. **健康路径**：按 `dual-path-framework.md` 整理已知事实与缺失信息 → `red`/`yellow`/`green` 行动优先级 → 下一步与观察升级条件 → 可选传统视角。
3. **饮食路径**：按 `diet-index.md` 读场景与库存（`法观.md` §5 + `gamito` + `write_diet_bridge.py get-consumption`）→ 过寒凉生冷硬过滤与体质/营养核验（`nutribalance`）→ 先对话给出候选方案并按 `diet-index.md` 同步更新 `#bridgeData.recipes[]`（`patch`）；**仅在用户明确确认已吃、采购或入库后**再调用 `append-consumption` 或更新库存 → 提示打开/刷新 `法观-饮食仪表盘.md`。

## 输出契约

遵循 `governance/contracts/output-contract.md`：
- **健康评估**：输出「风险分层（`red`/`yellow`/`green`）→ 已知事实与缺失信息 → 下一步 → 依据与上下文 → 非诊断边界」。
- **饮食日常问餐/采购/标记已吃**：走日常轻轨回执（菜谱/清单 + 库存与工具依据 + `write_diet_bridge.py` 真实命令回执 + 下一步）；对话方案必须与 `#bridgeData.recipes[]` 一致。

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/health-diet`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
