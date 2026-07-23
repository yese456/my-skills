# 给接收方的快速上手说明（douyin-copywriting-pipeline）

这个 Skill 只做一件事：**抖音热门视频 → 下载 → 腾讯云 ASR 转写 → 总结 → 改写成“掌工厂”口播文案**，到文案交付为止，**不生成视频**。

压缩包发给你之后，不能直接解压就用，需要完成下面 5 步配置。配置成本很低，全程约 5 分钟。

---

## 第 1 步：解压到正确位置

把 `douyin-copywriting-pipeline/` 整目录放到你的 WorkBuddy skills 目录下：

```
Windows:  C:/Users/<你的用户名>/.workbuddy/skills/douyin-copywriting-pipeline/
macOS:    /Users/<你的用户名>/.workbuddy/skills/douyin-copywriting-pipeline/
Linux:    /home/<你的用户名>/.workbuddy/skills/douyin-copywriting-pipeline/
```

（若用 WorkBuddy 的“导入 Skill”功能，按界面提示指向解压目录即可。）

---

## 第 2 步：安装 Python 依赖（必需）

需要 Python 3.10+。在终端执行：

```bash
python3 -m pip install tencentcloud-sdk-python-asr requests
```

---

## 第 3 步：安装系统工具（必需）

- `ffmpeg`：从 https://ffmpeg.org 下载并加入 PATH，验证 `ffmpeg -version`。
- `curl`：Windows 一般自带；macOS/Linux 自带。验证 `curl --version`。

---

## 第 4 步：配置你自己的腾讯云 ASR 密钥（必需）

在工作目录（你打算跑任务的目录）下新建 `.env` 文件，内容：

```env
TENCENT_SECRET_ID=你的腾讯云SecretId
TENCENT_SECRET_KEY=你的腾讯云SecretKey
```

密钥要求：
- 腾讯云账号已开通“语音识别 ASR”服务；
- 该 SecretId/Key 拥有 ASR 接口权限；
- 不需要 TTS、不需要图库、不需要 BGM。

> 不要把自己或别人的 `.env` 一起打包发给他人，密钥会泄露。

---

## 第 5 步：连接 MCP 连接器（必需）

这个 Skill **不会把 MCP 连接器一起打包**，接收方必须在自己的 WorkBuddy 里单独启用。

### 必需：`agentkey`

用途：搜索抖音热门视频，生成 `raw_search/*.json`、`videos_consolidated.json` 和 `report.md`。

配置方式：

1. 打开 WorkBuddy 的连接器 / MCP 管理入口。
2. 搜索或找到 `agentkey`。
3. 点击连接 / 启用，并按提示完成授权。
4. 确认状态为已连接 / connected。

如果没配置 `agentkey`，就不能按关键词搜索抖音热门视频。

### 可选但推荐：`douyin-mcp`

用途：当视频下载地址过期、分享链接无法直接下载时，作为兜底解析视频信息和下载地址。

配置方式同上：在 WorkBuddy 连接器 / MCP 管理入口中启用 `douyin-mcp`。

如果不配置 `douyin-mcp`，搜索仍可用，但部分视频下载失败时少一个兜底方案。

更详细的 MCP 说明见：

```text
references/mcp_tools.md
```

---

## 配置完成后：跑一次自检

```bash
PYTHON_BIN="python3"   # 或你的 WorkBuddy 托管运行时路径
"$PYTHON_BIN" "<skill>/scripts/setup_check.py" --check
```

应全部 OK：`ffmpeg`、`tencent_secret_id`、`tencent_secret_key`、`tencent_sdk_asr`、`tencent_creds_valid`、`requests`。

---

## 最小可用依赖清单（一句话）

Python 3.10+ + ffmpeg + curl + `tencentcloud-sdk-python-asr` + `requests` + 工作目录 `.env` 里的腾讯云 ASR 密钥 + 已连接的 `agentkey`。满足这 6 项即可跑完整个文案链路，不涉及任何视频生成。
