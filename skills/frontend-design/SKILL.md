---
name: frontend-design
description: "工程前端与 Web/App 界面设计：新建或重构网站、Web 应用、桌面/插件 UI、落地页与控制台，覆盖视觉方向、首屏构图、字体色阶、动效与双视口实渲验收。边界：内容图卡/封面/漫图→media；架构→keel；代码门禁→coding-protocol。"
license: Apache-2.0
metadata:
  author: dhammavipassi
  upstream: google-gemini/demolab
  version: "1.0.0"
---

# Frontend Design

Commit to an unmistakable visual point of view, match the opening screen to the product's real job, and let **typography, proportion, color, art-directed imagery, and calibrated motion** carry the interface instead of decorative chrome. Verify every finished surface live across desktop and mobile viewports.

**Input / Output**：输入为网站、Web/桌面应用、插件 UI、落地页或控制台的设计与改版需求及工程样式上下文；输出为满足字体色阶与无噪音交互纪律、并通过桌面端与 `390×844` 移动端真实渲染目检的界面代码与样式。

## Out of scope

- **NOT for content-publishing media cards or editorial attachments**（小红书 `1080×1440` 图卡、公众号封面、长读卡 `ljg-card`、漫画分镜、静态信息图、多平台发稿）→ route to `media` / `content`。
- **NOT for load-bearing system architecture, state ownership, or boundary migration** → route to `keel`。
- **NOT for backend/CLI bug fixes, non-UI refactors, or Git/test gate mechanics** → route to `coding-protocol`。

## Composition

- Honor existing repository framework conventions, component primitives, and design tokens first; apply the craft rules below for new surfaces or redesigns.
- Pair stateful interactive UIs with the repository Feature Map (`~/.config/ai-instructions/rules/craft.md`) and `coding-protocol` for code/test gates.
- Load 1-hop references on demand:
  - `references/craft-and-anti-patterns.md` — full palette, typography, opening-screen, imagery, motion, and anti-pattern catalog.
  - `references/hero-and-motion-patterns.md` — spatial hero archetypes, kinetic typography, and scroll/motion choreography for landing pages and showcases.

## 交接进入协议

由其他技能（如 `project-align`、`coding-protocol`、`open-source-launch` 或 `media` 交互原型分支）交接进入时，先核对目标工程已有样式变量与技术栈，输出本轮已读参考文件清单（同会话已读免重复列举），并在交付前附桌面端与 `390×844` 移动端真实渲染回看结果；源侧含 `return_to` 时按其回传。

## Non-Negotiable UI Invariants

1. **Tailored Direction & Tokens**: derive palette from the subject rather than reflex beige or dark-neon-purple; single-line desktop nav with stronger wordmark; WCAG AA `>= 4.5:1` contrast; one deliberate accent.
2. **Typography Discipline**: `<= 2` font families (`font-variant-numeric: tabular-nums` for numbers instead of a 3rd monospace); `<= 3` body font sizes (`4` only for dense dashboards/tables); uniform paragraph/list scale; zero `< 13px` text above the fold.
3. **Format-Matched First Screen**: consoles, tools, docs, and indexes open directly into live UI (zero `100vh` marketing banner); hero-led pages avoid the `50/50` split trap, bleed to `y = 0`, keep hero copy `<= 25` words with one primary CTA and zero bottom KPI strip.
4. **Art-Directed Media & Calibrated Motion**: project-relative assets or inline SVG/Canvas only (zero guessed URLs or `/Users/...` paths); brisk `140ms–240ms` ease-out animating `transform`/`opacity`/`clip-path` only; honor `prefers-reduced-motion: reduce`.
5. **Anti-Pattern Elimination**: zero eyebrow kickers, zero non-interactive chips/badges, zero decorative `01`/`02` prefixes or fake `"LIVE"` dots, zero button walls or nested card cages, zero AI filler copy (*"seamless"*, *"elevate"* / 空泛「赋能」「闭环」).

## Pre-Delivery Dual-Viewport Rendered Critique

1. **Self-audit** against all 5 invariants above (`references/craft-and-anti-patterns.md`).
2. **Render & visually inspect live output** (real fonts/styles loaded) across **desktop (opening viewport + scrolled below-the-fold) and `390×844` mobile**: verify single-line desktop nav, scrolled header separation, WCAG AA contrast, zero collisions/clipped display type, and zero horizontal overflow on mobile before handoff.

---

> 云端说明：本 Skill 由 `devin-plugin/build.py` 从本地个人技能库（canonical 目录 `/Users/dhammavipassi/Github_projects/Skill-Studio/skills/frontend-design`）生成的云端镜像。文中若提及本机专属脚本、数据或路径（`~/Github_projects/...`、`Skill-Studio`、Mac 应用等），在云端 VM 中不可用时请如实说明，并改用仓库内等价物或跳过该步骤；其余流程与判据照常适用。
