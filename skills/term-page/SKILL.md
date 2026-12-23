---
name: term-page
description: "术语页新建与修复：处理佛法/术数/健康/茶学正式术语页、经典出处表、典籍索引、全库搜索、读摘引验与列语言校验。边界：拆词/FSRS→learning；英语单词/词块词卡→word-card；巴利三藏教理问答→pariyatti；领域实修/判断→patipatti/metaphysics/health-diet/tea；通用 Vault→obsidian-cli。"
metadata:
  author: dhammavipassi
  version: 2.4.0
  category: knowledge
---

# term-page：全领域术语页新建与修复（路由型）

负责正式术语页新建、修复与经典出处校验。引擎四步领域无关；语言列、必做层级、主张政策由 `domains/<name>.json` 与 `term_category_profiles` 决定。架构图见 `architecture.md`。

## 输入与输出

- **输入**：目标领域（`domain`）、术语名、类别与权威典籍库存。
- **输出**：落在领域 `term_ssot_dir` 的合规术语页，回执仅报 `术语页路径 + 状态(draft/active) + 必做层覆盖 + 校验退出码 + next_action`。

## 领域工作入口与路由

只对知识域建正式术语页；日程、个人档案、运营策略不建页。

| domain | Vault Area | 领域配置 | 适用范围 |
|:---|:---|:---|:---|
| dhamma | Dhamma-Practice | `domains/dhamma.json` | 南传上座部佛法术语 |
| metaphysics | Metaphysics | `domains/metaphysics.json` | 术数术语 |
| health | Health | `domains/health.json` | 瑜伽解剖、中医、传统功法、调理 |
| tea | Tea-Studies | `domains/tea.json` | 茶学术语 |

> 非术语域（Personal / Self-Media-Operation）不建页。命令入口与脚本清单见 `references/00-discovery-contract.md`；领域配置位于包根 `domains/`。

## 术语实体定位

生产默认一术语一文件 `<term>.md`；`scripts/term_locator.py` 仅对 frontmatter 声明 `term_collection: true` 的文档暴露 heading 级实体，文件与 collection 同名命中必报歧义。完整规则与迁移门见 `references/04-term-location-contract.md`。

## 交接进入协议

受委托进入时按路由直读目标参考与命中领域配置（同会话已读免重复读取），直出轻量结构化回执，免附 19 字段 YAML 交接块与已读文件清单。

## 核心路由（4 步，领域无关）

详细执行顺序见 `references/01-ai-workflow.md`（按模块 `3 → 1 → 2 → 4` 搭建）：

1. **读典籍索引**：`python3 scripts/term_builder.py index --domain <d>` — 建立全库层级×典籍×语种覆盖矩阵。
2. **AI 判断典籍路由**：结合领域层级定义判断目标层级、优先典籍、语言与选择理由（只定精读优先级，不缩小搜索空间）。
3. **结构化升级 + 全库搜索**：`python3 scripts/term_builder.py search <term> --domain <d>` — `dhamma` 领域优先委托 `tipitaka` 合并巴利三藏结构化候选，始终跑全库 `rg` 兜底；跨包委托时携带 `return_to: term-page#<domain>/<term>`。
4. **读→摘→引→验 + 单入口验收**：阅读候选段上下文区分「核心定义」与「顺带提及」，人工确认后组装出处表并运行单入口验收：
   `python3 scripts/run_term_pipeline.py --domain <d> --file <页> [--dry-run] [--json]`（等价 `python3 scripts/term_builder.py gate ...`）。

## 按需参考路由

- 发现契约：`references/00-discovery-contract.md`
- 六步顺序：`references/01-ai-workflow.md`
- 页面模板：`references/02-term-templates.md`
- 验收与回退：`references/03-acceptance-check.md`
- 定位与迁移门：`references/04-term-location-contract.md`

## 输出契约

- **严禁照抄已有术语页推论**：所有定义与出处必须经读→摘→引→验回溯至权威典籍原文；典籍发现严格按 `MD → PDF → 同层换书 → 合法缺失`，严禁列语言串栏。
- **已有页原子替换**：建立回滚点后在临时草稿重搭，`run_term_pipeline.py`（串联建页预检、`verify_citation_lang.py` 列语言门禁与 `verify_batch.py` PDF 链接门禁）返回 `0` 后再原子替换并设为 `active`。
- **PDF 测绘归口**：PDF 转 Markdown 由 `scripts/convert_to_markdown.py` 持有。

## 边界

拆术语/概念地图/FSRS → `learning`；巴利三藏教理问答（经律论取证辨析）→ `pariyatti`；实修心念与他域专业判断 → `patipatti` / `metaphysics` / `health-diet` / `tea`；概念解剖 → `ljg`；通用 Vault 操作 → `obsidian-cli`。

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/term-page`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
