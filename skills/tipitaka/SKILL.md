---
name: tipitaka
description: "南传上座部巴利三藏本地只读搜索：FTS5 经文检索、词典与词形分析、相似检索与三语对照（clove/bilara/庄春江）。边界：正式术语页与出处表→term-page；学习→learning；戒律/阿毗达摩等教理专家问答→pariyatti；佛法实修与心念梳理→patipatti。"
metadata:
  author: dhammavipassi
  version: 1.0.2
  category: knowledge
  harness_type: verification_harness
---

# tipitaka：南传上座部巴利三藏本地搜索

架构图：`architecture.md`。治理、修复或重编排前先读本图，再进入查询或维护路径。

## 路由

| 路径 | 命令 |
|---|---|
| search | `tipitaka_cli.py search "vikāla" --lemma` / `--intersect` |
| get_sutta | `tipitaka_cli.py get_sutta mn1 --lang pli,en,zh` |
| dict / word | `tipitaka_cli.py dict "dhamma"`（权威分档） / `word "bhikkhūnaṁ"` |
| title | `tipitaka_cli.py title p93` |
| similar | `tipitaka_cli.py similar "sammāsambuddha" --limit 10` |
| coord / verify | `tipitaka_cli.py coord cscd:73:391 [--next 2]` / `verify cscd:73:391` |
| quote / link / book | `tipitaka_cli.py quote <ref> <引文>` / `link <ref>` / `book 73` |
| report | `tipitaka_cli.py report` |

完整参数和降级规则见 `references/02-commands.md`；schema 见 `references/01-data-schema.md`；对齐与维护门禁见 `references/03-alignment.md`；庄春江译本的显式 UID 来源状态见 `references/translation-uid-map.json`；触发回归见 `evals/trigger_cases.json`。

## 研究工作流

- 查询运行时只读 SQLite；导入、构建、对齐、审计仅在显式维护动作中写入 `data/`、`data/align_output/`、`reports/`。
- **语言参数边界（Gotcha）**：`search --lang` 仅接受 `all / pli / en / dict`（不含 `zh`）；查中文词条用 `dict "<词>" --lang zh`，按经号拉汉译对照用 `get_sutta <uid> --lang pli,en,zh`。
- 汉译是 MN/AN/SN/DN1 的机器候选投影，不等于完整或人工语义确认；DN2–34 与小部未覆盖。`verified=1` 才表示人工复核，实时统计以 `report` 为准。
- **引证精简直出**：直出库内经号坐标（如 `[mn1:8]`）、巴汉/巴英原文与词典释义（含汉译置信标记 `✅`/`⚠️`/`🧪`），省去客套导语与过程包装；`similar` 仅用于召回，大经按段定位不整篇载入。
- 对齐产物先 dry-run 和 A1–A4 校验，再由明确授权动作 `--apply` 入库；无稳定坐标、金标准或 mismatch 证据不得扩大覆盖。

## 交接进入协议

受委托进入时直读命中路由参考（同会话已读免重复读取），直出真实结果与路径，免附已读文件清单与公文块；引证直出经号坐标、巴汉原文、词典释义与置信状态。

## 验收契约

```bash
python3 scripts/tipitaka_cli.py search "bhagavā" --lang pli --limit 3
python3 scripts/tipitaka_cli.py get_sutta dn1 --lang pli,en,zh
python3 -m unittest discover -s tests
```

## 触发边界

术语页→term-page；教理专家问答→pariyatti；佛法实修与心念梳理→patipatti；Vault 写入→用户确认；学习闭环→learning；飞书操作→lark。

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/tipitaka`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
