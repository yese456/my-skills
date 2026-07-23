# Automation 定时调度配置示例

## 方式一：手动触发（推荐先用这个测试）

直接在对话中说：

> "加载 douyin-content-scraper skill，搜索关键词「CRM系统」，获取播放量前10的视频，提取文案"

Agent 会自动加载 Skill 并执行完整流程。

---

## 方式二：定时自动化

通过 `automation_update` 工具创建定时任务。以下是三种典型配置：

### 示例1：每日早上9点采集

```json
{
  "mode": "create",
  "name": "每日抖音热门采集-CRM",
  "prompt": "加载 douyin-content-scraper skill。搜索关键词「CRM系统」，获取播放量前10的视频，提取每个视频的完整文案。将报告保存到工作目录，文件名格式 douyin-report-CRM-{当天日期}.md。完成后告诉我采集了哪些视频。",
  "scheduleType": "recurring",
  "rrule": "FREQ=DAILY;BYHOUR=9;BYMINUTE=0",
  "status": "ACTIVE",
  "cwds": "C:/Users/eric/OneDrive/vs code/ai-image-platform"
}
```

### 示例2：每周一采集上周热点

```json
{
  "mode": "create",
  "name": "每周抖音热点汇总",
  "prompt": "加载 douyin-content-scraper skill。搜索关键词「CRM系统」和「ERP系统」，各获取播放量前5的视频，提取文案。将两份报告合并为一个周报，保存到工作目录。文件名格式 douyin-weekly-{年-周数}.md。",
  "scheduleType": "recurring",
  "rrule": "FREQ=WEEKLY;BYDAY=MO;BYHOUR=9;BYMINUTE=0",
  "status": "ACTIVE",
  "cwds": "C:/Users/eric/OneDrive/vs code/ai-image-platform"
}
```

### 示例3：单次立即执行（测试用）

```json
{
  "mode": "create",
  "name": "抖音采集-测试",
  "prompt": "加载 douyin-content-scraper skill。搜索关键词「MES系统」，获取播放量前5的视频，提取文案并生成报告。",
  "scheduleType": "once",
  "scheduledAt": "2026-07-03T12:00:00",
  "cwds": "C:/Users/eric/OneDrive/vs code/ai-image-platform"
}
```

---

## 关键参数说明

| 参数 | 说明 |
|------|------|
| `name` | 任务名称，用于列表展示和管理 |
| `prompt` | 执行指令，**必须包含**："加载 douyin-content-scraper skill" |
| `scheduleType` | `recurring`（循环）或 `once`（单次） |
| `rrule` | RFC 5545 调度规则，见下方速查 |
| `scheduledAt` | 单次任务的执行时间（ISO 8601） |
| `cwds` | 工作目录，报告输出位置 |
| `status` | `ACTIVE` 或 `PAUSED` |
| `connectorIds` | 需要的 MCP 连接器，如腾讯文档 `["tencent-docs"]` |
| `expertId` | 可选，指定执行时的 Expert 人格 |

## RRULE 速查

| 频率 | RRULE |
|------|-------|
| 每天早上9点 | `FREQ=DAILY;BYHOUR=9;BYMINUTE=0` |
| 每天早中晚三次 | `FREQ=DAILY;BYHOUR=9,13,18;BYMINUTE=0` |
| 每周一9点 | `FREQ=WEEKLY;BYDAY=MO;BYHOUR=9;BYMINUTE=0` |
| 每月1号9点 | `FREQ=MONTHLY;BYMONTHDAY=1;BYHOUR=9;BYMINUTE=0` |
| 每2小时 | `FREQ=HOURLY;INTERVAL=2` |
