---
name: focus-timer
description: "通过 Just Focus 在 macOS 当下立即开始/停止番茄专注与短长休息，或回写刚结束专注时长。边界：未来日程排块→learning；管任务→omnifocus；Weave 阅读计时→weave。"
metadata:
  author: dhammavipassi
  version: 0.3.2
  maturity_tier: production
  category: productivity
---

# focus-timer

负责响应用户即时触发，把番茄专注统一落到 **Just Focus（macOS）**。可按 OmniFocus 任务的 `defer`~`due` 估算番茄个数。

架构图：`architecture.md`。治理、修复或重编排前先读本图，再进入通道与绑定细节。

## 先读什么

1. 用户意图：启动或停止；要求暂停/恢复时说明该操作在 Just Focus App 内完成，AppleScript 无对应命令。
2. 通道：Just Focus（`references/00-justfocus-applescript.md` + `scripts/justfocus.sh`）。
3. 若绑定任务：读 OmniFocus `deferDate`/`dueDate`/`estimatedMinutes`（`omnifocus`）。

## 核心契约

- **专注通道**：Just Focus（系统提醒/菜单栏）。注意 `start pomodoro` 无时长参数，实际使用 Just Focus 应用内预设（当前默认 **60 分钟**）；用户请求其他时长（如 50 分钟）时须在回执中如实标注 `requested 50 → started 60（需在 Just Focus 偏好设置中修改）`，不静默宣称已设为指定分钟数。
- **任务真源**：OmniFocus；不做第二套任务库。
- **与 IR 计时分工**：Just Focus 记专注番茄；IR 侧栏计时记阅读点耗时。
- **数据回流**：绑定 OF 任务写回时长须 `--dry-run` 并经确认。
- **对端分工**：日程时间块由 `learning` 排进 OF；读任务字段走 `omnifocus`（交接关系见 `../learning/references/learning/cross-skill-handoffs.md`）。

## 交接进入协议

受委托进入时直读命中路由参考（同会话已读免重复读取），直出真实结果与路径，免附已读文件清单与公文块。

## 执行流程

### 启动

```bash
osascript -e 'tell application "JustFocus" to start pomodoro'
```

停止：`tell application "JustFocus" to stop`。休息：`short break` / `long break`。

### 与学习流协同

经 IR 阅读：日历点开到期点 → **IR 侧栏计时** + **Just Focus**。

### 记录专注时长

结束后可写回 OF；写前 `--dry-run`。

## 输出契约

- 单行回执：`Just Focus: <start|stop|short-break|long-break> · <时长>m[ · OF:<task_id>]`，省去过程旁白与交接包装块。
- 不做任务 CRUD，不做内容消化。

## 回退与边界

- Just Focus 未运行：先 `launch` 再 `start pomodoro`。
- iPhone/iPad：Just Focus 不参与；库内以 IR 计时为主。

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/focus-timer`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
