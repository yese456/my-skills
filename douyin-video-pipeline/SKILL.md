---
name: douyin-video-pipeline
agent_created: true
description: This skill should be used when the user wants to run an end-to-end Douyin short-video content pipeline: search Douyin for trending videos on a topic (via Agentkey/TikHub), transcribe them with Tencent Cloud ASR, summarize each video, rewrite the summaries into platform-native voiceover scripts for a product, then fully produce real vertical videos — fetch matched B-roll (media-downloader), generate emotional voiceover (Tencent TTS), drive audio-synced Remotion editing, and add matched BGM (SenseAudio) — with automatic degradation and retry at every stage. Triggers include "把抖音热门视频转写成口播文案并生成视频", "搜抖音XX话题视频做竞品分析并产出口播稿", "把这批视频做成短视频", "提取这些抖音视频文案改成我们产品的口播并出片".
disable: true
---

# 抖音视频 → 口播文案 → 成片 流水线（增强版 · 含素材/配音/BGM）

## Overview

端到端流水线，把"抖音热门视频"变成"自家产品的真实短视频成片"。九个阶段严格串联，每个阶段产出明确的中间 JSON/文件，阶段之间通过文件交接，支持断点续跑与自动降级。

1. **环境搭建** — 检测/安装依赖、引导填写密钥（腾讯云 / 图库 / SenseAudio）、自动自检。
2. **视频搜索** — 按关键词+天数搜索抖音热门视频，产出带链接报表，让用户选下载范围。
3. **转写与总结** — 下载→ffmpeg 抽音频→腾讯云 ASR 转写→逐条总结核心观点。
4. **口播文案生成** — 用户提供产品名+卖点，把每条总结改写成口播脚本（≤300s，3-5s 钩子，CTA），**每段附英文 `keywords` 供素材检索**。
5. **素材获取** — 按每段 `keywords` 调 media-downloader 高精度下载 B-roll，失败三级重试，无果则占位降级。
6. **配音生成** — 腾讯云长文本 TTS 逐段生成配音，按情感基调匹配音色，拼接并输出带时间线的 `voiceovers.json`。
7. **视频剪辑** — Remotion **由配音时长驱动**：字幕按时间线精确切换、B-roll 按段展示，渲染静音成片。
8. **BGM 配乐** — SenseAudio 按主题生成配乐，ffmpeg 与配音混音（BGM 压低不掩人声）。
9. **串联与交付** — 各环节重试/降级策略汇总，产出 `final/*.mp4` 并交付。

> 全链路自动化：Phase 5→6→7→8 由一个清晰的依赖链串联（见下方「数据契约」）。

## 数据契约（阶段间 JSON 交接格式）

全部落在工作目录 `<root>/`：

| 文件 | 产出阶段 | 消费阶段 | 关键字段 |
|------|---------|---------|---------|
| `videos_consolidated.json` | 2 | 2 | 去重视频清单 |
| `report.md` | 2 | 用户 | 带链接报表 |
| `selected.json` | 2 | 3 | 用户选定 `vid` 清单 |
| `transcripts/{id}.txt` + `transcripts.md` | 3 | 4 | 纯文本转写 |
| `summaries.json` | 3(agent) | 4 | `{id,author,topic,link,core_views[],key_info[]}` |
| `scripts.json` | 4(agent) | 5,6,7 | `{n,topic,author,videoId,link,brand,tagline,durationSec,sections:[{tag,text,keywords[]}]}` |
| `assets.json` | 5 | 7 | 每段 `{tag,keywords,assets:[绝对路径],status:ok|fallback}` |
| `voiceovers.json` | 6 | 7,8 | `{n,mergedAudio,totalDuration,segments:[{tag,text,start,end,voiceType}],status:ok|partial|silent}` |
| `remotion/src/data.json` | 7(脚本生成) | 7(渲染) | 合并后的 `{n,brand,tagline,topic,author,totalDuration,silent,segments:[{tag,text,start,end,assets:[staticFile名]}],sections[]}` |
| `render/zgc-NN.mp4` | 7 | 8 | 静音成片 |
| `final/zgc-NN.mp4` | 8 | 9 | 配音+BGM 最终成片 |

**依赖关系**：`scripts.json` →(5)→ `assets.json` →(7合并)→ `data.json`；`scripts.json` →(6)→ `voiceovers.json` →(7合并)→ `data.json`；`data.json`+(渲染)→ `render/*`；`render/*`+`voiceovers.json` →(8)→ `final/*`。即素材与配音两条线在 Phase 7 的合并步骤汇合。

## Important Constraints

- 抖音搜索接口不返回播放量；视频搜索/解析不返回口播文案，必须走 ASR。
- 转写依赖**腾讯云 ASR（16k_zh）**；配音依赖**腾讯云长文本 TTS**；二者共用 `TENCENT_SECRET_ID/KEY`。
- 素材依赖 media-downloader（Pexels/Pixabay/Unsplash，需免费 API Key）；BGM 依赖 SenseAudio（`SENSEAUDIO_API_KEY`）。
- 口播脚本避"最/第一/100%"等绝对化表述，不在口播里引导站外引流。
- 所有密钥写入工作目录 `.env`（已 `.gitignore`），**不写 mcp.json / 全局配置**。
- **降级是设计内行为**：素材/BGM 缺失不阻断主流程（占位素材 / 无 BGM）；配音失败退化为静音字幕片。

---

## Phase 1 — 环境搭建引导

### 1.1 弹窗说明所需准备
`AskUserQuestion` 确认卡片，列出：ffmpeg、Node、Chrome、Python venv（asr+tts SDK+requests）、两个连接器（Agentkey、douyin-mcp）、三类密钥（腾讯云、图库、SenseAudio）。

### 1.2 检测
```bash
PYTHON="C:/Users/pangpang/.workbuddy/binaries/python/versions/3.13.12/python.exe"
"$PYTHON" "<skill>/scripts/setup_check.py" --check
```
脚本输出状态表，核心项（ffmpeg/node/chrome/腾讯云/requests）全 OK 才算就绪；`media_keys`、`senseaudio_key` 为可选，缺失仅降级。

### 1.3 引导填写密钥（每项 `AskUserQuestion` 弹窗，用户填"其他/自定义"）
- **腾讯云**（必填）：`TENCENT_SECRET_ID` + `TENCENT_SECRET_KEY` → 写入 `.env`。
- **图库**（可选，素材增强）：`PEXELS_API_KEY` / `PIXABAY_API_KEY` / `UNSPLASH_ACCESS_KEY`（至少一个）→ 写入 `.env`。未配置则 Phase 5 全降级占位。
- **SenseAudio**（可选，BGM）：`SENSEAUDIO_API_KEY` → 写入 `.env`。未配置则 Phase 8 无 BGM。
- **腾讯云 SDK / requests 缺失**：`"$PYTHON" "<skill>/scripts/setup_check.py" --install-deps`。

### 1.4 连接器自检
用 MCP 测试 Agentkey（`list_tools`/`find_tools`）与 douyin-mcp（`parse_douyin_video_info`）；未连接则提示用户先在连接器面板连上。

### 1.5 收尾
`--check` 核心全 OK 才放行 Phase 2。

---

## Phase 2 — 视频搜索
（同基础版）`AskUserQuestion` 收集热词（分隔符隔开）+ 天数（默认 7）+ 排序；逐词调 `mcp__agentkey__execute_tool`（`TikHub/fetch_video_search_v2_...`，`publish_time:<天>, content_type:1, sort_type:1`）；`scripts/search_helpers.py --indir raw_search --outdir .` 解析去重出 `videos_consolidated.json` + `report.md`；`AskUserQuestion` 确认"全部下载 / 指定部分"→写 `selected.json`。详见 `references/mcp_tools.md`。

---

## Phase 3 — 转写与总结
### 3.1 下载+抽音频+ASR
```bash
"$PYTHON" "<skill>/scripts/transcribe.py" --root .
```
已转写 `txt` 自动跳过（断点续跑）。
### 3.2 逐条总结（agent 执行）
读 `transcripts/{id}.txt`，写 `summaries.json`：`{id,author,topic,link,core_views[],key_info[]}`（3-5 观点+2-4 信息）。

---

## Phase 4 — 口播文案生成
### 4.1 `AskUserQuestion` 收集：产品名（如"掌工厂"）+ 核心卖点（可多个，分隔符隔开，如"数字化管理 / 生产效率提升 / MES / 私有化部署"）。
### 4.2 逐条改写（agent 执行）→ `scripts.json`
每段对象 **必须含 `keywords`（1-2 个英文具体视觉词，用于 Phase 5 图库检索，保证高精度）**：
```json
{
  "n": 1, "brand": "掌工厂", "tagline": "数字化管理 · MES · 生产效率提升",
  "topic": "…", "author": "…", "videoId": "…", "link": "…",
  "durationSec": 250,
  "sections": [
    {"tag":"钩子","text":"…","keywords":["factory worker","old master"]},
    {"tag":"痛点","text":"…","keywords":["messy paper records","factory floor"]},
    {"tag":"卖点","text":"…（**加粗卖点**）","keywords":["mes dashboard","scan qr"]},
    {"tag":"行动","text":"…（关注+留资 CTA）","keywords":["team meeting","tablet"]}
  ]
}
```
**硬约束**：≤300s（约 1000-1250 字）；前 3-5s 钩子（冲突/反差/悬念/共鸣）；自然融入卖点（**加粗**标记）；口语化有感染力；结尾明确 CTA；每 2-4 卖点。合规：避绝对化、不站外引流。
先写"视频内容总结"再写"口播文案"，分两部分；汇总 `口播文案.md`。

---

## Phase 5 — 素材获取（NEW）
```bash
"$PYTHON" "<skill>/scripts/material_fetch.py" --root . [--per-section 2] [--no-video]
```
脚本逻辑：
- 读 `scripts.json`，对每段用其 `keywords`（英文）调 media-downloader 的 `media_cli.py image "<kw>"`（Pexels/Pixabay 英文匹配更准）。
- **三级重试**：精确组合词 → 单关键词 → 宽同义词（`factory manufacturing`）→ 仍失败标 `status:"fallback"`（Phase 7 用品牌占位卡兜底）。
- 输出 `assets.json`。
> 高精度关键：关键词由 Phase 4 在写脚本时给出具体英文视觉词，避免脚本内泛化检索。

---

## Phase 6 — 配音生成（NEW）
```bash
"$PYTHON" "<skill>/scripts/tts_tencent.py" --root . [--gap 0.25]
```
脚本逻辑：
- 每段去 `**` 标记后作 TTS 文本；按 `tag` 选 VoiceType（情感匹配）：钩子=1007 欢馨(活泼) / 痛点=1010 舒雅(关切) / 卖点=1004 情感男声(自信) / 行动=1007(温暖)。
- 调腾讯云长文本 TTS：`CreateTtsTask`(VoiceType,Codec=mp3,SampleRate=16000)→轮询 `DescribeTtsTaskStatus`→下载音频。
- 分段拼接（段间 0.25s 静音），`ffprobe` 算每段时间 → 输出带绝对时间线的 `voiceovers.json`（`segments:[{tag,text,start,end,voiceType}]`，`totalDuration`）。
- **重试**：每段失败重试 2 次；仍失败该段用静音占位（时长按字数估），时间线连续；整视频全失败 → `status:"silent"`，Phase 7 退化为 `durationSec` 计时。

---

## Phase 7 — 视频剪辑（NEW · 音频驱动）
### 7.1 合并数据
```bash
"$PYTHON" "<skill>/scripts/build_remotion_data.py" --root . --remotion "<skill>/scripts/remotion"
```
把 `scripts.json`+`assets.json`+`voiceovers.json` 合并为 `remotion/src/data.json`，并把素材复制到 `remotion/public/assets/`（Remotion 用 `staticFile` 引用）。
### 7.2 渲染静音成片
```bash
cd "<skill>/scripts/remotion" && npm install   # 首次
node render.mjs --data src/data.json --out render --chrome "<Chrome路径>"
```
- `AudioDriven.tsx`：**视频时长 = 配音总时长**（`totalDuration`）。字幕按 `segments` 的 `start/end` 时间窗精确切换；B-roll 按段展示（Ken Burns 缓推），无素材段显示品牌占位卡；进度条；结尾 90 帧行动卡。
- `silent` 模式：无配音时间线时按字数均分（与原基础版一致）。
- 输出 `render/zgc-NN.mp4`（静音，供 Phase 8 混音）。单条失败不中断整体。

---

## Phase 8 — BGM 配乐（NEW）
```bash
"$PYTHON" "<skill>/scripts/bgm.py" --root . [--bgm-gain 0.18]
```
脚本逻辑：
- 读 `voiceovers.json` 取时长/主题 → 构造 SenseAudio 风格串（工厂/提效→`corporate, modern, clean, light electronic, uplifting` + 时长提示）。
- 调 SenseAudio `create`（instrumental, negative_tags 去人声）→ 轮询 → 下载 `bgm/zgc-NN.mp3`。
- ffmpeg 混音：`[配音]volume=1.0` + `[BGM]volume=0.18` → `amix` → `final/zgc-NN.mp4`（视频流 copy，音轨 aac）。BGM 音量压到不影响人声清晰。
- **降级**：无 `SENSEAUDIO_API_KEY` 或 BGM 生成失败 → 仅 mux 配音（无 BGM）；无配音 → 复制静音成片。输出 `final.json`。

---

## Phase 9 — 串联、降级与交付
### 9.1 重试与降级矩阵
| 环节 | 失败处理 | 降级产物 |
|------|---------|---------|
| 素材(5) | 三级重试仍空 | 品牌占位卡（Phase 7 显示） |
| 配音(6) | 段重试2次→静音占位；全失败 | 静音字幕片（`silent` 计时） |
| 渲染(7) | 单条异常捕获，continue | 其余正常出片 |
| BGM(8) | 无 Key / 生成失败 | 无 BGM 成片 |
| 任一阶段缺输入 | 脚本报缺文件并退出码 2 | 提示回到对应 Phase |

### 9.2 交付
`ffprobe` 校验 `final/*.mp4` 时长与 `render/*.mp4` 一致（混音不应改时长）；`present_files` 交付 `final/*.mp4` + `口播文案.md` + 中间 JSON。

---

## Troubleshooting
- **ASR `AuthFailure`**：密钥失效 → Phase 1.3 重填。
- **素材全 fallback**：图库 Key 未配或关键词太偏 → 配 Pexels/Pixabay Key，或 Phase 4 用更通用的英文 `keywords`。
- **TTS `AuthFailure`**：腾讯云未开通"语音合成"服务 → 控制台开通；新用户有免费额度。
- **Remotion 卡住**：确认 `--chrome` 真实存在 + `chromiumOptions` 带 `--no-sandbox`；核少时降 `render.mjs` 的 `concurrency`。
- **中文乱码**：系统需有 Microsoft YaHei/SimHei/Noto Sans SC（组件已优先指定）。
- **BGM 无声音**：检查 `SENSEAUDIO_API_KEY` 与配额；混音用 `-shortest` 以配音时长为准。
- **续跑**：Phase 3 已有 txt 跳过；Phase 6 已有 `voice/n.mp3` 可跳过（脚本未内置跳过，重跑会覆盖）；重渲染 `render/` 会被 overwrite。

## Resources
- `scripts/setup_check.py` — Phase 1 检测/安装/密钥校验（含图库、SenseAudio、TTS SDK）。
- `scripts/search_helpers.py` — Phase 2 解析 Agentkey 原始 JSON → 报表+链接。
- `scripts/transcribe.py` — Phase 3 下载+抽音频+腾讯云 ASR。
- `scripts/material_fetch.py` — Phase 5 高精度素材获取（调 media-downloader）。
- `scripts/tts_tencent.py` — Phase 6 情感配音生成（腾讯云长文本 TTS）+ 时间线。
- `scripts/build_remotion_data.py` — Phase 7 合并数据 + 素材入库。
- `scripts/remotion/` — Phase 7 Remotion 项目（AudioDriven 音频驱动组件 + render.mjs）。
- `scripts/bgm.py` — Phase 8 SenseAudio 配乐 + ffmpeg 混音。
- `references/mcp_tools.md` — Agentkey / douyin-mcp 工具名与参数。

## 测试场景（验收用）
1. 搜索近 7 天 "ERP" 相关关键词（多个热词分隔），取 10 个视频 → 走 Phase 2-3 得到 10 条文案（`transcripts/`）。
2. 以"掌工厂"工厂管理提效卖点走 Phase 4 → 10 条口播脚本（`scripts.json`，每段含 `keywords`）。
3. 走通 Phase 5→8 全链路 → 生成 10 个 `final/zgc-NN.mp4` 新视频（含素材、配音、字幕同步、BGM）。
