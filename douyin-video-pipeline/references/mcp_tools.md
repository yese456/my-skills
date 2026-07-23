# MCP 工具清单（Agentkey / douyin-mcp）

本流水线 Phase 2（搜索）与 Phase 3（取下载地址）依赖以下 MCP 连接器。运行前需确认已连接。

## 1. Agentkey（抖音搜索，底层为 TikHub）

连接器名：`agentkey`（状态应为 connected）。

### 发现工具
- `mcp__agentkey__list_tools` — 列出全部工具（前缀/分类筛选）。
- `mcp__agentkey__find_tools` — 语义搜索工具，参数 `query` / `q`（中文也可）。
  - 例：`find_tools({ q: "douyin video search by keyword hot trending" })`

### 视频搜索（核心）
- 工具：`mcp__agentkey__execute_tool`
- 参数：
  - `name`: `TikHub/fetch_video_search_v2_api_v1_douyin_search_fetch_video_search_v2_post`
  - `params`:
    - `keyword` (str): 搜索词，如 "AI效率工具"
    - `sort_type` (str): `"1"`=按点赞, `"0"`=综合, `"2"`=最新
    - `publish_time` (str): 天数过滤，`"3"`/`"7"`/`"15"`/`"30"`
    - `content_type` (str): `"1"`=视频
    - `cursor` (int): 翻页，从 `0` 开始
- 返回：JSON。关键路径 `data.data.business_data[].data.aweme_info`，含 `aweme_id / desc / author(nickname,unique_id) / statistics(digg_count,comment_count,share_count,collect_count) / create_time / video.play_addr.url_list`。
- 注意：返回体量较大，建议把整段结果用 Write 保存到 `raw_search/kwN.json` 再交给 `scripts/search_helpers.py` 解析。

### 其它有用工具（可选）
- 抖音指数热词：`TikHub/fetch_hot_words_api_v1_douyin_index_fetch_hot_words_get`
- 有效日期：`TikHub/fetch_all_valid_date_api_v1_douyin_index_fetch_all_valid_date_get`

## 2. douyin-mcp（取下载地址）

连接器名：`douyin-mcp`（状态应为 connected）。

- `mcp__douyin-mcp__parse_douyin_video_info`
  - 参数：`share_link`（如 `https://www.iesdouyin.com/share/video/7658675123729354003/`）
  - 返回：`title`、下载地址（`video_url` 或 `play_url` 等字段）
  - 用途：当 `scripts/transcribe.py` 用 `aweme_id` 直链下载失败时，改用此工具取真实下载地址。
- `mcp__douyin-mcp__extract_douyin_text`
  - 语音转写，**依赖 DashScope API Key**（本流水线不用，已改腾讯云 ASR）。仅作备忘。

## 调用示例（Phase 2）

```
DeferExecuteTool(
  toolName = "mcp__agentkey__execute_tool",
  params = {
    name: "TikHub/fetch_video_search_v2_api_v1_douyin_search_fetch_video_search_v2_post",
    params: { keyword: "AI效率工具", sort_type: "1", publish_time: "7", content_type: "1", cursor: 0 }
  }
)
```

把返回 JSON 写盘：
```
Write(path="raw_search/kw1.json", content=<返回文本>)
```
随后 `python search_helpers.py --indir raw_search --outdir .` 解析。
