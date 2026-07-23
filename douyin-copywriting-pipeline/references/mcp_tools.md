# MCP / 连接器配置说明（Agentkey / douyin-mcp）

本 Skill 在“抖音热门视频搜索”和“视频链接解析兜底”阶段会用到 WorkBuddy 的 MCP/连接器能力。  
**注意：Skill 压缩包不会自动安装或授权 MCP 连接器**，接收方需要在自己的 WorkBuddy 里单独启用。

---

## 一句话结论

| 连接器 | 是否必需 | 用途 | 不配置会怎样 |
|---|---|---|---|
| `agentkey` | **必需** | 搜索抖音热门视频，底层调用 TikHub 抖音搜索接口 | 不能按关键词搜索热门视频，无法生成 `raw_search/*.json` 和 `report.md` |
| `douyin-mcp` | 可选但推荐 | 当分享链接或下载地址失效时，重新解析抖音视频信息 / 下载地址 | 搜索仍可用，但部分视频下载失败时少一个兜底方案 |

如果只想跑完整“关键词搜索 → 选视频 → 转写 → 口播文案”链路，**至少必须启用 `agentkey`**。

---

## 1. `agentkey` 连接器（必需）

### 它负责什么

`agentkey` 用来调用 TikHub 的抖音搜索工具，获取：

- 视频 ID
- 作者 / 创作者
- 视频描述
- 点赞数
- 收藏数
- 评论数
- 分享链接
- 视频播放 / 下载相关信息

本 Skill 的 Phase 2 会把这些原始搜索结果保存到：

```text
<root>/raw_search/<关键词>.json
```

然后由：

```bash
python <skill>/scripts/search_helpers.py --indir <root>/raw_search --outdir <root>
```

生成：

```text
videos_consolidated.json
report.md
```

### 小白怎么配置

在 WorkBuddy 中操作：

1. 打开 WorkBuddy 的连接器 / 工具 / MCP 管理入口。
2. 搜索或找到 `agentkey`。
3. 点击连接 / 启用。
4. 如果界面要求授权，按提示完成授权。
5. 确认状态显示为已连接 / connected / 可用。

> 不要把 `agentkey` 的授权信息写进 Skill 压缩包，也不要写进 `.env`。它是 WorkBuddy 连接器层面的配置。

### 怎么验证是否可用

运行任务前，让助手检查是否存在 `mcp__agentkey` 系列工具，尤其是：

```text
mcp__agentkey__find_tools
mcp__agentkey__execute_tool
```

如果能找到并调用，说明 `agentkey` 已经连上。

### 搜索工具名称

本 Skill 默认使用 Agentkey 里的 TikHub 抖音搜索工具：

```text
TikHub/fetch_video_search_v2_api_v1_douyin_search_fetch_video_search_v2_post
```

常用参数：

| 参数 | 示例 | 说明 |
|---|---|---|
| `keyword` | `ERP` | 搜索关键词 |
| `sort_type` | `1` | `1`=按点赞，`0`=综合，`2`=最新 |
| `publish_time` | `7` | 最近 7 天；也可用 `3` / `15` / `30` |
| `content_type` | `1` | 视频内容 |
| `cursor` | `0` | 翻页游标，第一页从 0 开始 |

返回 JSON 的关键数据通常在：

```text
data.data.business_data[].data.aweme_info
```

其中互动数据在：

```text
statistics.digg_count
statistics.comment_count
statistics.share_count
statistics.collect_count
```

---

## 2. `douyin-mcp` 连接器（可选但推荐）

### 它负责什么

`douyin-mcp` 主要作为兜底：当 `selected.json` 里的 `video_url` 过期、`aweme/v1/play` 下载失败、或者用户只给了一个抖音分享链接时，可以重新解析视频信息和下载地址。

常用工具：

```text
mcp__douyin-mcp__parse_douyin_video_info
```

输入通常是：

```text
share_link = https://www.iesdouyin.com/share/video/xxxx/
```

可能返回：

- 标题 / title
- 作者信息
- 视频 ID
- 下载地址 / `download_url` / `video_url` / `play_url`

### 小白怎么配置

在 WorkBuddy 中操作：

1. 打开连接器 / MCP 管理入口。
2. 搜索或找到 `douyin-mcp`。
3. 点击连接 / 启用。
4. 如果界面要求授权或信任，按提示完成。
5. 确认状态显示为已连接 / connected / 可用。

### 不配置可以吗？

可以，但有影响：

- **关键词搜索**：不受影响，仍由 `agentkey` 完成。
- **视频下载失败兜底**：能力变弱。如果抖音下载链接过期，可能需要人工重新提供链接或重新搜索。

---

## 3. `.env` 和 MCP 的区别

很多新手容易混淆，这里单独说明：

| 配置 | 放在哪里 | 用途 |
|---|---|---|
| 腾讯云 ASR 密钥 | 当前工作目录 `.env` | 用于语音转文字 |
| `agentkey` 授权 | WorkBuddy 连接器 / MCP 管理页 | 用于搜索抖音视频 |
| `douyin-mcp` 授权 | WorkBuddy 连接器 / MCP 管理页 | 用于解析抖音链接 / 下载地址兜底 |

`.env` 里只放：

```env
TENCENT_SECRET_ID=你的腾讯云SecretId
TENCENT_SECRET_KEY=你的腾讯云SecretKey
```

不要把 MCP Token、连接器配置、第三方授权信息写进 `.env` 或 Skill 包里。

---

## 4. 常见报错与处理

| 现象 | 可能原因 | 处理方式 |
|---|---|---|
| 找不到抖音搜索工具 | `agentkey` 没启用或没授权 | 到 WorkBuddy 连接器管理页启用 `agentkey` |
| 不能生成 `raw_search/*.json` | 没有成功调用 Agentkey 搜索 | 先确认 `mcp__agentkey__execute_tool` 可用 |
| `report.md` 没生成 | `raw_search` 目录为空或 JSON 格式不对 | 先确认搜索结果已保存到 `<root>/raw_search/*.json` |
| 视频下载失败 | 抖音播放地址过期 / 被限制 | 尝试启用 `douyin-mcp` 重新解析分享链接 |
| ASR 报鉴权失败 | 这不是 MCP 问题，是腾讯云 ASR `.env` 密钥问题 | 检查 `.env` 中 `TENCENT_SECRET_ID` / `TENCENT_SECRET_KEY` |

---

## 5. 给使用者的最小检查清单

使用前确认这 5 件事：

- [ ] WorkBuddy 已启用 `agentkey` 连接器（必需）
- [ ] 可选启用 `douyin-mcp` 连接器（推荐）
- [ ] 当前工作目录有 `.env`，且包含腾讯云 ASR 密钥
- [ ] Python 依赖已安装：`tencentcloud-sdk-python-asr`、`requests`
- [ ] 系统工具可用：`ffmpeg`、`curl`

只要以上条件满足，就可以跑完整文案链路。