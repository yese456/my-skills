---
name: ele-ardot
description: "在 ardot 画布上生成/修改 Element Plus 风格设计稿（页面、列表、表单、详情、仪表盘、弹窗、后台框架等）的专用技能。当用户要在 ardot / .ardot 设计文件中画或改 Element Plus 风格的界面时使用，例如：在ardot里画一个Element Plus任务中心页、用ardot生成MES后台原型、ardot画Element Plus表格页、把PRD转成ardot设计稿、生成ardot Element Plus弹窗。注意：本技能只负责 ardot 画布设计，静态 HTML 原型仍用 `ele` 技能，两者不可混用。"
agent_created: true
---

# ele-ardot — ardot 画布上的 Element Plus 设计层

本技能是 `ardot-design-assistant`（通用 ardot 路由器）与 `ele`（静态 HTML 原型）之间的**专层**：在 ardot 画布上产出符合 Element Plus 设计语言的稿子。

它内嵌了一份**离线组件库固化文档**（`references/element-plus-library-catalog.md`），把 ardot 组件库文件 `692928831333519` 的令牌、组件规范、节点 ID 全部沉淀为可读文档。**核心目的就是避免在 ardot 里反复打开/聚焦那个易掉线的组件库文件。**

## 何时用本技能

- 用户在 ardot 设计文件里要画/改 Element Plus 风格的页面、列表、表单、详情、仪表盘、弹窗、后台框架、状态标签等。
- 触发词示例：ardot 画 Element Plus、生成 ardot 设计稿、把 PRD 转 ardot 稿、MES 后台 ardot 原型。
- **不要用本技能**：生成静态 HTML 原型文件（`public/` 下）→ 用 `ele`；纯前端 Vue 实现 → 遵循 `review-site/` / `mes-admin-prototype/` 代码库。

## 工作流（复用 ardot-design-assistant）

完整画布操作必须走 ardot MCP 工具。标准流程见 `ardot-design-assistant` 的 SKILL.md：

1. **确保设计文件已打开**：`create_design`（新建）/ `open_design`（按 URL 或 ID 打开）/ `fetch_file_info`（取当前 fileId）。
   - ⛔ 硬门：调用 `create_design` / `open_design` 后**必须等文件就绪上下文**，再发任何 `fetch_*` / `batch_read`。
2. **读取现有状态**（并行）：`fetch_editor_state` + `fetch_variables`；修改已有节点再加 `batch_read` / `capture_layout`。
3. **加载本技能规范**（见下「规范加载」）—— 这一步替代 ardot-design-assistant 里「打开组件库文件」的动作。
4. **执行设计**：`batch_edit`（≤25 ops/批），顺序 结构 → 内容 → 样式 → 校验。op：`I()` 插入 / `U()` 更新 / `C()` 复制 / `M()` 移动 / `D()` 删除 / `G()` 图片。
5. **分层校验**：按 `ardot-design-assistant` 的 T1–T5 分层校验，每节最多 2 次修复迭代。

## 规范加载（关键差异点）

**不要打开 ardot 组件库文件 `692928831333519`**，直接读本技能内嵌文档：

- `references/element-plus-library-catalog.md` —— **主规范源**。含：
  - §1 设计令牌（品牌/语义色、文字/图标色、边框/填充/背景、字体、圆角/间距/尺寸、阴影/动效），浅色值已与令牌清单逐项核对。
  - §2 组件清单 + ardot 节点 ID（按需定向深读用）。
  - §3 全部 68 个组件详细规范（前 14 个高频组件给完整参数，其余速查）。
  - §4 任务中心页落地速查（本仓库 MES 场景常用布局）。
  - §5 ardot 操作备忘（避免重复踩坑）。
- `references/ElementPlus设计令牌清单.md` —— **令牌权威源**。从官方 Figma UI Kit 导出 412 变量，含 Light / Dark / Dark Alpha 全模式 + `var(--el-*)` Web 映射。**需要 Dark 模式、Dark Alpha 模式，或某个原始变量的精确解析值时，查此文件，不要凭记忆补。**

## 主路径 vs 兜底

**主路径（默认）：按规范画，不碰组件库文件。**
- 颜色用 `{r,g,b}`（0–1 浮点，**不带 `a` 键**），见 §1.1 浮点小抄。
- 直接按 §3 组件规范用 `batch_edit` 从令牌搭出按钮 / 输入框 / 表格 / Tag / 菜单等。
- 标准 Element Plus 组件变体的色值已等价于文档令牌，无需回读。

**兜底（仅在以下情况）：**
- 需要某组件**变体的像素级精确**填充/内边距；**且**该组件库对个别组件做过**定制改色/改尺寸**。
- 此时按 catalog §0.1 手法：先 `batch_read` 取变体**子节点 ID**（`COMPONENT_SET` 只回选择高亮描边，拿不到真实填充），再读该子节点本身，`readDepth:1~2` 拿 `fills`/`strokes`/`cornerRadius`/`padding`/字号。
- ⚠️ **ardot 适配器限制（务必告知用户）**：单文档绑定 + 易掉线。深度读取极易触发 `NO_ADAPTER`。建议：保持组件库文件在 ardot 前台聚焦、不要切换；一次只提取 1 个组件；读完即停。若仍掉线，降级回主路径用文档令牌。

## ardot 操作速查（提炼自 catalog §5）

- **颜色**：`fills`/`strokes` 用 `{r,g,b}`（0–1），不带 `a` 键。
- **批量编辑** `batch_edit`：单批 ≤25 op；`I(parent,{...})` / `U(id,{...})` / `D(id)` / `M(...)` / `C(...)` / `G(...)`；父节点用变量承接上一 `I` 返回。
- **布局**：flex 用 `layout:"vertical"/"horizontal"`；对齐 `counterAxisAlignItems` / `primaryAxisAlignItems`（大写枚举）；尺寸 `fill_container` / `hug_contents`；**圆角 `cornerRadius`**（非 borderRadius）；**填充 `fill`**（非 textColor）。
- **字体**：`fontName:{family:"Inter",style:"Regular"}`；字重用字符串 `"400"`/`"700"`。
- **验证**：`fetch_editor_state` 看页面树；`batch_read` 读节点结构做结构化校验（比截图可靠，当前模型环境无法读位图像素）。
- **组件复用**：优先复制 + 更新（`C()` + `U()`），少从零生成；图标做成 component 后 `I(parentId,{type:"ref",ref:"iconId"})` 插入实例。

## 与现有技能的边界

| 技能 | 输出物 | 场景 |
|---|---|---|
| `ele-ardot`（本技能） | ardot 画布设计稿（.ardot） | 在 ardot 里画 Element Plus 界面 |
| `ele` | 静态 HTML 原型（`public/` 下单文件） | 浏览器可直接打开的评审原型 |
| `ardot-design-assistant` | 通用 ardot 设计（任意风格） | 非 Element Plus 的 ardot 设计 |

## 完成后

- 在 ardot 内用 `capture_screenshot` / `capture_layout` 做分层校验。
- 若需把稿子转成代码/HTML，交给 `ardot-design-assistant` 的 design-to-code 流程（本技能不负责出码）。
- 涉及 volafox MES 高频页（任务中心、采购、客户），优先复用 catalog §4 的落地速查布局与状态 Tag 映射。
