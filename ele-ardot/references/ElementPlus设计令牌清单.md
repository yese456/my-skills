# Element Plus 设计令牌完整清单

来源文件：`Element Plus Design System for Figma UI Kit`  
读取日期：2026-07-28  
导出范围：当前 Figma 文件全部 **412** 个本地变量。数值为各模式下最终解析结果；语义变量的 Alias 来源也一并保留。

## Collection 概览

| Collection | 模式 | 变量数 | 角色 |
|---|---|---:|---|
| Theme | Light / Dark / Dark Alpha | 129 | 语义 Token：通过 Alias 连接原始值与组件用途 |
| Color | Mode 1 | 228 | 原始颜色与透明度色阶 |
| Number | Mode 1 | 30 | 原始数值基线 |
| Font | Win / Mac | 22 | 字体与排版基线 |
| Fixed words | Mode 1 | 3 | 固定字符串与布尔值 |

## 字段说明

- **模式值（解析后）**：变量在该模式下的最终值；颜色使用 HEX，带 Alpha 的颜色为 8 位 HEX。
- **Alias 来源**：仅语义变量显示，表示它引用的 Primitive Token；空值说明该变量本身就是原始值。
- **Scope**：Figma 变量可出现在的属性选择器范围。
- **Web 映射**：已写入 Figma 的 `WEB` Code Syntax；`—` 表示未配置。

## Theme（129 个）

| 名称 | 类型 | Scope | Web 映射 | 模式值（解析后） | Alias 来源 |
|---|---|---|---|---|---|
| `Text/Disabled` | COLOR | TEXT_FILL | `var(--el-text-color-disabled)` | Light=#C0C4CC；Dark=#6C6E72；Dark Alpha=#F0F5FF66 | Light=Light/Text/Disabled；Dark=Dark/Text/Disabled；Dark Alpha=DarkAlpha/Text/Disabled |
| `Icon/Disabled` | COLOR | SHAPE_FILL | `var(--el-icon-color-disabled)` | Light=#C0C4CC；Dark=#6C6E72；Dark Alpha=#F0F5FF66 | Light=Light/Text/Disabled；Dark=Dark/Text/Disabled；Dark Alpha=DarkAlpha/Text/Disabled |
| `Icon/Placeholder` | COLOR | SHAPE_FILL | `var(--el-icon-color-placeholder)` | Light=#A8ABB2；Dark=#8D9095；Dark Alpha=#F0F5FF8C | Light=Light/Text/Placeholder；Dark=Dark/Text/Placeholder；Dark Alpha=DarkAlpha/Text/Placeholder |
| `Icon/Secondary` | COLOR | SHAPE_FILL | `var(--el-icon-color-secondary)` | Light=#909399；Dark=#393A3C；Dark Alpha=#F0F5FFA6 | Light=Light/Text/Secondary；Dark=Dark/Info/Info-7；Dark Alpha=DarkAlpha/Text/Secondary |
| `Icon/Regular` | COLOR | SHAPE_FILL | `var(--el-icon-color-regular)` | Light=#606266；Dark=#CFD3DC；Dark Alpha=#F0F5FFD9 | Light=Light/Text/Regular；Dark=Dark/Text/Regular；Dark Alpha=DarkAlpha/Text/Regular |
| `Icon/Primary` | COLOR | SHAPE_FILL | `var(--el-icon-color-primary)` | Light=#303133；Dark=#E5EAF3；Dark Alpha=#F0F5FFF2 | Light=Light/Text/Primary；Dark=Dark/Text/Primary；Dark Alpha=DarkAlpha/Text/Primary |
| `Icon/Write` | COLOR | SHAPE_FILL | `var(--el-icon-color-write)` | Light=#FFFFFF；Dark=#FFFFFF；Dark Alpha=#FFFFFF | Light=White → White/100；Dark=White → White/100；Dark Alpha=White → White/100 |
| `Text/Placeholder` | COLOR | TEXT_FILL | `var(--el-text-color-placeholder)` | Light=#A8ABB2；Dark=#8D9095；Dark Alpha=#F0F5FF8C | Light=Light/Text/Placeholder；Dark=Dark/Text/Placeholder；Dark Alpha=DarkAlpha/Text/Placeholder |
| `Text/Secondary` | COLOR | TEXT_FILL | `var(--el-text-color-secondary)` | Light=#909399；Dark=#A3A6AD；Dark Alpha=#F0F5FFA6 | Light=Light/Text/Secondary；Dark=Dark/Text/Secondary；Dark Alpha=DarkAlpha/Text/Secondary |
| `Text/Regular` | COLOR | TEXT_FILL | `var(--el-text-color-regular)` | Light=#606266；Dark=#CFD3DC；Dark Alpha=#F0F5FFD9 | Light=Light/Text/Regular；Dark=Dark/Text/Regular；Dark Alpha=DarkAlpha/Text/Regular |
| `Text/Primary` | COLOR | TEXT_FILL | `var(--el-text-color-primary)` | Light=#303133；Dark=#E5EAF3；Dark Alpha=#F0F5FFF2 | Light=Light/Text/Primary；Dark=Dark/Text/Primary；Dark Alpha=DarkAlpha/Text/Primary |
| `Text/Write` | COLOR | TEXT_FILL | `var(--el-text-color-write)` | Light=#FFFFFF；Dark=#FFFFFF；Dark Alpha=#FFFFFF | Light=White → White/100；Dark=White → White/100；Dark Alpha=White → White/100 |
| `Fill/Blank` | COLOR | FRAME_FILL, SHAPE_FILL | `—` | Light=#FFFFFF；Dark=#00000000；Dark Alpha=#FAFCFF0F | Light=Light/Fill/Blank；Dark=Dark/Fill/Blank；Dark Alpha=DarkAlpha/Fill/Blank |
| `Fill/Extra Light` | COLOR | FRAME_FILL, SHAPE_FILL | `var(--el-fill-color-extra-light)` | Light=#FAFCFF；Dark=#191919；Dark Alpha=#FAFCFF0A | Light=Light/Fill/ExtraLight；Dark=Dark/Fill/ExtraLight；Dark Alpha=DarkAlpha/Fill/ExtraLight |
| `Fill/Lighter` | COLOR | FRAME_FILL, SHAPE_FILL | `var(--el-fill-color-lighter)` | Light=#FAFAFA；Dark=#1D1D1D；Dark Alpha=#FAFCFF0A | Light=Light/Fill/Lighter；Dark=Dark/Fill/Lighter；Dark Alpha=DarkAlpha/Fill/Lighter |
| `Fill/Light` | COLOR | FRAME_FILL, SHAPE_FILL | `var(--el-fill-color-light)` | Light=#F5F7FA；Dark=#262727；Dark Alpha=#FAFCFF14 | Light=Light/Fill/Light；Dark=Dark/Fill/Light；Dark Alpha=DarkAlpha/Fill/Light |
| `Fill/Base` | COLOR | FRAME_FILL, SHAPE_FILL | `var(--el-fill-color)` | Light=#F0F2F5；Dark=#303030；Dark Alpha=#FAFCFF1F | Light=Light/Fill/Base；Dark=Dark/Fill/Base；Dark Alpha=DarkAlpha/Fill/Base |
| `Fill/Dark` | COLOR | FRAME_FILL, SHAPE_FILL | `var(--el-fill-color-dark)` | Light=#EBEDF0；Dark=#39393A；Dark Alpha=#FAFCFF29 | Light=Light/Fill/Dark；Dark=Dark/Fill/Dark；Dark Alpha=DarkAlpha/Fill/Dark |
| `Fill/Darker` | COLOR | FRAME_FILL, SHAPE_FILL | `var(--el-fill-color-darker)` | Light=#E6E8EB；Dark=#424243；Dark Alpha=#FAFCFF33 | Light=Light/Fill/Darker；Dark=Dark/Fill/Darker；Dark Alpha=DarkAlpha/Fill/Darker |
| `Bg/Page` | COLOR | FRAME_FILL, SHAPE_FILL | `var(--el-bg-color-page)` | Light=#F2F3F5；Dark=#0A0A0A；Dark Alpha=#0A0A0A66 | Light=Light/Background/Page；Dark=Dark/Background/Page；Dark Alpha=DarkAlpha/Background/Page |
| `Bg/Base` | COLOR | FRAME_FILL, SHAPE_FILL | `var(--el-bg-color)` | Light=#FFFFFF；Dark=#141414；Dark Alpha=#141414 | Light=Light/Background/Base；Dark=Dark/Background/Base；Dark Alpha=DarkAlpha/Background/Base |
| `Bg/Overlay` | COLOR | FRAME_FILL, SHAPE_FILL | `var(--el-bg-color-overlay)` | Light=#FFFFFF；Dark=#1D1E1F；Dark Alpha=#1D1E1F | Light=Light/Background/Overlay；Dark=Dark/Background/Overlay；Dark Alpha=DarkAlpha/Background/Overlay |
| `Bg/Opposite` | COLOR | FRAME_FILL, SHAPE_FILL | `—` | Light=#FFFFFF00；Dark=#00000000；Dark Alpha=#00000000 | Light=Light/Background/Transparent；Dark=Dark/Background/Transparent；Dark Alpha=DarkAlpha/Background/Transparent |
| `Border/Darker` | COLOR | STROKE_COLOR | `var(--el-border-color-darker)` | Light=#CDD0D6；Dark=#636466；Dark Alpha=#F5F8FF59 | Light=Light/Border/Darker；Dark=Dark/Border/Darker；Dark Alpha=DarkAlpha/Border/Darker |
| `Border/Dark` | COLOR | STROKE_COLOR | `var(--el-border-color-dark)` | Light=#D4D7DE；Dark=#58585B；Dark Alpha=#F5F8FF4D | Light=Light/Border/Dark；Dark=Dark/Border/Dark；Dark Alpha=DarkAlpha/Border/Dark |
| `Border/Base` | COLOR | STROKE_COLOR | `var(--el-border-color)` | Light=#DCDFE6；Dark=#4C4D4F；Dark Alpha=#F5F8FF40 | Light=Light/Border/Base；Dark=Dark/Border/Base；Dark Alpha=DarkAlpha/Border/Base |
| `Border/Light` | COLOR | STROKE_COLOR | `var(--el-border-color-light)` | Light=#E4E7ED；Dark=#414243；Dark Alpha=#F5F8FF33 | Light=Light/Border/Light；Dark=Dark/Border/Light；Dark Alpha=DarkAlpha/Border/Light |
| `Border/Lighter` | COLOR | STROKE_COLOR | `var(--el-border-color-lighter)` | Light=#EBEEF5；Dark=#363637；Dark Alpha=#F5F8FF26 | Light=Light/Border/Lighter；Dark=Dark/Border/Lighter；Dark Alpha=DarkAlpha/Border/Lighter |
| `Border/Extra Light` | COLOR | STROKE_COLOR | `var(--el-border-color-extra-light)` | Light=#F2F5FC；Dark=#2B2B2C；Dark Alpha=#F5F8FF1A | Light=Light/Border/ExtraLight；Dark=Dark/Border/ExtraLight；Dark Alpha=DarkAlpha/Border/ExtraLight |
| `Border/0` | FLOAT | STROKE_FLOAT | `—` | Light=0；Dark=0；Dark Alpha=0 | Light=0；Dark=0；Dark Alpha=0 |
| `Border/1` | FLOAT | STROKE_FLOAT | `var(--el-border-width)` | Light=1；Dark=1；Dark Alpha=1 | Light=1；Dark=1；Dark Alpha=1 |
| `Border/2` | FLOAT | STROKE_FLOAT | `—` | Light=2；Dark=2；Dark Alpha=2 | Light=2；Dark=2；Dark Alpha=2 |
| `Primary/color-dark-2` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-primary-dark-2)` | Light=#337ECC；Dark=#66B1FF；Dark Alpha=#66B1FF | Light=Light/Primary/Primary-Dark-2；Dark=Dark/Primary/Primary-Dark-2；Dark Alpha=DarkAlpha/Primary/Primary-Dark-2 |
| `Success/color-dark-2` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-success-dark-2)` | Light=#529B2E；Dark=#85CE61；Dark Alpha=#7AC17A | Light=Light/Success/Success-Dark-2；Dark=Dark/Success/Success-Dark-2；Dark Alpha=DarkAlpha/Success/Success-Dark-2 |
| `Success/color` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-success)` | Light=#67C23A；Dark=#67C23A；Dark Alpha=#59B259 | Light=Light/Success/Success；Dark=Dark/Success/Success；Dark Alpha=DarkAlpha/Success/Success |
| `Success/color-3` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-success-3)` | Light=#95D475；Dark=#4E8E2F；Dark Alpha=#59B259B2 | Light=Light/Success/Success-3；Dark=Dark/Success/Success-3；Dark Alpha=DarkAlpha/Success/Success-3 |
| `Success/color-5` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-success-5)` | Light=#B3E09C；Dark=#3E6B27；Dark Alpha=#59B25980 | Light=Light/Success/Success-5；Dark=Dark/Success/Success-5；Dark Alpha=DarkAlpha/Success/Success-5 |
| `Success/color-7` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-success-7)` | Light=#D1EDC4；Dark=#2D481F；Dark Alpha=#59B2594D | Light=Light/Success/Success-7；Dark=Dark/Success/Success-7；Dark Alpha=DarkAlpha/Success/Success-7 |
| `Success/color-8` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-success-8)` | Light=#E1F3D8；Dark=#25371C；Dark Alpha=#59B25933 | Light=Light/Success/Success-8；Dark=Dark/Success/Success-8；Dark Alpha=DarkAlpha/Success/Success-8 |
| `Success/color-9` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-success-9)` | Light=#F0F9EB；Dark=#1C2518；Dark Alpha=#59B2591A | Light=Light/Success/Success-9；Dark=Dark/Success/Success-9；Dark Alpha=DarkAlpha/Success/Success-9 |
| `Primary/color` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-primary)` | Light=#409EFF；Dark=#409EFF；Dark Alpha=#409EFF | Light=Light/Primary/Primary；Dark=Dark/Primary/Primary；Dark Alpha=DarkAlpha/Primary/Primary |
| `Primary/color-3` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-primary-3)` | Light=#79BBFF；Dark=#3375B9；Dark Alpha=#409EFFB2 | Light=Light/Primary/Primary-3；Dark=Dark/Primary/Primary-3；Dark Alpha=DarkAlpha/Primary/Primary-3 |
| `Primary/color-5` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-primary-5)` | Light=#A0CFFF；Dark=#2A598A；Dark Alpha=#409EFF80 | Light=Light/Primary/Primary-5；Dark=Dark/Primary/Primary-5；Dark Alpha=DarkAlpha/Primary/Primary-5 |
| `Primary/color-7` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-primary-7)` | Light=#C6E2FF；Dark=#213D5B；Dark Alpha=#409EFF4D | Light=Light/Primary/Primary-7；Dark=Dark/Primary/Primary-7；Dark Alpha=DarkAlpha/Primary/Primary-7 |
| `Primary/color-8` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-primary-8)` | Light=#D9ECFF；Dark=#1D3043；Dark Alpha=#409EFF33 | Light=Light/Primary/Primary-8；Dark=Dark/Primary/Primary-8；Dark Alpha=DarkAlpha/Primary/Primary-8 |
| `Primary/color-9` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-primary-9)` | Light=#ECF5FF；Dark=#18222C；Dark Alpha=#409EFF1A | Light=Light/Primary/Primary-9；Dark=Dark/Primary/Primary-9；Dark Alpha=DarkAlpha/Primary/Primary-9 |
| `Warning/color-dark-2` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-warning-dark-2)` | Light=#B88230；Dark=#EBB563；Dark Alpha=#DEB578 | Light=Light/Warning/Warning-Dark-2；Dark=Dark/Warning/Warning-Dark-2；Dark Alpha=DarkAlpha/Warning/Warning-Dark-2 |
| `Warning/color` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-warning)` | Light=#E6A23C；Dark=#E6A23C；Dark Alpha=#D6A356 | Light=Light/Warning/Warning；Dark=Dark/Warning/Warning；Dark Alpha=DarkAlpha/Warning/Warning |
| `Error/color-dark-2` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-error-dark-2)` | Light=#C45656；Dark=#F78989；Dark Alpha=#D67E7E | Light=Light/Error/Error-Dark-2；Dark=Dark/Error/Error-Dark-2；Dark Alpha=DarkAlpha/Error/Error-Dark-2 |
| `Error/color` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-error)` | Light=#F56C6C；Dark=#F56C6C；Dark Alpha=#CC5E5E | Light=Light/Error/Error；Dark=Dark/Error/Error；Dark Alpha=DarkAlpha/Error/Error |
| `Error/color-3` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-error-3)` | Light=#F89898；Dark=#B25252；Dark Alpha=#CC5E5EB2 | Light=Light/Error/Error-3；Dark=Dark/Error/Error-3；Dark Alpha=DarkAlpha/Error/Error-3 |
| `Error/color-5` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-error-5)` | Light=#FAB5B5；Dark=#854040；Dark Alpha=#CC5E5E80 | Light=Light/Error/Error-5；Dark=Dark/Error/Error-5；Dark Alpha=DarkAlpha/Error/Error-5 |
| `Error/color-7` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-error-7)` | Light=#FCD3D3；Dark=#582E2E；Dark Alpha=#CC5E5E4D | Light=Light/Error/Error-7；Dark=Dark/Error/Error-7；Dark Alpha=DarkAlpha/Error/Error-7 |
| `Error/color-8` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-error-8)` | Light=#FDE2E2；Dark=#412626；Dark Alpha=#CC5E5E33 | Light=Light/Error/Error-8；Dark=Dark/Error/Error-8；Dark Alpha=DarkAlpha/Error/Error-8 |
| `Error/color-9` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-error-9)` | Light=#FEF0F0；Dark=#2B1D1D；Dark Alpha=#CC5E5E1A | Light=Light/Error/Error-9；Dark=Dark/Error/Error-9；Dark Alpha=DarkAlpha/Error/Error-9 |
| `Warning/color-3` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-warning-3)` | Light=#EEBE77；Dark=#A77730；Dark Alpha=#D6A356B2 | Light=Light/Warning/Warning-3；Dark=Dark/Warning/Warning-3；Dark Alpha=DarkAlpha/Warning/Warning-3 |
| `Warning/color-5` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-warning-5)` | Light=#F2D09D；Dark=#7D5B28；Dark Alpha=#D6A35680 | Light=Light/Warning/Warning-5；Dark=Dark/Warning/Warning-5；Dark Alpha=DarkAlpha/Warning/Warning-5 |
| `Warning/color-7` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-warning-7)` | Light=#F8E3C5；Dark=#533F20；Dark Alpha=#D6A3564D | Light=Light/Warning/Warning-7；Dark=Dark/Warning/Warning-7；Dark Alpha=DarkAlpha/Warning/Warning-7 |
| `Warning/color-8` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-warning-8)` | Light=#FAECD8；Dark=#3E301C；Dark Alpha=#D6A35633 | Light=Light/Warning/Warning-8；Dark=Dark/Warning/Warning-8；Dark Alpha=DarkAlpha/Warning/Warning-8 |
| `Warning/color-9` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-warning-9)` | Light=#FCF6EC；Dark=#292218；Dark Alpha=#D6A3561A | Light=Light/Warning/Warning-9；Dark=Dark/Warning/Warning-9；Dark Alpha=DarkAlpha/Warning/Warning-9 |
| `Info/color-dark-2` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-info-dark-2)` | Light=#73767A；Dark=#A6A9AD；Dark Alpha=#808185 | Light=Light/Info/Info-Dark-2；Dark=Dark/Info/Info-Dark-2；Dark Alpha=DarkAlpha/Info/Info-Dark-2 |
| `Info/color` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-info)` | Light=#909399；Dark=#909399；Dark Alpha=#606266 | Light=Light/Info/Info；Dark=Dark/Info/Info；Dark Alpha=DarkAlpha/Info/Info |
| `Info/color-3` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-info-3)` | Light=#B1B3B8；Dark=#6B6D71；Dark Alpha=#606266B2 | Light=Light/Info/Info-3；Dark=Dark/Info/Info-3；Dark Alpha=DarkAlpha/Info/Info-3 |
| `Info/color-5` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-info-5)` | Light=#C7C9CC；Dark=#525457；Dark Alpha=#60626680 | Light=Light/Info/Info-5；Dark=Dark/Info/Info-5；Dark Alpha=DarkAlpha/Info/Info-5 |
| `Info/color-7` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-info-7)` | Light=#DEDFE0；Dark=#393A3C；Dark Alpha=#6062664D | Light=Light/Info/Info-7；Dark=Dark/Info/Info-7；Dark Alpha=DarkAlpha/Info/Info-7 |
| `Info/color-8` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-info-8)` | Light=#E9E9EB；Dark=#2D2D2F；Dark Alpha=#60626633 | Light=Light/Info/Info-8；Dark=Dark/Info/Info-8；Dark Alpha=DarkAlpha/Info/Info-8 |
| `Info/color-9` | COLOR | ALL_FILLS, STROKE_COLOR | `var(--el-color-info-9)` | Light=#F4F4F5；Dark=#202121；Dark Alpha=#6062661A | Light=Light/Info/Info-9；Dark=Dark/Info/Info-9；Dark Alpha=DarkAlpha/Info/Info-9 |
| `Mark/Base` | COLOR | FRAME_FILL, SHAPE_FILL | `var(--el-mask-color)` | Light=#FFFFFFE5；Dark=#000000CC；Dark Alpha=#000000CC | Light=Light/Mask/Base；Dark=Dark/Mask/Base；Dark Alpha=DarkAlpha/Mask/Base |
| `Mark/Extra Light` | COLOR | FRAME_FILL, SHAPE_FILL | `var(--el-mask-color-extra-light)` | Light=#FFFFFF4D；Dark=#0000004D；Dark Alpha=#0000004D | Light=Light/Mask/ExtraLight；Dark=Dark/Mask/ExtraLight；Dark Alpha=DarkAlpha/Mask/ExtraLight |
| `Overlay/Base` | COLOR | FRAME_FILL, SHAPE_FILL | `var(--el-overlay-color)` | Light=#000000CC；Dark=#000000CC；Dark Alpha=#000000CC | Light=Light/Overlay/Base；Dark=Dark/Overlay/Base；Dark Alpha=DarkAlpha/Overlay/Base |
| `Overlay/Light` | COLOR | FRAME_FILL, SHAPE_FILL | `var(--el-overlay-color-light)` | Light=#000000B2；Dark=#000000B2；Dark Alpha=#000000B2 | Light=Light/Overlay/Light；Dark=Dark/Overlay/Light；Dark Alpha=DarkAlpha/Overlay/Light |
| `Overlay/Lighter` | COLOR | FRAME_FILL, SHAPE_FILL | `var(--el-overlay-color-lighter)` | Light=#00000080；Dark=#00000080；Dark Alpha=#00000080 | Light=Light/Overlay/Lighter；Dark=Dark/Overlay/Lighter；Dark Alpha=DarkAlpha/Overlay/Lighter |
| `Disabled/Border` | COLOR | STROKE_COLOR | `var(--el-disabled-border-color)` | Light=#E4E7ED；Dark=#414243；Dark Alpha=#F5F8FF33 | Light=Border/Light → Light/Border/Light；Dark=Border/Light → Dark/Border/Light；Dark Alpha=Border/Light → DarkAlpha/Border/Light |
| `Disabled/Bg` | COLOR | FRAME_FILL, SHAPE_FILL | `var(--el-disabled-bg-color)` | Light=#F5F7FA；Dark=#262727；Dark Alpha=#FAFCFF14 | Light=Fill/Light → Light/Fill/Light；Dark=Fill/Light → Dark/Fill/Light；Dark Alpha=Fill/Light → DarkAlpha/Fill/Light |
| `Disabled/Text` | COLOR | TEXT_FILL | `var(--el-disabled-text-color)` | Light=#C0C4CC；Dark=#6C6E72；Dark Alpha=#F0F5FF66 | Light=Text/Disabled → Light/Text/Disabled；Dark=Text/Disabled → Dark/Text/Disabled；Dark Alpha=Text/Disabled → DarkAlpha/Text/Disabled |
| `White` | COLOR | ALL_FILLS, STROKE_COLOR, EFFECT_COLOR | `--el-color-white` | Light=#FFFFFF；Dark=#FFFFFF；Dark Alpha=#FFFFFF | Light=White/100；Dark=White/100；Dark Alpha=White/100 |
| `Black` | COLOR | ALL_FILLS, STROKE_COLOR, EFFECT_COLOR | `--el-color-black` | Light=#000000；Dark=#000000；Dark Alpha=#000000 | Light=Black/100；Dark=Black/100；Dark Alpha=Black/100 |
| `Radius/Circle` | FLOAT | CORNER_RADIUS | `var(--el-border-radius-ciecle)` | Light=9999；Dark=9999；Dark Alpha=9999 | Light=Full；Dark=Full；Dark Alpha=Full |
| `Radius/Round` | FLOAT | CORNER_RADIUS | `var(--el-border-radius-round)` | Light=20；Dark=20；Dark Alpha=20 | Light=20；Dark=20；Dark Alpha=20 |
| `Radius/Base` | FLOAT | CORNER_RADIUS | `var(--el-border-radius-base)` | Light=4；Dark=4；Dark Alpha=4 | Light=4；Dark=4；Dark Alpha=4 |
| `Radius/Small` | FLOAT | CORNER_RADIUS | `var(--el-border-radius-small)` | Light=2；Dark=2；Dark Alpha=2 | Light=2；Dark=2；Dark Alpha=2 |
| `Radius/None` | FLOAT | CORNER_RADIUS | `var(--el-border-radius-none)` | Light=0；Dark=0；Dark Alpha=0 | Light=0；Dark=0；Dark Alpha=0 |
| `Size/Icon/8` | FLOAT | WIDTH_HEIGHT | `var(--el-size-icon-8)` | Light=8；Dark=8；Dark Alpha=8 | Light=8；Dark=8；Dark Alpha=8 |
| `Size/Icon/10` | FLOAT | WIDTH_HEIGHT | `var(--el-size-icon-10)` | Light=10；Dark=10；Dark Alpha=10 | Light=10；Dark=10；Dark Alpha=10 |
| `Size/Button/Small` | FLOAT | WIDTH_HEIGHT | `—` | Light=24；Dark=24；Dark Alpha=24 | Light=24；Dark=24；Dark Alpha=24 |
| `Size/Input/Small` | FLOAT | WIDTH_HEIGHT | `—` | Light=24；Dark=24；Dark Alpha=24 | Light=24；Dark=24；Dark Alpha=24 |
| `Size/Icon/12` | FLOAT | WIDTH_HEIGHT | `var(--el-size-icon-12)` | Light=12；Dark=12；Dark Alpha=12 | Light=12；Dark=12；Dark Alpha=12 |
| `Size/Icon/14` | FLOAT | WIDTH_HEIGHT | `var(--el-size-icon-14)` | Light=14；Dark=14；Dark Alpha=14 | Light=14；Dark=14；Dark Alpha=14 |
| `Size/Button/Default` | FLOAT | WIDTH_HEIGHT | `—` | Light=32；Dark=32；Dark Alpha=32 | Light=32；Dark=32；Dark Alpha=32 |
| `Size/Input/Default` | FLOAT | WIDTH_HEIGHT | `—` | Light=32；Dark=32；Dark Alpha=32 | Light=32；Dark=32；Dark Alpha=32 |
| `Size/Icon/16` | FLOAT | WIDTH_HEIGHT | `var(--el-size-icon-16)` | Light=16；Dark=16；Dark Alpha=16 | Light=16；Dark=16；Dark Alpha=16 |
| `Size/Icon/18` | FLOAT | WIDTH_HEIGHT | `var(--el-size-icon-18)` | Light=18；Dark=18；Dark Alpha=18 | Light=18；Dark=18；Dark Alpha=18 |
| `Size/Button/Large` | FLOAT | WIDTH_HEIGHT | `—` | Light=40；Dark=40；Dark Alpha=40 | Light=40；Dark=40；Dark Alpha=40 |
| `Size/Input/Large` | FLOAT | WIDTH_HEIGHT | `—` | Light=40；Dark=40；Dark Alpha=40 | Light=40；Dark=40；Dark Alpha=40 |
| `Size/Icon/20` | FLOAT | WIDTH_HEIGHT | `var(--el-size-icon-20)` | Light=20；Dark=20；Dark Alpha=20 | Light=20；Dark=20；Dark Alpha=20 |
| `Size/Icon/24` | FLOAT | WIDTH_HEIGHT | `var(--el-size-icon-24)` | Light=24；Dark=24；Dark Alpha=24 | Light=24；Dark=24；Dark Alpha=24 |
| `Size/Icon/28` | FLOAT | WIDTH_HEIGHT | `var(--el-size-icon-28)` | Light=28；Dark=28；Dark Alpha=28 | Light=28；Dark=28；Dark Alpha=28 |
| `Size/Icon/32` | FLOAT | WIDTH_HEIGHT | `var(--el-size-icon-32)` | Light=32；Dark=32；Dark Alpha=32 | Light=32；Dark=32；Dark Alpha=32 |
| `Size/Icon/48` | FLOAT | WIDTH_HEIGHT | `var(--el-size-icon-48)` | Light=48；Dark=48；Dark Alpha=48 | Light=48；Dark=48；Dark Alpha=48 |
| `Size/Icon/64` | FLOAT | WIDTH_HEIGHT | `var(--el-size-icon-64)` | Light=64；Dark=64；Dark Alpha=64 | Light=64；Dark=64；Dark Alpha=64 |
| `Size/Icon/104` | FLOAT | WIDTH_HEIGHT | `var(--el-size-icon-104)` | Light=104；Dark=104；Dark Alpha=104 | Light=104；Dark=104；Dark Alpha=104 |
| `Size/Icon/128` | FLOAT | WIDTH_HEIGHT | `var(--el-size-icon-128)` | Light=128；Dark=128；Dark Alpha=128 | Light=128；Dark=128；Dark Alpha=128 |
| `Space/0` | FLOAT | GAP | `—` | Light=0；Dark=0；Dark Alpha=0 | Light=0；Dark=0；Dark Alpha=0 |
| `Space/2` | FLOAT | GAP | `—` | Light=2；Dark=2；Dark Alpha=2 | Light=2；Dark=2；Dark Alpha=2 |
| `Space/4` | FLOAT | GAP | `—` | Light=4；Dark=4；Dark Alpha=4 | Light=4；Dark=4；Dark Alpha=4 |
| `Space/6` | FLOAT | GAP | `—` | Light=6；Dark=6；Dark Alpha=6 | Light=6；Dark=6；Dark Alpha=6 |
| `Space/Small-8` | FLOAT | GAP | `—` | Light=8；Dark=8；Dark Alpha=8 | Light=8；Dark=8；Dark Alpha=8 |
| `Space/Default-12` | FLOAT | GAP | `—` | Light=12；Dark=12；Dark Alpha=12 | Light=12；Dark=12；Dark Alpha=12 |
| `Space/Large-16` | FLOAT | GAP | `—` | Light=16；Dark=16；Dark Alpha=16 | Light=16；Dark=16；Dark Alpha=16 |
| `Space/20` | FLOAT | GAP | `—` | Light=20；Dark=20；Dark Alpha=20 | Light=20；Dark=20；Dark Alpha=20 |
| `Space/24` | FLOAT | GAP | `—` | Light=24；Dark=24；Dark Alpha=24 | Light=24；Dark=24；Dark Alpha=24 |
| `Space/28` | FLOAT | GAP | `—` | Light=28；Dark=28；Dark Alpha=28 | Light=28；Dark=28；Dark Alpha=28 |
| `Space/32` | FLOAT | GAP | `—` | Light=32；Dark=32；Dark Alpha=32 | Light=32；Dark=32；Dark Alpha=32 |
| `Space/36` | FLOAT | GAP | `—` | Light=36；Dark=36；Dark Alpha=36 | Light=36；Dark=36；Dark Alpha=36 |
| `Space/40` | FLOAT | GAP | `—` | Light=40；Dark=40；Dark Alpha=40 | Light=40；Dark=40；Dark Alpha=40 |
| `Shadow/4` | COLOR | EFFECT_COLOR | `—` | Light=#0000000A；Dark=#0000001F；Dark Alpha=#0000001F | Light=Black/4；Dark=Black/12；Dark Alpha=Black/12 |
| `Shadow/8` | COLOR | EFFECT_COLOR | `—` | Light=#00000014；Dark=#00000040；Dark Alpha=#00000040 | Light=Black/8；Dark=Black/25；Dark Alpha=Black/25 |
| `Shadow/12` | COLOR | EFFECT_COLOR | `—` | Light=#0000001F；Dark=#0000005C；Dark Alpha=#0000005C | Light=Black/12；Dark=Black/36；Dark Alpha=Black/36 |
| `Shadow/16` | COLOR | EFFECT_COLOR | `—` | Light=#00000029；Dark=#00000073；Dark Alpha=#00000073 | Light=Black/16；Dark=Black/45；Dark Alpha=Black/45 |
| `Shadow/Num/-8` | FLOAT | EFFECT_FLOAT | `—` | Light=-8；Dark=-8；Dark Alpha=-8 | Light=-8；Dark=-8；Dark Alpha=-8 |
| `Shadow/Num/0` | FLOAT | EFFECT_FLOAT | `—` | Light=0；Dark=0；Dark Alpha=0 | Light=0；Dark=0；Dark Alpha=0 |
| `Shadow/Num/4` | FLOAT | EFFECT_FLOAT | `—` | Light=4；Dark=4；Dark Alpha=4 | Light=4；Dark=4；Dark Alpha=4 |
| `Shadow/Num/6` | FLOAT | EFFECT_FLOAT | `—` | Light=6；Dark=6；Dark Alpha=6 | Light=6；Dark=6；Dark Alpha=6 |
| `Shadow/Num/8` | FLOAT | EFFECT_FLOAT | `—` | Light=8；Dark=8；Dark Alpha=8 | Light=8；Dark=8；Dark Alpha=8 |
| `Shadow/Num/12` | FLOAT | EFFECT_FLOAT | `—` | Light=12；Dark=12；Dark Alpha=12 | Light=12；Dark=12；Dark Alpha=12 |
| `Shadow/Num/16` | FLOAT | EFFECT_FLOAT | `—` | Light=16；Dark=16；Dark Alpha=16 | Light=16；Dark=16；Dark Alpha=16 |
| `Shadow/Num/20` | FLOAT | EFFECT_FLOAT | `—` | Light=20；Dark=20；Dark Alpha=20 | Light=20；Dark=20；Dark Alpha=20 |
| `Shadow/Num/32` | FLOAT | EFFECT_FLOAT | `—` | Light=32；Dark=32；Dark Alpha=32 | Light=32；Dark=32；Dark Alpha=32 |
| `Shadow/Num/48` | FLOAT | EFFECT_FLOAT | `—` | Light=48；Dark=48；Dark Alpha=48 | Light=48；Dark=48；Dark Alpha=48 |

## Color（228 个）

| 名称 | 类型 | Scope | Web 映射 | 模式值（解析后） | Alias 来源 |
|---|---|---|---|---|---|
| `Light/Primary/Primary-8` | COLOR | TEXT_FILL | `light-primary-8` | Mode 1=#D9ECFF | — |
| `Light/Primary/Primary-7` | COLOR | — | `light-primary-7` | Mode 1=#C6E2FF | — |
| `Light/Primary/Primary-5` | COLOR | — | `—` | Mode 1=#A0CFFF | — |
| `Light/Primary/Primary-3` | COLOR | — | `—` | Mode 1=#79BBFF | — |
| `Light/Primary/Primary` | COLOR | — | `—` | Mode 1=#409EFF | — |
| `Light/Primary/Primary-Dark-2` | COLOR | — | `—` | Mode 1=#337ECC | — |
| `Light/Primary/Primary-9` | COLOR | — | `—` | Mode 1=#ECF5FF | — |
| `Light/Success/Success-9` | COLOR | — | `—` | Mode 1=#F0F9EB | — |
| `Light/Success/Success-8` | COLOR | — | `—` | Mode 1=#E1F3D8 | — |
| `Light/Success/Success-7` | COLOR | — | `—` | Mode 1=#D1EDC4 | — |
| `Light/Success/Success-5` | COLOR | — | `—` | Mode 1=#B3E09C | — |
| `Light/Success/Success-3` | COLOR | — | `—` | Mode 1=#95D475 | — |
| `Light/Success/Success` | COLOR | — | `—` | Mode 1=#67C23A | — |
| `Light/Success/Success-Dark-2` | COLOR | — | `—` | Mode 1=#529B2E | — |
| `Light/Warning/Warning-9` | COLOR | — | `—` | Mode 1=#FCF6EC | — |
| `Light/Warning/Warning-8` | COLOR | — | `—` | Mode 1=#FAECD8 | — |
| `Light/Warning/Warning-7` | COLOR | — | `—` | Mode 1=#F8E3C5 | — |
| `Light/Warning/Warning-5` | COLOR | — | `—` | Mode 1=#F2D09D | — |
| `Light/Warning/Warning-3` | COLOR | — | `—` | Mode 1=#EEBE77 | — |
| `Light/Warning/Warning` | COLOR | — | `—` | Mode 1=#E6A23C | — |
| `Light/Warning/Warning-Dark-2` | COLOR | — | `—` | Mode 1=#B88230 | — |
| `Light/Error/Error-9` | COLOR | — | `—` | Mode 1=#FEF0F0 | — |
| `Light/Error/Error-8` | COLOR | — | `—` | Mode 1=#FDE2E2 | — |
| `Light/Error/Error-7` | COLOR | — | `—` | Mode 1=#FCD3D3 | — |
| `Light/Error/Error-5` | COLOR | — | `—` | Mode 1=#FAB5B5 | — |
| `Light/Error/Error-3` | COLOR | — | `—` | Mode 1=#F89898 | — |
| `Light/Error/Error` | COLOR | — | `—` | Mode 1=#F56C6C | — |
| `Light/Error/Error-Dark-2` | COLOR | — | `—` | Mode 1=#C45656 | — |
| `Light/Info/Info-9` | COLOR | — | `—` | Mode 1=#F4F4F5 | — |
| `Light/Info/Info-8` | COLOR | — | `—` | Mode 1=#E9E9EB | — |
| `Light/Info/Info-7` | COLOR | — | `—` | Mode 1=#DEDFE0 | — |
| `Light/Info/Info-5` | COLOR | — | `—` | Mode 1=#C7C9CC | — |
| `Light/Info/Info-3` | COLOR | — | `—` | Mode 1=#B1B3B8 | — |
| `Light/Info/Info` | COLOR | — | `—` | Mode 1=#909399 | — |
| `Light/Info/Info-Dark-2` | COLOR | — | `—` | Mode 1=#73767A | — |
| `Light/Text/Disabled` | COLOR | — | `—` | Mode 1=#C0C4CC | — |
| `Light/Text/Placeholder` | COLOR | — | `—` | Mode 1=#A8ABB2 | — |
| `Light/Text/Secondary` | COLOR | — | `—` | Mode 1=#909399 | — |
| `Light/Text/Regular` | COLOR | — | `—` | Mode 1=#606266 | — |
| `Light/Text/Primary` | COLOR | — | `—` | Mode 1=#303133 | — |
| `Light/Fill/Blank` | COLOR | — | `—` | Mode 1=#FFFFFF | — |
| `Light/Fill/ExtraLight` | COLOR | — | `—` | Mode 1=#FAFCFF | — |
| `Light/Fill/Lighter` | COLOR | — | `—` | Mode 1=#FAFAFA | — |
| `Light/Fill/Light` | COLOR | — | `—` | Mode 1=#F5F7FA | — |
| `Light/Fill/Base` | COLOR | — | `—` | Mode 1=#F0F2F5 | — |
| `Light/Fill/Dark` | COLOR | — | `—` | Mode 1=#EBEDF0 | — |
| `Light/Fill/Darker` | COLOR | — | `—` | Mode 1=#E6E8EB | — |
| `Light/Border/ExtraLight` | COLOR | — | `—` | Mode 1=#F2F5FC | — |
| `Light/Border/Lighter` | COLOR | — | `—` | Mode 1=#EBEEF5 | — |
| `Light/Border/Light` | COLOR | — | `—` | Mode 1=#E4E7ED | — |
| `Light/Border/Base` | COLOR | — | `—` | Mode 1=#DCDFE6 | — |
| `Light/Border/Dark` | COLOR | — | `—` | Mode 1=#D4D7DE | — |
| `Light/Border/Darker` | COLOR | — | `—` | Mode 1=#CDD0D6 | — |
| `Light/Background/Transparent` | COLOR | — | `—` | Mode 1=#FFFFFF00 | — |
| `Light/Background/Overlay` | COLOR | — | `—` | Mode 1=#FFFFFF | — |
| `Light/Background/Base` | COLOR | — | `—` | Mode 1=#FFFFFF | — |
| `Light/Background/Page` | COLOR | — | `—` | Mode 1=#F2F3F5 | — |
| `Light/Mask/ExtraLight` | COLOR | — | `—` | Mode 1=#FFFFFF4D | — |
| `Light/Mask/Base` | COLOR | — | `—` | Mode 1=#FFFFFFE5 | — |
| `Light/Overlay/Lighter` | COLOR | — | `—` | Mode 1=#00000080 | — |
| `Light/Overlay/Light` | COLOR | — | `—` | Mode 1=#000000B2 | — |
| `Light/Overlay/Base` | COLOR | — | `—` | Mode 1=#000000CC | — |
| `Dark/Primary/Primary-9` | COLOR | — | `—` | Mode 1=#18222C | — |
| `Dark/Primary/Primary-8` | COLOR | — | `—` | Mode 1=#1D3043 | — |
| `Dark/Primary/Primary-7` | COLOR | — | `—` | Mode 1=#213D5B | — |
| `Dark/Primary/Primary-5` | COLOR | — | `—` | Mode 1=#2A598A | — |
| `Dark/Primary/Primary-3` | COLOR | — | `—` | Mode 1=#3375B9 | — |
| `Dark/Primary/Primary` | COLOR | — | `—` | Mode 1=#409EFF | — |
| `Dark/Primary/Primary-Dark-2` | COLOR | — | `—` | Mode 1=#66B1FF | — |
| `Dark/Success/Success-9` | COLOR | — | `—` | Mode 1=#1C2518 | — |
| `Dark/Success/Success-8` | COLOR | — | `—` | Mode 1=#25371C | — |
| `Dark/Success/Success-7` | COLOR | — | `—` | Mode 1=#2D481F | — |
| `Dark/Success/Success-5` | COLOR | — | `—` | Mode 1=#3E6B27 | — |
| `Dark/Success/Success-3` | COLOR | — | `—` | Mode 1=#4E8E2F | — |
| `Dark/Success/Success` | COLOR | — | `—` | Mode 1=#67C23A | — |
| `Dark/Success/Success-Dark-2` | COLOR | — | `—` | Mode 1=#85CE61 | — |
| `Dark/Warning/Warning-9` | COLOR | — | `—` | Mode 1=#292218 | — |
| `Dark/Warning/Warning-8` | COLOR | — | `—` | Mode 1=#3E301C | — |
| `Dark/Warning/Warning-7` | COLOR | — | `—` | Mode 1=#533F20 | — |
| `Dark/Warning/Warning-5` | COLOR | — | `—` | Mode 1=#7D5B28 | — |
| `Dark/Warning/Warning-3` | COLOR | — | `—` | Mode 1=#A77730 | — |
| `Dark/Warning/Warning` | COLOR | — | `—` | Mode 1=#E6A23C | — |
| `Dark/Warning/Warning-Dark-2` | COLOR | — | `—` | Mode 1=#EBB563 | — |
| `Dark/Error/Error-9` | COLOR | — | `—` | Mode 1=#2B1D1D | — |
| `Dark/Error/Error-8` | COLOR | — | `—` | Mode 1=#412626 | — |
| `Dark/Error/Error-7` | COLOR | — | `—` | Mode 1=#582E2E | — |
| `Dark/Error/Error-5` | COLOR | — | `—` | Mode 1=#854040 | — |
| `Dark/Error/Error-3` | COLOR | — | `—` | Mode 1=#B25252 | — |
| `Dark/Error/Error` | COLOR | — | `—` | Mode 1=#F56C6C | — |
| `Dark/Error/Error-Dark-2` | COLOR | — | `—` | Mode 1=#F78989 | — |
| `Dark/Info/Info-9` | COLOR | — | `—` | Mode 1=#202121 | — |
| `Dark/Info/Info-8` | COLOR | — | `—` | Mode 1=#2D2D2F | — |
| `Dark/Info/Info-7` | COLOR | — | `—` | Mode 1=#393A3C | — |
| `Dark/Info/Info-5` | COLOR | — | `—` | Mode 1=#525457 | — |
| `Dark/Info/Info-3` | COLOR | — | `—` | Mode 1=#6B6D71 | — |
| `Dark/Info/Info` | COLOR | — | `—` | Mode 1=#909399 | — |
| `Dark/Info/Info-Dark-2` | COLOR | — | `—` | Mode 1=#A6A9AD | — |
| `Dark/Text/Disabled` | COLOR | — | `—` | Mode 1=#6C6E72 | — |
| `Dark/Text/Placeholder` | COLOR | — | `—` | Mode 1=#8D9095 | — |
| `Dark/Text/Secondary` | COLOR | — | `—` | Mode 1=#A3A6AD | — |
| `Dark/Text/Regular` | COLOR | — | `—` | Mode 1=#CFD3DC | — |
| `Dark/Text/Primary` | COLOR | — | `—` | Mode 1=#E5EAF3 | — |
| `Dark/Fill/Blank` | COLOR | — | `—` | Mode 1=#00000000 | — |
| `Dark/Fill/ExtraLight` | COLOR | — | `—` | Mode 1=#191919 | — |
| `Dark/Fill/Lighter` | COLOR | — | `—` | Mode 1=#1D1D1D | — |
| `Dark/Fill/Light` | COLOR | — | `—` | Mode 1=#262727 | — |
| `Dark/Fill/Base` | COLOR | — | `—` | Mode 1=#303030 | — |
| `Dark/Fill/Dark` | COLOR | — | `—` | Mode 1=#39393A | — |
| `Dark/Fill/Darker` | COLOR | — | `—` | Mode 1=#424243 | — |
| `Dark/Border/ExtraLight` | COLOR | — | `—` | Mode 1=#2B2B2C | — |
| `Dark/Border/Lighter` | COLOR | — | `—` | Mode 1=#363637 | — |
| `Dark/Border/Light` | COLOR | — | `—` | Mode 1=#414243 | — |
| `Dark/Border/Base` | COLOR | — | `—` | Mode 1=#4C4D4F | — |
| `Dark/Border/Dark` | COLOR | — | `—` | Mode 1=#58585B | — |
| `Dark/Border/Darker` | COLOR | — | `—` | Mode 1=#636466 | — |
| `Dark/Background/Transparent` | COLOR | — | `—` | Mode 1=#00000000 | — |
| `Dark/Background/Overlay` | COLOR | — | `—` | Mode 1=#1D1E1F | — |
| `Dark/Background/Base` | COLOR | — | `—` | Mode 1=#141414 | — |
| `Dark/Background/Page` | COLOR | — | `—` | Mode 1=#0A0A0A | — |
| `Dark/Mask/ExtraLight` | COLOR | — | `—` | Mode 1=#0000004D | — |
| `Dark/Mask/Base` | COLOR | — | `—` | Mode 1=#000000CC | — |
| `Dark/Overlay/Lighter` | COLOR | — | `—` | Mode 1=#00000080 | — |
| `Dark/Overlay/Light` | COLOR | — | `—` | Mode 1=#000000B2 | — |
| `Dark/Overlay/Base` | COLOR | — | `—` | Mode 1=#000000CC | — |
| `DarkAlpha/Primary/Primary-9` | COLOR | — | `—` | Mode 1=#409EFF1A | — |
| `DarkAlpha/Primary/Primary-8` | COLOR | — | `—` | Mode 1=#409EFF33 | — |
| `DarkAlpha/Primary/Primary-7` | COLOR | — | `—` | Mode 1=#409EFF4D | — |
| `DarkAlpha/Primary/Primary-5` | COLOR | — | `—` | Mode 1=#409EFF80 | — |
| `DarkAlpha/Primary/Primary-3` | COLOR | — | `—` | Mode 1=#409EFFB2 | — |
| `DarkAlpha/Primary/Primary` | COLOR | — | `—` | Mode 1=#409EFF | — |
| `DarkAlpha/Primary/Primary-Dark-2` | COLOR | — | `—` | Mode 1=#66B1FF | — |
| `DarkAlpha/Success/Success-9` | COLOR | — | `—` | Mode 1=#59B2591A | — |
| `DarkAlpha/Success/Success-8` | COLOR | — | `—` | Mode 1=#59B25933 | — |
| `DarkAlpha/Success/Success-7` | COLOR | — | `—` | Mode 1=#59B2594D | — |
| `DarkAlpha/Success/Success-5` | COLOR | — | `—` | Mode 1=#59B25980 | — |
| `DarkAlpha/Success/Success-3` | COLOR | — | `—` | Mode 1=#59B259B2 | — |
| `DarkAlpha/Success/Success` | COLOR | — | `—` | Mode 1=#59B259 | — |
| `DarkAlpha/Success/Success-Dark-2` | COLOR | — | `—` | Mode 1=#7AC17A | — |
| `DarkAlpha/Warning/Warning-9` | COLOR | — | `—` | Mode 1=#D6A3561A | — |
| `DarkAlpha/Warning/Warning-8` | COLOR | — | `—` | Mode 1=#D6A35633 | — |
| `DarkAlpha/Warning/Warning-7` | COLOR | — | `—` | Mode 1=#D6A3564D | — |
| `DarkAlpha/Warning/Warning-5` | COLOR | — | `—` | Mode 1=#D6A35680 | — |
| `DarkAlpha/Warning/Warning-3` | COLOR | — | `—` | Mode 1=#D6A356B2 | — |
| `DarkAlpha/Warning/Warning` | COLOR | — | `—` | Mode 1=#D6A356 | — |
| `DarkAlpha/Warning/Warning-Dark-2` | COLOR | — | `—` | Mode 1=#DEB578 | — |
| `DarkAlpha/Error/Error-9` | COLOR | — | `—` | Mode 1=#CC5E5E1A | — |
| `DarkAlpha/Error/Error-8` | COLOR | — | `—` | Mode 1=#CC5E5E33 | — |
| `DarkAlpha/Error/Error-7` | COLOR | — | `—` | Mode 1=#CC5E5E4D | — |
| `DarkAlpha/Error/Error-5` | COLOR | — | `—` | Mode 1=#CC5E5E80 | — |
| `DarkAlpha/Error/Error-3` | COLOR | — | `—` | Mode 1=#CC5E5EB2 | — |
| `DarkAlpha/Error/Error` | COLOR | — | `—` | Mode 1=#CC5E5E | — |
| `DarkAlpha/Error/Error-Dark-2` | COLOR | — | `—` | Mode 1=#D67E7E | — |
| `DarkAlpha/Info/Info-9` | COLOR | — | `—` | Mode 1=#6062661A | — |
| `DarkAlpha/Info/Info-8` | COLOR | — | `—` | Mode 1=#60626633 | — |
| `DarkAlpha/Info/Info-7` | COLOR | — | `—` | Mode 1=#6062664D | — |
| `DarkAlpha/Info/Info-5` | COLOR | — | `—` | Mode 1=#60626680 | — |
| `DarkAlpha/Info/Info-3` | COLOR | — | `—` | Mode 1=#606266B2 | — |
| `DarkAlpha/Info/Info` | COLOR | — | `—` | Mode 1=#606266 | — |
| `DarkAlpha/Info/Info-Dark-2` | COLOR | — | `—` | Mode 1=#808185 | — |
| `DarkAlpha/Text/Disabled` | COLOR | — | `—` | Mode 1=#F0F5FF66 | — |
| `DarkAlpha/Text/Placeholder` | COLOR | — | `—` | Mode 1=#F0F5FF8C | — |
| `DarkAlpha/Text/Secondary` | COLOR | — | `—` | Mode 1=#F0F5FFA6 | — |
| `DarkAlpha/Text/Regular` | COLOR | — | `—` | Mode 1=#F0F5FFD9 | — |
| `DarkAlpha/Text/Primary` | COLOR | — | `—` | Mode 1=#F0F5FFF2 | — |
| `DarkAlpha/Fill/Blank` | COLOR | — | `—` | Mode 1=#FAFCFF0F | — |
| `DarkAlpha/Fill/ExtraLight` | COLOR | — | `—` | Mode 1=#FAFCFF0A | — |
| `DarkAlpha/Fill/Lighter` | COLOR | — | `—` | Mode 1=#FAFCFF0A | — |
| `DarkAlpha/Fill/Light` | COLOR | — | `—` | Mode 1=#FAFCFF14 | — |
| `DarkAlpha/Fill/Base` | COLOR | — | `—` | Mode 1=#FAFCFF1F | — |
| `DarkAlpha/Fill/Dark` | COLOR | — | `—` | Mode 1=#FAFCFF29 | — |
| `DarkAlpha/Fill/Darker` | COLOR | — | `—` | Mode 1=#FAFCFF33 | — |
| `DarkAlpha/Border/ExtraLight` | COLOR | — | `—` | Mode 1=#F5F8FF1A | — |
| `DarkAlpha/Border/Lighter` | COLOR | — | `—` | Mode 1=#F5F8FF26 | — |
| `DarkAlpha/Border/Light` | COLOR | — | `—` | Mode 1=#F5F8FF33 | — |
| `DarkAlpha/Border/Base` | COLOR | — | `—` | Mode 1=#F5F8FF40 | — |
| `DarkAlpha/Border/Dark` | COLOR | — | `—` | Mode 1=#F5F8FF4D | — |
| `DarkAlpha/Border/Darker` | COLOR | — | `—` | Mode 1=#F5F8FF59 | — |
| `DarkAlpha/Background/Transparent` | COLOR | — | `—` | Mode 1=#00000000 | — |
| `DarkAlpha/Background/Overlay` | COLOR | — | `—` | Mode 1=#1D1E1F | — |
| `DarkAlpha/Background/Base` | COLOR | — | `—` | Mode 1=#141414 | — |
| `DarkAlpha/Background/Page` | COLOR | — | `—` | Mode 1=#0A0A0A66 | — |
| `DarkAlpha/Mask/ExtraLight` | COLOR | — | `—` | Mode 1=#0000004D | — |
| `DarkAlpha/Mask/Base` | COLOR | — | `—` | Mode 1=#000000CC | — |
| `DarkAlpha/Overlay/Lighter` | COLOR | — | `—` | Mode 1=#00000080 | — |
| `DarkAlpha/Overlay/Light` | COLOR | — | `—` | Mode 1=#000000B2 | — |
| `DarkAlpha/Overlay/Base` | COLOR | — | `—` | Mode 1=#000000CC | — |
| `White/2` | COLOR | — | `—` | Mode 1=#FFFFFF05 | — |
| `White/4` | COLOR | — | `—` | Mode 1=#FFFFFF0A | — |
| `White/6` | COLOR | — | `—` | Mode 1=#FFFFFF0F | — |
| `White/8` | COLOR | — | `—` | Mode 1=#FFFFFF14 | — |
| `White/10` | COLOR | — | `—` | Mode 1=#FFFFFF1A | — |
| `White/12` | COLOR | — | `—` | Mode 1=#FFFFFF1F | — |
| `White/16` | COLOR | — | `—` | Mode 1=#FFFFFF29 | — |
| `White/20` | COLOR | — | `—` | Mode 1=#FFFFFF33 | — |
| `White/25` | COLOR | — | `—` | Mode 1=#FFFFFF40 | — |
| `White/30` | COLOR | — | `—` | Mode 1=#FFFFFF4D | — |
| `White/36` | COLOR | — | `—` | Mode 1=#FFFFFF5C | — |
| `White/40` | COLOR | — | `—` | Mode 1=#FFFFFF66 | — |
| `White/45` | COLOR | — | `—` | Mode 1=#FFFFFF73 | — |
| `White/50` | COLOR | — | `—` | Mode 1=#FFFFFF80 | — |
| `White/55` | COLOR | — | `—` | Mode 1=#FFFFFF8C | — |
| `White/60` | COLOR | — | `—` | Mode 1=#FFFFFF99 | — |
| `White/65` | COLOR | — | `—` | Mode 1=#FFFFFFA6 | — |
| `White/72` | COLOR | — | `—` | Mode 1=#FFFFFFB8 | — |
| `White/80` | COLOR | — | `—` | Mode 1=#FFFFFFCC | — |
| `White/90` | COLOR | — | `—` | Mode 1=#FFFFFFE5 | — |
| `White/100` | COLOR | — | `—` | Mode 1=#FFFFFF | — |
| `Black/2` | COLOR | — | `—` | Mode 1=#00000005 | — |
| `Black/4` | COLOR | — | `—` | Mode 1=#0000000A | — |
| `Black/6` | COLOR | — | `—` | Mode 1=#0000000F | — |
| `Black/8` | COLOR | — | `—` | Mode 1=#00000014 | — |
| `Black/10` | COLOR | — | `—` | Mode 1=#0000001A | — |
| `Black/12` | COLOR | — | `—` | Mode 1=#0000001F | — |
| `Black/16` | COLOR | — | `—` | Mode 1=#00000029 | — |
| `Black/20` | COLOR | — | `—` | Mode 1=#00000033 | — |
| `Black/25` | COLOR | — | `—` | Mode 1=#00000040 | — |
| `Black/30` | COLOR | — | `—` | Mode 1=#0000004D | — |
| `Black/36` | COLOR | — | `—` | Mode 1=#0000005C | — |
| `Black/40` | COLOR | — | `—` | Mode 1=#00000066 | — |
| `Black/45` | COLOR | — | `—` | Mode 1=#00000073 | — |
| `Black/50` | COLOR | — | `—` | Mode 1=#00000080 | — |
| `Black/55` | COLOR | — | `—` | Mode 1=#0000008C | — |
| `Black/60` | COLOR | — | `—` | Mode 1=#00000099 | — |
| `Black/65` | COLOR | — | `—` | Mode 1=#000000A6 | — |
| `Black/72` | COLOR | — | `—` | Mode 1=#000000B8 | — |
| `Black/80` | COLOR | — | `—` | Mode 1=#000000CC | — |
| `Black/90` | COLOR | — | `—` | Mode 1=#000000E5 | — |
| `Black/100` | COLOR | — | `—` | Mode 1=#000000 | — |

## Number（30 个）

| 名称 | 类型 | Scope | Web 映射 | 模式值（解析后） | Alias 来源 |
|---|---|---|---|---|---|
| `-8` | FLOAT | — | `—` | Mode 1=-8 | — |
| `0` | FLOAT | — | `—` | Mode 1=0 | — |
| `1` | FLOAT | — | `—` | Mode 1=1 | — |
| `2` | FLOAT | — | `—` | Mode 1=2 | — |
| `4` | FLOAT | — | `—` | Mode 1=4 | — |
| `6` | FLOAT | — | `—` | Mode 1=6 | — |
| `8` | FLOAT | — | `—` | Mode 1=8 | — |
| `10` | FLOAT | — | `—` | Mode 1=10 | — |
| `12` | FLOAT | — | `—` | Mode 1=12 | — |
| `13` | FLOAT | — | `—` | Mode 1=13 | — |
| `14` | FLOAT | — | `—` | Mode 1=14 | — |
| `16` | FLOAT | — | `—` | Mode 1=16 | — |
| `18` | FLOAT | — | `—` | Mode 1=18 | — |
| `20` | FLOAT | — | `—` | Mode 1=20 | — |
| `22` | FLOAT | — | `—` | Mode 1=22 | — |
| `24` | FLOAT | — | `—` | Mode 1=24 | — |
| `26` | FLOAT | — | `—` | Mode 1=26 | — |
| `28` | FLOAT | — | `—` | Mode 1=28 | — |
| `32` | FLOAT | — | `—` | Mode 1=32 | — |
| `36` | FLOAT | — | `—` | Mode 1=36 | — |
| `40` | FLOAT | — | `—` | Mode 1=40 | — |
| `44` | FLOAT | — | `—` | Mode 1=44 | — |
| `48` | FLOAT | — | `—` | Mode 1=48 | — |
| `52` | FLOAT | — | `—` | Mode 1=52 | — |
| `56` | FLOAT | — | `—` | Mode 1=56 | — |
| `60` | FLOAT | — | `—` | Mode 1=60 | — |
| `64` | FLOAT | — | `—` | Mode 1=64 | — |
| `104` | FLOAT | — | `—` | Mode 1=104 | — |
| `128` | FLOAT | — | `—` | Mode 1=128 | — |
| `Full` | FLOAT | — | `—` | Mode 1=9999 | — |

## Font（22 个）

| 名称 | 类型 | Scope | Web 映射 | 模式值（解析后） | Alias 来源 |
|---|---|---|---|---|---|
| `Font Size/extra-small` | FLOAT | FONT_SIZE | `var(--el-font-size-extra-small)` | Win=12；Mac=12 | Win=12；Mac=12 |
| `Font Size/small` | FLOAT | FONT_SIZE | `var(--el-font-size-small)` | Win=13；Mac=13 | Win=13；Mac=13 |
| `Font Size/base` | FLOAT | FONT_SIZE | `var(--el-font-size-base)` | Win=14；Mac=14 | Win=14；Mac=14 |
| `Font Size/medium` | FLOAT | FONT_SIZE | `var(--el-font-size-medium)` | Win=16；Mac=16 | Win=16；Mac=16 |
| `Font Size/large` | FLOAT | FONT_SIZE | `var(--el-font-size-large)` | Win=18；Mac=18 | Win=18；Mac=18 |
| `Font Size/extra-large` | FLOAT | FONT_SIZE | `var(--el-font-size-extra-large)` | Win=20；Mac=20 | Win=20；Mac=20 |
| `Line Height/extra-small` | FLOAT | LINE_HEIGHT | `var(--el-font-line-height-extra-small)` | Win=20；Mac=20 | Win=20；Mac=20 |
| `Line Height/small` | FLOAT | LINE_HEIGHT | `var(--el-font-line-height-small)` | Win=22；Mac=22 | Win=22；Mac=22 |
| `Line Height/base` | FLOAT | LINE_HEIGHT | `var(--el-font-line-height-base)` | Win=22；Mac=22 | Win=22；Mac=22 |
| `Line Height/medium` | FLOAT | LINE_HEIGHT | `var(--el-font-line-height-medium)` | Win=24；Mac=24 | Win=24；Mac=24 |
| `Line Height/large` | FLOAT | LINE_HEIGHT | `var(--el-font-line-height-large)` | Win=26；Mac=26 | Win=26；Mac=26 |
| `Line Height/extra-large` | FLOAT | LINE_HEIGHT | `var(--el-font-line-height-extra-large)` | Win=28；Mac=28 | Win=28；Mac=28 |
| `Font Family/Name` | STRING | FONT_FAMILY | `var(--el-font-family)` | Win=Inter；Mac=SF Pro | — |
| `Font Weight/Thin(100)` | STRING | FONT_STYLE | `var(--el-font-weight-thin)` | Win=100；Mac=100 | — |
| `Font Weight/Extra Light(200)` | STRING | FONT_STYLE | `var(--el-font-weight-extra-light)` | Win=200；Mac=200 | — |
| `Font Weight/Light(300)` | STRING | FONT_STYLE | `var(--el-font-weight-light)` | Win=300；Mac=300 | — |
| `Font Weight/Regular(400)` | STRING | FONT_STYLE | `var(--el-font-weight-regular)` | Win=400；Mac=400 | — |
| `Font Weight/Meadium(500)` | STRING | FONT_STYLE | `var(--el-font-weight-primary)` | Win=500；Mac=500 | — |
| `Font Weight/Semi Bold(600)` | STRING | FONT_STYLE | `var(--el-font-weight-semi-bold)` | Win=600；Mac=600 | — |
| `Font Weight/Bold(700)` | STRING | FONT_STYLE | `var(--el-font-weight-bold)` | Win=700；Mac=700 | — |
| `Font Weight/Extra Bold(800)` | STRING | FONT_STYLE | `var(--el-font-weight-extra-bold)` | Win=800；Mac=800 | — |
| `Font Weight/Black(900)` | STRING | FONT_STYLE | `var(--el-font-weight-black)` | Win=900；Mac=900 | — |

## Fixed words（3 个）

| 名称 | 类型 | Scope | Web 映射 | 模式值（解析后） | Alias 来源 |
|---|---|---|---|---|---|
| `False` | BOOLEAN | ALL_SCOPES | `—` | Mode 1=false | — |
| `Ture` | BOOLEAN | ALL_SCOPES | `—` | Mode 1=true | — |
| `Default` | STRING | ALL_SCOPES | `—` | Mode 1=Default | — |

## 使用约定

1. 组件和页面优先使用 `Theme` 语义变量；不要在业务页面直接绑定 `Color`、`Number` 或 `Font` 中的原始变量。
2. 新增 Token 时遵循现有层级斜线命名、Scope 和 Alias 策略；只补充不存在的 Token，避免重复集合。
3. CSS 继续以 `--el-*` 变量为唯一映射；已校验 `Text/Regular`、`Icon/Regular`、`Bg/Overlay` 的 Web Code Syntax。
4. 对应的可视化查阅页面：`public/ElementPlus设计规范style-guide.html`。

