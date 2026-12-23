---
name: pipe-rescue
description: "情报管道故障救援引擎：处理管道报错、采集失败、没跑完与 OmniFocus 故障任务，执行扫描→根因修复→最小补跑→验证→消账闭环。边界：例行同步→daily-sync；通用任务→omnifocus。"
metadata:
  version: 0.2.0
  category: maintenance
  author: dhammavipassi
---

# pipe-rescue

人工触发的管道故障救援引擎。报错已推入 OmniFocus「⚙️ 系统推送 / 管道故障」单槽位或当日任务未收官时，按下方六阶段执行根因修复、最小补跑与幂等消账；`_scripts/failure_gate.py` 与 automation-hub digest 是互补账本，恢复后一并消账。架构图见 `architecture.md`。

## 覆盖范围

读取 `references/01-pipeline-matrix.md` 的覆盖范围（8 条生产管道 + 2 条只读识别管道）；机器配置唯一真源为 `scripts/pipelines.conf`。

## 硬约束（全程有效）

1. 日期统一采用管道时区 `Asia/Taipei`（脚本内固定 TZ）。
2. 删除一律走 `mv <path> ~/.Trash/`。
3. 推送统一经 `_scripts/push_omnifocus_task.sh`，禁止旁路直写 OmniFocus；机器槽位只写 `⚙️ 系统推送` 8 容器（无 Due、`--replace`），需要人动手的故障同时登记 `_scripts/failure_gate.py`。
4. 修复只做本地精准 `git add <修改文件>` 提交，不 push 远端、不 stash、不 reset；目标文件已 dirty 则转人工。
5. 改代码前逐文件建 `<file>.bak.<ts>` 备份并持排他锁，回滚只做反向复制，必过仓内测试。
6. `FORCE` 重采仅限「采集真失败且当日无本地源数据」；AI/落盘/推送故障一律复用当日已采数据，首选 `launchctl kickstart`。
7. 消账必过 `scripts/rescue-verify.sh` 证据门；已消账或已恢复时重跑 `rescue-clear.sh` 保持幂等 `exit 0`。

## 交接进入协议

受委托进入（如 `content` 在 `c2_sources` 发现管道报错/故障任务，或 `daily-sync` 分流采集故障）时按路由直读目标参考（同会话已读免重复读取：先核对 `scripts/rescue-scan.sh` 三源 JSON，再按命中阶段读 `references/00-rescue-playbook.md` 或 `references/02-stage-diagnosis.md`），直出结构化救援回执，免附公文块与已读清单；有 `return_to`（如 `content@c2_sources`）时，在 `rescue-verify.sh` 通过并完成 `rescue-clear.sh` 消账后，按挂起锚点回传 `ready` 证据继续下一跳（如进入 `content` 选题）。

## 按需参考路由

- 执行总控：`references/00-rescue-playbook.md`（含主要脚本入口）
- 管道语义：`references/01-pipeline-matrix.md`
- 分段诊断：`references/02-stage-diagnosis.md`
- 推送消账：`references/03-push-surface.md`
- 补跑安全：`references/04-rerun-safety.md`
- 加固规程：`references/05-hardening.md`

## 核心流程（六阶段）

1. **扫描（只读）**：`scripts/rescue-scan.sh [--date YYYY-MM-DD]` 聚合 OmniFocus「⚙️ 系统推送 / 管道故障」故障任务、失败台账与管道状态；同步读取 `python3 ~/Github_projects/_scripts/failure_gate.py show` 与 `~/Github_projects/_scripts/hub/state/digest.md`，输出五形态（完成 / 未收官 / 待消账 / 静默数据丢弃 / 守护空转）及在飞状态。
2. **判定**：归段（采集 / AI / 落盘 / 推送 / 链级）并分流路径（`auto` / `human` / `readonly` / `clear`）；「待消账」直通阶段 5，绝不重跑健康管道。
3. **修复**：按 `references/02-stage-diagnosis.md` 修复根因（≤3 行就地外科修复，复杂逻辑由隔离 worktree 子代理执行），过仓内测试并本地提交。
4. **最小补跑**：`scripts/rescue-rerun.sh <pipeline>`（`x-timeline` settle 失败补跑前必跑 `rollback_dedupe_from_run.py` 回滚去重库）。
5. **验证与消账**：`scripts/rescue-verify.sh <pipeline>` 通过后，执行 `scripts/rescue-clear.sh --date <date> --apply` 勾销 OmniFocus 故障任务、回收 `.pushed` 戳、归零 `.attempts` 并解冻 G2 锁；同时用 `resolve_omnifocus_alert.sh` / `failure_gate.py resolve-latest` 关闭对应 Gate/digest 账本。
6. **回执与落盘**：写入 `~/.local/state/pipe-rescue/` 台账，终端仅输出精简三项回执。

## 输入与输出

- **输入**：用户报错描述、OmniFocus 故障任务或目标日期（默认 `Asia/Taipei` 当日）。
- **输出**：轻量救援回执表（仅含 **根因定位 + 最小补跑回执 + 消账状态**，附必要人工动作项与台账路径），零公文模板。

## 阻塞处理与验收契约

- 扫码/Cookie/CAPTCHA/TCC 权限阻断保留故障任务并输出操作指引；OmniFocus 探针 15s 超时自动降级双源扫描与 `pending-clear-<date>.json` 排队。
- 健康在飞静默观察；仅僵滞在飞（>15m 零推进且探针失败）执行 `SIGTERM → SIGKILL` 清锁接管。
- 验收底线：修复必附测试退出码 `0`，勾销必附 `rescue-verify.sh` `verdict=pass` 证据，已消账重跑幂等 `exit 0`。

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/pipe-rescue`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
