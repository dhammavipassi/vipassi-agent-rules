---
name: bilingual
description: "整本图书翻译与双语电子书工作台：EPUB/TXT/DOCX/PDF 翻译、双语合并及 translate-book/BBM 试翻、断点续跑与验收。边界：转 Markdown→convert-documents-to-markdown。"
metadata:
  author: dhammavipassi
  version: 1.2.0
  category: content
---

# 图书翻译与双语电子书制作

负责整书翻译与段落级双语电子书构建编排。架构图见 `architecture.md`。

## 输入与输出

- **输入**：源书（EPUB / TXT / DOCX / PDF）、目标语言、可选术语表（`glossary.json`）、输出格式与交付目录。
- **输出**：轻量验收回执，**仅报「段落对齐率 + 术语表命中 + 产物路径」**（`| 段落对齐率 | 术语表命中 | 产物路径 |`）。

## 按需参考路由与 SSOT

1. `references/engines.md`：按质量、批量与既有分块选择执行线
2. `references/providers.md`：BBM provider、密钥环境变量与网络边界
3. `references/resume-and-checks.md`：试翻、检查点断点续跑与验收契约
4. `references/bilingual-merge.md`：成对 `chunk*.md` / `output_chunk*.md` 本地双语合并
5. `references/translate-book-engine.md`：`translate-book` 质量线的委托边界与产物契约

底层翻译由 `translate-book` 与 BBM 承担；本包持有引擎路由、检查点安全封装、原子双语合并器与验收门禁。

## 边界与路由

| 场景 | 执行线 |
|:---|:---|
| 正式归档、术语强一致、出版级交付 | `translate-book` 质量线 |
| 命令行批量、多 provider、直出双语 EPUB | `scripts/run_bbm.py` |
| 已有 `chunk*.md` 与 `output_chunk*.md` | `scripts/merge_bilingual.py` |

Out of scope（不负责）：单句/短段点译、网页/字幕即时翻译、单条术语考证（→ `term-page`）、纯文档转 Markdown（→ `convert-documents-to-markdown`）。

## 交接进入协议

受 `term-page` 或其他上游委托进入时，先读本文件与命中引擎参考（同会话已读免重复读取），完成后按 `return_to` 回传「段落对齐率 + 术语表命中 + 产物路径」。

## 执行流程

1. **环境只读探测**：`python3 {baseDir}/scripts/setup_bbm.py --check`（缺失时仅在用户确认后运行 `--install`，支持中断克隆断点恢复）。
2. **小样本试翻或计划预检**：
   ```bash
   python3 {baseDir}/scripts/run_bbm.py --book book.epub --model gemini --api-key "$KEY" --test --num 10
   python3 {baseDir}/scripts/run_bbm.py --book book.epub --model gemini --api-key "$KEY" --language zh-hans --resume
   ```
   `--resume` 校验分段参数签名检查点：参数漂移时拒绝脏续跑（`exit 2`），已完成检查点幂等跳过重复计费（`exit 0`）。
3. **成对分块双语合并**：
   ```bash
   python3 {baseDir}/scripts/merge_bilingual.py --temp-dir /path/to/book_temp --dry-run
   python3 {baseDir}/scripts/merge_bilingual.py --temp-dir /path/to/book_temp --format epub --resume
   ```

## 输出与验收

所有脚本在输入缺失、编码损坏、检查点参数冲突或子进程异常时必须返回非零退出码；交付终端仅输出「段落对齐率 + 术语表命中 + 产物路径」三项指标回执。细则见 `references/resume-and-checks.md`。

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/bilingual`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
