---
name: douyin-copywriting-pipeline
agent_created: true
description: This skill should be used when the user wants to search Douyin hot videos by topic, extract or transcribe their speech, summarize the original content, and rewrite it into short-video voiceover scripts for a product such as 掌工厂, without producing final videos. Triggers include "搜抖音热门视频并提取文案", "把这些抖音链接转成口播文案", "根据竞品视频生成掌工厂文案", "只要文案不要生成视频", "批量转写总结改写口播".
---

# 抖音视频 → 转写总结 → 产品口播文案流水线（无视频生成版）

## Overview

执行一条轻量级内容生产流水线：按关键词搜索抖音热门视频，生成可筛选的视频清单，下载并用腾讯云 ASR 转写，提炼每条视频的核心观点，再按指定产品卖点改写成适合抖音/视频号的口播文案。

本 Skill **只交付文案和结构化数据**，明确不进入素材获取、配音、Remotion 剪辑、BGM、视频渲染等成片环节。适合快速做选题研究、竞品内容拆解、批量口播稿生成。

## 适用场景

使用此 Skill 处理以下任务：

- 搜索近 3/7/15/30 天抖音某个话题下的热门视频，并产出链接报表。
- 从一批抖音视频链接中提取/转写原始口播文案。
- 对下载的视频转写结果做总结，提炼核心观点和关键信息。
- 把竞品/行业视频内容改写为“掌工厂”或其他产品的短视频口播稿。
- 用户明确说“只要文案”“不要生成视频”“先不要成片”“不需要最后生成视频环节”。

不要使用此 Skill 处理以下任务：

- 需要最终输出 MP4 成片、配音、BGM、字幕动画、Remotion 渲染时，改用 `douyin-video-pipeline`。
- 需要小红书/公众号/长文章内容策略且不涉及抖音视频转写时，按普通内容策略处理。

## 交付物

默认工作目录 `<root>/` 下产出：

| 文件 | 说明 |
|------|------|
| `raw_search/*.json` | 抖音搜索原始结果，按关键词保存 |
| `videos_consolidated.json` | 去重后的视频清单，含作者、描述、点赞、收藏、评论、分享链接、下载地址等数据 |
| `report.md` | 可读版热门视频索引报表，字段顺序为：话题、创作者、点赞、收藏、评论、视频链接，方便用户选视频 |
| `selected.json` | 用户确认后要转写的视频清单 |
| `audio/*.mp4` / `audio/*.mp3` | 下载的视频和抽取音频，仅作转写中间文件 |
| `transcripts/{id}.txt` | 每条视频的 ASR 转写文本 |
| `transcripts.md` | 所有转写文案汇总 |
| `summaries.json` | 每条视频的结构化总结 |
| `scripts.json` | 改写后的产品口播文案结构化数据 |
| `口播文案.md` 或 `<产品名>口播文案_N条.md` | 最终交付给用户的文案报告 |

## 数据契约

### `selected.json`

```json
[
  {
    "id": "765xxxx",
    "vid": "765xxxx",
    "author": "作者名(@unique_id)",
    "topic": "ERP",
    "desc": "原视频标题或描述",
    "share_url": "https://www.iesdouyin.com/share/video/.../",
    "video_url": "https://aweme.snssdk.com/aweme/v1/play/?video_id=..."
  }
]
```

### `summaries.json`

```json
[
  {
    "id": "765xxxx",
    "author": "作者名(@unique_id)",
    "topic": "ERP",
    "link": "https://www.iesdouyin.com/share/video/.../",
    "core_views": ["核心观点1", "核心观点2", "核心观点3"],
    "key_info": ["关键信息1", "关键信息2"],
    "usable_angles": ["可迁移到掌工厂的角度1", "角度2"]
  }
]
```

### `scripts.json`

```json
[
  {
    "n": 1,
    "brand": "掌工厂",
    "tagline": "数字化管理 · MES · 生产效率提升",
    "topic": "ERP",
    "author": "作者名(@unique_id)",
    "videoId": "765xxxx",
    "link": "https://www.iesdouyin.com/share/video/.../",
    "targetDurationSec": 45,
    "contentType": "产品种草/行业痛点/解决方案",
    "completionStrategy": "前3秒抛冲突，5秒内进入工厂管理痛点，20秒前给出掌工厂解决方案，结尾用问题引导评论。",
    "sections": [
      {"tag": "钩子", "seconds": "0-3", "text": "老板，如果你的工厂还靠微信群追订单，问题可能不是员工不努力。"},
      {"tag": "痛点", "seconds": "4-15", "text": "订单进度、物料库存、外协节点分散在不同表里，现场一忙，数据就滞后。"},
      {"tag": "卖点", "seconds": "16-35", "text": "掌工厂把订单、生产、质检、交付串成一条线，管理层看进度，现场按节点执行。"},
      {"tag": "行动", "seconds": "36-45", "text": "你们工厂最头疼的是订单、库存还是交期？评论区打出来，我下一条拆。"}
    ]
  }
]
```

## Workflow

### Phase 1 — 环境自检

在工作目录 `<root>` 下运行：

```bash
PYTHON="python3"   # 或你的 WorkBuddy 托管运行时，路径形如 C:/Users/<用户名>/.workbuddy/binaries/python/versions/3.13.12/python.exe
"$PYTHON" "<skill>/scripts/setup_check.py" --check
```

核心要求：

- `ffmpeg` 可用：用于从视频中抽取 16k 单声道音频。
- `.env` 存在并含 `TENCENT_SECRET_ID` / `TENCENT_SECRET_KEY`。
- Python 依赖可用：`tencentcloud-sdk-python-asr`、`requests`。
- Agentkey 连接器可用：用于抖音关键词搜索，是搜索模式的必需前提。
- douyin-mcp 连接器可选：当下载地址失效时，用于补充解析真实下载地址。

MCP / 连接器配置说明：

- Skill 压缩包只包含脚本和文档，**不会自动安装或授权 MCP 连接器**。
- 小白用户需要先在 WorkBuddy 的连接器 / MCP 管理入口中启用 `agentkey`。
- 若希望提高下载成功率，建议同时启用 `douyin-mcp`。
- 详细配置步骤、验证方式和常见问题见 `references/mcp_tools.md`。

安装依赖：

```bash
"$PYTHON" "<skill>/scripts/setup_check.py" --install-deps
```

`.env` 示例：

```env
TENCENT_SECRET_ID=你的SecretId
TENCENT_SECRET_KEY=你的SecretKey
```

只把密钥写入当前工作目录 `.env`，不要写入全局配置或 MCP 配置文件。

### Phase 2 — 搜索热门视频或整理已有链接

#### 2.1 关键词搜索模式

收集用户输入：

- 搜索关键词：支持多个，如 `ERP, MES, 工厂管理, 生产管理软件`。
- 时间范围：默认 7 天，可选 3/7/15/30。
- 数量目标：默认 10 条。
- 排序：默认点赞排序。

通过 Agentkey 调用 TikHub 抖音搜索工具，将每个关键词的原始结果保存为：

```text
<root>/raw_search/<关键词>.json
```

再运行：

```bash
"$PYTHON" "<skill>/scripts/search_helpers.py" --indir "<root>/raw_search" --outdir "<root>"
```

输出：

- `videos_consolidated.json`
- `report.md`：热门视频索引表，列顺序固定为 `话题` → `创作者` → `点赞` → `收藏` → `评论` → `视频链接`，其中收藏和评论必须放在视频链接前方。

向用户展示 `report.md` 摘要，让用户确认“全部转写”或“指定序号转写”，再写 `selected.json`。

#### 2.2 已有链接模式

如果用户直接给抖音链接：

1. 优先用 douyin-mcp 解析链接，提取 `id/vid/title/author/download_url`。
2. 若只拿到分享链接，则写入 `selected.json`，后续由 `transcribe.py` 尝试 `aweme/v1/play` 下载。
3. 每条记录必须保留 `share_url`，方便回查来源。

### Phase 3 — 下载、抽音频、腾讯云 ASR 转写

运行：

```bash
"$PYTHON" "<skill>/scripts/transcribe.py" --root "<root>"
```

脚本行为：

- 读取 `selected.json`。
- 优先使用 `video_url` / `download_url` 下载视频。
- 下载失败时尝试 `https://aweme.snssdk.com/aweme/v1/play/?video_id=<vid>&ratio=720p&line=0`。
- 使用 ffmpeg 抽取 16k 单声道 mp3。
- 调腾讯云 ASR `16k_zh` 识别。
- 已存在 `transcripts/{id}.txt` 时跳过，支持断点续跑。

输出：

- `transcripts/{id}.txt`
- `transcripts.md`

### Phase 4 — 总结原视频内容

读取每个 `transcripts/{id}.txt`，为每条视频生成结构化总结，写入 `summaries.json`。

总结要求：

- `core_views`：3-5 条核心观点。
- `key_info`：2-4 条关键信息，包括场景、问题、方法、数据、案例。
- `usable_angles`：2-3 个可迁移到目标产品的选题角度。
- 不照搬原视频措辞，避免版权和同质化风险。
- 标记明显不可用内容：广告夸张、绝对化承诺、医疗/金融等敏感表述。

推荐总结模板：

```markdown
## 原视频总结：{作者}/{主题}
- 核心观点：
  1. ...
  2. ...
- 关键信息：
  - ...
- 可迁移角度：
  - ...
- 不建议复用：
  - ...
```

### Phase 5 — 改写为产品口播文案

向用户确认：

- 产品名：默认“掌工厂”。
- 核心卖点：如“MES、生产进度可视化、订单协同、库存管理、质检追溯、私有化部署”。
- 目标时长：默认 30-45 秒；深度讲解可 60 秒以内。
- 内容风格：默认“工厂老板能听懂的口语化销售型口播”。

每条总结改写成一条口播稿，写入 `scripts.json` 和 Markdown 文案报告。

#### 口播结构硬约束

每条必须包含 4 段：

1. **0-3 秒钩子**：冲突/反差/悬念/共鸣，不能铺垫。
2. **4-15 秒痛点**：放大原视频中可迁移的问题。
3. **16-35 秒卖点**：自然植入产品能力，避免硬广堆词。
4. **36-45 秒行动**：评论互动/关注下一条/私信咨询，但不要引导站外平台。

#### 完播率优化策略

每条脚本都必须写 `completionStrategy`，说明如何提升完播：

- 前 3 秒：直接抛问题或冲突。
- 第 5 秒前：进入具体场景，不讲空话。
- 每 8-12 秒：切换一个信息点，避免一口气念到底。
- 结尾：留下可评论的问题或下一条预告。

#### 合规要求

- 避免“最好、第一、100%、一定、保证、彻底解决”等绝对化表述。
- 不虚构客户案例、数据、权威背书。
- 不引导跳转站外平台。
- 如果涉及财务、医疗、教育、未成年人等敏感内容，先降级为一般表达。

### Phase 6 — 交付，不生成视频

交付前检查：

- `scripts.json` 数量是否等于用户要求的视频数量。
- 每条是否都有 4 段结构。
- 每条是否有 `completionStrategy`。
- Markdown 报告是否包含“原视频总结”和“改写口播文案”两部分。
- 是否明确标注来源链接，方便用户回看。

默认交付：

- `<产品名>口播文案_N条.md`
- `scripts.json`
- `summaries.json`
- `transcripts.md`
- 如用户需要，再交付 `report.md`

不要继续执行素材获取、TTS、Remotion、BGM、视频渲染。若用户后续要求“把这些文案生成视频”，再切换到 `douyin-video-pipeline`。

## 推荐文案报告格式

```markdown
# 掌工厂短视频口播文案（N条）

## 01｜{主题/标题}

### 原视频信息
- 作者：...
- 链接：...
- 话题：...

### 原视频总结
- 核心观点：...
- 关键信息：...
- 可迁移角度：...

### 掌工厂口播文案
**完播策略**：前3秒用“微信群追订单”制造共鸣，20秒前给出生产进度可视化方案，结尾让老板评论最痛的管理环节。

| 时间 | 段落 | 口播 |
|------|------|------|
| 0-3s | 钩子 | ... |
| 4-15s | 痛点 | ... |
| 16-35s | 卖点 | ... |
| 36-45s | 行动 | ... |

---
```

## 常见问题

- **搜索结果没有播放量**：抖音搜索接口通常返回点赞、评论、分享、收藏，不一定返回播放量；用互动数据做热度代理。
- **视频下载失败**：优先检查 `video_url` 是否过期；可用 douyin-mcp 重新解析分享链接。
- **ASR 报 AuthFailure**：腾讯云密钥错误或服务未开通。
- **ASR 文本很乱**：短视频口语、BGM、多人声会影响识别；总结时先过滤口癖和无效重复。
- **文案太像原视频**：必须重组表达：保留“问题洞察”，替换“案例/表达/卖点”，不要逐句搬运。

## Resources

- `scripts/setup_check.py` — 检查 ffmpeg、腾讯云 ASR 密钥与 Python 依赖。
- `scripts/search_helpers.py` — 解析 Agentkey/TikHub 抖音搜索结果，生成去重清单和报表。
- `scripts/transcribe.py` — 下载视频、抽音频、调用腾讯云 ASR，生成转写文本。
- `references/mcp_tools.md` — Agentkey 与 douyin-mcp 的工具参数参考。
