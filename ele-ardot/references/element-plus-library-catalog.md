# Element Plus 组件库离线参考文档（ardot 库固化版）

> **用途**：本仓库做 ardot / HTML / Vue 设计稿时，优先读本文件获取组件规范与节点索引，**无需每次在 ardot 中打开并聚焦组件库文件**。
> 组件库 ardot 文件：`692928831333519`（ardot MCP 适配器为单文档绑定，聚焦成本高，故沉淀为本离线文档）。
> 设计基线请配合仓库根目录 `DESIGN.md` 与 `ele` 技能使用。
> 令牌权威源：`ElementPlus设计令牌清单.md`（官方 Figma UI Kit 导出 412 变量，含 Light/Dark/Dark Alpha 全模式 + `--el-*` Web 映射）。本文 §1 浅色值已与其逐项核对；需 Dark 模式或原始变量精确值请查该清单。

---

## 0. 何时仍需回读 ardot 组件库文件

- 需要某组件**变体的像素级精确**填充 / 内边距（`batch_read` 对 Figma `COMPONENT_SET` 变体集只返回选择高亮描边，不展开内部填充）。
- 本文件未覆盖的冷门组件细节。
- 操作方式：在 ardot 编辑器聚焦该组件库文件，用下方「节点 ID」定向 `batch_read` 深读即可，不必通读全库。

### 0.1 变体级像素精确还原的「正确手法」（实测有效路径）

> 关键坑：`batch_read` 直接读 `COMPONENT_SET`（变体集容器，如 Tag `44:13712` 内的变体集）只会回选择高亮描边，**拿不到真实填充**。

1. **先取变体子节点 ID**：用 `batch_read` 对该组件的页面节点（如 Tag 页 `44:13712`）读 `readDepth:1~2`，拿到其内部的**单个变体子节点 ID**（命名形如 `Tag/danger`、`Tag/primary`，是 `COMPONENT_SET` 的直接子级）。
2. **再读变体子节点本身**：用 `batch_read` 直接读这些**变体子节点 ID**（而非变体集容器），`readDepth:1~2` 即可拿到真实的 `fills` / `strokes` / `cornerRadius` / `padding` / 字号等像素级令牌。
3. 若变体子节点内部还有内容层（如 Tag 内的文字 + 背景矩形），按需再下钻一层读取。

### 0.2 ardot 适配器在「深度读取」下的实测限制（重要）

- ardot MCP 适配器为**单文档绑定 + 易掉线**：同一时刻只连编辑器里**当前聚焦**的那一个文件；焦点一切走或空闲稍久即 `NO_ADAPTER`。
- **`batch_read` 深度读取极易触发掉线**：本项目中对组件库做 `readDepth≥2` 的 `batch_read` 多次在「连接成功 → 下一调用即 `NO_ADAPTER`」间反复横跳，最小负载的 `readDepth:1` 也无法保证稳定。
- **应对建议**：做一次变体提取时，请**保持组件库文件在 ardot 编辑器前台聚焦且不要切换**，并在我发起读取的窗口内不要操作编辑器；建议**一次只提取 1 个组件**（不要批量 4~5 个），读完即停，降低掉线概率。
- **结论**：对本仓库而言，组件库 `692928831333519` 是**标准 Element Plus 实现**，其变体色值与本文 §1 令牌一致；因此**标准组件的变体像素值已等同于文档令牌**，无需回读。仅当该库对个别组件做过**定制改色/改尺寸**时，才必须按 0.1 手法回读——且需你配合保持连接稳定。

---

## 1. 设计规范令牌（Element Plus 标准）

> **权威源**：`ElementPlus设计令牌清单.md`（从官方 Figma UI Kit 导出 412 个变量，含 Light / Dark / Dark Alpha 全模式 + `var(--el-*)` Web 映射）。本文 §1 的浅色（Light）值已与该清单逐项核对并补全；**需要 Dark / Dark Alpha 模式值或某个原始变量的精确解析值时，直接查阅该清单**，不要凭记忆补。
> **ardot 配色要点**：颜色用 `{r,g,b}`（0–1 浮点），**不要带 `a` 键**（否则报 `Unrecognized key(s): 'a'`）。下方每类先给 HEX（Light），关键色再附 ardot 浮点小抄；其余档位按「各通道 ÷255」同法换算。

### 1.1 品牌与语义色（完整色阶）

| 角色（CSS 变量） | 主色 | light-3 | light-5 | light-7 | light-8 | light-9 | dark-2 |
|---|---|---|---|---|---|---|---|
| Primary 主色 `--el-color-primary` | `#409EFF` | `#79BBFF` | `#A0CFFF` | `#C6E2FF` | `#D9ECFF` | `#ECF5FF` | `#337ECC` |
| Success 成功 `--el-color-success` | `#67C23A` | `#95D475` | `#B3E09C` | `#D1EDC4` | `#E1F3D8` | `#F0F9EB` | `#529B2E` |
| Warning 警告 `--el-color-warning` | `#E6A23C` | `#EEBE77` | `#F2D09D` | `#F8E3C5` | `#FAECD8` | `#FCF6EC` | `#B88230` |
| Error 危险 `--el-color-error`（组件库亦称 Danger） | `#F56C6C` | `#F89898` | `#FAB5B5` | `#FCD3D3` | `#FDE2E2` | `#FEF0F0` | `#C45656` |
| Info 信息 `--el-color-info` | `#909399` | `#B1B3B8` | `#C7C9CC` | `#DEDFE0` | `#E9E9EB` | `#F4F4F5` | `#73767A` |

**ardot 浮点小抄**（关键色 → `{r,g,b}`）：
`#409EFF`→`{r:0.251,g:0.620,b:1}`、`#67C23A`→`{r:0.404,g:0.761,b:0.227}`、`#E6A23C`→`{r:0.902,g:0.635,b:0.235}`、`#F56C6C`→`{r:0.961,g:0.424,b:0.424}`、`#909399`→`{r:0.565,g:0.573,b:0.600}`、`#ECF5FF`→`{r:0.925,g:0.961,b:1}`、`#F0F9EB`→`{r:0.941,g:0.976,b:0.922}`、`#FEF0F0`→`{r:0.996,g:0.941,b:0.941}`、`#FCF6EC`→`{r:0.988,g:0.965,b:0.925}`。
> 其余档位（light-5/7/8、dark-2 等）按 HEX→浮点同法换算（各通道 ÷255）。

### 1.2 文字色 / 图标色

| 角色（CSS 变量） | 浅色值（Light） | 用途 |
|---|---|---|
| text-color-primary `--el-text-color-primary` | `#303133` | 标题、重点文字 |
| text-color-regular `--el-text-color-regular` | `#606266` | 正文 |
| text-color-secondary `--el-text-color-secondary` | `#909399` | 辅助说明 |
| text-color-placeholder `--el-text-color-placeholder` | `#A8ABB2` | 输入框 placeholder |
| text-color-disabled `--el-text-color-disabled` | `#C0C4CC` | 禁用态 |
| icon-color-regular `--el-icon-color-regular` | `#606266` | 常规图标 |
| icon-color-primary `--el-icon-color-primary` | `#303133` | 强调图标 |
| icon-color-secondary `--el-icon-color-secondary` | `#909399` | 次级图标 |
| icon-color-placeholder `--el-icon-color-placeholder` | `#A8ABB2` | 占位图标 |
| icon-color-disabled `--el-icon-color-disabled` | `#C0C4CC` | 禁用图标 |
| icon-color-write `--el-icon-color-write` | `#FFFFFF` | 主色按钮上的图标 |

### 1.3 边框 / 填充 / 背景 / 遮罩 / 浮层

| 类别 | 变量 | 浅色值（Light） |
|---|---|---|
| 边框-最重 Border/Darker `--el-border-color-darker` | `#CDD0D6` |
| 边框-重 Border/Dark `--el-border-color-dark` | `#D4D7DE` |
| 边框-基准 Border/Base `--el-border-color` | `#DCDFE6` |
| 边框-轻 Border/Light `--el-border-color-light` | `#E4E7ED` |
| 边框-更轻 Border/Lighter `--el-border-color-lighter` | `#EBEEF5` |
| 边框-最轻 Border/ExtraLight `--el-border-color-extra-light` | `#F2F5FC` |
| 边框宽 Border/1 · Border/2 | `1` · `2` |
| 填充-空白 Fill/Blank `--el-fill-color-blank` | `#FFFFFF` |
| 填充-特浅 Fill/ExtraLight `--el-fill-color-extra-light` | `#FAFCFF` |
| 填充-更浅 Fill/Lighter `--el-fill-color-lighter` | `#FAFAFA` |
| 填充-浅 Fill/Light `--el-fill-color-light` | `#F5F7FA` |
| 填充-基准 Fill/Base `--el-fill-color` | `#F0F2F5` |
| 填充-重 Fill/Dark `--el-fill-color-dark` | `#EBEDF0` |
| 填充-更重 Fill/Darker `--el-fill-color-darker` | `#E6E8EB` |
| 背景-页面 Bg/Page `--el-bg-color-page` | `#F2F3F5` |
| 背景-基准 Bg/Base `--el-bg-color` | `#FFFFFF` |
| 背景-浮层 Bg/Overlay `--el-bg-color-overlay` | `#FFFFFF` |
| 背景-反向 Bg/Opposite | 透明 |
| 遮罩-基准 Mask/Base `--el-mask-color` | `#FFFFFFE5` |
| 遮罩-特浅 Mask/ExtraLight `--el-mask-color-extra-light` | `#FFFFFF4D` |
| 浮层-基准 Overlay/Base `--el-overlay-color` | `#000000CC` |
| 浮层-轻 Overlay/Light `--el-overlay-color-light` | `#000000B2` |
| 浮层-更轻 Overlay/Lighter `--el-overlay-color-lighter` | `#00000080` |
| 禁用-边框 Disabled/Border `--el-disabled-border-color` | `#E4E7ED` |
| 禁用-背景 Disabled/Bg `--el-disabled-bg-color` | `#F5F7FA` |
| 禁用-文字 Disabled/Text `--el-disabled-text-color` | `#C0C4CC` |

### 1.4 字体

- **字体栈**：Windows → `Inter`；macOS → `SF Pro`；CSS 变量 `--el-font-family`。ardot 已装 Inter（Regular/Medium/SemiBold/Bold），统一用 `fontName:{family:"Inter",style:"…"}`。
- **字号（px）与行高（px）**：

| 档 | Font Size | Line Height |
|---|---|---|
| extra-small | `12` | `20` |
| small | `13` | `22` |
| base | `14` | `22` |
| medium | `16` | `24` |
| large | `18` | `26` |
| extra-large | `20` | `28` |

- **字重（ardot `fontName.style` 字符串）**：Thin `100` / ExtraLight `200` / Light `300` / **Regular `400`** / Medium `500` / SemiBold `600` / **Bold `700`** / ExtraBold `800` / Black `900`。
- 等宽（代码类）：`JetBrains Mono`。

### 1.5 圆角 / 间距 / 尺寸

- **圆角（CORNER_RADIUS）**：Circle `9999`（大圆角/头像）、Round `20`、Base `4`、Small `2`、None `0`。
- **间距（GAP）**：`0` / `2` / `4` / `6` / `8` / `12` / `16` / `20` / `24` / `28` / `32` / `36` / `40`（基准为 4 的倍数；表单项常用 `18`–`22`）。
- **组件高度（WIDTH_HEIGHT）**：Button 与 Input 一致 —— Small `24`、Default `32`、Large `40`。
- **图标尺寸（Icon）**：`8` / `10` / `12` / `14` / `16` / `18` / `20` / `24` / `28` / `32` / `48` / `64` / `104` / `128`。
- **表格行高**：default `48`、small `40`；表头背景 `#f5f7fa`，表头文字 `#909399`（Medium 字重）。

### 1.6 阴影 / 层级 / 动效

- **阴影令牌（EFFECT_COLOR，8 位 HEX）**：Shadow/4 `#0000000A`、Shadow/8 `#00000014`、Shadow/12 `#0000001F`、Shadow/16 `#00000029`。
- **阴影偏移（EFFECT_FLOAT）**：`-8` / `0` / `4` / `6` / `8` / `12` / `16` / `20` / `32` / `48`。
- 实战映射：卡片轻阴影 ≈ `Shadow/8`（0 2px 12px rgba(0,0,0,0.08) 级）；弹窗/下拉 ≈ `Shadow/16` + `Overlay/Base` 遮罩（`#000000CC`）。
- **动效**：常规时长 `0.2s`；缓动 `cubic-bezier(0.4,0,0.2,1)`。

---

## 2. 组件清单（按分类，含 ardot 节点 ID）

> 节点 ID 用于按需定向深读（见 §0）。分隔页以 `━━━` 命名。

### 🔵 基础 / 文档页
| 页面 | 节点 ID |
|---|---|
| 📚 封面 | `137:25883` |
| 🚩 文档说明 | `1463:46121` |
| 📗 模板案例 | `3177:54297` |
| 🔵 设计基础 | `5845:15928` |
| 💠 文档元素 | `5827:54231` |

### ✅ Basic 基础组件
| 页面 | 节点 ID |
|---|---|
| 1-Button 按钮 | `12:2479` |
| 1-Button Group 按钮组 | `5837:16310` |
| 1-Icon 图标 | `6:1102` |
| 1-Link 链接 | `1220:26096` |
| 1-Text 文本(2.3.0) | `5803:2777` |
| 1-Scrollbar 滚动条 | `5808:55352` |
| 1-Space 间距 | `5817:5478` |
| 1-Splitter 分隔面板(2.10.0) | `6589:19102` |

### ✅ Form 表单组件
| 页面 | 节点 ID |
|---|---|
| 2-Cascader 级联选择器 | `49:21191` |
| 2-Checkbox 多选框 | `33:1507` |
| 2-ColorPickerPanel 颜色选择器面板(2.11.0) | `6594:1782` |
| 2-ColorPicker 颜色选择器 | `33:6076` |
| 2-DatePicker 日期选择器 | `1231:32169` |
| 2-DateTimePicker 日期时间选择器 | `52:9881` |
| 2-Form 表单 | `1240:38783` |
| 2-Input 输入框 | `34:2902` |
| 2-InputNumber 数字输入框 | `60:15711` |
| 2-InputTag 标签输入框(2.9.0) | `6575:6308` |
| 2-Radio 单选框 | `19:2021` |
| 2-Rate 评分 | `1266:33218` |
| 2-Select 选择器 | `43:5086` |
| 2-Slider 滑块 | `71:18548` |
| 2-Switch 开关 | `58:31102` |
| 2-TimePicker 时间选择器 | `1232:53816` |
| 2-TimeSelect 时间选择 | `3293:49775` |
| 2-Transfer 穿梭框 | `67:16244` |
| 2-Upload 上传 | `74:19366` |

### ✅ Data 数据展示
| 页面 | 节点 ID |
|---|---|
| 3-Avatar 头像 | `1300:45524` |
| 3-Badge 徽章 | `88:22006` |
| 3-Calendar 日历 | `1313:40150` |
| 3-Card 卡片 | `1314:40376` |
| 3-Carousel 走马灯 | `89:22071` |
| 3-Collapse 折叠面板 | `1323:40424` |
| 3-Descriptions 描述列表 | `91:22349` |
| 3-Empty 空状态 | `90:22284` |
| 3-Image 图片 | `6055:431` |
| 3-Pagination 分页 | `94:22961` |
| 3-Progress 进度条 | `96:24398` |
| 3-Result 结果 | `102:24416` |
| 3-Statistic 统计组件(2.2.30) | `6242:14416` |
| 3-Segmented 分段控制器(2.7.0) | `6243:916` |
| 3-Skeleton 骨架屏 | `3743:52231` |
| 3-Table 表格 | `75:21467` |
| 3-Tag 标签 | `44:13712` |
| 3-Timeline 时间线 | `93:24446` |
| 3-Tour 漫游式引导(2.5.0) | `6117:75669` |
| 3-Tree 树形控件 | `104:24352` |
| 3-TreeSelect 树选择 | `1335:41761` |

### ✅ Navigation 导航
| 页面 | 节点 ID |
|---|---|
| 4-Anchor 锚点(2.6.0) | `6244:11901` |
| 4-Backtop 回到顶部 | `1517:47115` |
| 4-Breadcrumb 面包屑 | `105:25236` |
| 4-Dropdown 下拉菜单 | `1338:48941` |
| 4-Menu 菜单 | `109:25583` |
| 4-Page Header 页头 | `1435:46146` |
| 4-Steps 步骤条 | `1435:53366` |
| 4-Tabs 标签页 | `1449:45652` |

### ✅ Feedback 反馈组件
| 页面 | 节点 ID |
|---|---|
| 5-Alert 警告 | `10:5` |
| 5-Dialog 对话框 | `1466:46463` |
| 5-Drawer 抽屉 | `1469:49082` |
| 5-Loading 加载 | `1470:49083` |
| 5-Message 消息提示 | `1470:49084` |
| 5-MessageBox 弹框 | `1470:49085` |
| 5-Notification 通知 | `1470:49086` |
| 5-Popconfirm 气泡确认框 | `471:25883` |
| 5-Popover 气泡卡片 | `1470:49087` |
| 5-Tooltip 文字提示 | `68:18412` |

### ✅ Others 其他
| 页面 | 节点 ID |
|---|---|
| 6-Divider 分割线 | `1470:49088` |
| 6-Watermark 水印(2.4.0) | `6153:12319` |
| 外部组件 | `0:16777215` |

---

## 3. 组件详细规范（全部 68 个组件页）

> 以下为「标准 Element Plus」落地参数，直接套用即可对齐截图与组件库。前 14 个为任务中心 / 后台原型高频组件，给完整规范；其余为速查规范（同样可直接套用）。

### Button 按钮（`12:2479`）
- 类型：primary（主色填充 `#409EFF` 白字）/ success / warning / danger / info / default（白底 + `#dcdfe6` 边框 + `#606266` 字）/ text（纯文字按钮）
- 尺寸：large `h40`、default `h32`、small `h24`；圆角 `4`
- 状态：default / hover（primary-light-3）/ active（primary-dark-2）/ disabled（填充 light-9 + `#c0c4cc` 字）
- 任务中心页头按钮：`+ 新增任务`（primary）、`导入` / `导出`（default）

### Input 输入框（`34:2902`）
- 默认 `h32`、small `h24`；边框 `#dcdfe6`、圆角 `4`、内边距 `0 12`；聚焦边框变 `#409EFF`
- placeholder 色 `#a8abb2`、字号 `14`
- 任务中心筛选栏：搜索框 + `查询`(primary) / `重置`(default) 按钮

### Select 选择器（`43:5086`）
- 外观同 Input；展开下拉：白底、圆角 `4`、选项 hover `#f5f7fa`、选中文字 `#409EFF`
- 用于状态 / 产品类别 / 负责人等筛选维度

### DatePicker 日期选择器（`1231:32169`）
- 触发框同 Input；面板白底、圆角 `4`、选中日 `#409EFF`、today 边框 `#409EFF`
- 用于「计划时间」区间筛选

### Table 表格（`75:21467`）
- 外边框 `#ebeef5`；表头背景 `#f5f7fa`、文字 `#909399`、字重 Medium
- 单元格文字 `#606266`、行高 default `48` / small `40`；hover 行 `#f5f7fa`
- 列类型：selection（复选框）/ index / expand / 普通列 / 操作列（文字按钮）
- 状态列用 Tag 渲染；加急 / 逾期行可加浅色底微染强调
- 订单编号列用 Link 蓝色 `#409EFF`

### Tag 标签（`44:13712`）
- 类型色：success `#67C23A` / info `#909399` / warning `#E6A23C` / danger `#F56C6C` / primary `#409EFF`
- 浅底模式（light）：背景为对应 light-9，文字为对应主色（如 danger light 底 `#fef0f0` + 字 `#f56c6c`）
- 圆角 `4`、字号 `12`、内边距 `0 8`、高度 `default 24` / small `20`
- 任务中心状态映射：待排产→info / 待开工→primary / 生产中→success / 待质检→warning / 已完成→success / 加急→danger / 即将逾期→warning / 已逾期→danger（深）

### Tabs 标签页（`1449:45652`）
- 顶部水平标签栏；选中态：文字 `#409EFF` + 底部 `2px` 主色下划线
- 任务中心 9 状态：全部 / 待排产 / 待开工 / 生产中 / 待质检 / 已完成 / 加急 / 即将逾期 / 已逾期
- 可在标签上叠加 Badge 计数

### Pagination 分页（`94:22961`）
- 底部右对齐；「共 N 条」文字 `#909399`
- 页码按钮：默认白底 `#dcdfe6` 边、选中 `#409EFF` 白字、disabled `#c0c4cc`
- 含：上一页 / 页码 / 下一页 / 跳转

### Breadcrumb 面包屑（`105:25236`）
- 路径文字 `#909399`、分隔符 `/`、末级 `#606266`
- 任务中心：「首页 / 工厂任务管理 / 任务中心」

### Page Header 页头（`1435:46146`）
- 标题 `#303133` 字重 SemiBold `18`；可带面包屑与右侧操作按钮

### Menu 菜单（`109:25583`）
- 侧边栏：背景深 `#212327` 或浅 `#ffffff`；选中项主色 `#409EFF` 或浅底 `#ecf5ff` + 主色字
- 分组标题 `#909399` 小字；常规项 `#606266`

### Dialog 对话框 / Drawer 抽屉（`1466:46463` / `1469:49082`）
- 白底、圆角 `4`、标题 `#303133` SemiBold；遮罩 `rgba(0,0,0,0.5)`
- 底部操作区：取消(default) + 确定(primary)

### Form 表单（`1240:38783`）
- label 右对齐、`#606266`；控件间距 `18`；必填项 label 前红色 `*`

### Alert 警告（`10:5`）
- success/warning/info/error 四色浅底 + 左侧色条 + 图标；圆角 `4`

---

### 其余组件速查（按分类，标准 Element Plus 参数）

**Basic 基础**
- Button Group 按钮组（`5837:16310`）：多个 Button 横向组合，仅首尾保留圆角、中间去分隔边框；用于批量操作组。
- Icon 图标（`6:1102`）：线性图标，默认 `#606266`、size 14/16/18；hover 主色；可用 SVG 或字体图标。
- Link 链接（`1220:26096`）：文字链接，默认主色 `#409EFF`；类型同 Button（primary/success/warning/danger/info/default）；hover 显示下划线。
- Text 文本（`5803:2777`）：纯文本排版基元；字号 12–20，字重 Regular/Medium/SemiBold/Bold。
- Scrollbar 滚动条（`5808:55352`）：自定义滚动条，thumb `#c0c4cc`、track 透明，宽 6–10。
- Space 间距（`5817:5478`）：布局间距容器，size 4/8/16/24；支持横向/纵向与自动换行。
- Splitter 分隔面板（`6589:19102`）：可拖拽分隔的布局容器，handle 宽 4–6、`#dcdfe6`。

**Form 表单**
- Cascader 级联选择器（`49:21191`）：多级联动下拉，面板白底、选中 `#409EFF`、hover `#f5f7fa`。
- Checkbox 多选框（`33:1507`）：方框 + 标签；选中主色填充 + 白勾；支持 indeterminate 半选；与 Checkbox Group 联动。
- ColorPicker 颜色选择器（`33:6076`）：触发块显示当前色，面板含预设色 + 渐变条 + hex 输入。
- ColorPickerPanel（`6594:1782`）：颜色选择器面板本体，供 ColorPicker 内嵌复用。
- DateTimePicker 日期时间选择器（`52:9881`）：日期 + 时间，触发同 Input，面板含时间滚轮。
- InputNumber 数字输入框（`60:15711`）：带步进按钮的数值输入，h32/small24，支持 prefix/suffix 槽。
- InputTag 标签输入框（`6575:6308`）：输入即生成 Tag，回车提交，标签可删除。
- Radio 单选框（`19:2021`）：圆点 + 标签；选中主色圆心；Radio Group 互斥。
- Rate 评分（`1266:33218`）：默认 5 星（可配置），未选 `#dcdfe6`、选中 `#F7BA2A` 金；支持半星/disabled。
- Slider 滑块（`71:18548`）：轨道 `#e4e7ed`、已选 `#409EFF`、滑块圆 `#fff` 带主色边；支持范围双滑块。
- Switch 开关（`58:31102`）：开 `#409EFF` / 关 `#dcdfe6`，圆钮白；可加文字/icon。
- TimePicker 时间选择器（`1232:53816`）：滚动时间面板，选中 `#409EFF`。
- TimeSelect 时间选择（`3293:49775`）：下拉时间选项列表，步长可配。
- Transfer 穿梭框（`67:16244`）：双列表 + 左右迁移按钮，选中 `#409EFF`、禁用灰。
- Upload 上传（`74:19366`）：点击/拖拽上传；样式有 button / picture-card（缩略图网格）；含进度条 + 成功/失败态。

**Data 数据展示**
- Avatar 头像（`1300:45524`）：圆形/方形，size 32/40/56，可图片/文字/Icon；fallback 背景 `#c0c4cc`。
- Badge 徽章（`88:22006`）：右上角红点/数字（danger `#F56C6C`），sup 定位；dot 模式无数字。
- Calendar 日历（`1313:40150`）：月历，选中日 `#409EFF`、today 边框 `#409EFF`、hover `#f5f7fa`。
- Card 卡片（`1314:40376`）：白底圆角 4、浅边框/轻阴影；含 header/body/footer 槽。
- Carousel 走马灯（`89:22071`）：横向轮播，指示器小圆点、选中主色；自动/手动。
- Collapse 折叠面板（`1323:40424`）：手风琴/非手风琴，header 箭头旋转，内容区 `#fff`。
- Descriptions 描述列表（`91:22349`）：键值对网格，label 列 `#f5f7fa` 底、`#606266` 字。
- Empty 空状态（`90:22284`）：图标 + 描述文字 + 可选操作；居中布局。
- Image 图片（`6055:431`）：懒加载 + 预览 + 适配；占位 `#f5f7fa`、加载失败 fallback。
- Progress 进度条（`96:24398`）：线型/环形；success `#67C23A`、普通 `#409EFF`、异常 `#F56C6C`；带百分比文字。
- Result 结果（`102:24416`）：成功/警告/信息/错误四态大图标 + 标题 + 描述 + 操作区。
- Statistic 统计组件（`6242:14416`）：大数字 + 标题 + 前后缀/精度；用于数据看板。
- Segmented 分段控制器（`6243:916`）：胶囊分段切换，选中白底 + 阴影、未选透明。
- Skeleton 骨架屏（`3743:52231`）：占位骨架（段落/图片/按钮），active 呼吸动画。
- Timeline 时间线（`93:24446`）：纵向节点轴，节点圆点 + 内容；type 可着色。
- Tour 漫游式引导（`6117:75669`）：分步高亮遮罩引导，含上一步/下一步/关闭。
- Tree 树形控件（`104:24352`）：可展开层级，选中 `#ecf5ff` 底 + 主色字、hover `#f5f7fa`。
- TreeSelect 树选择（`1335:41761`）：下拉内嵌 Tree，选中回填输入框。

**Navigation 导航**
- Anchor 锚点（`6244:11901`）：页面内锚点导航，选中主色、滚动联动。
- Backtop 回到顶部（`1517:47115`）：右下浮球，点击回顶；默认 `#fff` 底带阴影、图标主色。
- Dropdown 下拉菜单（`1338:48941`）：触发 + 浮层菜单，项 hover `#f5f7fa`、分割线 `#ebeef5`。
- Steps 步骤条（`1435:53366`）：横向/纵向步骤，完成 `#67C23A`、进行主色、待办 `#c0c4cc`；含描述。

**Feedback 反馈**
- Drawer 抽屉（`1469:49082`）：侧边滑出面板（左/右），遮罩 + 头部 + 主体 + 底部操作。
- Loading 加载（`1470:49083`）：全屏/容器遮罩 + 旋转圈；可配文字。
- Message 消息提示（`1470:49084`）：顶部居中轻提示，type 四色 + 图标，约 3s 自动关。
- MessageBox 弹框（`1470:49085`）：确认/输入类模态，标题 + 内容 + 取消/确定。
- Notification 通知（`1470:49086`）：右上角通知卡，type 四色 + 标题 + 内容 + 关闭。
- Popconfirm 气泡确认框（`471:25883`）：气泡内二次确认（取消/确定），用于危险操作。
- Popover 气泡卡片（`1470:49087`）：浮层卡片（可富内容），trigger click/hover。
- Tooltip 文字提示（`68:18412`）：hover 小气泡纯文字；dark 背景 `#303133` 白字。

**Others 其他**
- Divider 分割线（`1470:49088`）：水平/垂直分隔，`#dcdfe6`；可带居中文字。
- Watermark 水印（`6153:12319`）：平铺水印文字/图片，防篡改；低透明度 `#c0c4cc`。

---

## 4. 任务中心页落地速查（本次项目）

- **布局**：左侧 Menu 导航 + 主内容区（Page Header 页头 + Tabs 状态切换 + 筛选栏 + Table 宽表 + Pagination）
- **状态 Tab 计数**：全部 128 / 待排产 23 / 待开工 15 / 生产中 31 / 待质检 8 / 已完成 86 / 加急 5 / 即将逾期 12 / 已逾期 3
- **状态 Tag 映射**：见 §3 Tag 节
- **表格列**：selection / 订单编号(Link) / 产品信息(含缩略图) / 产品规格 / 计划时间 / 数量 / 状态(Tag) / 操作(查看)
- **强调行**：加急、逾期行底色微染（danger light-9 `#fef0f0` / warning light-9 `#fdf6ec`）

---

## 5. ardot 操作备忘（避免重复踩坑）

- **连接**：ardot MCP 适配器单文档绑定，需目标文件在编辑器**聚焦**才连得上；切换文件易掉连，掉连即停、不走旁路。
- **颜色**：`fills`/`strokes` 用 `{r,g,b}`（0–1），**不带 `a` 键**。
- **批量编辑** `batch_edit`：单批 ≤ 25 个 op；op 语法 `I(parent,{...})` / `U(id,{...})` / `D(id)` / `M(...)` / `C(...)` / `G(...)`；父节点用变量承接上一 `I` 的返回。
- **布局**：flex 用 `layout:"vertical"/"horizontal"`；对齐 `counterAxisAlignItems` / `primaryAxisAlignItems`（大写枚举）；尺寸 `fill_container` / `hug_contents`；圆角 `cornerRadius`（非 borderRadius）；填充 `fill`（非 textColor）。
- **字体**：`fontName:{family:"Inter",style:"Regular"}`；字重用字符串 `"400"/"700"`。
- **验证**：`fetch_editor_state` 看页面树；`batch_read` 读节点结构做结构化校验（比截图可靠，因当前模型环境无法读位图像素）。
- **组件库变体**：`COMPONENT_SET` 节点 `batch_read` 只回选择高亮，需像素级精确时按 §2 节点 ID 定向深读。
