---
name: signal
description: "外部信号研判（signal）：裸发 URL（如 x.com/twitter.com、GitHub、文章链接且未指定仅抓取）默认进入本技能，或判断链接、开源项目、文章、观点靠谱吗、值不值得研究/安装采用进系统与核查真伪；第一步经 search/scripts/route_url.py 统一 URL 闸抓原文再出采用/核查结论。边界：仅显式搜索抓取正文→search；选题写稿→content；佛法材料与心念梳理→patipatti；个人选项权衡→decision。"
metadata:
  author: dhammavipassi
  version: "1.0.0"
  category: research
---

# 外部信号研判（signal）

负责评估外部链接、开源项目、文章或观点**值不值得研究、采用进本机系统或核查真伪**：先用统一 URL 入口（`search/scripts/route_url.py` + `defuddle`）抓干净原文，再按分类器路由到 `project`（项目采用研判）或 `claim`（外部观点研究核查），绝不拿标题或二手转述代替一手证据。

- **触发与输入**：用户直接裸发 URL（如 x.com/twitter.com、GitHub 仓库、文章链接且未指定仅抓取），或发来 URL、GitHub 仓库、技术/行业文章与外部观点询问「这个链接靠谱吗」「值不值得研究/装进系统」「是不是真的」「帮我核查真伪」「值不值得跟进/写成选题」；第一步统一走 `search/scripts/route_url.py` 抓原文再研判。

## 边界与门禁

- 只做全源检索、抓取正文或跨平台搜索（不含采用/真伪研判）→ `search`；
- 个人多方案利弊权衡（买不买/换不换赛道）→ `decision`；佛法文章/讲座核验与心念梳理 → `patipatti`（纯巴利词汇释义直交 `tipitaka` / `term-page`，教理专家问答直交 `pariyatti`，不经本包三跳绕路）；
- 身体症状与单一医疗/健康主张核查 → `health-diet`；
- 选题定题、消化写稿与多平台发布 → `content`（研判结论为「值得写」时，先对话交付结论，经用户明确确认后统一调用 `python3 {baseDir}/../content/scripts/topic_pool.py capture` 过私域红线追加五列速记行，**严禁手写追加**；若用户同句明确要求「靠谱就直接写」，核查通过后落盘 `创作输入.md` + `核查单.md` 携证据与 `return_to: signal#<slug>` 直转 `content` `--track direct`）。
- **显式保存与 Git 同步门**：默认对话交付；保存与 Git 同步是两项独立授权，用户明确要求同步并知悉会推送远端后，才调 `bash {baseDir}/scripts/signal_router_git_sync.sh`（默认 `--dry-run` 预览，`--execute` 会执行 `git commit` 与 `git push`，不做 pull 或 autostash）。

## 交接进入协议

受委托进入（如 `wechat` / `lark` / `search` 传入待研判 URL 或观点）时直读本文件执行流程与 `references/signal-router-index.md`（同会话已读免重复读取）；完成原文提取与 `project`/`claim` 研判后，有 `return_to` 按挂起锚点回传结论与证据卡，否则直接交付请求方。

## 执行流程（2-hop 直达）

1. **统一 URL 闸提取原文**：输入为 URL 时**第一步必跑** `python3 {baseDir}/../search/scripts/route_url.py "<URL>"`：命中专用平台（`x.com`/`twitter.com` 一律走 `x_research.py thread`，**严禁 `bb-browser` 直抓 X**；YouTube/小红书/付费墙按返回命令执行），仅当 `platform=web` 时按 `references/link-extraction-defuddle.md` 跑 `defuddle parse <url> --md`（动态非 X 页走 `bb-browser`，PDF 走 MinerU）；抓不到原文时降级标「线索」，不伪造一手核查。
2. **分类器分诊**：读 `references/signal-classifier.md` 判定 `L1` 处理类型与 `L0` 领域标签：
   - `project` → 加载 `references/signal-router-project-adoption-v2.0.md` + 按需读 `references/machine-project-context.md`（把用户原始输入与抓取正文原样注入，不预压缩为摘要）；
   - `claim` → 加载 `references/signal-router-claim-research-v2.0.md`（同上，原样注入全文）；
   - `mind` / 佛法文章核验 → 立即转交 `patipatti`（纯巴利词汇直转 `tipitaka`，教理专家问答直转 `pariyatti`）；医疗主张 → 立即转交 `health-diet`；无评估意图 → 退出本包按普通阅读处理。
3. **输出交付与后续动作**：先对话交付完整研判；仅经用户明确确认后保存至对应领域既有承载位，或调用 `../content/scripts/topic_pool.py capture` 追加速记行至 `选题库.md`。

## 输出契约与阻塞回退

遵循 `governance/contracts/output-contract.md` 与 `references/signal-router-index.md`：
- `claim`：逐条输出「命题 | 来源与定位 | 已读上下文 | 支持关系 | 限制/反证 | 证据状态」与下一步；
- `project`：输出项目证据卡、与本机现有栈的重合/替代评估、试装与回滚边界及明确结论（采用 / 观察 / 拒绝）；
- 抓取失败、原文不完整或权限受阻时立即明示缺口并降级为「待核/线索」，不编造结论。

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/signal`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
