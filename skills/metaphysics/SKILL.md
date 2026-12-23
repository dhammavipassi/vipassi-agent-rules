---
name: metaphysics
description: "术数排盘与占断：八字、紫微、六爻、奇门、梅花、六壬、太乙、七政、择日风水、塔罗占星等 22 体系，算命/运势/卜卦/排盘起卦与流年合盘走 mingyu 等本地引擎。边界：决策纠结→decision；系统学习→learning；术语页→term-page。"
metadata:
  author: dhammavipassi
  version: "1.0.0"
  category: metaphysics
---

# 术数排盘与占断（metaphysics）

覆盖八字、紫微斗数、综合印证、铁板神数、六爻/周易、梅花易数、奇门遁甲、大小六壬、金口诀、太乙神数、七政四余、黄历择日、风水堪舆、西方占星/合盘、塔罗/雷诺曼等 22 术数体系；引擎排盘与经典推演严格分层。

- **触发与输入**：用户给出出生参数（公历/农历、经度与真太阳时口径）、起卦/起局参数或具体术数体系与问题，要求排盘、起卦、流年大运、合盘、择日或术数方法论证。

## 边界与干净室铁律

- 决策僵持与多方案利弊权衡 → `decision`（其 S4 决疑起卦再委托本包）；系统学习计划与阅读排程 → `learning`；新建正式术语页 → `term-page`；身体症状与临床医疗判断 → `health-diet`。
- **真太阳时法度**：正式八字/紫微命理一律以**真太阳时**为唯一排盘口径；出生时刻落在时辰交界 ±15 分钟内强制复核，不直接用钟表时速查盘定论。
- **干净室推理红线**：排盘、起卦、定格局用神与断语推演全流程严禁检索或读取 `2_Areas/Metaphysics/个案占断/`、`实战回验/` 或历史 `研读笔记.md` 套版模仿；仅以本轮输入与权威典籍（`references/authority-sources.md`）独立推导；推演与落盘解耦，未获用户明确保存授权不提前探测或写入目录。
- **隐私红线**：公网通道与外部输出严禁暴露个人阳历生日、出生地经纬度与四柱原盘；私下背景仅作现实校准，不写入当事人阅读成品。

## 交接进入协议

受委托进入（如 `decision` S4 决疑起卦或 `learning` 方法/实盘咨询）时直读本文件执行管线与 `references/index.md`（同会话已读免重复读取）；`decision` S4 阶段 A 只返回**纯盘面（无任何解读）**，阶段 B 才在干净室返回原典规则论证、不替对方编排人生决定；由 `learning` 委托咨询方法或实盘回验时，按交接块回传 `method_ref`、`evidence_context`、`risk_context`、`output_contract` 与 `next_action`，控制权立即回到 `learning`；其他场景按 `return_to` 回传请求方。

## 执行流程（排盘子管线 + 方法层）

1. **开场形态与参数校验**：八字/紫微先定分析口径（八字独立 / 紫微独立 / `zonghe-yinzheng.md` 综合印证）与受众形态（研究留档 vs 当事人成品）；缺关键参数立即停并补问。
2. **非写入规划与引擎健康检查**：
   - 运行 `bash {baseDir}/scripts/route.sh --system <体系> [--engine <引擎>] [--topic <主题>]` 获取纯规划 JSON（`writes_files: false`）；
   - 运行 `bash {baseDir}/scripts/health-check.sh` 校验 `mingyu` / `taibu` / `fatecat` / `lunar-javascript` / `iztro` 可用性（引擎列表见 `references/engine-table.md` 与 `references/mcp-setup.md`）。
3. **调引擎出盘面 + 查原典论证**：先出结构化计算 envelope，再按 `references/index.md` 单跳加载对应体系方法文件（八字流年/大运前必读 `references/koujing-caijue.md`）；涉天纪/倪海厦按 `../health-diet/references/nihaisha-evidence-search.md` 对照板书与 PDF。
4. **验收与显式落盘**：先对话交付；仅经用户明确确认保存后写入 `研读笔记.md` 实盘验证、`实战回验/` 或 `个案占断/`，写后跑 `test -s` 校验非空（桌面环境以 Obsidian `newtab` 打开核对，无头或远程环境跳过界面打开）。

## 输出契约与阻塞回退

遵循 `governance/contracts/output-contract.md` 与 `references/output-templates.md`，分开呈现：**① 参数与真太阳时盘面 ② 引擎计算回执 ③ 原典规则与定位（未核标「出处待考/待核」） ④ 现实限制与反证 ⑤ 待回验问题与写入授权状态**。缺参数、引擎失败或原典未核时停在对应环节，不伪造稳定断语；回传对象：决疑→`decision`，学习回验→`learning`。

## 核心参考索引

总入口：`references/index.md`（索引全部 22 体系方法卡、引擎表、路由规则与输出模板）。

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/metaphysics`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
