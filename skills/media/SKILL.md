---
name: media
description: "多模态媒体工坊：受 content@c8_form（或 learning 阶段4学习可视化）委托，制作生图、配图、封面、小红书图卡、漫画、信息图、SVG、PPT、视频成片、播客配音、NotebookLM / 知识库转播客与作曲；按平台尺寸出图并真实渲染目检回看。冷启动正式发布视频且无上游 content run/c3b_admission/c7 时回转 content 总链；单独调用只做视觉样片/非发布图卡。边界：选题写稿发布→content；工程网页 UI→frontend-design；铸卡→ljg；剪映精剪→yichen-jianying-edit。"
metadata:
  author: dhammavipassi
  version: "1.1.0"
  category: media
---

# 多模态媒体工坊（media）

受 `content@c8_form` 或 `learning` 阶段 4 学习可视化委托，负责生图、封面、小红书多卡图文、信息图、架构图、SVG、漫画、PPT、交互 HTML 视觉制品、代码渲染与 AI 视频成片、播客配音、作曲编曲与音视频后处理；按平台规格出图并强制真实渲染目检回看。**正式发布视频是 c8 的出口，不是本 Skill 的入口。**

- **触发与输入**：用户给出视觉或音视频制作目标、主题素材（或 `content` 的《表达与画面蓝图》）、目标平台尺寸与风格要求，要求生成图片、图卡、漫画、信息图、PPT、视频、配音、NotebookLM / 知识库转播客、音乐或字幕转换。

## 核心门禁与边界

- **冷启动回转门**：用户直接要求“从零做一支正式发布视频”，且未带 `content` run、`准入单.md`（含 `node_id`）、`消化卡.md`、`表达与画面蓝图.md`、`作者确认.md`（`state.json` 可核）时，不进入制作；回 `content` 总链先定题、过 `c3b_admission` 消化资格、写唯一内核。单独调用只做视觉样片/非发布图卡，不冒充正式发布件。
- **video Gate 0–4 强门禁**：正式产线 `production_90` 默认 `require_gates=True`；Gate 0 四源件（`准入单.md` / `消化卡.md` / `表达与画面蓝图.md` / `作者确认.md`）路径与 SHA-256 齐备，`node_id` 只认 CLI / `state.json` / `准入单.md` 且禁 slug 回退；Gate 1/2 统一反自签（`copy-approval.json` 绑定 `script_sha256`，`style-frames-approved.json` 逐帧 SHA-256）；Gate 4 owner-review.md 硬校验三看/时间码/结论/确认人/日期；Gate 状态只记 episode 的 `video-state.json`，某关产物哈希变化其后各关自动 stale。
- **跨包边界**：选题、消化写稿、去 AI 味、多平台排版发布与复盘 → `content`；工程前端网站/Web App/产品落地页/控制台 UI → `frontend-design`；认知结构长图铸卡（仅 `-l/-w/-c`）→ `ljg`；剪映无界面草稿精剪与原生导出 → `yichen-jianying-edit`；显式 `/eli5` 纯小白单页 HTML 图解 → `eli5`；URL/X 抓取与视频字幕下载 → `search`；外部链接采用/真伪研判 → `signal`。
- **生图计划确认门**：凡调用 AI 生图、小红书多卡或漫画分镜槽，先输出提示词与版面计划给用户确认，再执行生图；可读汉字图卡/架构图优先走 `figura` 或 HTML/CSS + Playwright 确定性渲染，避免生图模型硬写长段中文。
- **视觉交付回看门禁**：所有图卡、封面、漫画、SVG、HTML 与视频成片交付前必看真实渲染截图或帧拼图（核对文字截断、元素重叠、安全区与 360px 手机字号）；高风险对外视觉件另过独立干净上下文盲审。
- **本机音视频与私域红线**：严禁在本机下载或运行 Whisper / TTS / torch / 本地 ASR；配音、转写与视频生成一律走云端 API（MiniMax / MiMo / Edge / Gemini API / Google Flow），本机仅用 `ffmpeg` 混音、压制与检查；Google 来源保留 SynthID 水印。产出物默认落本轮运行目录或 `内容创作中台/video/episodes/<ID>/out/`（MP4 不入 Vault 二进制），严禁将个人命盘、禅修体验、心念个案与家人 PII 放入视觉或视频素材。

## 交接进入协议

受委托进入（如 `content` `c8_form` 形态制作、`learning` 阶段 4 步骤 7 视觉化/交互 Demo）时，先读本页槽位表与 `references/创作形式工具路由.md`（同会话已读免重复读取），核对 `return_to`、`node_id`、`准入单.md`、`消化卡.md`、`表达与画面蓝图.md`、`作者确认.md` 与 `state.json` 及目标平台；正式发布视频缺上游来源回执时不制作，回转 `content` 总链。产出真实落盘文件并完成渲染目检与 `python3 {baseDir}/scripts/verify_media_artifacts.py <artifact-manifest.json>` 校验后，按 `return_to` 回传文件路径与规格回执；`artifact-manifest.json` 的 `work_id` / `run_date` / `node_id` 必须与 `state.json` 完全一致（跨作品物证不得复用），不擅改上游文案或触发发布。

## 1-hop 能力槽速查

完整槽位真源见 `references/创作形式工具路由.md`（机器契约单源在 `../content/references/contracts/slot-registry.yaml` 与 `artifact-manifest.schema.json`）：

| 制作形态 | 1-hop 路由文档 |
|---|---|
| 选型、计划门与回看门总表 | `references/创作形式工具路由.md`、`references/媒体生产成本路由.md`、`references/全模态主线-gemini-api.md` |
| 生图、封面、多卡图卡、漫画、信息图、PPT | `references/媒体元素生产管线.md`、`references/生成与发布-生图.md`、`references/生成与发布-视觉制品.md`、`references/生成与发布-家族路由.md`、`references/演示创作-open-kimi-ppt.md` |
| 交互 HTML 视觉原型与多端安全区 | `references/生成与发布-设计制品.md`、`references/平台媒体尺寸约束.md`、`references/共享可视化与多端约束.md` |
| 视频分镜、代码渲染、AI 视频与后处理 | `references/视频分镜方法论.md`、`references/视频提示词模板库.md`、`references/视频工作间-claude-code-video-toolkit.md`、`references/讲解视频-claude-video-kit.md`、`references/媒体后处理速查-ffmpeg.md` |
| 播客、云配音、作曲编曲与字幕提取 | `references/播客叙事方法论.md`、`references/播客制作全流程.md`、`references/播客与知识库产出-notebooklm.md`、`references/音乐曲式与提示词工程.md`、`references/音乐提示词跨平台路由.md`、`references/华语歌词创作方法论.md`、`references/生成与发布-转换与提取.md` |

## 输出契约

遵循 `governance/contracts/output-contract.md`：交付真实落盘文件路径、尺寸/时长规格校验结果、渲染目检结论与合规说明（SynthID / 无本地音视频模型）；无真实产出文件不得宣称已完成。正式发布视频另须回传 `node_id`、`准入单.md`、`消化卡.md`、`表达与画面蓝图.md`、`作者确认.md` 与 `state.json` 回执。

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/media`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
