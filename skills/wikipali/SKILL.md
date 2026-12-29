---
name: wikipali
description: "WikiPali 线上巴利三藏与注疏 CLI 客户端（wikipali / wikipali-login）：查询实时词典（含巴缅/U Hau Sein/巴汉增订）、词形展开、经文定位（locate）、印本页码与可点击出处（ref，含缅/PTS/VRI/泰页码）及本文↔义注↔复注段落对齐（related/related-cs）。边界：离线全文 FTS5 极速检索与三语对照→tipitaka；教理问答与戒律/阿毗达摩证据闸门→pariyatti；正式术语页→term-page；实修心念梳理→patipatti。"
metadata:
  version: "0.29.0"
  author: "wikipali-plugins (macOS ported)"
---

# WikiPali 线上巴利三藏与注疏客户端

纯 Python 标准库 CLI（无虚拟环境依赖），全局入口 `~/.local/bin/wikipali`（指向本包 `bin/wikipali`）。

## 只读公开能力（无需登录）

默认端点 `https://www.wikipali.cc/api`（可用 `wikipali endpoint` 查看 / 切换 `www` 或 `next`）。

```bash
wikipali endpoint                          # 查看当前 API 端点
wikipali forms <word>                      # 展开巴利词形
wikipali word <word>                       # 词典释义与形态分析（含巴汉增订/巴缅/U Hau Sein）
wikipali locate <章节名/中文译名>            # 按经名/品名/律章名查坐标（容错无变音符）
wikipali ref <book:para>                   # 生成缩写 + 缅/PTS/VRI/泰印本页码 + 可点击链接
wikipali get <book:para> [...]             # 按坐标取原文
wikipali find <关键词>                      # 逐词 + 多词 RRF 融合检索
wikipali phrase "<短语>"                    # 多词短语检索（黑体定义优先）
wikipali related <book:para>               # 根本 ↔ 义注 ↔ 复注段落对应
wikipali related-cs <book_name> <cs_para>  # 按 CST 书名 + 段号查注释层
wikipali versions <book:para>              # 查看某坐标现有译本
wikipali guide conventions                 # 打印共享约定（api-read / api-write 同理）
```

## 输出契约

- 词典与形态查询直出 `word` / `forms` 返回的词头、词性、词根拆解与各辞书释义。
- 文献引用直出 `ref` / `locate` 返回的标准化坐标（如 `[a.ni.4. 87:1322; 缅 aṃ 1 p.476](https://www.wikipali.cc/...)`）；未命中时明确标注未查到，严禁编造坐标。

## 写入与登录边界

- 写侧命令（`write` / `term-add` / `discuss-add` / `note-push` 等）须先由本人在终端运行 `wikipali-login`（凭据存 `~/.wikipali/credentials.json`，`0600`）；AI 不接触、不回显密码。
- 本包不含 `SECRETS.md`、私有代理或任何个人 Windows 路径；对外交付文稿引用坐标时遵守「零凭印象」，找不到坐标须明说。

## 参考文件

- `references/conventions.md`：坐标、引用格式、文献层次与站点约定
- `references/api-read.md`：读侧端点参考
- `references/api-write.md`：写侧端点参考
- `references/citation-abbrev.tsv` / `citation-book-name.csv` / `citation-book-name.md` / `citation-books.tsv`：巴利与缅甸文献缩写对照表

## 触发边界

离线本地 5GB CSCD FTS5 检索与三语对照 → `tipitaka`；三藏教理专家问答与答案闸门 → `pariyatti`；正式术语页与出处表 → `term-page`；实修心念梳理 → `patipatti`。

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/wikipali`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
