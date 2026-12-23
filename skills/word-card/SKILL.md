---
name: word-card
description: "英语单词/词块按需解码成一张「词义原型卡」：原始画面→认知框架→生活例句→检索。适用于用户问某个英文词怎么讲、原始画面是什么、近义词怎么分、要一张词卡；不批量背词、不默认制 FSRS 卡。边界：系统性词汇学习/排期→learning；正式术语页→term-page；词源考据→search。"
metadata:
  author: dhammavipassi
  version: "1.0.0"
  category: language
---

# 词义原型卡（word-card）

把用户当下遇到的一个英文词或词块，解码成一张可看、可读、可回忆的卡。核心不是“给出中文释义”，而是先让人看见词的**语义重心**，再用边界对比把它和近邻词分开，最后放回用户自己的生活与领域语境。

- **触发**：某个英文词怎么讲 / 原始画面是什么 / do 和 make 有什么区别 / 给我一张词卡 / 把 yield 讲清楚 / 这个词为什么这样用。
- **不触发**：一次要背 50 个词、词频表、词根词缀体系课、正式术语页、成体系的词汇课程与复习排期。

## 不变量

1. **一次一个词或词块**。用户给一句话也只选 1 个；不批量生成，不顺手多送。
2. **卡是解码工具，不是记忆单位**。默认不写 FSRS；用户明确说“做成卡/进复习”才走 `weave`，且只做词块 + 语境卡。
3. **有语境优先**。能从对话或当前材料拿到原句就带上；不能就问一句“你在哪句里遇到它的？”，用户不想答就跳过，卡面标“独立词”。
4. **不编造事实**。IPA、词源、出处只写核实过的；查不到就留空并标“待核”。画面是**语义原型**，不是伪词源故事。
5. **抽象词不硬造画面**。没有具体动作/物体的词，用 `relation`（结构关系）或 `contrast`（边界对比），不要硬画一个假场景。

## 交接进入协议

受委托进入时（如 learning 路由出单词解码、term-page 判定非正式术语页）：直读调用方给出的词与原句语境，按 Workflow 逐条执行；交付时直出词卡本体与轻量结构化回执（词、词性、语义原型类型、落点路径），免附重型 YAML 交接块与已读文件清单；委托方用 `return_to` 指明的，回传时原样携带。

## Workflow

1. **锁词与语境**：确定词形/词块、词性、用户的原句。若是短语（take for granted），整体当一条词块处理。
2. **核事实**：跑
   ```bash
   python3 ~/Github_projects/English-Learning/tools/word_card.py lookup "<word>"
   ```
   取 IPA 与词典义项作参考；释义必须用自己的话重写，不整段抄词典。网络失败或查不到：`ipa` 设 `null`，并在对话里说“发音待核”。
3. **选画面模式**：
   - `scene`：有具体动作/物体/人的词（do、carry、fold、pour）。
   - `relation`：抽象关系、过程、条件（sustain、depend、afford、constrain）。
   - `contrast`：主要难点在近邻词边界，且没有单一画面（affect/effect、borrow/lend、say/tell）。
4. **写卡 JSON**：模板用
   ```bash
   python3 ~/Github_projects/English-Learning/tools/word_card.py new "<word>" --context "<原句>"
   ```
   默认落在 `~/Github_projects/English-Learning/runs/word-cards/<slug>.json`；也可以直接写同结构 JSON。字段契约见 `references/card-schema.md`，机器契约是
   `~/Github_projects/English-Learning/tools/wordcard/schema.json`。
5. **校验并渲染**：
   ```bash
   python3 ~/Github_projects/English-Learning/tools/word_card.py render \
     ~/Github_projects/English-Learning/runs/word-cards/<slug>.json
   ```
   需要覆盖旧卡才加 `--force`；不要手改 `.svg/.html/.md`，它们是生成物。
6. **对话交付**：只回三样——一句话内核、边界问题、一个词块；再给 SVG 与 HTML 的绝对路径。聊天端支持本地图片时，用 `![<word> 词义原型卡](<svg 绝对路径>)` 内联；不要倾倒 JSON、不要复述整张卡，也不要自动 `open` 窗口。
7. **检索收口**：把 `retrieval.prompt_zh` 问给用户，等回答；再揭晓 `answer_en`。用户答完可问一句“要不要把这个词块放进 Weave 复习？”，不自动写入。

## 输出与落点

| 产物 | 路径 | 说明 |
|---|---|---|
| 卡 JSON | `~/Github_projects/English-Learning/runs/word-cards/<slug>.json` | 唯一可编辑源 |
| SVG | 同目录 `<slug>.svg` | 1200px 宽竖卡，适合发图/打印 |
| HTML | 同目录 `<slug>.html` | 屏幕阅读与打印预览 |
| Markdown | 同目录 `<slug>.md` | Obsidian 可读，引用同目录 SVG |
| 索引 | 同目录 `00-index.md` | 每次渲染重建 |

- 这是**学习执行记录**，归 English-Learning 项目；不写 Vault 正文，不往 `5_Attachments` 复制，除非用户明确要求嵌入某篇笔记。
- 要嵌入 Obsidian 时，只复制 SVG 到 `5_Attachments/学习卡片/英语词卡/`，并在目标笔记用 `![[<slug>.svg]]`；源 JSON 仍留项目。

## 与现有系统的关系

- 方法契约：`~/Github_projects/English-Learning/docs/architecture/method.md` §5.1（词块优先、每次 1–3 条、不背词频表、不追词根词缀体系）。本卡只做“解码”，不取代会话与 FSRS 选择。
- FSRS：用户明确要求时交 `weave`；一张卡只考一个点，正面是词块/语境问题，背面是完整例句，不把整张词卡塞进一张复习卡。
- 术语：领域术语的稳定译名与出处归 `term-page`；本卡只做语言用法，不建正式术语页。
- 不要为每个生词制卡；只在用户当下确实要弄懂它时生成。

## 质量自检（交付前逐条过）

- [ ] 一次只有一个词/词块，且带了语境或明确标“独立词”。
- [ ] `core_zh` 说清重心，不是同义词堆叠。
- [ ] 画面模式与词性匹配；抽象词没有硬造场景。
- [ ] `contrast.question` 能直接自问，2–3 个近邻词各有边界例句。
- [ ] 2–4 条词块能整块使用；两条例句都像人话。
- [ ] IPA/词源/来源要么可点开，要么明确“待核”，没有编造。
- [ ] 默认没有写 FSRS；没有批量生成。
- [ ] 示范卡已标 `demonstration: true`，没有被当成 Owner 真实学习记录。
- [ ] `render` 成功，SVG/HTML 路径已给用户，索引已更新。

## 参考

- `references/card-method.md`：为什么这样设计、与 English-Learning 方法的关系、被否决的方案。
- `references/card-schema.md`：字段速查、字段写作规则与常见校验错误。
- `references/examples.md`：scene / relation / contrast 三种范例与改写对照。
- 机器契约：`~/Github_projects/English-Learning/tools/wordcard/schema.json`
- 工具：`~/Github_projects/English-Learning/tools/word_card.py`

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/word-card`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
