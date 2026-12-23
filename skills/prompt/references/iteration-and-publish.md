# 迭代与发布

## 三个工作区

| 区域 | 路径 | 权限 |
|---|---|---|
| 模块库 | `Agent-Assets/Modules/` | 只读；不在本 Skill 里改 |
| 工作台 | `Agent-Assets/Workbench/` | 唯一迭代写区 |
| 成品库 | `Agent-Assets/Production/` | 默认只读；用户确认后复制入 |
| live Skill | `skills/<id>/prompts/` | 原地迭代，不搬进 Workbench |

## 非破坏迭代

1. 从 `Production/` 或用户原稿复制到 `Workbench/<slug>/<slug>-v0.1.md`。
2. 每次迭代生成新版本，不在原稿上原地改写；旧版移入 `Workbench/<slug>/archive/`。
3. `Workbench/<slug>/` 根目录只保留最新版。
4. live Skill 内的 prompt 直接在原目录迭代；只把 Prompt Factory 当参考资产库。

## 发布门

- 用户明确确认「发布」后，才从 `Workbench/` 复制到 `Production/<领域>/`。
- 发布前自评 ≥9/10，或通过用户认可的 eval。
- 发布后运行：

```bash
python3 Agent-Assets/scripts/update_indexes.py
```

- 不直接改 `Production/` 原件；不在 `Production/` 里做 A/B。
- 发布失败或用户撤回：保留 Workbench 版本，不删除原件；需要时把新文件移到 `Workbench/<slug>/archive/`。

## 与 live Skill 的边界

- live Skill 自带完整 Prompt 体系时，不在 `Agent-Assets/` 维护第二份同义版本。
- live Skill 若引用 `Production/` 成品，必须在 Skill 的说明或 references 里留可追踪记录。
- 修改 live Skill 的 `SKILL.md` 合同、触发词、eval，不归本 Skill；交 `qiaomu-meta-skill` 或 `project-align`。

## 回滚

- 新包：`mv skills/prompt ~/.Trash/`。
- 注册表：只删除本次追加的 `- id: prompt` 块。
- 资产修复：用开工前快照还原；不对整个仓库执行 `git checkout/reset/clean`。
- 分发：`bash sync.sh --cleanup` 清理断链，不动其他 skill。
