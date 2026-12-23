---
name: project-align
description: "项目最佳实践对齐总控：覆盖 0→1 创业/新建项目立项、存量工程降熵、9 维反样例过拟合质量自查、Pilot v2 C901/AST 防反弹门禁、端到端验真、PBT/形式化不变量路由与实战者上游演进台账。边界：系统磁盘/Vault 治理→governance；日常同步→daily-sync。"
metadata:
  author: dhammavipassi
  version: "1.2.0"
  category: governance
  upstream_inspiration: "卡兹克 Day-1; lencx/skills (keel, coding-protocol); poteto/pstack; 龙海 uw-mode; Victor Wu; Philipp Schmid; 万水引 HERO; 微信收藏 9 维质量自查"
---

<!-- PATH_REGISTRY
vars:
  skill_hub: "~/Github_projects/Skill-Studio"
  pstack: "~/Github_projects/community-skills-sources/coding/cursor-plugins/pstack"
paths:
  - id: align-cli
    path: "{skill_hub}/skills/governance/scripts/project_align.py"
  - id: readonly-gates
    path: "{skill_hub}/skills/governance/scripts/run_all_readonly_gates.py"
  - id: matrix
    path: "{skill_hub}/skills/governance/references/project-best-practice-matrix.md"
  - id: keel
    path: "{skill_hub}/skills/keel/SKILL.md"
  - id: coding-protocol
    path: "{skill_hub}/skills/coding-protocol/SKILL.md"
  - id: verification
    path: "{skill_hub}/skills/coding-protocol/references/verification.md"
  - id: frontend-design
    path: "{skill_hub}/skills/frontend-design/SKILL.md"
  - id: pstack-worker
    path: "{pstack}/skills/poteto-mode/worker.md"
  - id: pstack-verify
    path: "{pstack}/skills/create-verification-skill/SKILL.md"
  - id: pstack-formal
    path: "{pstack}/skills/create-formal-verification-skill/SKILL.md"
  - id: pstack-interrogate
    path: "{pstack}/skills/interrogate/SKILL.md"
  - id: pstack-correct
    path: "{pstack}/skills/correct/SKILL.md"
PATH_REGISTRY -->

# project-align：项目最佳实践对齐总控（全生命周期唯一入口）

负责统一串联 8 位一线实战者方法论、上游只读追踪仓（`pstack v0.15.51` / `lencx/skills` / `obra/superpowers` / `agent-autoloop`）与 48 仓战验的极薄总控：按**场景 × 项目画像（`app`/`pipeline`/`skill`/`workshop`）**路由对应剧本与机械工具，绝不平铺大 Prompt。

## 交接进入协议

受委托进入时先按下方场景路由表定位对应剧本与工具（同会话已读免重复读取：0→1 创业/新建读 `references/zero-to-one-playbook.md`；存量拆解/Swarm/PBT/多栈门禁读 `references/execution-playbooks.md`；系统质量自查与反样例过拟合读 `references/quality-audit-playbook.md`；上游实战者谱系与追踪状态读 `references/reference-lineage.md` 与 `references/practitioner-registry.yaml`），直出分诊/审查表、实测退出码与 Commit SHA，免附交接礼仪块。

## 输入与输出

- **输入**：单个或多个目标仓库名/路径（或 `--all` 全库扫描），以及任务场景（0→1 立项 / 存量降熵 / 9 维质量自查 / 门禁加固 / E2E 与形式化验真）。
- **输出**：场景分诊或三分类审查表、按 `P1–P7 × M01–M12` 核销的实测产物（命令 + 退出码 + Commit SHA）、未覆盖项与 3–5 句白话说明。

## 全场景 × 全项目路由总图

| 场景 / 阶段 | 适用项目 | 必走入口与剧本 | 委托与机械门禁 |
|---|---|---|---|
| **0→1 创业 / 新建项目** | `app` / `pipeline` / `skill` / `workshop` | `references/zero-to-one-playbook.md` | 需求澄清 → `{{path:keel}}` 定界 → `{{path:align-cli}} bootstrap` + `scaffold_arch_gate.py` → UI 走 `{{path:frontend-design}}` |
| **存量重构 / 架构降熵** | 任意既有仓 | Phase 0–4 + `references/execution-playbooks.md` | `triage_align.py` 分诊 → `{{path:keel}}` 破环 → 12 步收敛 + `/swarm` 写审分离 → Pilot v2 锁门禁 |
| **工程质量自查（反样例过拟合）** | 新上线前 / 存量体检 | `references/quality-audit-playbook.md` | 9 维自查（样例固化/假适配器/测试污染生产/4 级恢复证据/反机械拆文件）+ 全量消费者追查 + 三分类裁决 |
| **日常修 Bug / 小功能** | 任意仓 | 直接委托 `{{path:coding-protocol}}` | 风险分级最小改动 → 真实用户面验真 → 复发核心 Bug 升格 PBT / `{{path:pstack-correct}}` |
| **性能攻坚 / 疑难故障** | 核心热路径 / 线上异常 | `{{path:verification}}` + `pstack/hillclimb` | 7 点防测偏、A/B 交替实测、`runtime/trace-forensics` |
| **并发 / 状态机不变量证伪** | 锁 / 队列 / 异步状态机（opt-in） | `{{path:pstack-formal}}` + `statechart` | 提取隐式不变量与反例（不进 `M10` 全仓强门禁） |

## 核心边界与红线

- **分工边界**：系统磁盘/Vault 治理→`governance`；多仓同步与上游 `reference-check` 追踪→`daily-sync`；开源发布窗口→`open-source-launch`；单点修 bug→`coding-protocol`。
- **与 Skill 门禁双层叠加**：任何项目（`app`/`pipeline`/`workshop`/`skill`）的新建与优化一律以本 Skill 为工程底座（含 9 维自查与 Pilot v2）；对象为 Skill 包时，在工程底座之上叠加 `qiaomu-meta-skill` 与 `Skill-Studio/scripts-governance/govern_skill.py`（包触发/渐进披露/交接门禁），两者串联互补、互不替代。
- **执行红线**：存量大改前必跑 `triage_align.py`；动共享仓前查活跃线程防撞车、暂停热写 LaunchAgent、重叠脏文件先打 WIP checkpoint；0 单测存量禁盲拆；淘汰代码一律 `mv` 入 `~/.Trash/`；未经单次显式授权禁 `git push` 或改公开可见性；禁 `# noqa: C901`、`skipTest` 充绿，亦**不为凑指标机械切碎连贯模块**。

## 存量对齐五阶段状态机（Phase 0–4）

1. **Phase 0 · 机检分诊与安全护栏**：运行 `python3 {baseDir}/scripts/triage_align.py <target> [--all] [--include-workshops] [--json]`，按返回的 `mode`（`clean` / `gate-harden` / `workshop-on-demand` / `test-first-guard` / `direct-execute` / `swarm-wave` / `boost-then-swarm`）决策；涉及 agent-facing 文本瘦身时先跑 `python3 ~/Github_projects/Skill-Studio/skills/governance/scripts/agent_text_audit.py <target> [--all]` 分层盘点。
2. **Phase 1 · 宏观架构定界（条件委托）**：新立项、跨模块破环或大型多仓波次委托 `{{path:keel}}`；高风险波次先经多模型会审与本地回退 tag `campaign<N>-base/<repo>`。
3. **Phase 2 · 标准对齐与骨架落地**：对照 `{{path:matrix}}`（`P1–P7 × M01–M12`），新建跑 `bootstrap`、存量跑 `audit --deep --checklist` 按 12 步收敛。
4. **Phase 3 · 编码执行、多栈门禁与实证验收**：按 `{{path:coding-protocol}}` 与 `{{path:verification}}` 执行；并行 Worker 守 `{{path:pstack-worker}}` 零加戏；验收以真实用户面 E2E（`{{path:pstack-verify}}`）与 9 维反样例过拟合自查为主（`{{path:pstack-interrogate}}` 仅高风险/跨厂商按需启用）。
5. **Phase 4 · Pilot v2 机械固错与全绿收口**：运行 `python3 {baseDir}/scripts/scaffold_arch_gate.py <repo> --write` 装上零跳过双复杂度门禁并锁 `C901 <= 15` / `ruff==0.15.20`；公开仓跑净室导出；全量测试、`audit --deep` 与 `{{path:readonly-gates}}` 全绿后本地提交并确认 `0` 遗留 worktree。

## 按需参考路由

- 0→1 创业/新建项目全流程：`references/zero-to-one-playbook.md`
- 存量拆解、Swarm 写审分离、PBT/形式化路由、Pilot v2 与多栈门禁：`references/execution-playbooks.md`
- 工程质量系统自查与反样例过拟合 9 维协议：`references/quality-audit-playbook.md`
- 八大实战者谱系、演进记录与上游追踪台账：`references/reference-lineage.md`、`references/practitioner-registry.yaml`

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/project-align`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
