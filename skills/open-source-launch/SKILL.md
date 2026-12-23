---
name: open-source-launch
description: "开源发布总控：评估开源就绪、十二维审计、隔离私有配置、产出公开导出树与发布物料并一次一个发布。边界：多仓同步→daily-sync；仓库治理→governance；内容发布→content。"
metadata:
  author: dhammavipassi
  version: 1.1.0
  category: governance
---

# open-source-launch：开源发布总控

> **W0 绝对安全红线**：**严禁 Agent 调用 `flip_public.sh` 或将任何仓库切为 public**（含禁止 `gh repo edit --visibility public`、禁止未经显式单次授权 push/建 release/对外发帖）。可见性切换永远由 Owner 本人手动执行。

## 输入与输出

- **输入**：候选仓库路径或项目池、本轮阶段（组合筛选 / 单仓门禁审计 / 发布准备 / 复盘）。
- **输出**：终端**仅输出门禁状态表与违规项定位**（`| 门禁项 | 状态 | 退出码 | 违规项定位 (path:line) |`）；详细归档报告按需落 `reports/`。

## 交接进入协议

受委托进入时按路由直读目标参考（同会话已读免重复读取：单仓审计直读 `references/standard.md` 与 `references/audit-recipes.md`），直出门禁状态表与违规项定位，免附公文块与已读清单。

## 按需参考路由

- 十二维标准与硬门禁：`references/standard.md`
- 旗舰开源插件代码质量十维标准（C1–C10）：`references/code-quality-standard.md`
- 架构文档包六视图规范：`references/architecture-diagrams.md`
- 许可证与第三方归属：`references/attribution.md`
- 按技术栈审计配方：`references/audit-recipes.md`
- 发布节奏与物料清单：`references/launch-playbook.md`
- 候选池基线（仅作参考，使用前必须重扫目录）：`references/portfolio.md`

## 核心约束与合同

1. **可见性铁律**：严禁 Agent 调用 `flip_public.sh` 或把任何仓库切为 `public`；所有门禁脚本保持 100% 只读或仅在系统临时目录生成隔离导出树。
2. **单窗口单项目**：一次一个发布窗口、一次只改一个项目；法务许可、上游归属与个人数据边界未清零前不进入导出。
3. **证据判负**：每项门禁绑定命令、退出码与违规文件行号；无实测证据记 `BLOCKED`。
4. **私有层零泄漏**：凭据、真实个人路径、账号数据与内部协作目录只留私有层；架构六视图（`docs/architecture/overview.md`）齐备才算文档达标。

## 工作流

1. **候选分流与评分（Phase 0–1）**：排除上游镜像、私域笔记与强绑私域凭据的管道；按 `references/standard.md` 六维选出唯一窗口项目。
2. **一键发布门禁只读审计（Phase 2）**：
   ```bash
   python3 {baseDir}/scripts/audit_release_gate.py <repo> [--dry-run] [--json]
   node {baseDir}/scripts/audit_plugin_code_quality.mjs <repo> [--companion <dir>] [--json]
   ```
   单入口串联只读门禁：① `scripts/audit_repo.py` + `scripts/check_export_contract.py` 静态契约 → ② Obsidian 插件自动串联 `scripts/audit_plugin_code_quality.mjs` 十维代码工艺审计（C1–C10）→ ③ 双次独立导出 SHA256 一致性比对 → ④ 导出树 `gitleaks` 凭据扫描 → ⑤ 导出树 `reuse lint` 许可证合规门禁。
3. **按序修复（Phase 3）**：许可证与归属 → 凭据与个人路径剥离 → 公开导出脚本 → 干净安装与测试 CI → 架构与社区健康文件 → 仓库内 `LAUNCH.md` 发布事实单；**对外平台宣发长短文（公众号/小红书/X/即刻/Show HN）委托 `content` `--track direct`（携 `LAUNCH.md` 与 `return_to: open-source-launch#<repo>`，过黑话门与品味记忆）**，项目独立落地页委托 `frontend-design`。
4. **干净环境验收与 Owner 发布（Phase 4–6）**：源码树外临时目录验证安装、测试与示例全绿，确认全池私有态（`stage_report.py --expect private`）后，交由 Owner 决定对外动作。

## 硬门禁判定与失败回退

- **硬门禁（任一 `FAIL`/`BLOCKED` 禁止进入发布准备）**：许可证不明、命中凭据或个人路径、双次导出哈希不一致、`gitleaks` 或 `reuse` 未通过、干净环境安装失败。
- **回退规则**：审计误报登记依据，严禁为迎合单仓削弱门禁脚本；发现许可争议或隐私风险立即中止分发并按 `SECURITY.md` 处置。

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/open-source-launch`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
