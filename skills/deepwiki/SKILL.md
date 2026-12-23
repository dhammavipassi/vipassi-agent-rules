---
name: deepwiki
description: "用 DeepWiki CLI 查询任意公开 GitHub 仓库的 DeepWiki 文档：目录（toc）、全文（wiki）与 AI 问答（ask）。当用户说 deepwiki、DeepWiki 问一下、查一下这个 GitHub 仓库的 wiki/文档、看看这个开源仓库的文档怎么写，或用口语称呼（如念住手册，见 references/wiki-index.md）要求查某本已登记 Wiki 的文档时触发。边界：读本地/私有仓库代码直接读文件；GitHub 代码搜索与找项目→search；本地 Obsidian 笔记→obsidian-cli。"
metadata:
  author: dhammavipassi
  version: 1.0.0
  maturity_tier: production
  category: research
---

# deepwiki

对任意公开 GitHub 仓库，用本机全局命令 `deepwiki`（npm 包 `@seflless/deepwiki`）查询 DeepWiki 文档层：目录 → 全文 → 问答。它是全局 CLI，不是 MCP，不需要在各 Agent 里单独配置；任何能执行 shell 的宿主直接调用同名命令。

## 输入与输出

- **输入**：`owner/repo` 形式的公开 GitHub 仓库名，或 `references/wiki-index.md` 里已登记的称呼/别名（如「念住手册」）；可选的问题或关注页面。
- **输出**：wiki 页面目录（`toc`）、Markdown 全文（`wiki`），或带出处的 AI 回答（`ask`）；加 `--json` 输出原始 JSON。

## 触发场景

- 用户提到 deepwiki / DeepWiki；或要求「查一下 `<owner>/<repo>` 的 wiki / 文档」「问一下这个开源仓库怎么做 X」。
- 需要的只是公开仓库的文档级理解（架构、用法、概念）；不要求看源码本体。

## 边界

- 读本机或私有仓库代码：直接读文件或用 `gh`；DeepWiki 只索引公开仓库。
- 找开源项目、搜 GitHub 代码：走 `search`（`gh search repos/code`）；DeepWiki 不做项目发现。
- 仓库未被 DeepWiki 收录（命令报 Repository not found）：如实说明，改读仓库原文 README / docs。
- DeepWiki 页面是 AI 生成的派生阅读层，关键结论回引仓库原文文件或链接。

## 多本 Wiki 的区分

DeepWiki 是「一个公开 GitHub 仓库 = 一本 Wiki」，没有跨 Wiki 的关键词检索。用户用口语称呼指代 Wiki 时，先读 `references/wiki-index.md` 把称呼映射到 `owner/repo`：

- 唯一命中 → 直接用该仓库执行 `toc` / `wiki` / `ask`。
- 命中多行 → 列出候选（称呼 + 仓库）请用户选，不猜。
- 无命中 → 请用户给出 `owner/repo`，不编造仓库名。
- 用户直接给出 `owner/repo` 或 GitHub URL 时不必查表；跨 Wiki 对比用 `deepwiki ask <repo1> <repo2> "问题"`。

## 命令

```bash
deepwiki toc <owner>/<repo>                 # wiki 页面目录
deepwiki wiki <owner>/<repo>                # 拉取完整 wiki 文本
deepwiki ask <owner>/<repo> "问题"          # 对该仓库提问
deepwiki ask <repo1> <repo2> "问题"         # 跨仓库对比问答（多仓；偶发 Unknown error 可重试）
deepwiki ask <owner>/<repo> "问题" --json   # 原始 JSON（全局选项：--json / -q / --no-color）
```

安装与升级、选项、退出码、故障处理详见 `references/cli-reference.md`。

## 执行流程

1. 确认仓库是公开 GitHub 仓库（`owner/repo`；用户只给称呼时按 `references/wiki-index.md` 映射），问题属文档级。
2. 先 `deepwiki toc <owner>/<repo>` 看有哪些页面；需要细节再 `deepwiki wiki`，内容大时用文本工具截取相关段。
3. 直接问答用 `deepwiki ask`，回答里说明是 DeepWiki 派生页；关键结论对照仓库原文。
4. 命令失败（未收录、参数错误、网络）按 `references/cli-reference.md` 的故障表如实回报，不编造内容。

## 交接进入协议

受委托进入时先读 `references/cli-reference.md` 与 `references/wiki-index.md`，直出命令结果与来源路径；完成后把结果与来源回传调用方。

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/deepwiki`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
