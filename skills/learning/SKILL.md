---
name: learning
description: "学习与生命编排总控：资料采集入库、EPUB/PDF/MD 阅读标注、IR 阅读点、FSRS 制卡复习、拆词与日/周/月/年规划复盘及 OmniFocus 对账。边界：术语页→term-page；英语单词/词块词卡→word-card；实修心念→patipatti；教理问答→pariyatti；决策→decision；拆书→ljg；写稿→content；底层→weave；专注→focus-timer。"
metadata:
  author: dhammavipassi
  version: 2.2.3
  category: life
---

# 学习与生命编排总控

编排学习内容链与生命节奏，执行写入只落两份真源：`~/Obsidian` 下的**内容与 IR 排期**、**OmniFocus 任务**（不生 Run Sheet、总清单、次日索引，不提交凭据）；方向与边界读下节三份上位真源，不另建平行规划页。

## 上位真源

规划、复盘、临时空档与跨 Skill 编排先读三份真源：`2_Areas/Personal/自己/法观.md`（归趣、心法、愿景、生命领域）、`2_Areas/Personal/自己/法观-当前现实.md`（地点、生活档位、每日时间窗、硬约束）、`2_Areas/Personal/自己/2027-年度规划.md`（§一目标、§二本期边界、§三当前因缘载体表；跨年换为 `法观` 顶栏指向的当前阶段规划）。若 `~/Github_projects/Guardian-OS/state/active_reality.json` 存在且日期窗覆盖当天，同时读取作为**实时场景覆层**（多源实证或本人确认的离家场景、`home_rhythm_applicable=false`、静默窗与睡眠提醒优先于静态居家假设；缺失或过期回退 `法观-当前现实.md`，绝不静默改写使命真源）。再读 `0_System/weave/learning-orchestration.md` 与 `.irdeck`/OmniFocus 运行态。当前现实与年度边界优先于计划量；改 `法观` 或 `法观-当前现实` 交 `profile` 预览确认后写入，改年度目标/边界/载体表先经 Owner 拍板。`1_Projects/总控视图/生命架构全景图.md` 由 `scripts/render_life_architecture.py` 从三份真源 + OmniFocus 自动投影生成，只读、内容未变不重写、不手改。

## 第一不变量：日日有修

强度高峰/恢复交替；按当前载体拉取式推进，不设 14 天强排满，不批量新建阅读点、不补债，单日容量见 `learning-orchestration.md`「每日阅读容量」。IR 写入后必跑 `python3 {baseDir}/../weave/scripts/verify_irdeck.py --overview`：单日超载与 `estimatedMinutes` 缺失是硬门禁；排期空档与尾部余量只作编排提示，不得为消除提示硬凑阅读点。

## Workflow

`阶段 1 采集 → 1.5 完备性 → 2 入库 → 2.5 IR 编排 → 3 链接 → 4 消化八步 → 5 创作 → 6 沉淀 → 7 复盘`

内容链产阅读点，日编排排入当天时间块，OmniFocus 管提醒执行；生活扰动直改两真源。

## Router Rules

| 用户意图 | 入口文件 |
|:---|:---|
| 今天怎么安排、今天学什么、时间线 | `references/daily-planning.md` |
| 有几小时空、空出一段时间该做什么、临时空档 | `references/daily-planning.md` §临时空档建议 |
| 推迟、顺延、今天不学了、重新排任务 | `references/daily-planning.md` §生活扰动处置 / §今日剩余停做；`scripts/llo_tx.py` |
| 临时事件、临时任务、新机会、计划被打断、这件事要不要做、怎么排 | `references/event-triage.md`（捕获→澄清→判决→写回→回归） |
| 周/月/季/半年/年规划复盘（含月末载体复核、年末归趣重述） | `references/periodic-review.md` |
| 调整年度目标、更换因缘载体、切换生活档位 | 先读三份上位真源；`法观`/`法观-当前现实` 交 `profile` 预览确认，`2027-年度规划` 载体表经 Owner 拍板后同步重排日历与 OmniFocus |
| 查看/调整/分析 OmniFocus | `references/omnifocus-command-ssot.md` |
| 开始学 XX、继续学习 | 读专题 `.irdeck` 的 `deck.settings.learning`，恢复最早未完成阶段，再按下行进入 |
| 采集资料、完备性检查 | 阶段 1/1.5：`references/learning/stage-1-2-acquire-ingest.md` |
| 输入含 URL，或要抓取/检索/监听 X、Reddit、小红书、B站、YouTube、GitHub、知乎、豆瓣、V2EX、公众号、付费墙、音视频 | 交 `search`：URL 先跑 `{baseDir}/../search/scripts/route_url.py`；非 URL 意图按 `../search/references/引擎契约.md` 的意图×平台表选引擎；再回阶段 1/2 入库 |
| 入库 | 阶段 2：`references/learning/stage-1-2-acquire-ingest.md` |
| IR 录入编排、链接导入 | 阶段 2.5–3：`references/learning/stage-2.5-3-ir-link.md` |
| 读完了、处理标注、这轮标了什么、高亮/批注怎么处理 | `references/learning/reading-marks.md` §唯一决策表；`scripts/extract_reading_marks.py`、`scripts/llo_tx.py` |
| 怎么标、该用哪个颜色、某个标注什么意思、忘了格式、想简化标注 | `references/learning/reading-marks.md` §速查 |
| 阅读中的疑问、再读、制卡、摘录、双链、IR 日历回跳、FSRS 复习 | `references/learning/weave-operations.md` §阅读中的输入与对应动作；术语→`term-page`，运行态→`weave` |
| 某个英文单词/词块怎么讲、原始画面、近义词边界、要一张词卡 | `word-card`（按需解码卡；默认不进 FSRS） |
| 一次多个阅读请求、并行处理 | `references/learning/weave-operations.md` §多请求并行与主线程验收 |
| 对读组录入、三语对齐并进 | `references/learning/parallel-reading-group.md` |
| 书籍元素勘察、格式对齐 | `references/learning/book-element-survey-and-align.md` + `task-checklist-protocol.md` |
| 消化八步、苏格拉底、抓手自推、掌握度 | 阶段 4：`references/learning/eight-step-digestion.md`、`socratic-digestion-mode.md`、`evidence-grading-and-mastery-markers.md` |
| 回读原文；制卡 / FSRS制卡 / 选区制卡 | 阶段 4 步骤 6：`references/learning/eight-step-digestion.md` §步骤6 |
| 写篇文章做个卡 / 单次创作可视化 | 阶段 5 单次创作：`references/learning/stage-5-7-create-settle-review.md` §阶段5 |
| 学习产出要做发布级视频（B站/YouTube/视频号） | 走 `content` 学习中单主题入口 A 档；步骤 6/7/8 或主题案成熟门 + `c3b_admission`（锁 `node_id`，`.irdeck` 须绑定本节点）；`media` 只做阶段 4 学习可视化，不直接发布 |
| 收到 `content@c3b_admission` 回流补学、未学透主题补齐 | `references/learning/cross-skill-handoffs.md` §c3b 回流；补阶段 1–4/步骤 6–8 后按 `return_to` 回传 |
| 沉淀 | 阶段 6：`references/learning/stage-5-7-create-settle-review.md` |
| 复盘 | 阶段 7：`references/learning/stage-5-7-create-settle-review.md` |
| 学习排期、推迟、暂停、跨 Skill 交接、主题案进入学习 | `references/learning/cross-skill-handoffs.md`（主题案见 §主题案桥） |
| 今天所有任务都不会再做了 / 今天不学了 | W-S.1：`references/daily-planning.md` §今日剩余停做（直接执行不追问） |

## 交接进入协议

先读路由再读命中入口，输出附已读清单；有 `return_to` 按其回传。

## c3b 回流补学

收到 `return_to: content#<date>/<slug>@c3b_admission` 时，按 `references/learning/cross-skill-handoffs.md` §c3b 回流：先核对 `.irdeck` 是否已绑定回流节点（`node_id` / `node_ids`），再读专题或主题案状态，补阶段 1–4/步骤 6–8；学透后回传 `digest_ref`、`current_step`、`next_action`、`acceptance`，不直接进入 `content` 创作。

## IR 专题与创作节点绑定

- `content` 的 `c3b_admission` 会核验 `.irdeck` 的 `deck.settings.learning` 是否显式绑定本节点；绑定/换绑统一经 `../weave/scripts/ir_ops.py --set-learning` 写 `node_id` / `node_ids`（形如 `D1.1`），禁止跨题冒用。
- 受控枚举：`evidence_state ∈ ai_draft/user_source_checked/practice_checked/stable`；`practice_state ∈ not_started/in_progress/practice_checked/stable`；`maturity ∈ skeleton/preview_ready/source_ready/study_active/practice_ready/verified/archived`；`current_step` 为 1–8 整数。
- `content` 的 full/direct 准入要求 `evidence_state ∈ practice_checked/stable` 或 `maturity=verified`，fast 放宽到 `user_source_checked`；步骤 7 费曼反转通过后可作为 `c5d_digest` 的复用证据（`step7_passed=true` 仍由 `workflow.py` 直查 `.irdeck`）。

## 数据与外部边界
- **Vault 只收最终阅读对象**：整本 Markdown（仅图片/版式为本体时留 PDF/EPUB）；`.survey.md`、日志、报告留项目后端。单书直放领域目录，多书建系列目录。
- **图片上云**：用 `scripts/upload_images_to_cloud.py` 上传替换 URL，Vault 不留 `media/`、`images/`（`5_Attachments/学习卡片/<专题>/` 除外）。
- 专题生命周期真源为 `.irdeck` `deck.settings.learning`；全局策略见 `learning-orchestration.md`。
- 任务真源 OmniFocus（带 `correlation_id`）；`${OMNIFOCUS} forecast/sync-json/sync/completed/changed/review/review-project` 交 `omnifocus`。专注→`focus-timer`，Weave/PDF++→`weave`，术语→`term-page`，经文→`tipitaka`，教理问答→`pariyatti`，实修心念→`patipatti`，拆书/概念降秩→`ljg`，外部信号研判→`signal`，写稿/发布级视频→`content`，阶段 4 学习可视化→`media`，个人档案/法观改写→`profile`，健康饮食→`health-diet`，术数→`metaphysics`，茶学→`tea`。
- 全局与项目 `AGENTS.md`（防御预算、正向编排、删文件 `mv ~/.Trash/`、凭据冷热分离禁调 `op`、窄搜分段读）优先统摄本包。

## 常见踩坑（Gotchas）

- **禁手改 `.irdeck`**：建点走 `import_to_ir.py`，改期/状态走 `ir_ops.py`（自动触发 `ir_post_write.py` 级联），并以 `python3 {baseDir}/../weave/scripts/verify_irdeck.py --check-runtime-cache` 验收。
- **停做禁伪造完成**：当日不做用 `${OMNIFOCUS} drop <id> YYYY-MM-DD` 或 `llo_tx.py stop-today`，禁用 `complete`。
- **只承接当天 `T`**：远期队列只留 IR，不为未来预建 OmniFocus 执行链；当天任务也必须经用户明确确认后写入。
- **标注提取只读**：`extract_reading_marks.py` 与 `llo_tx.py marks-plan` 仅产计划，写入前核对槽位去重。

## Output Contract

直出简洁回执：`current_step` / `next_action` / `route` / `acceptance` / `evidence_state`；跨 Skill 交接按 `cross-skill-handoffs.md` 直传，零公文块。排期说明目标日、幂等跳过项与回读结果；回读未过不得报完成；移动端另做设备验收。

## 参考入口

- `OMNIFOCUS="{baseDir}/../omnifocus/scripts/omnifocus-sync.sh"`；IR 工具 `{baseDir}/../weave/scripts/`、`../weave/references/workflows.md`；模板 `references/templates/`。
- 快照、日编排预演、事务与出库：`scripts/llo_snapshot.py`、`scripts/llo_materialize_day.py`（只产建议载荷，不自动写 OmniFocus）、`scripts/llo_tx.py`、`scripts/capture_topic_seed.py`；入库：`scripts/ingest/`；横切规范：`references/learning/obsidian-interaction.md`、`references/learning/domain-config-protocol.md`、`references/domain-registry.yml`。

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/learning`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
