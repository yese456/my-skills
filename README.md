# workbuddy-skills

WorkBuddy 用户级技能（Skills）集合仓库。本仓库用于集中存放、版本化管理可跨项目复用的技能。

## 包含的技能

| 目录 | 技能 | 用途 |
|---|---|---|
| `product-proposal-framework/` | 产品开发商业方案框架 | 一键生成两层结构的产品开发商业方案（售前 Deck + PRD 伴侣页），含可配置参数契约与自包含离线模板 |
| `douyin-copywriting-pipeline/` | 抖音文案流水线 | 按话题搜索抖音热视频 → 转写语音 → 总结原文 → 生成二创文案 |
| `douyin-video-pipeline/` | 抖音视频流水线 | 抖音视频生成/剪辑相关流水线 |
| `douyin-content-scraper/` | 抖音内容抓取 | 抖音内容抓取类技能 |
| `ele/` | Element Plus HTML 原型 | 生成/更新单文件 HTML 原型页，高度还原 Element Plus 风格（Volafox、工厂、B2B、MES、评审页等）；用于 HTML 页面、静态原型、PRD 伴侣页、评审页、仪表盘、表格、表单、弹窗、详情页 |
| `ele-ardot/` | Element Plus ardot 设计稿 | 在 ardot 画布上生成/修改 Element Plus 风格设计稿（页面、列表、表单、详情、仪表盘、弹窗、后台框架等）；静态 HTML 原型仍用 `ele` 技能，两者不混用 |
| `image-generate/` | 图像生成（Seedream） | 基于 Seedream 模型生成图像；用户需要从文本提示词或参考图创建图像时调用 |
| `third-party-imagegen/` | 第三方 GPT Image 生图 | 通过 OpenAI 兼容转发服务调用 `gpt-image-2`、`gpt-image-2.5` 或供应商别名，兼容 Cloudflare/WAF 请求头限制 |
| `seedance-video/` | 视频生成（Seedance） | 基于字节 Seedance 生成 AI 视频：支持文生视频、图生视频（首帧/首+尾帧/参考图）及任务查询管理；支持 Seedance 1.5 Pro（含音频）、1.0 Pro、1.0 Pro Fast、1.0 Lite |
| `video-generate/` | 视频生成（Seedream） | 基于 Seedream 模型生成视频；用户需要从文本提示词、图像或参考素材创建视频时调用 |
| `grok-skill/` | Grok Build 第二意见 | 通过本机官方 Grok Build CLI 获取架构、代码审查、故障分析、研究和方案决策的独立第二意见；默认保持项目只读并按需启用 Web 搜索或子代理 |

第三方 GPT Image Skill 的教程见 [`third-party-imagegen/references/imagegen-gpt-image-2.5-tutorial.md`](./third-party-imagegen/references/imagegen-gpt-image-2.5-tutorial.md)。

## 安装方式

将需要的技能目录整体复制到 WorkBuddy 的用户级技能目录即可（Windows 示例）：

```powershell
# 用户级（本机所有项目可用）
$env:WB = "$env:USERPROFILE\.workbuddy\skills"
Copy-Item -Recurse -Force product-proposal-framework $env:WB\

# 或项目级（仅当前仓库，可随 git 提交共享）
# Copy-Item -Recurse -Force product-proposal-framework "<your-project>\.workbuddy\skills\"
```

复制后重启/刷新 WorkBuddy 会话即可在对话中通过技能名调用。

## 目录约定

每个技能遵循 WorkBuddy 技能规范：

```
<skill-name>/
├── SKILL.md          # 技能入口：触发条件、使用场景、工作流
├── references/       # 详细参考文档（按需加载）
├── assets/           # 模板、脚手架等可复用资源
└── scripts/          # 辅助脚本（如有）
```

## 许可证

本项目以 MIT 许可证发布，详见 [LICENSE](./LICENSE)。
单个技能如自带独立许可证声明，以技能内声明为准。
