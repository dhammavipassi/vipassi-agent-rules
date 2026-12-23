---
name: pariyatti
description: "巴利三藏教理专家问答（经藏/律藏/论藏三域取证）：戒律/学处/开缘/犯相/犍度程序，阿毗达摩/心所/心路/缘起/七论/法数，以及经藏尼柯耶/止观双运/三净肉等分层取证、出处辨析与 D1–D7 代码闸门核验。边界：只查经文坐标或词典→tipitaka；实修心念梳理→patipatti；正式术语页→term-page；学习计划→learning。"
metadata:
  author: dhammavipassi
  version: "0.2.0"
  category: knowledge
  harness_type: verification_harness
---

# pariyatti：巴利三藏教理专家问答

`pariyatti` 是用户-facing 的巴利三藏教理问答应用层，内含 `vinaya`、`abhidhamma`、`sutta` 三个领域包；文献事实只允许来自 `tipitaka/canon_core`（本地只读 `tipitaka.db`），选词、FTS5 检索、教义红线与 D1–D7/E 回答闸门在本层确定性执行。

输入是用户关于经藏、律藏或论藏的中文/巴利教理问题；输出是分层取证后的中文回答（推荐附文末 `citations-json` 结构化引用块 + `[^id]` 脚注）、`evidence_pack.v1` 与 `answer_gate.v1` 检查回执。

## 硬边界

- 第一人称情绪/心念梳理转 `patipatti`；现实危机先安全中断。
- 现代解说、BMC/VN 与卡片一律标为现代材料或索引，原典（L1）、义注（L2.1）、复注（L2.2/L2.3）、纲要（L3）严格分层。
- 涉及真实僧团或当事人的判罪与羯磨程序，只给文献要件与“需由僧团/师长确认”的边界。
- 坐标统一使用经本地核验的 typed coordinate `cscd:<book>:<para>`；WikiPali `pcd` 号只作纠错对照。

## 固定流程（3 步确定性闭环）

1. **一键取证**：运行 `scripts/pariyatti_cli.py research "<问题>" --domain auto --evidence-out evidence.json --pretty`，一次性完成中文→巴利选词、律学学处/论藏卡片/经藏 UID 与多词交集检索、本地 B.2 分档词典速查（Tier 1 为本地库内 `u-hau-sein` / `CPD` / `my-han2`，Tier 2 为 `PTS` / `syhy` / `glossary` 等）、澄清提示与 `evidence_pack.v1` 落盘；若 `clarification_hint` 触发关键歧义，先问一个最关键澄清问题。
2. **结构化成文**：按命中领域的 `domain/packs/<domain>/persona.md` 与 `domain/templates/<task>.schema.json` 必需槽位撰写回答，正文用 `[^1]` 引用并在「分层依据」中附可点击 WikiPali 链接（`[《书名》 cscd:B:P](https://next.wikipali.cc/pcd/article/chapter/...)`），文末附 `citations-json` 块（含 `id`/`ref`/`layer_label`/`book_title`/`quote`/`quote_kind`/`claim`）。
3. **代码闸门核验**：交付前运行 `scripts/pariyatti_cli.py check`，一次性验真坐标、书层、书名↔书号与复合册 207 段落边界（D1）、可点击 WikiPali 链接完备性、写断（D2）、引文（D4，防 `zh_translation` 伪装巴利绕过）、禁贬损义注（D5）、易混巴利词译串（D7）、第二人称判罪红线与单档存疑信号（E）。（检索与闸门耗时为本地脚本实测值，不含模型成文时间。）

## 命令

```bash
python3 scripts/pariyatti_cli.py research "比库非时食有哪些开缘" --domain auto --evidence-out evidence.json --pretty
python3 scripts/pariyatti_cli.py check --domain vinaya --task offense --evidence evidence.json --answer answer.md --pretty
python3 scripts/pariyatti_cli.py answer-pack --domain vinaya --task offense --rule pc37 --pretty
python3 scripts/pariyatti_cli.py answer-pack --domain sutta --task sutta-inquiry --sutta an4.170 --pretty
python3 scripts/pariyatti_cli.py answer-pack --domain abhidhamma --task dhamma-analysis --term viriya --term-limit 4 --pretty
python3 scripts/pariyatti_cli.py rule-lookup pc37 --pretty
python3 scripts/pariyatti_cli.py pick-terms "止观双运" --pretty
python3 scripts/pariyatti_cli.py card-search --domain abhidhamma 精进 --limit 5
python3 scripts/pariyatti_cli.py material-search 非时食 --limit 5
```

律学 560 条学处/犍度确定性坐标索引见 `domain/packs/vinaya/rule_index.v1.json`（227 比库 + 311 比库尼含 75 众学法/7 灭诤 + 22 犍度，2,496 唯一坐标全量本地机验）；BMC/VN 大文件已入 Vault，页码与哈希清单见 `domain/packs/vinaya/materials.roster.json`，PDF 书签锚点见 `material_anchors.v1.json`，页文本与 FTS5 索引为 `page_text_index.sqlite`（页码均为 PDF 物理页；未审计许可，不入 git）；结构速查见 `references/vinaya/bmc-structure.md` 与 `references/vinaya/vn-materials-structure.md`。论藏卡片清单 351 条（350 篇保真正文入库于 `domain/cards/abhidhamma/`，排除 1 篇上游环境指令；元数据 `card_index.v1.json`，本地 FTS5 缓存 `card_search_index.sqlite` 不入 git）；113 词出现位置抽样见 `domain/packs/abhidhamma/term_index.v1.json`（仅抽样，不作代表性出处）。经藏 101 册书目与《清净道论》上下册（book 64/65，统一为 L3）见 `domain/packs/sutta/` 与 `domain/templates/sutta-inquiry.schema.json`。开发/终评口径见 `references/evaluation/parity-protocol.md`（独立封存 20 题真实 WorkBuddy 5.12.3 双评委盲评回执与方法学披露见 `evals/final_parity_protocol.v1.json`）。

## 领域人格

律学、论藏、经藏专家人格、权威顺序、取证流程与红线分别见 `domain/packs/vinaya/persona.md`、`domain/packs/abhidhamma/persona.md` 与 `domain/packs/sutta/persona.md`。

## 交接进入协议

受委托进入时优先读取本文件、命中领域 `domain/packs/<domain>/persona.md`、`scope.json` 与对应模板，并运行 `research` + `check` 闭环；输出应含 `evidence_pack.v1` 或可复核的 `answer_gate.v1` 回执。文献事实由 `tipitaka` 决定，术语页生产转 `term-page`。

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/pariyatti`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
