---
name: search
description: "全源检索工作台：当用户明确要求搜索、调研、抓取正文、拆解账号或监听时触发（URL 正文抓取与 x.com/twitter.com 平台路由统一先经本 skill 的 route_url.py 执行）；覆盖 X/Twitter（含书签线程）、Reddit/HN、小红书、公众号、视频号、B站、YouTube、GitHub、知乎、豆瓣、V2EX 与付费墙。「调研/研究/查一下某主题」类请求一律经本 skill 编排，通用网页先走原生 WebSearch/WebFetch、平台检索走引擎委托表、深研走三层工作流——禁止裸 WebSearch 糊弄即收。边界：裸发链接/默认研判→signal；创作发布→content；私域聊天→wechat；飞书→lark。"
metadata:
  author: dhammavipassi
  version: "0.3.1"
---

# search

意图过澄清门：唯一命中即执行，多走向按 `references/意图澄清.md` 确认目标、平台。平台检索、书签、订阅、付费墙走专用引擎；通用网页先走原生，不够再升级。包负责路由和验收。

> 正向编排：凡「调研/研究/查一下某主题」类请求（无论是否点平台名）入口都在本 skill——按意图×平台命中引擎委托表，通用网页先用原生 WebSearch/WebFetch，不够再升级第二层平台引擎或第三层 Deep Research；裸 WebSearch 搜两下就收算编排漏检。

## 调用与跨轮契约

- 每次新的用户检索请求（即使在同一会话中、前一任务刚用本 skill 完成）都视为一次**新的调研 run**：重新走澄清门、重新跑 `resolve_output_dir.py` 解析落点（同一主题同一天可复用目录）、独立执行收口审计门。不因「上下文里已有 skill 规则」省略这些机械步骤——规则常驻不等于步骤可省。
- 一轮调研的收口以**收口审计门通过 + 状态如实汇报**为完成判据，不是以「结论已经口头告诉用户」为完成。

**输入**：平台、动作、主题。**输出**：落点中的非敏感原始件、来源、状态、摘要。**边界**：认证缺口报 `AUTH_REQUIRED`，由 Owner 在 Chrome 登录后复用登录态；社区 RSS 取流、站内关键词检索与持续监听分开记录。

## URL 入口硬规则（先过闸，再谈通道）

输入里出现任何 URL（含 X 推文/长文、B站/YouTube、公众号、小红书、Reddit、GitHub），**第一步**执行：

```bash
python3 scripts/route_url.py "<URL>"
```

按返回的 `status` 与 `command` 直接执行，不再自行挑通道：

- `READY` → 执行 `command`；`platform=web` 时走原生 WebFetch/WebSearch
- `BLOCKED` → 按 `note` 补上下文（例如 X Article id 不是 tweet id，需引用它的 status 链接）
- **禁止**用 `fetch_content` / Jina / Playwright / bb-browser 直抓 `x.com`、`twitter.com`：X 一律走 `x_research.py thread`（长文带 `article{title,text}`）

这条闸是物理承载位：路由不再依赖模型记忆选择，与 `references/引擎契约.md` 同源。改动路由规则时同步改 `route_url.py` 与其 `--self-test`。

## 输出目录契约

- 先确定调用方指定的绝对落点；未指定时按以下规则解析绝对落点，本机可用时执行 `python3 {baseDir}/scripts/resolve_output_dir.py --topic "<主题>" --channel "<通道>"`，以其 stdout 为唯一解析结果：调用方在 `~/Github_projects/<项目>/` 内时用 `<项目>/runs/<run_date>/<主题>/调研/<通道>/`；其余 cwd（含 `~/Obsidian`）一律用 `~/.local/state/search/runs/<run_date>/<主题>/调研/<通道>/`。Vault 不收原始调研运行件；需要入库时另按 learning/signal/content 的消化契约写正式笔记。原生件按通道放入落点，并保留来源 URL、引擎实际源路径、运行时间与状态。
- 外部引擎有固定目录时按原命令执行，结束后复制非敏感原始件到调用方落点；固定源路径见 `references/引擎契约.md`，不向这些命令追加不存在的 `--out`（X 书签导出器除外）。
- 保留原始 manifest、stop_reason 和 `source_path`/`collected_path`/`manifest_path`；缺失字段标记 `unavailable`，不补造。
- 状态：非零退出、引擎报错或原始件不可读 → `ERROR`；缺引擎/认证/宿主能力/源路径 → `BLOCKED`；exit 0 无结果 → `EMPTY`；未穷尽 → `PARTIAL`。报告写引擎返回的真实绝对路径，没生成就写“未生成”。

## 引擎委托表（SSOT 在 `references/引擎契约.md`）

路由前读 `references/引擎契约.md` 的引擎委托表；每通道的实测状态与不可用清单见 `references/通道口径.md`。

## 工作流（三层递进）

**第一层：通用网页原生能力。** 未指定平台的通用网页检索先试 WebSearch/WebFetch、直接 HTTP / `defuddle`，英文/技术搜索可用 exa `web_search_exa`（`r.jina.ai` 匿名接口已 401，未配 Key 不默认使用）。明确平台的站内检索或专用意图直接进入第二层，避免把公开网页索引误当成平台内检索结果。

**第二层：平台检索。** 已明确平台或专用通道的意图直接进入；其他按意图×平台选引擎：

| 意图 | 引擎 |
|---|---|
| X 公域检索（全站关键词/用户/线程与回复） | x-timeline-collector `x_research.py {search\|user\|thread}` |
| X 个人书签（近期收藏/指定收藏日期窗/历史导出） | x-bookmarks-pipeline 本地 JSON + 独立导出脚本，保留分页停止状态与档案来源 |
| Reddit 已知社区快速取流/监听 | upvote-monitor `collect` → upvote-rss；直接 RSS URL 读取也按该契约执行 |
| Reddit 站内任意关键词 | 无专用通道：原生 WebSearch `site:reddit.com <词>`，声明只是网页索引样本 |
| 小红书（关键词/笔记/评论/日报/账号） | `xhs-insight-pipeline` 唯一引擎：先查语料与本地库，再按需读取日报/评论分诊/关键词产出，实时采集须显式授权（会点赞/收藏）；能力面见引擎契约 |
| B站关键词/视频详情 | bili `search` / `video`；字幕需 B 站登录，未登录按缺口报 |
| 音视频链接的转写与解构（X/B站/YouTube/视频号/播客） | `video-pipeline` 唯一引擎：`main.py process --url <链接|本地文件>`，或把链接写进 `0_Inbox/待消化音视频.md` 由守护进程接单；产出笔记落在 `3_Resources/Auto-Feeds/音视频解构/` |
| V2EX 关键词 | 原生网页/Exa `site:v2ex.com`，按 URL 主机名过滤；热榜走公开 API |
| HN 关键词与取流 | Algolia `hn.algolia.com/api/v1/search`；取流走 `hnrss.org/frontpage`（`upvote-monitor hn` 端点已失效，不路由） |
| 知乎 / 豆瓣关键词 | `opencli zhihu search` / `opencli douban search`（已实测返回 JSON） |
| 订阅监听（盯 r/ClaudeAI 新帖/每天收某版） | upvote-monitor `collect`（Reddit）；HN 用 RSS 读取，不用已失效的 hn collect |
| 付费墙抓取（Economist/FT/NYT 文章、频道更新） | paywall-digest `run.py {--url\|--channel\|--all}` |
| YouTube 关键词/视频字幕 | yt-dlp `ytsearchN:` / `--write-subs` |
| 代码仓库（GitHub 找类似项目） | gh `search repos/code` |
| NotebookLM 网页深度寻源（全网聚源与引用提取） | 先 `notebooklm create "<主题>" --json`，再 `notebooklm source add-research "<词>" -n <notebook_id> --from web --mode fast\|deep`（`~/.local/bin/notebooklm`，CLI SSOT 见 `governance/contracts/external-clis.yaml`；未登录或区域受限标 `AUTH_REQUIRED` / `REGION_GATE` 待 Owner 跑 `notebooklm login`） |
| RSS/Atom 源 URL 阅读 | 原生 WebFetch 取 XML；有 `feedparser` 的宿主可解析条目（先探包） |

命令签名以引擎契约为准，回退顺序见通道口径。

**第三层：Deep Research。** 复杂主题广度综述、多角度深度调查、穷尽式对比或跨平台交叉验证 → 先探路定界，再按独立角度并行派发研究子代理/多引擎执行，产出汇总到同一调研目录。编排纪律、子代理任务卡四要素与每引擎能力矩阵见 `references/DeepResearch编排.md`。

## 交接进入协议

受委托进入时直读命中路由参考（同会话已读免重复读取），直出真实结果与路径，免附已读文件清单与公文块；按 `ERROR`/`BLOCKED`/`EMPTY`/`PARTIAL` 如实回传状态码与引擎真实绝对路径。

## 执行规则

- **长媒体不手工拼链路**：遇到视频/播客链接，search 只负责取原帖正文、作者与元数据；转写与解构一律交 `video-pipeline`。先查 `main.py status` / `data/logs/pipeline.log` 确认该链接是否已在队列或已解构，再决定是入队还是等守护接单；不临时调用 `音频转写工坊` 或 `bili` 拼转写链，那会绕开媒体管线自己的通道链、断点与落盘契约。
- **`video-pipeline` 运行期间不并发调 `bb-browser`**：它持有 `~/.cache/media-pipelines/aistudio_browser.lock`，浏览器通道依赖 `bb-browser` 守护进程；外部同时驱动 `bb-browser` 会让两端互相重启守护进程，导致 `bb eval` 空返回。
- 引擎调用前读 `references/引擎契约.md` 确认命令签名与输出口径，不凭记忆调参
- 验收口径：核对链接、正文、日期、去重与停止条件；exit 0 或非空 JSON 不证明正文完整。X 不承诺全站或全部书签覆盖；个人书签按推算收藏日期筛选，推文发布时间单独保留；`cursor_loop`/`page_limit` 不代表分页遍历完成
- `site:` 搜索结果必须逐条检查真实 URL 域名；站外结果不计入目标平台覆盖
- 失败回退：按 `references/通道口径.md` 每通道 fallback 链执行
- 认证缺口标记 `BLOCKED`（`AUTH_REQUIRED`），不自动 login；opencli 只复用已有 Chrome 会话

## 方法论入口（按需读）

- X 深查维度、用户拆解、分析 prompts → `references/X深查方法论.md`
- 付费墙频道、限流纪律、失败语义 → `references/付费墙通道.md`
- Reddit 订阅 collect/hn/insight 调用面 → `references/Reddit订阅.md`
- exa/yt-dlp/gh/jina 参数细节 → `references/网页与视频.md`

## 验收契约

- 澄清门正确：唯一命中不问、直接执行；多走向才发问，只问未定维度
- 路由选择：意图 × 平台唯一命中通道
- 验收如实：正文与覆盖逐项核验，blocked 项如实报缺口
- **收口审计门**：最终汇报前必须运行 `python3 {baseDir}/scripts/closure_audit.py "<落点>" --expect-track ...` 并逐条应答其 5 条人工清单；Deep Research 场景完整流程见 `references/DeepResearch编排.md` 的「收口审计门」与「子代理停滞接管协议」两节
- **完成口径**：汇报语言严格区分「检索产出」（实际拿到的数据量与落点）与「合规缺口」（文书性欠账）——禁止把合规缺口的表述写得像检索没执行；每轨必须同时报告数据量（条数/件数）与状态码

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/search`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
