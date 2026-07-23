# workbuddy-skills

WorkBuddy 用户级技能（Skills）集合仓库。本仓库用于集中存放、版本化管理可跨项目复用的技能。

## 包含的技能

| 目录 | 技能 | 用途 |
|---|---|---|
| `product-proposal-framework/` | 产品开发商业方案框架 | 一键生成两层结构的产品开发商业方案（售前 Deck + PRD 伴侣页），含可配置参数契约与自包含离线模板 |
| `douyin-copywriting-pipeline/` | 抖音文案流水线 | 按话题搜索抖音热视频 → 转写语音 → 总结原文 → 生成二创文案 |
| `douyin-video-pipeline/` | 抖音视频流水线 | 抖音视频生成/剪辑相关流水线 |
| `douyin-content-scraper/` | 抖音内容抓取 | 抖音内容抓取类技能 |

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
