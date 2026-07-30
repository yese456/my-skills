# Element Plus HTML Prototype DESIGN.md

This reference translates Element Plus web patterns into a `DESIGN.md`-style document for the Volafox repository. The section structure follows the chapter model highlighted by VoltAgent's `awesome-design-md`: Visual Theme, Color Palette, Typography, Components, Layout, Depth, Do/Don't, Responsive, and Agent Prompt Guide.

Official reference entry:

- [Element Plus 组件总览](https://element-plus.org/zh-CN/component/overview)
- [Button 按钮](https://element-plus.org/zh-CN/component/button)
- [Form 表单](https://element-plus.org/zh-CN/component/form)
- [Table 表格](https://element-plus.org/zh-CN/component/table)
- [Dialog 对话框](https://element-plus.org/zh-CN/component/dialog)
- [Tag 标签](https://element-plus.org/zh-CN/component/tag)
- [Pagination 分页](https://element-plus.org/zh-CN/component/pagination)
- [Card 卡片](https://element-plus.org/zh-CN/component/card)
- [Theming 主题](https://element-plus.org/zh-CN/guide/theming)

Coverage note:

- This component catalog was aligned against the official overview page on 2026-06-14.
- The overview page exposed Element Plus version `2.14.1` and the component slugs from `affix` through `watermark`.

Image source note:

- Real imagery for HTML prototypes should preferentially come from Pixabay, Unsplash, or Pexels.
- This guidance was cross-checked against the official license pages on 2026-06-14.

## 1. Visual Theme & Atmosphere — 视觉主题与氛围

整体氛围应当是典型的 Element Plus 企业后台风格，而不是营销站或概念稿：

- 明亮、中性、克制，以白色和浅灰为主背景
- 信息密度中高，适合工厂、B2B、MES、审批、台账、排程、看板场景
- 重点依靠结构、对齐、留白、状态色和边界层次建立秩序
- 页面情绪是“专业、稳定、可操作、可评审”，不是“炫技、品牌大片、视觉实验”
- 组件视觉尽量贴近 Element Plus 默认主题，避免加入额外品牌化风格
- 动效应轻、快、短，服务可理解性，不服务装饰感
- 图标应作为结构辅助，不成为页面主视觉中心

页面第一眼应满足这几个判断：

1. 看起来像真实管理后台，而不是线框图
2. 看起来像 Element Plus，而不是任意通用 UI 库
3. 可以直接给业务方评审，并承载真实字段、状态、操作路径

氛围关键词：

- 专业
- 稳定
- 清晰
- 中性
- 高效率
- 可评审
- 低装饰
- 真实图片优先

## 2. Color Palette & Roles — 配色方案

以下颜色作为默认精确值使用；除非用户明确要求，不要偏离：

```css
:root {
  --el-color-primary: #409eff;
  --el-color-primary-light-3: #79bbff;
  --el-color-primary-light-5: #a0cfff;
  --el-color-primary-light-7: #c6e2ff;
  --el-color-primary-light-8: #d9ecff;
  --el-color-primary-light-9: #ecf5ff;
  --el-color-success: #67c23a;
  --el-color-warning: #e6a23c;
  --el-color-danger: #f56c6c;
  --el-color-error: #f56c6c;
  --el-color-info: #909399;
  --el-bg-color: #ffffff;
  --el-bg-color-page: #f2f3f5;
  --el-bg-color-overlay: #ffffff;
  --el-text-color-primary: #303133;
  --el-text-color-regular: #606266;
  --el-text-color-secondary: #909399;
  --el-text-color-placeholder: #a8abb2;
  --el-border-color: #dcdfe6;
  --el-border-color-light: #e4e7ed;
  --el-border-color-lighter: #ebeef5;
  --el-border-color-extra-light: #f2f6fc;
  --el-fill-color: #f0f2f5;
  --el-fill-color-light: #f5f7fa;
  --el-fill-color-blank: #ffffff;
  --el-box-shadow-light: 0 2px 12px rgba(0, 0, 0, 0.08);
  --el-border-radius-base: 4px;
  --el-font-size-extra-large: 20px;
  --el-font-size-large: 18px;
  --el-font-size-medium: 16px;
  --el-font-size-base: 14px;
  --el-font-size-small: 13px;
  --el-font-size-extra-small: 12px;
  --el-disabled-bg-color: #f5f7fa;
  --el-disabled-text-color: #c0c4cc;
  --el-disabled-border-color: #e4e7ed;
  --el-mask-color: rgba(0, 0, 0, 0.5);
  --el-transition-duration: 0.2s;
}
```

建议语义角色：

- 主品牌/主操作色：`#409EFF`
- 主色浅底：`#ECF5FF`
- 成功：`#67C23A`
- 警告：`#E6A23C`
- 危险/错误：`#F56C6C`
- 信息：`#909399`
- 页面底色：`#F2F3F5`
- 主要文字：`#303133`
- 常规文字：`#606266`
- 次要文字：`#909399`
- 占位文字：`#A8ABB2`
- 常规边框：`#DCDFE6`
- 浅边框：`#E4E7ED`
- 更浅边框：`#EBEEF5`
- 极浅填充：`#F5F7FA`
- 遮罩：`rgba(0, 0, 0, 0.5)`
- 阴影：`0 2px 12px rgba(0, 0, 0, 0.08)`

中性色阶建议：

- `#FFFFFF` 纯白内容面
- `#FAFAFA` 轻背景补充面
- `#F5F7FA` 表头/禁用/浅填充
- `#F2F3F5` 页面底
- `#EBEEF5` 极浅分隔
- `#E4E7ED` 浅分隔
- `#DCDFE6` 标准边框
- `#C0C4CC` 禁用与弱提示
- `#A8ABB2` 占位
- `#909399` 次级信息
- `#606266` 常规文字
- `#303133` 主文字

透明色角色：

- 主色浅描边/hover 底：`rgba(64, 158, 255, 0.10)` 到 `rgba(64, 158, 255, 0.16)`
- 成功浅底：`rgba(103, 194, 58, 0.12)`
- 警告浅底：`rgba(230, 162, 60, 0.12)`
- 危险浅底：`rgba(245, 108, 108, 0.12)`
- 信息浅底：`rgba(144, 147, 153, 0.12)`

状态使用原则：

- 不要为业务状态自行发明新的综合色盘
- 状态优先用 Tag、Alert、Badge 等 Element Plus 语义色表达
- 同一页面中的“通过/启用/完成”必须统一颜色，不可混用蓝绿

## 3. Typography Rules — 排版规则

字体策略：

- 中文与正文：`Inter, 'PingFang SC', 'Helvetica Neue', Arial, sans-serif`
- 等宽与编码/编号：`JetBrains Mono, 'SFMono-Regular', Consolas, monospace`

字阶与排版：

| 用途 | 字号 | 字重 | 行高 | 字距 |
|---|---:|---:|---:|---:|
| 页面标题 | 20px | 600 | 28px | 0 |
| 区块标题 | 16px | 600 | 24px | 0 |
| 卡片标题/重点字段 | 14px | 600 | 22px | 0 |
| 正文/表单/表格 | 14px | 400 | 22px | 0 |
| 辅助说明 | 13px | 400 | 20px | 0 |
| 标签/注释/占位 | 12px | 400 | 18px | 0 |
| 数字编码/单号 | 13px | 500 | 20px | 0.2px |

排版规则：

- 标题层级最多 3 级，避免出现 4 种以上近似字号
- 后台页面不使用夸张大标题，也不使用过小正文
- 表头字重保持克制，优先依靠背景和边框建立区分
- 长表单说明使用 13px，避免与主输入内容争抢注意力
- 纯数字、金额、单号、批次号可使用等宽字体或半等宽表达，保证扫描效率
- 大段正文不超过 2 种字重，避免后台页面出现 editorial 式强排版

字重映射建议：

- 400：正文、表单、辅助文案
- 500：字段值强调、标签、编号、次级标题
- 600：页面标题、区块标题、对话框标题

文本截断规则：

- 表格和卡片摘要优先单行省略
- 长说明文本最多 2 到 3 行截断，必要时配 tooltip
- 不要让超长字段直接撑坏布局

## 4. Component Stylings — 组件样式

本节按 Element Plus 官方组件总览全量覆盖。静态 HTML 原型不需要完整复刻行为，但必须复刻默认视觉语义、尺寸、状态和结构层级。

### 4.1 Basic 基础组件

#### Button 按钮

- 默认高度 32px，小号 28px，大号 40px
- 圆角 4px，边框 1px
- 主按钮 `#409EFF` 实底白字
- 默认按钮白底灰边框
- Plain / Text / Link 按语义色生成浅底或透明态
- 禁用态使用浅灰底、浅灰边和低对比文字

#### Border 边框

- 默认使用 `#DCDFE6`、`#E4E7ED`、`#EBEEF5` 三层边框深度
- 分区靠 1px 细线，不使用粗描边
- 表格、卡片、分组表单边框需统一

#### Color 色彩

- 严格使用主色、成功、警告、危险、信息五类语义色
- 色彩主要服务于状态和操作优先级，不承担品牌装饰任务

#### Container 布局容器

- Header / Aside / Main / Footer 结构清晰
- Header 白底或浅灰底，Aside 常用白底 + 右边框
- Main 为主滚动内容区

#### Icon 图标

- 图标尺寸常用 14px / 16px
- 颜色跟随文本层级，不默认高饱和
- 仅用于辅助识别，不替代文字本身
- 线性图标优先，风格保持统一
- 图标与文字间距常用 6px 到 8px
- 行内按钮图标与文案垂直居中
- 禁止混用多套风格差异明显的图标库视觉

#### Layout 布局

- 使用 24 栅格心智，但静态 HTML 可用 CSS Grid/Flex 实现
- 栅格间距以 16px 或 20px 为主

#### Link 链接

- 默认主色文字，无下划线
- Hover 明显变色，必要时加下划线
- 不做成高饱和营销样式

#### Text 文本

- 支持 `primary / regular / secondary / placeholder / disabled`
- 支持 success / warning / danger / info 语义文本

#### Scrollbar 滚动条

- 细滚动条、低存在感
- 滑块浅灰，Hover 略深
- 不使用粗黑系统风滚动条皮肤

#### Space 间距

- 行内或小组件间距统一 8px / 12px / 16px
- 不使用任意值堆叠

#### Splitter 分隔面板

- 分隔条细、浅、可拖拽感弱提示
- 两侧内容卡片化时保持统一边界

#### Typography 排版

- 保持 20 / 16 / 14 / 13 / 12 这组后台字阶
- 标题和正文权重克制，不做海报化排版

### 4.2 Config Provider 全局配置

#### Config Provider 全局配置

- 在静态原型中体现为统一 token、统一尺寸、统一语言和状态文案
- 同一页面内禁止混用不同圆角、不同主色、不同输入高度

### 4.3 Form 表单组件

#### Autocomplete 自动补全输入框

- 外观与 Input 一致
- 下拉面板白底、浅边框、轻阴影
- 激活项浅蓝底

#### Cascader 级联选择器

- 输入框外壳与 Select 一致
- 面板为多列级联白底菜单
- 当前项高亮，悬停浅底

#### Checkbox 多选框

- 方形 14px 左右
- 选中后主色底 + 白色勾选
- 半选态明确

#### ColorPickerPanel 颜色选择器面板

- 作为纯面板组件时保持白底、浅边框、轻阴影
- 操作手柄和滑块保留标准控件感

#### Color Picker 颜色选择器

- 输入壳体沿用 Input
- 色块预览区域边界清晰

#### Date Picker Panel 日期选择器面板

- 面板白底、轻阴影
- 日期单元格规则网格
- 当前日期/选中日期用主色强调

#### Date Picker 日期选择器

- 输入外壳与 Input 一致
- 范围选择时双输入统一在一个控件内表现

#### DateTime Picker 日期时间选择器

- 在 Date Picker 基础上增加时间列
- 日期区与时间区边界清晰

#### Form 表单组件

- Label 14px 常规字重
- Label 到控件 8px
- 默认项间距 18px，搜索表单可压缩到 12px
- 错误信息 12px，危险色

#### Input 输入框

- 高度 32px
- 左右内边距 11px
- 4px 圆角
- Focus 主色边框 + 浅外发光
- 过渡时长 0.2s，过渡属性为 border-color、box-shadow、background-color

#### Input Number 数字输入框

- 外壳同 Input
- 两侧或右侧步进按钮边界明确
- 交互区不可过窄

#### Input Tag 标签输入框

- 输入容器支持多 Tag 折行
- Tag 采用浅底小圆角状态块

#### Input OTP

- 多格等宽输入
- 每格边框独立，焦点格主色高亮
- 数字对齐居中

#### Mention 提及

- 输入外观同 textarea / input
- 提及面板类似 Autocomplete 下拉
- 高亮匹配项和头像/名称行距保持克制

#### Radio 单选框

- 圆形选项控件
- 选中态主色圆点
- Button 风格单选时按轻按钮组处理

#### Rate 评分

- 星形或图标沿一条基线排列
- 未选中浅灰，选中后警告色倾向

#### Select

- 外观与 Input 相同，带下拉箭头
- 下拉菜单白底、轻阴影、选中项主色

#### Virtualized Select 虚拟化选择器

- 视觉上与 Select 一致
- 仅在长列表说明中标注虚拟滚动，不做额外视觉差异

#### Slider 滑块

- 轨道浅灰
- 已选区主色
- 滑块圆形白底带描边或轻阴影

#### Switch 开关

- 关闭态灰底
- 开启态主色底
- 圆形按钮平滑滑动的视觉暗示
- 状态切换动效应短促，建议 0.2s 到 0.25s

#### Time Picker 时间选择器

- 输入壳体同 Input
- 下拉面板为时间列，Hover 和选中有浅底/主色表现

#### Time Select 时间选择

- 本质为时间列表选择器
- 视觉接近 Select + 时间项列表

#### Transfer 穿梭框

- 双列表卡片并排
- 标题栏浅底
- 中间操作按钮垂直排列

#### TreeSelect 树形选择

- 选择框沿用 Select
- 下拉区展示树节点缩进、展开箭头、勾选或高亮态

#### Upload 上传器

- 拖拽区白底或浅底、虚线边框
- 上传列表文件项使用细边框和状态图标
- 主操作按钮仍沿用标准 Button

### 4.4 Data 数据展示

#### Avatar 头像

- 圆形或圆角方形
- 默认背景柔和，不喧宾夺主

#### Badge 徽章

- 小尺寸红点或计数胶囊
- 用于消息数量和状态提醒

#### Calendar 日历

- 月视图网格清晰
- 日期格以细边界和轻 hover 为主

#### Card 卡片

- 白底、浅边框、4px 圆角
- 标题与内容层次清楚

#### Carousel 走马灯

- 企业后台中少用
- 如使用，控件与指示器保持克制，避免宣传页视觉

#### Collapse 折叠面板

- 面板头高度统一
- 箭头旋转表示展开
- 内容区白底或继承父容器

#### Descriptions 描述列表

- 标签列与内容列对齐清楚
- 适合详情页概览区

#### Empty 空状态

- 图示轻量、文案清楚
- 辅助操作按钮不超过 1 到 2 个

#### Image 图片

- 图片容器有浅底或边框
- 预览遮罩和工具按钮克制

#### Infinite Scroll 无限滚动

- 视觉上仅表现为连续列表
- 底部保留加载中或无更多数据提示

#### Pagination 分页

- 页码按钮轻量紧凑
- 当前页主色实底
- 可带总数、页大小、跳转

#### Progress 进度条

- 轨道浅灰
- 已完成区按语义色填充
- 支持线形、环形的低装饰实现

#### Result 结果

- 图标或插图 + 标题 + 说明 + 操作
- 常用于成功/失败/无权限等反馈页

#### Skeleton 骨架屏

- 使用浅灰占位块和脉冲感
- 保持真实内容结构比例

#### Table 表格

- 表头底色 `#F5F7FA`
- 表头文字 `#909399`
- 行高 44px 到 48px
- 单元格内边距 12px
- 行 Hover 极浅灰蓝

#### Virtualized Table 虚拟化表格

- 视觉同 Table
- 只在实现说明中注明海量数据场景

#### Tag 标签

- 浅底深字优先
- success / warning / danger / info / primary 语义固定

#### Timeline 时间线

- 竖向节点线
- 节点圆点按状态色变化
- 内容区字阶克制

#### Tour 漫游式引导

- 蒙层 + 高亮框 + 说明卡片
- 说明卡片白底、轻阴影、操作清楚

#### Tree 树形控件

- 缩进清晰
- 展开箭头轻量
- 选中或 hover 使用浅主色底

#### Virtualized Tree 虚拟化树形控件

- 视觉同 Tree
- 仅说明适用于长树数据

#### Statistic 统计组件

- 数值大于标签，但仍保持后台克制风格
- 数字支持等宽或半等宽表现

#### Segmented 分段控制器

- 看作紧凑型单选按钮组
- 激活段浅底或主色高亮
- 整体边框轻量

### 4.5 Navigation 导航

#### Affix 固钉

- 固定后保持原组件样式
- 可增加极轻阴影提示悬浮状态

#### Anchor 锚点

- 当前锚点主色高亮
- 导航线和缩进结构清楚

#### Backtop 回到顶部

- 悬浮小按钮
- 白底或浅底，轻阴影

#### Breadcrumb 面包屑

- 13px 次级文字
- 当前项常规或主文字色

#### Dropdown 下拉菜单

- 触发器可为按钮、链接或头像
- 菜单白底、轻阴影、浅 hover

#### Menu 菜单

- 顶部菜单或侧边菜单都保持规则列表结构
- 激活项可使用主色文字、浅底或左侧主色条
- 菜单展开收起可有轻微高度/透明度过渡，但不要夸张弹跳

#### Page Header 页头

- 返回、标题、补充说明、操作区四要素清楚
- 标题不宜过大

#### Steps 步骤条

- 节点、连线、标题、副标题层级分明
- 完成态/进行态/待开始态要明确区分

#### Tabs 标签页

- 底边型优先
- 激活项主色文字 + 底边
- 标签间距规律，不做夸张胶囊感
- 切换动效以底边位置变化和轻微内容切换为主

### 4.6 Feedback 反馈组件

#### Alert 提示

- 浅语义底色 + 对应语义文字/边框
- 图标与关闭按钮克制

#### Dialog 对话框

- 遮罩 `rgba(0, 0, 0, 0.5)`
- 白底、4px 圆角、16px 标题
- Footer 操作右对齐

#### Drawer 抽屉

- 从侧边滑入的白底面板
- 头部、内容、底部操作分区清晰

#### Loading 加载

- 蒙层可半透明白或透明暗层
- 旋转图标或加载文案居中
- 旋转速度平稳，不宜过快或过大

#### Message 消息提示

- 小型浮层提示
- 白底或浅语义底，轻阴影
- 用于短反馈

#### Message Box 消息弹出框

- 本质为标准确认 Dialog
- 标题、正文、确认/取消结构固定

#### Notification 通知

- 角落浮层卡片
- 标题 + 内容 + 关闭
- 信息密度高于 Message

#### Popconfirm 气泡确认框

- 小型确认浮层
- 包含文案、图标、确认/取消按钮

#### Popover 弹出框

- 白底卡片浮层 + 箭头
- 容纳更丰富说明或操作

#### Tooltip 文字提示

- 深色底浅色字优先
- 小尺寸圆角和箭头

### 4.7 Others 其他

#### Divider 分割线

- 1px 浅分隔线
- 可带标题文字，文字使用次级色

#### Watermark 水印

- 低对比、低存在感
- 不干扰正文阅读

## 5. Layout Principles — 布局原则

Recommended shell for enterprise prototypes:

- Page background: `--el-bg-color-page`
- Main content width: fluid, max 1440px when a centered layout is needed
- Outer page padding: 20px to 24px
- Card/panel inner padding: 16px to 20px
- Vertical gap between major blocks: 16px
- Grid gap for dense filter forms: 12px to 16px

Use this hierarchy:

1. Page header
2. Filter or summary area
3. Toolbar or segment tabs
4. Primary content region
5. Pagination or bottom actions

补充硬性规则：

- 页面外边距：20px 到 24px
- 大区块垂直间距：16px
- 卡片内边距：16px 到 20px
- 筛选项间距：12px 到 16px
- 表单 label 与输入框间距：8px
- 默认圆角：4px
- 不使用 12px 以上的大圆角
- 列表页优先“头部 + 筛选区 + 工具栏 + 表格 + 分页”的后台结构
- 详情页优先“返回/面包屑 + 标题区 + 概览区 + 内容区/标签页”
- 横向主操作区优先右对齐或两端分布，不做居中悬浮工具条
- 操作密集区域优先使用 8px/12px 节奏，而不是完全等距铺满

网格建议：

- 常规筛选区：2 到 5 列自适应栅格
- 仪表盘卡片：2 到 4 列
- 左右布局详情页：`320px / auto` 或 `360px / auto`

间距尺度建议：

- `4px`：超紧凑文本/小徽标微调
- `8px`：图标与文字、小按钮间距
- `12px`：表单项、小卡片内容、小型工具栏
- `16px`：标准区块内间距
- `20px`：页面主卡片内边距
- `24px`：页面外边距或区块大间距
- `32px`：模块级留白

圆角体系：

- `2px`：极小标签或内层细节，可选
- `4px`：默认组件圆角
- `8px`：仅用于少量较大浮层或图片容器，且要克制
- 禁止混用 4px、10px、14px、20px 这类无体系圆角

## 6. Depth & Elevation — 阴影与层级系统

层级应少而稳定：

- Level 0 页面底：`#F2F3F5`
- Level 1 主卡片/主容器：白底 + 浅边框
- Level 2 浮层/悬浮卡片：白底 + 轻阴影
- Level 3 Dialog / Drawer：白底 + 遮罩

阴影规则：

- 默认卡片可无阴影，仅靠边框分层
- 需要强调时用 `0 2px 12px rgba(0, 0, 0, 0.08)`
- 不使用厚重长阴影、彩色阴影、发光阴影
- 页面层级主要靠留白、边框、色面差，不靠强阴影堆叠

推荐层级 token：

- `z-0`: 普通内容
- `z-10`: 吸顶工具栏、固定页头
- `z-100`: Dropdown / Popover / Tooltip
- `z-200`: Drawer / Dialog mask
- `z-210`: Dialog / Drawer panel
- `z-300`: Notification / Tour

## 7. Do's and Don'ts — 设计最佳实践与禁忌

### Do

- 保持 Element Plus 默认观感
- 用真实业务字段名、真实按钮文案、真实状态流转
- 在列表页优先突出筛选、主操作、状态与表格
- 用统一的间距和对齐建立秩序
- 默认带 `演示模式` 开关，便于需求评审
- 需要图片时优先使用真实、可免费商用、风格统一的照片素材

### Don't

- 不要做成着陆页、官网、作品集风格
- 不要使用紫色渐变、玻璃态、霓虹、拟物、过强插画风
- 不要使用过大圆角、超粗阴影、超宽字距
- 不要混入多个设计体系的组件语义
- 不要让按钮、标签、卡片各自使用不同半径和边框规则
- 不要把空状态、禁用态、草稿态做得像错误态
- 不要加入无业务价值的动画、数字翻飞、组件漂浮感
- 不要把图标做成装饰主角，导致文字可读性下降
- 不要让布局在窄屏下靠缩放解决问题
- 不要使用带明显水印、强品牌 Logo、侵权风险高或人物背书风险高的图片

## 8. Responsive Behavior — 响应式断点与折叠策略

默认断点：

- `>= 1280px`：桌面宽屏，完整后台布局
- `1024px - 1279px`：标准桌面，筛选区可从 4 列降为 3 列
- `768px - 1023px`：平板，左右栏可折为上下布局
- `< 768px`：手机，筛选区单列，操作按钮换行或折叠

折叠策略：

- 列表页优先保留：标题、主操作、关键筛选、表格核心列
- 次级筛选可折叠到“更多筛选”
- 多按钮工具栏在窄屏下允许换行，不要压缩成不可点击的小按钮
- 表格过宽时优先横向滚动，不要强行把每列压窄到不可读
- 弹窗在小屏下降为近全屏宽度

触控约束：

- 手机和平板下主要可点击控件高度不低于 36px
- 演示模式批注不能遮挡主要操作区

响应式布局策略：

- 宽屏优先保证信息密度和对齐
- 中屏优先减少列数，不优先减少字号
- 小屏优先折叠筛选、改上下布局、保留核心动作
- 不通过整体缩放页面来“适配”手机

## 9. Agent Prompt Guide — AI 生成提示词指南

给代理的默认目标：

- 生成可直接在浏览器打开的单文件 HTML
- 一比一贴近 Element Plus 默认 Web 风格
- 适用于工厂/B2B/MES/审批/供应链后台
- 所有文案使用简体中文
- 默认包含 `演示模式`

推荐提示词模板：

```text
请基于 ele 规范生成一个单文件 HTML 原型页面。
页面类型：{列表页/详情页/表单页/弹窗页/排程页}
业务场景：{业务名称}
核心模块：{模块1}、{模块2}、{模块3}
要求：
1. 一比一贴近 Element Plus 默认样式与企业后台信息密度
2. 使用简体中文真实业务文案
3. 使用白底、浅灰页面底、4px 圆角、精确语义色
4. 包含 hover/focus/disabled/status 样式
5. 页面右上角内置演示模式开关，并对关键区域给出中文注释
6. 页面如需插图或场景图，优先使用 Pixabay、Unsplash、Pexels 的真实图片
7. 输出完整可直接打开的 HTML，不依赖外部框架
```

如果用户没有给足信息，优先补足这些内容再生成：

- 页面类型
- 主体对象，例如工单、供应商、排产单、采购单、质检单
- 关键状态
- 主操作
- 核心表格字段或表单字段

可复用短提示：

- “按 Element Plus 默认后台风格，不要做成营销站”
- “保持高保真企业管理界面，不要加入额外品牌化装饰”
- “状态色严格使用 success / warning / danger / info / primary 映射”
- “优先真实业务结构，其次才是视觉表现”
- “动效保持 0.2s 左右的轻量过渡，不做夸张动画”
- “图标统一使用克制的线性风格，服务导航与状态识别”
- “需要配图时使用真实商用友好图片，不要用低保真占位色块”

## Appendix — Core Component Recipes

### Motion & Interaction System

默认动效原则：

- 快：`0.2s` 为主，复杂场景不超过 `0.3s`
- 轻：以透明度、边框色、背景色、轻微位移为主
- 稳：使用标准 ease 或 ease-out，不使用弹跳、回弹、果冻效果
- 少：只有状态变化和层级切换才需要动效

推荐时长：

- Hover：`120ms` 到 `180ms`
- Focus：`180ms` 到 `220ms`
- 下拉/气泡出现：`180ms` 到 `240ms`
- Dialog / Drawer 出现：`220ms` 到 `280ms`
- Switch / Checkbox / Radio 状态切换：`150ms` 到 `220ms`

推荐缓动：

- 标准：`ease`
- 退出：`ease-in`
- 出现：`ease-out`

推荐动效属性：

- `opacity`
- `transform`
- `background-color`
- `border-color`
- `box-shadow`

避免事项：

- 避免大范围缩放
- 避免弹簧感与大位移动画
- 避免多个区域同时运动争抢注意力

### Iconography System

图标系统原则：

- 风格统一：线性、简洁、中性
- 尺寸统一：12px / 14px / 16px / 18px 四档优先
- 对齐统一：与文本基线或容器中心对齐
- 颜色统一：继承当前文本层级或语义色

图标使用场景：

- 导航：菜单、面包屑辅助、返回
- 操作：新增、编辑、删除、导出、筛选、刷新
- 状态：成功、警告、异常、信息
- 内容：附件、定位、时间、用户、部门

图标禁忌：

- 同一页混用填充风和线性风
- 用图标替代明确文字按钮
- 仅因“好看”堆很多装饰图标
- 将高饱和色赋给无状态意义图标

### Common Page Patterns

#### List Page

Recommended order:

1. Title + page-level primary CTA
2. Filter card
3. Toolbar with batch actions, tabs, count, export
4. Data table
5. Pagination

#### Detail Page

Recommended order:

1. Breadcrumb or back link
2. Title + status tag + top-right actions
3. Overview cards or description list
4. Tabbed content, timeline, records, or line items

#### Form Page

Recommended order:

1. Title
2. Form card sections grouped by business topic
3. Sticky or bottom action bar

#### Dashboard / Kanban / Scheduling

Keep Element Plus base styling, then scale the layout with cards, tabs, segmented areas, and light state colors. Do not drift into consumer-dashboard aesthetics.

### Demo Mode Pattern

Default behavior for review pages:

- Add a switch in the top-right corner labelled `演示模式`
- When on, add a dashed primary outline or tinted overlay to key regions
- Show small annotation chips such as `标题区`、`筛选区`、`主操作`、`数据表`、`状态标签`、`弹窗说明`
- Annotation style should be subtle, readable, and visually secondary

Keep implementation simple:

- CSS class toggle on `<body>`
- Tiny inline script for the switch

### HTML Authoring Skeleton

Use this structure as the baseline:

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>页面标题</title>
  <style>
    /* token variables */
    /* reset + base */
    /* layout */
    /* element-plus-like components */
    /* demo mode */
  </style>
</head>
<body>
  <div class="prototype-page">
    <header class="prototype-page__header"></header>
    <section class="prototype-page__filters"></section>
    <section class="prototype-page__content"></section>
  </div>
  <script>
    // demo mode toggle only when needed
  </script>
</body>
</html>
```

### What To Avoid

- 8px+ radii everywhere
- Big hero banners or consumer landing page layouts
- Gradient-heavy backgrounds
- Floating neon shadows
- Overusing icons or pills
- Oversized typography
- Dense dark mode unless explicitly requested

### Review Checklist

Check the output against this list:

- Does it look recognizably like Element Plus without Vue?
- Are all interactive states coherent?
- Is the spacing enterprise-grade and consistent?
- Is the Chinese copy specific to the business scenario?
- Does the page remain usable when opened directly as a local HTML file?

### Image Sourcing Rules

优先来源：

- Pixabay
- Unsplash
- Pexels

适用原则：

- 用于 HTML 原型展示时，优先选择可直接热链或可下载后本地引用的真实图片
- 图片内容应贴合工厂、制造、仓储、办公、产品、设备、物流、人员协作等 B2B 场景
- 同一页面避免混用过于不同的摄影风格

许可边界提醒：

- Pixabay：可免费使用与修改，但涉及可识别商标、Logo、品牌时，商业用途需额外谨慎；不可原样单独分发或售卖
- Unsplash：可免费用于商业和非商业用途，不需许可；不可将素材集合复制成相似或竞争服务，也不应原样售卖
- Pexels：照片和视频可免费使用与修改；不可暗示人物或品牌为产品背书，不可原样售卖或转分发到素材平台

实践建议：

- 如果页面是评审用静态原型，可优先选取稳定 CDN 图片链接
- 如果页面需要长期存档或离线演示，优先将图片下载到项目静态目录后再引用
- 如果图片主体含有人脸、车辆牌照、客户品牌、工厂铭牌、屏幕信息，需再判断是否可能引发误导或侵权风险
