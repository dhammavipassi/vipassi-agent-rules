---
name: governance
description: "系统治理路由总控：多局部治理、审计、目录清理、磁盘治理、云盘媒体与链接回写（Vault/Downloads/云盘/Mac 磁盘/Jellyfin）。边界：项目对齐→project-align；排程→learning；同步→daily-sync。"
metadata:
  author: dhammavipassi
  version: 2.10.0
  category: governance
---

# governance：系统治理路由总控

多局部统一治理入口，负责按 18 个通用维度 + 局部特有维度 + 项目最佳实践矩阵（P1–P7 × M01–M12）逐层审计、修复、沉淀与验证。维护地图见 `architecture.md`。

## 交接进入协议

受委托进入时先读通用基线（`references/universal-principles.md`、`references/universal-dimensions.md`）与本包命中局部路由参考（同会话已读免重复读取；涉及项目立项或架构降熵另读 `references/project-best-practice-matrix.md`；涉及磁盘移动或删除前另读 `references/disk-safety-contract.md`），直出结构化差异表与修复定位，免附交接礼仪块。

## 输入与输出

- **输入**：目标局部或具体仓库、该局部 `AGENTS.md`（Vault 以根 `AGENTS.md` 为契约）。
- **输出**：仅输出**结构化差异表**与**修复定位**（`| 单元 | 维度 | 偏移事实 | 修复定位 (path:line) | 验证退出码 |`），附完成级别（`pass` / `pass-with-owner-review` / `partial` / `fail`）与待拍板高风险项；零交接礼仪块。

## 核心边界

- 单仓/多仓项目 Day-1 立项与最佳实践架构降熵对齐 → `project-align`；学习生命周期与时间编排 → `learning`；内容创作 → `content`；视觉生产 → `media`；佛法实修与心念梳理 → `patipatti`；飞书 → `lark`；例行仓库同步 → `daily-sync`。
- 治理完一个单元再进下一单元；落盘文件删除一律走 `~/.Trash/`；高风险 C 级移除与目录重命名列清单等用户确认。

## 读取顺序

1. 通用基线：`references/universal-principles.md`、`references/universal-dimensions.md`、沉淀协议 `references/sedimentation-protocol.md`。
2. 局部策略（只读命中项）：
   - Obsidian：`references/obsidian-governance.md`
   - GitHub Projects 跨仓索引与登记盘点：`references/github-projects-governance.md`（单仓 Day-1 立项与存量代码降熵对齐统一交 `project-align`，不在本包直接跑 `project_align.py`）
   - Downloads：`references/downloads-governance.md`
   - 云盘：`references/cloud-drive-governance.md`
   - Mac 磁盘：`references/mac-disk-governance.md`（原则）、`references/disk-blind-spots.md`（发现层）、`references/disk-safety-contract.md`（安全执行契约）、`references/disk-inventory.md`（盘面画像）、`references/disk-verdicts.json`（判定账本）、`references/macos-system-data-deep-dive.md`（System Data 机制）
   - Jellyfin 媒体：`references/jellyfin-media-admission.md`
3. 脚本命令速查：`references/script-commands.md`（单仓立项/对齐 CLI 归口 `project-align` 调用）。

## 执行流程

1. **收敛需求与单仓/全局分流**：若命中单仓/多仓新建立项（`0→1`）或存量工程最佳实践降熵对齐，**直接转交 `project-align`**（带目标仓库路径与 `return_to: governance@unit`），不在本包原地重跑简化流程；全局/多局部治理（Vault / Downloads / 云盘 / Mac 磁盘 / Jellyfin / 跨仓注册表）合并多来源需求为唯一编号登记表。
2. **建立治理单元清单**：按命中局部 reference 的模块验收矩阵枚举全部被治单元、适用维度与通过条件。
3. **逐单元闭环**：读取局部 `AGENTS.md` → 盘点现状与 Deletion Test → 可逆修复与同批调用方迁移 → 复验，记齐四段证据（检查对象、判定证据、处置记录、残留风险）后关闭当前单元。
4. **只读门禁串联验收**：运行 `python3 {baseDir}/scripts/run_all_readonly_gates.py --json`（串联跨库双链、软链、注册表、`check-registry-integrity.sh`、`loop_doctor.py` 与 `check_ssot_drift.py`）；磁盘局部另跑 `python3 {baseDir}/scripts/doc_gate.py --all`，Obsidian 局部另跑 `architecture-audit`。

## 验收流程

1. **单元门**：适用维度走完 + 对应局部模块验收矩阵达标 + 四段证据齐（单仓工程门禁由 `project-align` 回传退出码与证据）。
2. **局部收口**：跨单元引用同步、`AGENTS.md` 与磁盘实际一致、旧路径零残留、局部经验回写对应 reference、跨局部纪律进 `references/universal-dimensions.md` §通用治理纪律。
3. **全局交付门**：门禁脚本退出码全为 0，输出结构化差异表与修复定位；任一单元未达通过条件不得标 `pass`。

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/governance`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
