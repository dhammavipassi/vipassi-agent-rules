---
name: wechat
description: "微信私域本地只读入口：查本机微信聊天记录、群聊、联系人、朋友圈、收藏夹与媒体，做日报、商单、待回复、复联、导出与回复草稿（不发送）。边界：公众号/视频号/公域→search；链接项目研判→signal；飞书→lark。"
---

# 微信私域本地总入口

把本机微信数据变成可核查、可执行的情报。回答顺序：发生了什么 → 和用户什么关系 → 现在该做什么 → 依据是哪条消息。

## 读取顺序

本文件 → `references/意图路由.md`（交互顺序 + 意图→命令）→ `references/引擎契约.md`（引擎签名/账号）→ 判商单/证据等级读 `references/信号规则.md`，首次使用或 `hub profile-status` 返回 `needs_context` 读 `references/个性化.md`，其余按需。账号别名只读 `~/.config/wechat-intelligence-hub/profile.json` 的 `wechat_accounts`，不把人名写进本包。

## 边界与硬约束

- **只读**：不发送/回复/转发/删除/点赞/操作 UI；回复只交付本地草稿。
- **本地优先**：原始聊天、联系人、商业信息不出本机，不喂外部服务；对外调研只用脱敏问题。
- **跨包交接**：从群聊/收藏提取出外部文章或开源项目 URL 且用户要求评估「靠不靠谱/值不值得装」时，剥离聊天室 PII 后原样带 URL 与出处摘要交 `signal`（带 `return_to: wechat#<chat>`）；公众号/视频号抓取交 `search`（对应外部管道 `wechat-insight-pipeline` / `video-pipeline`）；企微离线库属外部仓 `yichen-wecom-local-vault`。
- **证据分级**：结论标 `已确认`/`高概率`/`待核实`；置信度不写成事实，转发者不自动认定为品牌方。
- **新鲜度**：「最新/刚刚/今天」先走 reader 或 cli 实读；vault 是离线快照，hub `radar.db` 是两账号共用索引。过旧或通道失败明说缺口，不把没采到写成没有。
- **窗口与账号**：未给时间用过去 24h，给范围严格按范围；默认账号 1；用户用昵称/微信号指账号时对照 profile `wechat_accounts` 再加 `--account 2`。
- **授权门**：抓密钥、解密、重签副本、读取用户提供的 Windows 明文目录、`--apply` 清理、商机写外部系统，逐项获当次同意。取 key 不关 SIP、默认不重签官方微信。

## 统一入口

```bash
{{SKILL_DIR}}/scripts/wx.sh <引擎> <命令> [参数]
```

| 子命令 | 转发到 | 用途 |
|---|---|---|
| `wx.sh env` | 全部 | 五引擎状态 + 当前账号 |
| `wx.sh reader <cmd>` | rion-wechat-cli | 主力只读查询 |
| `wx.sh hub <cmd>` | wechat_intelligence_hub.py | 情报管线 |
| `wx.sh vault <cmd>` | yichen vault_cli.py | 离线 vault/FTS/导出 |
| `wx.sh chatlog <ep>` | chatlog-local (`:5030` 账号2实时 / `:5031` 账号1历史) | 实时便利+媒体直发 |
| `wx.sh cli <cmd>` | wx-cli-again | 极速只读+V2图片解密+备用取key |
| `wx.sh keys`/`decrypt` | yichen 采集 | 抓 key/解密建 vault（授权门） |

加 `--account 2`/`WX_ACCOUNT=2` 切账号 2。

## 意图路由

先定账号和窗口，再选最窄入口。全表与交互顺序见 `references/意图路由.md`。

- 最近：reader/cli unread、sessions、history、tail；日报/商机：先 `hub db-status`，过旧则 `db-index` 或改走 reader
- 来龙去脉：hub chat-search/person，原文 reader timeline/context；回复/行动：hub reply（先核对原文）、inbox、opportunities、triage
- 实体：reader；4.x 图片 cli extract；文件本体 chatlog HTTP；导出：vault/reader/cli export；自检：env、doctor

## 交接进入协议

受委托进入时直读命中路由参考（同会话已读免重复读取），直出真实结果与路径，免附已读文件清单与公文块；结论按证据分级回传，未采到的通道标明缺口，源侧含 `return_to` 时按其回传。

## 执行协议

解析账号（profile 别名 → 1|2）→ 定窗口 → 最近用 reader/cli 实读，日报才看 hub 索引新鲜度 → 最窄检索（先按人/主题/时间过滤）→ 补上下文（媒体读失败标 `附件待核实`）→ 去重归因（首发/转发/中间人/品牌分开标）→ 转行动（待回复/待兑现/等对方/临近截止/待结算）→ 商机状态写 `hub opportunities`/`triage`/`feedback-add` → 金额、日期、身份、输赢、对外回复由用户最终确认。

## 输出契约

按实际有效信号直出结论、行动项、消息证据与最终交付物路径，无信号的栏目一律省略，禁套八股空栏或贴长消息充数。重点呈现立即处理（≤10 项）、商单与合作机会（链接型与对话型合并去重）、待回复与复联提醒。回复请求严守零发送只读红线，仅输出 1～2 气泡口语本地草稿与单行事实核对，禁公文套话与多版本凑数。细则见 `references/交付模式.md`、`references/群聊编辑.md`、`references/回复风格.md`。

## 故障与回退

遇到故障时读取 `references/引擎契约.md` 的故障与回退。

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/wechat`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
