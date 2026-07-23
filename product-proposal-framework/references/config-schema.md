# Config Schema（可配置参数契约）

All proposal generation is driven by a single config object. Fields below are the contract between the caller and the templates. Every field has a default; the generator must fill defaults when the caller omits them and surface assumptions.

```yaml
meta:
  title: "多智能体销售与培训平台 · 方案"     # 方案主标题（H1）
  subtitle: "面向 XXX 的 AI 销售与培训一体化方案"  # 副标题/一句话定位
  vendor: "滚水科技"                          # 方案提供方（厂商）
  vendor_en: "boilingwater"                   # 用于 favicon/水印等
  client: "{{客户名称}}"                       # 客户/招标方（占位时显式标注）
  version: "v1.0"                             # 版本号
  date: "2026-07"                             # 方案日期（YYYY-MM）
  password: ""                                # 可选：访问密码（留空=公开）

theme:                                        # 设计令牌，对齐 Element Plus token 命名
  primary: "#2433FF"                          # --el-color-primary
  primary_soft: "#E8EDFF"                     # 主色浅底（卡片/高亮）
  text: "#1D2129"                             # --el-text-color-primary
  text_secondary: "#86909C"                   # --el-text-color-secondary
  border: "#E5E6EB"                           # --el-border-color
  bg: "#FFFFFF"
  bg_alt: "#F7F8FA"                           # 交替分区底色
  font_sans: "Inter Tight, 'PingFang SC', sans-serif"
  font_mono: "JetBrains Mono, monospace"

nav:
  enabled: true
  sticky: true                                # 侧边/顶部导航是否吸顶
  sections:                                   # 顺序=导航顺序，可增删/重排
    - { id: solutionInfo, label: "方案概览" }
    - { id: design,        label: "概要设计" }
    - { id: pricing,       label: "报价" }
    - { id: commercial,    label: "商务" }
    - { id: appendix,      label: "附录" }

zones:                                        # 每个分区启用的子模块（开关）
  solutionInfo:
    enabled: true
    modules: [overview_pain, value_prop, highlights, arch_overview]
  design:
    enabled: true
    modules: [tech_stack, business_flow, feature_overview]
  pricing:
    enabled: true
    modules: [rd_cost, ops_packages, server_cost, thirdparty_cost, year1_total, gift_items, optional_services]
    display: table                            # table | card  —— 报价呈现方式
  commercial:
    enabled: true
    modules: [staff, schedule, payment_nodes, deliverables, maintenance, addendum, attachments]
    schedule_display: gantt                   # gantt | timeline —— 排期呈现方式
  appendix:
    enabled: true
    modules: [qualifications, faq]

data_display:
  feature_list: table                         # table | tree  —— 功能清单呈现方式
  numbers_use_cny: true                       # 金额默认 ¥；false 时用配置货币
  currency_symbol: "¥"

demos:                                        # 演示链接（可多个；url 可本地化）
  - { label: "小程序演示",   url: "demos/mp/index.html",      blank: true }
  - { label: "管理后台演示", url: "demos/admin/index.html",   blank: true }
  - { label: "网关管理演示", url: "demos/gateway/index.html", blank: true }

companion_spec:                               # 是否生成功能规格子页（Tier 2）
  enabled: true
  file: "feature-spec.html"

review_mode:                                  # 演示/评审模式注释
  enabled: true

offline:
  localize_assets: true                       # 将 mermaid/fonts/demo 本地化

lang: "zh-CN"
```

## Field notes

- `meta.password`: when set, the generator must wrap the page behind a `__slug_login`-style gate OR clearly mark the file as access-controlled. Default empty = public.
- `nav.sections`: removing an id also removes the zone from the page; reordering changes nav + scroll order. Keep ids stable across regenerations so deep links survive.
- `zones.*.modules`: only listed modules are rendered. Unknown module ids are ignored with a warning.
- `data_display.feature_list: tree` switches the feature list to a collapsible module tree (see module-library `feature_overview`).
- `demos[].url`: can be a relative local path (after localize) or an absolute URL. `blank: true` opens in a new tab with `rel="noopener"`.
- `offline.localize_assets`: when true, never leave `https://cdn.*` or `https://fonts.*` runtime URLs in the final file except harmless `<link rel="preconnect">` hints.

## Minimal config (defaults-only)

A caller may pass just `{ meta: { title, client } }`. The generator expands the rest from defaults, producing a complete skeleton with all default zones/modules enabled.
