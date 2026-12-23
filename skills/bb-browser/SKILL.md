---
name: bb-browser
description: 强大的信息获取与浏览器自动化工具。通过浏览器 + 用户登录态，获取公域和私域信息。可访问任意网页、内部系统、登录后页面，执行表单填写、信息提取、页面操作。支持 site 系统（36 平台 103 命令一键调用）、带登录态的 fetch、网络请求拦截与 mock、操作录制等高级功能。
allowed-tools: Bash(bb-browser:*)
---

# bb-browser — 信息获取与受管浏览器自动化

## 托管浏览器与本机运行契约（`:9222`）

本机受管 Chrome 由唯一 LaunchAgent `com.dhammavipassi.bb-browser-broker`（`~/Github_projects/_scripts/bb_browser_broker.py`）代理监听 `127.0.0.1:9222`，独立 Profile 为 `~/.bb-browser/browser/user-data`（端口文件 `~/.bb-browser/browser/cdp-port`，出口 `~/Scripts/collector-proxy/ai-egress.pac`），与日常前台 Chrome 完全物理隔离。Chrome 按需启动、60 秒无命令自动隐藏、空闲 15 分钟（02:00–07:00 为 30 分钟）自动关闭。

1. **状态查看（无副作用，不唤醒 Chrome）**：`curl -s http://127.0.0.1:9222/broker/health`；`bb-browser status` 在 Chrome 空闲休眠时显示 `CDP connected: no` 属正常，下一条命令会自动唤醒并重连 `:9222`。
2. **标签页清理与干净重启 / 停机 SOP**：
   - 常规清理：`bb-browser tab` 列出全部标签页，逐个执行 `bb-browser close --tab <tabId>` 回收历史残留页。
   - 干净重启受管 Chrome：`curl -s -X POST http://127.0.0.1:9222/broker/restart`（严禁关闭或重启用户日常 Chrome）。
   - 立即休眠停机：`curl -s -X POST http://127.0.0.1:9222/broker/drain`；需要完全禁止自动拉起时：`curl -s -X POST http://127.0.0.1:9222/broker/pause`（恢复用 `/broker/resume`）。
3. **登录态失效人工显窗 SOP（`/broker/login-window`）**：
   - 需人工扫码或重新登录时：执行 `curl -s -X POST http://127.0.0.1:9222/broker/login-window`（唤醒并前置受管 Chrome，默认 30 分钟内不自动隐藏、不空闲关闭）。
   - 登录完成后：执行 `curl -s -X POST http://127.0.0.1:9222/broker/login-window/done` 立即隐藏并恢复正常空闲回收策略，或直接手动关闭该受管 Chrome 窗口。

## 核心工作流（`--tab <tabId>` 必填契约）

除 `open`、`tab`、`site`、`fetch`、`status` 外，所有页面级操作必须显式携带 `--tab <tabId>`，任务结束必须关闭新建标签页：

```bash
bb-browser open https://example.com              # 打开新标签页并返回 tabId（如 5）
bb-browser snap -i --tab 5                       # 获取可交互元素快照（返回 @0, @1...）
bb-browser fill @2 "username" --tab 5            # 清空并填写输入框
bb-browser click @1 --tab 5                      # 点击目标元素（页面变化后需重新 snap）
bb-browser eval "document.title" --tab 5         # 执行 JS 提取正文或状态
bb-browser close --tab 5                         # 任务完成后关闭该标签页
```

## Site 系统与带登录态 Fetch（优先通道）

获取结构化数据优先调用 `site` 适配器或 `fetch`，无需手工驱动 DOM：

```bash
bb-browser site list                             # 列出全部已安装平台适配器
bb-browser site info twitter/thread              # 查看适配器参数与返回结构
bb-browser site twitter/search "Claude Code"     # 直接调用适配器（自动复用域名标签页）
bb-browser fetch https://example.com/api/me --json
bb-browser fetch https://example.com/api/post --method POST --body '{"k":"v"}' --headers '{"Accept":"application/json"}'
```

## 常用页面与调试命令速查

### 导航与标签页管理

```bash
bb-browser tab                                   # 列出全部打开标签页及 tabId
bb-browser tab new https://example.com           # 新建标签页
bb-browser goto https://example.com/next --tab 5 # 在指定标签页内导航
bb-browser back --tab 5                          # 后退
bb-browser forward --tab 5                       # 前进
bb-browser reload --tab 5                        # 刷新页面
bb-browser close --tab 5                         # 关闭指定标签页
```

### 快照、元素交互与提取

```bash
bb-browser snap -i -c -d 4 --tab 5               # 交互元素 + 紧凑树 + 深度限制
bb-browser snap -s ".main" --json --tab 5        # 限定选择器并输出 JSON
bb-browser hover @3 --tab 5                      # 悬停
bb-browser type @2 "append" --tab 5              # 逐字符输入（不清空）
bb-browser select @4 "option" --tab 5            # 下拉选择
bb-browser check @6 --tab 5                      # 勾选复选框（取消用 uncheck）
bb-browser press Enter --tab 5                   # 发送按键
bb-browser scroll down 500 --tab 5               # 滚动页面（up/down + 像素）
bb-browser get text @5 --tab 5                   # 读取元素文本（支持 text|url|title|value|html）
bb-browser screenshot /tmp/page.png --tab 5      # 页面截图
```

### 网络监控与故障排查

```bash
bb-browser network requests "api" --tab 5        # 按关键词过滤网络请求
bb-browser console --tab 5                       # 查看控制台输出（清空加 --clear）
bb-browser errors --tab 5                        # 查看页面 JS 报错
bb-browser trace start --tab 5                   # 开始录制操作与请求时间线（结束用 trace stop）
```

## 按需参考文档

| 参考文件 | 适用场景 |
|---|---|
| [references/site-system.md](references/site-system.md) | 36+ 平台适配器清单、参数约定与自动标签页复用机制 |
| [references/snapshot-refs.md](references/snapshot-refs.md) | `snap -i` 输出结构、`@ref` 生命周期与动态页面重采样规范 |
| [references/fetch-and-network.md](references/fetch-and-network.md) | 带登录态 `fetch`、`network` 请求捕获与逆向流程 |
| [references/adapter-development.md](references/adapter-development.md) | 自定义 Site Adapter 编写（Tier 1–3）与抗前端改版提取模式 |

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/community-skills-sources/access/bb-browser/skills/bb-browser`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
