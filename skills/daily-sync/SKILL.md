---
name: daily-sync
description: "日常同步引擎：今日同步、更新 Skill/项目/GitHub 仓库/社区源与部署闭环；仅查更新用 --check。边界：建改 Skill→qiaomu-meta-skill；仓库治理→governance；管道报错救援→pipe-rescue。"
metadata:
  version: 2.9.0
  category: maintenance
  author: dhammavipassi
---

# daily-sync

负责多仓与插件日常同步一镜到底：用户要求同步/更新时一次执行完成全部闭环；用户只想查看更新时跑只读检查（`--check`），零写副作用、异常返非零退出码。架构图见 `architecture.md`。

## 边界与输入输出

- **边界**：创建/改进 Skill → `qiaomu-meta-skill`；系统与仓库结构治理 → `governance`；情报管道报错、没跑完与故障任务消账 → `pipe-rescue`；新建业务仓库 → `project-align`。
- **输入**：`scripts/registry.json`（含 `closure_mode` / `watch_paths`）、`docs/reference-projects/closure-ledger.json`、Git 远端状态、`community-skills-sources/`、`~/Github_projects/Skill-Studio/active-skills.yml`。
- **输出**：轻量终端同步回执，**仅报「有变更 / 跳过原因 / 失败仓」**（日报默认关闭，仅 `--report` 时落盘至 `${XDG_STATE_HOME:-$HOME/.local/state}/daily-sync`）。

## 交接进入协议

受委托进入时按路由直读目标参考（同会话已读免重复读取：命中闭环或阻塞时按需读 `references/00-sync-guide.md`），直出「有变更 / 跳过原因 / 失败仓」轻量回执，免附公文块与已读清单。

## 核心流程

1. **只读健康与闭环门禁（`phase0_health`）**：校验 `registry.json`、`check.sh`、`check-registry-integrity.sh`、`lark_router_audit.py`（只读，绝不自动 `--record` 盖戳）与 `closure_cli.py gate --with-repo`（软提示不阻塞，配置损坏 `rc=2` 拒绝 apply）。
2. **Git 与社区源同步（`phase12_projects`）**：`{baseDir}/scripts/run.sh --apply --yes` 按 `registry.json` 驱动 `sync-upstream.sh` 一次完成，并将 `runtime_contract` 项目前后指纹写入 `$STATE_DIR/last-sync-delta.jsonl`；`reference-check` 经 `closure_cli.py check-one` 按 `watch_paths` 判定水位（零命中不推复核任务、不写复核摘要）；`relevant_behind>0` 时由 `borrow-map-review.sh` 双写 OmniFocus「⚙️ 系统推送 / 复核收件箱」单槽位复核任务与 automation-hub 摘要。
3. **快照轴闭环与消费者验证（`phase13_closures` + `phase13b_consumer_verify`）**：先跑声明 `closure_cmd` 的快照闭环，再对 `last-sync-delta.jsonl` 中有真实变更的 `runtime_contract` 项目运行 `closure_cli.py verify-consumers`（无变更时零开销跳过）。
4. **社区源审计与插件闭环**：`phase3_community` 校验社区目录边界；`obsidian-plugin-update.sh --apply` + `phase38_bundle_reconcile` 恢复插件与补丁；`phase4_symlinks` 刷新跨平台软链；`phase39_life_architecture` 从三份真源 + OmniFocus 重新生成生命架构全景图投影（只写投影视图，不碰真源）。
5. **跨项目复核记账与自演化收口（`phase13c_self_evolve`）**：所有 `reference_digest` / `methodology_align` / `on_demand_archive` 水位统一记入 Git 追踪的 `docs/reference-projects/closure-ledger.json`，仅由显式 `closure_cli.py record` 原子推进；`auto-triage` 只自动核销 Git 可证明的噪声/零命中，并把同一 `remote_sha` 的既有 READY 提案改判 `AUTO_CLOSED`（保留证据、不再冒充 Owner 待办）；`evolve-sandbox` 对未裁决上游差异生成 Owner 提案，未变化的 READY 提案按 `remote_sha` 复用而不重复开沙盒；终端回执必须显示 `pending_owner` 数量。全阶段通过后写入 `$STATE_DIR/last-success.env`，供 runner 与手动执行共用同一幂等成功回执。
   - **提案卡生命周期**：READY 卡只在其 `(project, remote_sha)` 仍待裁决时存活。三条终态路径全部保证据不删卡：`AUTO_CLOSED`（auto-triage 噪声核销）、`DECIDED`（`closure_cli.py record` 记账时同 SHA 卡自动收口，agent/human 裁决不再留谎）、`SUPERSEDED`（`evolve-plan --write-queue` 重建队列时清扫不再 pending 的旧卡）。live-feed 数据源（`review_mode=live-feed`，如代理规则集这类以分支 HEAD 直读的远程 URL 数据）的纯数据翻涌由 `LIVE_FEED_DATA_CHURN` 规则自动核销，CI/契约/可执行文件仍升级裁决。

## 主要脚本与只读契约

- 全流程入口：`scripts/run.sh [--check | --apply --yes] [--skip-health] [--report]`
- 闭环引擎（`check`/`inspect`/`gate` 零写）：`python3 scripts/closure_cli.py {check|check-one|inspect|record|verify-consumers|gate}`
- 只读健康与一致性：`scripts/check.sh`、`scripts/check-registry-integrity.sh`、`scripts/probe-version.sh --check`
- 分项执行（均支持 `--check`）：`scripts/sync-upstream.sh`、`scripts/obsidian-plugin-update.sh`、`scripts/borrow-map-review.sh`
- 项目类型与五类 `closure_mode` 契约：`references/project-types.md`；操作与故障决策树：`references/00-sync-guide.md`
- 脚本铁律：`$VAR` 紧跟非 ASCII 字符必写 `${VAR}`；全部 `scripts/**/*.sh`（含 `lib/*.sh`）过 `bash -n`；严禁 `--force-with-lease` / 硬编码样例名 / 边跑边改在飞脚本。

## 验收契约

- **自主收敛**：脏工作区（`behind=0` 记跳过；`behind>0` autostash 恢复）、`docker-only` 本地镜像闭环、`watch_paths` 零变更降噪、宿主仓子参考经 SSOT 动态解析消费方。仅遗留 merge/rebase 与真实冲突 abort 硬停机。
- **验收底线**：`--check` 下全脚本与 `closure-ledger.json` 零写副作用，配置损坏返非零退出码；`--apply` 下任一同步、Docker、补丁、`closure_cmd` 或 `phase13b` 消费者验证失败均返非零且不丢未提交改动。

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/daily-sync`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
