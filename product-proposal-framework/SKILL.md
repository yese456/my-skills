---
name: product-proposal-framework
description: This skill should be used when generating product development commercial proposals (产品开发商业方案 / 售前方案 / 投标技术方案 / 解决方案白皮书), especially static HTML proposal pages for client review. It provides a reusable page framework (overview / design / pricing / commercial / appendix zones plus an optional detailed feature-spec companion), a module library with functional logic, configurable parameters (title, client, enabled modules, data-display mode, theme, demo links), and standard interaction logic (anchor scrollspy nav, tab switch, accordion, demo pop-out, export). Use it to scaffold a complete, offline-renderable, review-ready proposal from a config, eliminating repeated layout and structure design.
agent_created: true
---

# Product Proposal Framework（产品开发商业方案框架）

## Purpose

Provide a battle-tested, reusable framework for product development commercial proposals so that generating a new client-facing proposal does not require re-designing the page layout, module structure, or interaction patterns each time. The framework is extracted from a real delivered proposal (multi-agent sales & training platform) and generalized into a two-tier model.

## When to use

- User asks to "写一份产品方案 / 售前方案 / 投标技术方案 / 商业方案 / 解决方案".
- User wants a static, review-ready HTML proposal (single-page deck + optional detailed spec companion).
- User has a config (title, client, modules, pricing, demo links) and wants it rendered into a consistent, offline-openable page.
- User wants to reuse a proven proposal structure across different product types (SaaS, AI agent, hardware+software, platform, etc.).

Do **not** use this skill for: pure PRD/需求文档 (use the project's `ele` / Element Plus prototype flow), slide decks (use the `guizang-ppt-skill` or pptx skill), or non-proposal marketing pages.

## Framework model (two tiers)

**Tier 1 — 方案主页面 (proposal deck):** a fixed/sticky sidebar nav + scrollable content split into 5 standard zones. Each zone contains ordered sub-blocks. Zones are configurable (enable / disable / reorder).

| Zone id | 默认标签 | 典型子模块 |
|---|---|---|
| `solutionInfo` | 方案概览 | 背景痛点、价值主张、方案亮点(KPI)、架构总览 |
| `design` | 概要设计 | 技术选型、业务流程图、功能清单概览 |
| `pricing` | 报价 | 研发费用、运维服务包、服务器/第三方费用、首年成本汇总、赠送项、可选服务 |
| `commercial` | 商务 | 投入人员、项目排期、付款节点、交付物清单、维保/增补说明、商务附件 |
| `appendix` | 附录 | 资质参考、FAQ/说明 |

**Tier 2 — 功能规格子页 (feature-spec companion):** a PRD-style document (基础信息 / 概述 / 交付范围边界 / 端划分 / 功能模块树 / 功能清单 / 页面规划 / 业务流程图 / 页面层级图). Linked from the main page, opened in a new tab. Optional.

## Generation workflow

1. **Collect config.** Gather `meta`, `theme`, `nav`, `zones` (enabled sub-modules), `data_display`, `demos`, `companion_spec`, `review_mode`, `offline`, `lang`. Use `references/config-schema.md` as the contract. If the user supplies partial info, fill defaults from the schema and flag assumptions.
2. **Scaffold the page.** Copy `assets/proposal-template.html` as the starting point. It already contains: CSS-variable design tokens, sticky sidebar nav driven by `nav.sections`, all 5 zone shells, demo-link slots, Mermaid local reference, and the interaction script. If `companion_spec.enabled`, also copy `assets/feature-spec-template.html`.
3. **Fill zones.** For each enabled zone, render only the enabled sub-modules from `references/module-library.md`. Replace `{{...}}` placeholders and `data-*` hooks. Respect `data_display` switches (e.g. pricing `table` vs `card`, feature list `table` vs `tree`, schedule `gantt` vs `timeline`).
4. **Wire interactions.** Use `references/interaction-logic.md` to implement scrollspy nav highlight, smooth anchor scroll, tab switch, accordion, demo pop-out, copy/export, and print. The template's bundled script already covers scrollspy + smooth scroll + demo pop-out; add tab/accordion only where used.
5. **Localize assets (if `offline.localize_assets`).** Download Mermaid, fonts CSS, and any demo sites into `assets/` / `demos/`, then rewrite CDN/absolute URLs to relative local paths so the page opens from `file://` with no network.
6. **Apply Element Plus styling (project convention).** When the host project uses the `ele` skill (volafox-style static HTML prototypes), align the CSS tokens and component look with Element Plus defaults (`--el-color-primary`, etc.) and BEM naming. The template already uses Element Plus-compatible token names.
7. **Optional review mode.** If `review_mode.enabled`, add the 演示/评审 toggle that highlights key regions and shows 简体中文 annotations on title / filter / primary action / table / status / dialog nodes.
8. **Verify.** Open via a local static server (not `file://` when scripts need it) and confirm: every nav item scrolls to a real zone, enabled modules render, disabled modules are absent, demo links resolve, Mermaid diagrams render, and the page is self-contained when `offline` is true.

## Bundled resources

- `references/framework.md` — detailed layout spec: page shell, zone→subblock→subbody structure, CSS tokens, responsive rules, and the two-tier relationship.
- `references/module-library.md` — every module's HTML structure + functional logic (what data it shows, how it behaves, config knobs).
- `references/config-schema.md` — the full configurable-parameter contract with defaults and notes.
- `references/interaction-logic.md` — standard interaction patterns with minimal reference implementations.
- `assets/proposal-template.html` — self-contained starter scaffold for Tier 1.
- `assets/feature-spec-template.html` — starter scaffold for Tier 2 companion.

## Conventions

- **Offline-first:** prefer local assets so the proposal opens without network; keep CDN only when explicitly allowed.
- **CNY by default:** monetary values use `¥` and the Chinese red-up / green-down convention is NOT used here (proposal figures are neutral); flag if financial charts are added.
- **Language:** UI copy and doc body in 简体中文 unless `lang` says otherwise.
- **Self-contained:** single HTML file per tier; sub-pages and demos are separate files linked via relative paths.
- **Review-ready:** the page is meant to be sent to a requester for online review; keep it readable without a backend.

## Extension guide

To adapt the framework to a new proposal type:
- Add a zone or sub-module in `config-schema.md` + `module-library.md`, then add its shell to the template.
- Keep new modules as drop-in blocks inside the `zone-section → zone-subblock → zone-subbody` structure so styling stays consistent.
- Never hardcode client data into the template; always go through config placeholders.
