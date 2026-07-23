# Module Library（模块库与功能逻辑）

Each module is a drop-in block rendered inside `zone-subbody`. Functional logic = what data it shows, how it behaves, and which config knob controls it. Copy the snippet, replace `{{...}}`, and drop it in.

---

## solutionInfo（方案概览）

### overview_pain — 背景痛点
- **Shows:** 业务背景段落 + 3–5 条痛点（带图标/序号）。
- **Logic:** 静态展示；可折叠为 `details` 当条目多。
- **Config:** `zones.solutionInfo.modules` includes `overview_pain`.

```html
<div class="zone-subblock" id="sub-overview_pain">
  <div class="zone-subtitle">背景与痛点</div>
  <div class="zone-subbody">
    <p>{{背景段落}}</p>
    <ul class="pain-list">
      <li>{{痛点1}}</li><li>{{痛点2}}</li><li>{{痛点3}}</li>
    </ul>
  </div>
</div>
```

### value_prop — 价值主张
- **Shows:** 3–4 张价值卡片（标题 + 描述）。
- **Logic:** 网格布局，hover 抬升；纯展示。
- **Config:** enable flag.

```html
<div class="value-grid">
  <div class="value-card"><h4>{{价值1标题}}</h4><p>{{价值1描述}}</p></div>
  <div class="value-card"><h4>{{价值2标题}}</h4><p>{{价值2描述}}</p></div>
</div>
```

### highlights — 方案亮点（KPI）
- **Shows:** 关键数字卡（如 "提升 40% 转化率"）。
- **Logic:** `.kpi` 卡，数字用 `.num` 强调；可配 `data-count` 做入场计数动画（可选）。
- **Config:** `data_display.numbers_use_cny` 不影响此处（此处多为百分比/倍数）。

```html
<div class="kpi-row">
  <div class="kpi"><div class="num">{{40%}}</div><div class="label">{{转化率提升}}</div></div>
  <div class="kpi"><div class="num">{{7×24}}</div><div class="label">{{不间断服务}}</div></div>
</div>
```

### arch_overview — 架构总览
- **Shows:** 端到端架构图（mermaid flowchart / graph）。
- **Logic:** 渲染 `<pre class="mermaid">`；离线需本地 `mermaid.min.js`。
- **Config:** theme 主色注入 `themeVariables.primaryBorderColor`.

---

## design（概要设计）

### tech_stack — 技术选型
- **Shows:** 分层技术栈（前端/后端/基础设施/AI）表或卡片。
- **Logic:** 2 列键值表（`技术域 | 选型`）；可切卡片视图。
- **Config:** none extra.

### business_flow — 业务流程图
- **Shows:** 核心业务流程 mermaid 图。
- **Logic:** 同 arch_overview；可多图（用 tab 切换不同流程）。
- **Config:** 多流程时启用 `tab` 交互（见 interaction-logic）。

### feature_overview — 功能清单概览
- **Shows:** 功能清单（按端/模块分组）。
- **Logic:** `data_display.feature_list` 决定 `table`（平面表）或 `tree`（可折叠模块树，用 `<details>` 嵌套）。
- **Config:** `data_display.feature_list`.

```html
<!-- table 模式 -->
<div class="table-wrap"><table>
  <thead><tr><th>端/模块</th><th>功能</th><th>说明</th></tr></thead>
  <tbody>
    <tr><td>{{端}}</td><td>{{功能}}</td><td>{{说明}}</td></tr>
  </tbody>
</table></div>

<!-- tree 模式 -->
<details open><summary>{{端A}}</summary>
  <details><summary>{{模块1}}</summary>...功能项...</details>
</details>
```

---

## pricing（报价）

All pricing modules render tables with a `.table-row-total` summary row. `display: card` switches `rd_cost`/`ops_packages` to card groups.

### rd_cost — 研发费用
- **Shows:** 研发费用明细（按客户维度或按模块维度），含单价/数量/小计 + 合计行。
- **Logic:** 维度由数据决定；合计行 `.table-row-total` 自动求和（模板脚本可选计算，或预填）。
- **Config:** `zones.pricing.display`.

### ops_packages — 运维服务包
- **Shows:** 运维服务包（基础/标准/旗舰）对照表。
- **Logic:** 列=套餐，行=服务项，✓/— 标记。

### server_cost / thirdparty_cost
- **Shows:** 服务器资源费用、第三方服务（如大模型 API、短信）费用表。
- **Logic:** 同 rd_cost 表格结构。

### year1_total — 首年成本汇总
- **Shows:** 首年上线成本预估（研发费用 + 首年运维/服务器/第三方）。
- **Logic:** 高亮区；金额用 `{{currency_symbol}}`。
- **Config:** `data_display.currency_symbol`.

### gift_items — 赠送项
- **Shows:** 赠送内容清单（无价格或标价 0）。
- **Logic:** 列表/轻量表。

### optional_services — 可选服务项
- **Shows:** 可选增购服务（标注单价，默认不计入合计）。
- **Logic:** 与合计隔离，避免误导总价。

---

## commercial（商务）

### staff — 项目投入人员
- **Shows:** 角色 / 人数 / 投入工期 / 单价 表。
- **Logic:** 静态表；可合计人月。

### schedule — 项目排期
- **Shows:** 里程碑排期。
- **Logic:** `schedule_display: gantt` → mermaid gantt；`timeline` → 横向时间轴列表。
- **Config:** `zones.commercial.schedule_display`.

### payment_nodes — 付款节点
- **Shows:** 节点 / 比例 / 金额 / 触发条件 表。
- **Logic:** 比例合计=100%；金额随首年总价联动（预填）。

### deliverables — 交付物清单
- **Shows:** 交付物名称 / 格式 / 数量 表。
- **Logic:** 纯展示。

### maintenance / addendum — 维保/增补说明
- **Shows:** 段落说明（维保期限、响应级别；增补计费规则）。
- **Logic:** 静态富文本。

### attachments — 商务附件
- **Shows:** 附件链接列表（合同模板、资质扫描等）。
- **Logic:** 相对路径链接，新窗口打开。

---

## appendix（附录）

### qualifications — 资质参考
- **Shows:** 厂商资质/案例列表（可带 logo 占位）。
- **Logic:** 静态列表/卡片。

### faq — 说明/问答
- **Shows:** 常见问答。
- **Logic:** accordion（`<details>` 或 JS tab）；默认折叠。
- **Config:** interaction-logic accordion.

---

## cross-cutting

### demo links（演示入口）
- **Render location:** `site-header` 或 `solutionInfo` 内。
- **Logic:** 每个 `demos[]` 渲染为一个按钮，`blank` 时 `target="_blank" rel="noopener"`。
- **Config:** `demos`.
