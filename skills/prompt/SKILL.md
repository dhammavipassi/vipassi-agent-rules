---
name: prompt
description: "Prompt 构建与迭代工坊（Fast/Full 双档）：写、改、优化、重构、评审 prompt/提示词/系统提示词/Agent 指令，或诊断 AI 输出太泛、爱写官话、格式跑偏时触发；复用 Agent-Assets 方法库（Prompt Factory / 提示词工厂），少量信息直出成品，复杂需求走模块化组装与 Workbench 非破坏迭代。Use for prompt engineering, system prompt design, prompt rewrite, optimization and refactoring. 边界：写文章/公众号/小红书→content；生图/封面/视频/音乐→media；概念拆解/论文/铸卡→ljg；改代码→coding-protocol；Skill 包合同、触发词、eval→qiaomu-meta-skill 或 project-align。"
metadata:
  author: dhammavipassi
  version: "1.1.0"
  category: authoring
---

# Prompt 构建与迭代工坊

负责按需构建、优化、迭代与评审 Prompt；输入是用户的目标、材料与约束，输出是可直接复制的 Prompt 成品与模块账本。Use when 用户要写/改/优化/重构/评审 prompt、system prompt 或 Agent 指令。

## 读取顺序

1. 先读本页，判断 Fast / Full。
2. 按需读 [clarify-and-tiers](references/clarify-and-tiers.md)、[module-selection](references/module-selection.md)、[assembly-and-output](references/assembly-and-output.md)、[iteration-and-publish](references/iteration-and-publish.md)、[module-governance](references/module-governance.md)。
3. 运行 `python3 scripts/prompt_assets.py inventory --top 8` 查模块；需要证据时读 `reports/module-audit.json`。

## SSOT 与边界

- Prompt 资产唯一真源：`~/Github_projects/Skill-Studio/Agent-Assets/`；本包不复制模块正文、母版或静态目录。
- `Production/` 只读；`Workbench/` 是唯一迭代区；live Skill 内的 `prompts/*.md` 原地迭代，不搬进 Workbench。
- 本包负责 Prompt 正文与 Agent-Assets 资产；不负责：写文章/公众号/小红书（→content）、生图/视频/音乐成片（→media）、概念拆解/论文/铸卡（→ljg）、改仓库代码（→coding-protocol）、Skill 包合同/触发/eval（→qiaomu-meta-skill 或 project-align）。

## 交接进入协议

受其他 Skill 委托进入时，先读取调用方传入的目标上下文与 Agent-Assets 的 `主索引.md`，按 Fast/Full 产出 Prompt 或路径并回传；不修改调用方代码或 `SKILL.md` 合同。

## Fast / Full

- 默认 Fast：一次性、单输出、可直接对话使用；0–2 问（最多 3），模块 ≤3，不写盘。
- 升级 Full：指定 Agent-Assets/Production 或 live Skill 路径；多阶段/多角色/自检门禁；用户要沉淀/入库/非破坏迭代/A-B；Full 最多 4 问、模块 ≤6。
- 信息已足够时 0 问直出；缺失且会改变结构时才问，每题带 `默认：[推断值]`，允许「按默认」。槽位：①任务与成功标准/运行形态 ②输入与受众/语言 ③输出契约（格式/长度/schema）④红线与口味。

## 模块选择

- 先技能契约不变量：不虚构、缺证标未知、JSON 可解析、Markdown 层级、纯净仅机读、输出随任务分级；这些由本包直接执行，不从模块正文复制。
- 再选模块：Tier A 不变量（JSON/结构化Markdown/防幻觉/安全护栏/绝对纯净）优先；Tier B `E1-provisional` 仅在任务命中时选，账本标证据级；Tier C（E0/draft 未验证）不默认加载。
- 模块冲突时以输出契约为准；Fast ≤3、Full ≤6；账本写 `id@version → 作用 → 落点 → 证据级`。

## 输出契约

- Prompt 本体：单个围栏代码块，块内零元信息；对话使用场景把 `[[WikiLink]]` 展开为纯文本。
- Fast 块外 ≤3 行：模式与假设 / ≤3 模块账本 / 1 句「要入 Workbench 长期迭代回『转 Full』」。
- Full 块外：假设与取舍 / 模块账本表 / 4D 简检 / `Workbench/<slug>/` 路径与发布确认门。
- Fast 五块：角色 / 任务与成功标准 / 输入 / 约束 / 输出契约；Full 按母版九章剪裁，背景与审核可省。

## 验证

```bash
python3 scripts/prompt_assets.py doctor --assets-root ../../Agent-Assets --json
python3 scripts/prompt_assets.py inventory --top 8
python3 scripts/prompt_assets.py audit-modules --json
python3 scripts/prompt_assets.py validate-artifact <prompt.md>
```

## 边界

- 不写盘除非用户要求；不覆盖 `Production/` 原件；不改模块正文；不虚构模块或证据。
- 复杂需求先问清再组装；用户只给少量信息时用默认假设并在块外标注。
