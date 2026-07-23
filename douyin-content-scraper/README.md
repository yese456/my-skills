# 抖音内容采集 Skill

## 功能

- 在抖音网页版搜索指定关键词
- 按播放量排序，筛选 Top N 视频
- 进入视频详情页提取完整文案
- 生成结构化 Markdown 报告 + JSON 数据

## 前置条件

1. **Chrome 浏览器已开启远程调试**（地址栏输入 `chrome://inspect/#remote-debugging`，勾选 Allow remote debugging）
2. **已登录抖音**（在 Chrome 中访问 douyin.com 并完成登录）
3. 安装了 web-access skill（已内置）

## 快速使用

### 方式一：对话触发

直接在 WorkBuddy 对话中说：

```
加载 douyin-content-scraper skill，搜索关键词「CRM系统」，获取播放量前10的视频文案
```

### 方式二：定时自动化

参考 `references/automation-examples.md` 中的配置示例，使用 automation_update 工具创建定时任务。

### 方式三：指定参数

```
加载 douyin-content-scraper skill，搜索「ERP系统」，topN=5，sortBy=like，transcriptMode=full
```

## 参数说明

| 参数 | 默认值 | 可选值 | 说明 |
|------|--------|--------|------|
| keyword | （必填） | 任意关键词 | 搜索关键词 |
| topN | 10 | 1-20 | 获取前N条视频 |
| sortBy | play | play/like/time | 排序方式 |
| transcriptMode | auto | auto/full | auto=提取页面文案；full=含语音转文字 |

## 输出文件

执行后在工作目录生成两个文件：

1. `douyin-report-{keyword}-{YYYYMMDD}.md` — 人类可读的报告
2. `douyin-report-{keyword}-{YYYYMMDD}.json` — 结构化数据

## 文件结构

```
douyin-content-scraper/
├── SKILL.md                              # 核心指令（Agent 读取）
├── scripts/
│   └── extract-transcript.mjs            # DOM 提取辅助函数
└── references/
    └── automation-examples.md            # 定时任务配置示例
```

## 注意事项

- 单次采集不超过 20 条视频，避免触发风控
- 每条视频间隔 3-5 秒 + 随机延迟
- 抖音前端改版可能导致选择器失效，Skill 内置了降级探测策略
- 如遇验证码，暂停并通知用户手动处理
