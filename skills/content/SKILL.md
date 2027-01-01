---
name: content
description: "图文、音频、视频的统一创作入口：定题→c3b_admission 消化资格→调研核查→c5d 费曼白话消化/画面蓝图→c6 唯一内核→c6b 蓝图→c7 拍板→c8 派生 media/视频。含选题定题、写稿（公众号/小红书/X 稿）、去AI味、iMedia 排版发布、社媒互动运营（评论分析与回复草稿、参与讨论）、发布复盘与每日策略复习（走 workflow.py）。边界：单件生图/封面/视频成片制作→media；抓取→search；管道故障→pipe-rescue。"
metadata:
  author: dhammavipassi
  version: "1.1.0"
  category: content
---

# 图文、音频、视频的统一创作入口（content）

图文、音频、视频都从这里进入：从定题、`c3b_admission` 消化资格、调研核查、`c5d_digest` 费曼白话消化、`c6_kernel` 唯一内核、`c6b_blueprint` 画面蓝图、`c7` 作者拍板，到 `c8` 派生委托 `media`/视频生产，再到发布与复盘。视频是 c8 的出口，不是入口。`c2` 按 `workflow.yaml` `source_zones` 分区扫描：`dynamic` 公域动态空间（`3_Resources/Auto-Feeds` 任意平台目录，减私域排除列表）× `corpus` 静态沉淀空间（`3_Resources` 任意领域语料 + 主题案，减 `Auto-Feeds`），产出 `源料归集.md` + `source-candidates.json`。两头收敛（`converged` = 动态问题 × 静态沉淀，须 `dynamic_refs` + `corpus_refs` + `why_now`）是主议程；`corpus`/`seed`/`theme` 是静态沉淀次议程；`signal` 只供时机；`practice` 与私域日志不进 `full` 轨自动议程。

- **触发与输入**：用户要求每日选题、写公众号/小红书/X/博客/知乎等平台稿、学习产出转发布（带 `topic_context`）、去 AI 味打磨、写入 `live` 待发区、发布回写、社媒互动运营（评论分析与回复草稿、参与讨论）、发布后复盘、每日策略复习；或问“完整创作流程/步骤”、说“从零做一支视频”。

## 上位真源与阶段门

所有轨道进入 c1 前先读三份真源：`2_Areas/Personal/自己/法观.md`（归趣、心法、愿景）、`法观-当前现实.md`（生活档位、时间窗、硬约束）、`2027-年度规划.md`（§一目标、§二边界、§三当前因缘载体表），并只读检查 `~/Github_projects/Guardian-OS/state/active_reality.json` 作为实时场景覆层（当日有效且出现 `override_active` 恢复/退修档、或 `multi_source_observed`/`owner_confirmed` 命中的内容静默窗时，自动降载或暂停选题与生产，无需等待手改 `法观-当前现实.md`；缺失或过期回退静态真源）。当前内容载体行是「内容表达 · 自媒体 / AI 实践」：**一次只写 1 篇，15:00–17:00 交付窗（15:10 起笔），发完 1 篇并复盘后再定是否续接，可休眠**；60 天内不新开工程仓、管道与采集源，不挤压修行、睡眠与 18:00 离屏。载体休眠、退修/恢复档或现实承载不足时不自动选题与生产；Owner 点名的必要动作也只按当前现实承载执行，不反客为主。

## 边界与红线

- **唯一入口**：所有形态先进入本 Skill 总链；`media`/`video` 只接 `c8_form` 委托，冷启动正式发布视频且无上游 `content` run、`c3b_admission`、`c7` 时必须回转本 Skill，不得直接开工。
- **跨包边界**：单件生图、封面、小红书图卡、漫画、信息图、PPT、视频成片、播客配音与作曲 → 委托 `media`（带 `return_to: content#<run_date>/<slug>@c8_form` 与 `node_id`/`c3b_admission`/c5d/c6b/c7 源件回执）；读本入 Weave IR / 收口 → `weave`（`import_to_ir.py` / `ir_ops.py`）；项目落地页与工程前端 UI → `frontend-design`；纯站内检索与抓文 → `search`；外部链接采用/真伪研判 → `signal`；深度概念拆解与铸卡 → `ljg`；学习八步消化与排程 → `learning`；采集脚本报错与故障任务消账 → `pipe-rescue`（带 `return_to: content@c2_sources`）。
- **单写者与私域公域红线**：`content` 通过 `scripts/topic_pool.py` 独占 `选题库.md` 写入权（含私域红线机检）；禅修觉受、心念个案梳理、个人命盘、家人 PII、私人聊天原文及**受限不外传的内部/师承课件（如广法尊者企微解剖课）**严禁进入公域稿件；所有外部发布与账号操作必须获 Owner 显式授权，底稿确认 ≠ `live` 写入授权 ≠ 公开发布授权。
- **反自签与品味隔离**：`c5d_digest` 消化卡与所有 `blocked_on: owner` 阶段严禁 Agent 自签；未发布共创期的品味与雷区偏好通过 `品味回执.md` 经 Owner 授权写回 `创作资产.md#2.9`（`c1_context` 全轨自动加载，写回统一走 `workflow.py taste-writeback`），与正式发布复盘（`§5`/`§8`）严格隔离。
- **五次确认减负**：`full` 轨只保留中枢 `§9.3` 五次有意义确认（`选题.md`、`消化卡.md`、`作者确认.md`、`授权-live.md`、`授权-发布.md`）；`c3b_admission` 在 `full` 为机器门，复用真人签名；`选题总览.md` 由 c3（`full`）或 c3b（`direct`/`fast`）按 `node_id` 自动投影批注，不再做 0/244 前置死锁。

## 交接进入协议

受委托进入（如 `learning` 阶段 5〔步骤 7 费曼反转后〕携带 `topic_context`、`signal` 核查后直转 `--track direct`、主题案成熟门转 `c3b_admission`）时，先读本页执行器命令与 `references/创作总链.md`（同会话已读免重复读取）；先校验 `node_id` 与 `c3b_admission`，`learning` 交接再走 `workflow.py enter --topic-context <json>` 校验 `references/contracts/topic-context.schema.json`；回传结果：当 `topic_context` 携带 `ir_topic` 或 `return_to` 时，完成 `c11_writeback` / `c12_review` 后调用 `../learning/scripts/capture_topic_seed.py feedback-to-learning`（或 `../weave/scripts/ir_ops.py --set-learning`）回写 IR 专题并向 `return_to` 回传产物路径与发布状态；临时切走其他 Skill 时统一传 `return_to: content#<run_date>/<slug>@<stage>`。

## 核心工作流执行器（`workflow.py`）

`c2_source_intake` 落 `{run_dir}/源料归集.md` 与 `source-candidates.json`（`source_type ∈ converged/timely/corpus/seed/theme/signal/practice/owner`；`timely+propose` 须覆盖 ≥2 个公域 Auto-Feeds 平台，`signal`/`practice` 不得 `propose`）；`c3_topic_select` 经 `workflow.py slate` 展示去噪分类表（自动隐藏内部编号与 slug），`选题.md` 引用 `S-xx` 时核对存在且 `verdict=propose`，节点须已登记或先经 `topic_state_tx.py add-node` 立新节点。

`c3b_admission` 在三轨中位于 c4 前（`full` 为机器门复用真人签名，`direct`/`fast` 须 Owner 亲签），按五选一路径核验磁盘真证据并锁定 `c4` 非对称检索空间 `retrieval_mode`：`learning`（`.irdeck` 达标且绑定本节点，fast 放宽至 `user_source_checked`）、`主题案`（成熟门 + 四件事）、`一手实战`（Owner Opt-in 亲签 `口授.md` + `practice` 物证；原典强约束域骨架禁裸直通）、`动态沉淀`（`bottom_up`：公域 `动态锚点` + 静态 `沉淀锚点` 或纯时效显式 `无`）、`沉淀扩检`（`top_down`：本地 `3_Resources` / Google Drive 挂载或 `gdrive:3_Resources/...` / `主题案/`，非骨架节点可复用既有产物）。`动态沉淀` 与 `沉淀扩检` 过 c3b 不提前升 `有据`、c4 严禁免调研，必须分别执行全网社区扩展检索（`search`/DeepResearch）或本地+Google Drive 四层只读栈跨典籍聚拢，在 `调研/<通道>/` 落非空原始件并编出人类阅读空间 `调研/读本.md`（≥2 独立去回声源），经 c5 核查通过后晋升 `有据`，再由 Owner 通读 `读本.md` 后完成 `c5d_digest` 亲签费曼消化门。未通过 c3b 带 `return_to: content#<date>/<slug>@c3b_admission` 回转。

- **状态写者与一次性回写**：节点五态只经 `topic_state_tx.py` 推进（c3b→`有据`、c8→`形态就绪`、c9→`在产`、c11→`已发`，新增节点走 `add-node`）；`topic_pool.py` 独占池区 `select`/`assess`/`mark-published` 写入；c8 非纯文本须校验 `artifact-manifest.json` 身份（`work_id`/`run_date`/`node_id` 与 `state.json` 一致）；c11 由 `workflow.py advance` 原子回写（池区/节点/输出计划/content-index/`feedback-to-learning`，日志 `writeback-tx.json`，任一步失败即不推进）；c12 拆即时执行复盘（写下一轮约束文件 next-round-constraints.md）与 7–14 天效果复盘。

- **标准轨（`full`）**：`c1上下文→c2源料→c3选题（节点/确认人）→c3b_admission→c4调研→c5核查→c5d消化→c6内核→c6b蓝图→c7作者确认→c8形态制作→c9待发live→c10发布→c11回写→c12复盘`
- **有题直写轻轨（`direct`）**：`c1上下文→c3b_admission→c4调研→c5核查→c5d消化→c6内核→c6b蓝图→c7作者确认→c8形态制作→c9待发live→c10发布→c11回写→c12复盘`
- **B 档短帖快车道（`fast`）**：`c1上下文→c3b_admission→c4调研→c5轻核查（≥80字，四栏不减）→c5d消化→c7作者确认→c8形态制作→c9待发live→c10发布→c11回写→c12复盘`
- 推进与校验：`workflow.py status` / `advance` / `check` / `graph --track <track>` / `template <stage>` / `slate` / `taste-writeback`；费曼脱壳机检：`python3 {baseDir}/scripts/jargon_gate.py --run-dir <run_dir>`（空目录 fail-closed）。

## 1-hop 核心模块索引

完整意图分发、草稿四态与 c3b 准入细则见 `references/总控路由.md`；问流程、问步骤或说“从零做视频”时先读 `references/创作总链.md`，不要从 media/video 工具文档起答。
- 总链与准入：`references/创作总链.md`、`references/选题与定题.md`、`references/主题案工作流.md`、`references/学习中单主题入口协议.md`
- 立项与源料：`references/主题调研编排.md`、`references/源料就绪与补跑.md`、`references/情报源注册表.md`、`references/电子书获取入库-zlibrary.md`
- 上下文与落点：`references/项目落点索引.md`、`references/平台形态矩阵.md`、`references/通用上下文索引.md`、`references/平台上下文索引.md`、`references/ai-上下文索引.md`、`references/dharma-上下文索引.md`
- 创作与打磨：`references/平台创作.md`、`references/全平台串行创作协议.md`、`references/文本生成后端-gemini.md`、`references/发布前打磨.md`、`references/去AI味负面清单.md`（含 §十黑话脱壳硬规）
- 发布、互动与复盘：`references/发布与回写.md`、`references/生成与发布-平台发布.md`、`references/iMedia发布契约.md`、`references/互动运营流程.md`、`references/发布后复盘与系统优化.md`、`references/每日策略复习与反哺.md`、`references/review/review-routing.md`、`references/review/manual-entry.md`
- 机器契约：`references/contracts/`（`bridge.schema.json`、`platform-capability.json`、`artifact-manifest.schema.json`、`slot-registry.yaml`、`publish-status.yaml`、`topic-context.schema.json`）

## 输出契约与阻塞回退

遵循 `governance/contracts/output-contract.md`：按 `workflow.yaml` 逐阶段落盘产物并验证回执；缺 Owner 授权、`c3b_admission` 未过（无 `{run_dir}/准入单.md`）、`c5d_digest` 消化卡不全、命中 `jargon_gate.py` 黑话堆叠墙或 `check_kernel.py` 报错时立即拒绝推进并列出缺口，保留编辑区草稿不外发。

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/content`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
