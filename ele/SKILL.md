---
name: ele
description: Create or update single-file HTML prototype pages that closely reproduce Element Plus web UI for Volafox, factory, B2B, MES, and review pages. Use this skill when the user asks to generate HTML pages, static prototypes, PRD companion pages, review screens, dashboards, tables, forms, dialogs, or detail pages in an Element Plus style.
agent_created: true
---

Use this skill for static HTML prototype work in the Volafox repository when the target is a browser-openable page, not a running app.

Read [references/element-plus-spec.md](references/element-plus-spec.md) before writing HTML. That file is intentionally structured in a `DESIGN.md`-like format inspired by the section model highlighted in VoltAgent's `awesome-design-md` repository.

## Goals

- Reproduce Element Plus visual language as closely as possible in plain HTML and CSS.
- Match the repository conventions in `AGENTS.md`: Simplified Chinese copy, single-file HTML, BEM naming, CSS Grid + Flexbox, Element Plus token variables, default `演示模式`, and real-image usage rules.
- Output review-ready pages that can later be synced into `review-site/`.

## When This Skill Triggers

Use this skill when the user asks for any of the following:

- `ele`
- “生成 HTML 页面”
- 新建或改造 `public/` 下的原型页
- 按 Element Plus 风格做列表页、表单页、详情页、弹窗页、仪表盘页、审批页、排程页
- 把 PRD 转成静态 Web 原型

Do not use this skill when the task is primarily about Vue component implementation inside `review-site/` or `mes-admin-prototype/`; in those cases keep Element Plus fidelity, but follow the actual framework codebase.

## Required Output Contract

Produce a single self-contained HTML file unless the user explicitly asks for something else.

Every generated page should include:

1. A complete `<html>` document with embedded `<style>`.
2. Global CSS variables aligned to Element Plus tokens.
3. A page shell that reflects real business IA instead of a generic demo.
4. Simplified Chinese labels, helper text, empty states, and status text.
5. Default `演示模式` toggle in the top-right unless the user opts out.
6. Clear hover, active, disabled, selected, focus-visible, and status styles.
7. When the page benefits from imagery, use real-world images instead of placeholder blocks unless the user explicitly requests wireframe-only output.

## Working Rules

- Prefer semantic HTML first, then style it to resemble Element Plus.
- Use class names that mirror Element Plus structure where helpful, such as `el-button`, `el-card`, `el-tag`, `el-table`, `el-dialog`.
- Use repository font stacks:
  - `Inter, 'PingFang SC', 'Helvetica Neue', Arial, sans-serif`
  - `JetBrains Mono, 'SFMono-Regular', Consolas, monospace`
- Keep spacing dense but breathable. Enterprise pages should feel efficient, not marketing-like.
- Avoid inventing visual styles that drift from Element Plus.
- Do not add heavy gradients, glassmorphism, noisy textures, or decorative visuals unless the user explicitly requests them.
- When imagery is needed, prefer real images from Pixabay, Unsplash, or Pexels, and stay within their official license limits.

## Interaction Expectations

- Buttons follow primary, default, success, warning, danger, text/link variants.
- Inputs, selects, date ranges, and textareas share consistent height, border, radius, placeholder, and focus ring.
- Tables use compact enterprise density with aligned header, zebra/hover cues only when needed, and status tags for state communication.
- Cards, panels, dialogs, and drawers use thin borders, white surfaces, soft shadow, and 4px radius.
- Feedback states should use Element Plus semantic colors and never custom ad hoc palettes.

## Image Expectations

- Prefer real photos for banners, empty states, product areas, avatars, facility scenes, and contextual visual blocks when they add review value.
- Prefer clean industrial, warehouse, office, product, equipment, logistics, and manufacturing imagery for this repository.
- Keep image color temperature and realism consistent within one page.
- Avoid watermark-like overlays, obvious stock cliches, and photos with dominant third-party trademarks.
- Respect source licenses. In particular, avoid standalone resale, misleading endorsement implications, and risky use of recognizable people or brands.

## Demo Mode

Unless the user explicitly disables it, include a top-right `演示模式` switch that:

- Highlights the page title, filter area, main actions, primary content region, and important status or popup areas.
- Shows concise Simplified Chinese annotations for reviewers.
- Leaves business layout untouched when off.

Implementation can be pure CSS plus a tiny inline script if needed.

## File Naming

For files under `public/`, use the repository naming convention:

- `中文说明 + 英文标识.html`
- Example: `工单详情work-order-detail.html`

## Final Check

Before finishing:

- Ensure the HTML opens directly in the browser.
- Ensure copy is fully in Simplified Chinese.
- Ensure the layout uses Element Plus-like proportions and states.
- Ensure no broken anchor or local navigation targets were introduced.
