# Framework Spec（布局框架规范）

## Page shell (Tier 1)

```
┌───────────────────────────────────────────────────────────┐
│ site-header  (品牌 / 方案标题 / 版本 / 日期 / 演示入口)      │
├──────────┬────────────────────────────────────────────────┤
│          │ content                                         │
│  nav     │  ┌─ zone: solutionInfo (方案概览) ───────────┐  │
│ (sticky) │  │  zone-section → zone-subblock → zone-subbody│  │
│  sidebar │  ├─ zone: design (概要设计) ────────────────┤  │
│  - 方案概览│  │  ...                                      │  │
│  - 概要设计│  ├─ zone: pricing (报价) ─────────────────┤  │
│  - 报价   │  │  ...                                      │  │
│  - 商务   │  ├─ zone: commercial (商务) ──────────────┤  │
│  - 附录   │  │  ...                                      │  │
│          │  └─ zone: appendix (附录) ─────────────────┘  │
│          │ site-footer (厂商信息 / 版权 / 联系)            │
└──────────┴────────────────────────────────────────────────┘
```

- `site-header`: sticky top bar with brand + title + meta + demo buttons.
- `nav`: vertical anchor list on the left; `position: sticky; top: <header-height>`. Highlights the active zone via scrollspy (`aria-current` / `.active`).
- `content`: single scroll container; each `zone-*` is a full-width section with an `id` matching `nav.sections[].id`.

## Zone → Sub-block → Sub-body structure

Every zone follows the same nesting so styling and scrollspy stay consistent:

```html
<section id="zone-design" class="zone-section">
  <div class="zone-body">
    <h2 class="section-title">概要设计</h2>

    <div class="zone-subblock" id="sub-tech_stack">
      <div class="zone-subtitle">技术选型</div>
      <div class="zone-subbody">
        <!-- module content: table / cards / mermaid -->
      </div>
    </div>

    <div class="zone-subblock" id="sub-business_flow">
      <div class="zone-subtitle">业务流程图</div>
      <div class="zone-subbody">
        <pre class="mermaid">flowchart TD ...</pre>
      </div>
    </div>
  </div>
</section>
```

Class contract (BEM-friendly, Element Plus-aligned):
- `.zone-section` — full-width section; alternate `bg` / `bg_alt` per zone for rhythm.
- `.zone-body` — max-width container (e.g. `1080px`), centered, padding.
- `.section-title` — H2 zone title.
- `.zone-subblock` — one sub-module; optional `id="sub-<module>"` for deep links.
- `.zone-subtitle` — H3 sub-module title.
- `.zone-subbody` — content area.
- `.kpi` / `.num` / `.col-num` — KPI highlight cards (number + label).
- `.table-wrap` / `.table-row-total` — tables; `.table-row-total` is the summary row.

## CSS tokens (root variables)

```css
:root{
  --el-color-primary:#2433FF;
  --el-color-primary-soft:#E8EDFF;
  --el-text-color-primary:#1D2129;
  --el-text-color-secondary:#86909C;
  --el-border-color:#E5E6EB;
  --bg:#FFFFFF; --bg-alt:#F7F8FA;
  --font-sans:"Inter Tight","PingFang SC",sans-serif;
  --font-mono:"JetBrains Mono",monospace;
}
```

## Responsive

- `>=1080px`: sidebar nav fixed left (e.g. `240px`), content to the right.
- `<1080px`: nav collapses to a top horizontal scroll tab bar or a hamburger; zones stack full-width.
- Tables: allow horizontal scroll inside `.table-wrap` on narrow screens; KPI cards reflow to 2-up then 1-up.

## Two-tier relationship (Tier 1 ↔ Tier 2)

- Tier 1 is the sales/pitch deck (skim-friendly, decision-oriented).
- Tier 2 (`feature-spec.html`) is the PRD companion (depth, edge cases, module tree).
- Link from Tier 1 (e.g. in `solutionInfo` or `appendix`) → Tier 2 via relative `feature-spec.html` opened in a new tab.
- Tier 2 reuses the same tokens and nav pattern so the two read as one system.

## Module slot legend (what goes where)

| Zone | Module | Visual |
|---|---|---|
| solutionInfo | overview_pain | 段落 + 痛点列表 |
| solutionInfo | value_prop | 3–4 价值卡片 |
| solutionInfo | highlights | KPI 数字卡 (`.kpi`) |
| solutionInfo | arch_overview | 架构图 (mermaid) |
| design | tech_stack | 技术栈表/卡片 |
| design | business_flow | 流程图 (mermaid) |
| design | feature_overview | 功能清单表/树 |
| pricing | rd_cost | 费用表 (按客户/模块) + 合计行 |
| pricing | ops_packages | 运维服务包表 |
| pricing | server_cost | 服务器费用表 |
| pricing | thirdparty_cost | 第三方费用表 |
| pricing | year1_total | 首年成本汇总 (高亮) |
| pricing | gift_items | 赠送项列表 |
| pricing | optional_services | 可选服务项 |
| commercial | staff | 投入人员表 |
| commercial | schedule | 排期 (gantt/timeline) |
| commercial | payment_nodes | 付款节点表 |
| commercial | deliverables | 交付物清单 |
| commercial | maintenance | 维保说明 |
| commercial | addendum | 增补说明 |
| commercial | attachments | 商务附件链接 |
| appendix | qualifications | 资质参考 |
| appendix | faq | 说明/问答 (accordion) |
