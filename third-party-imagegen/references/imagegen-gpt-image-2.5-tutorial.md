# Codex App + OpenAI 兼容转发服务生图教程

本教程用于通过第三方 OpenAI 兼容服务调用以下图片模型：

- `gpt-image-2`
- `gpt-image-2.5`
- 服务商提供的 `gpt-image-2.5-*` 别名
- `grok-imagine-image-2.0`
- `grok-imagine-image-quality`

其中 Grok 模型由转发服务内部的 xAI 图片适配器路由到对应的上游服务。对 Codex skill 来说，统一使用转发服务暴露的 Images API，不直接调用 `/v1/responses`。

## 1. 模型与接口

`gpt-5.6-sol` 等对话模型负责理解指令；真正生成图片的是请求中 `model` 字段指定的图片模型。转发服务需要提供：

```text
POST /v1/images/generations
```

并支持返回 `data[].b64_json` 或 `data[].url`。

模型名决定上游路由：

```json
{
  "model": "gpt-image-2.5"
}
```

或：

```json
{
  "model": "grok-imagine-image-2.0"
}
```

不要把图片请求发送到：

```text
/v1/responses
```

如果服务返回“model is only supported on `/v1/images/generations` and `/v1/images/edits`”，说明客户端使用了错误的接口路由。

## 2. 配置环境变量

你需要从第三方中继服务获取两个值：

- `OPENAI_API_KEY`：中继服务 API 密钥；
- `OPENAI_BASE_URL`：中继地址，通常以 `/v1` 结尾，例如 `https://your-relay.example.com/v1`。

不要把真实密钥发送到聊天或提交到 Git。设置后重启 Codex App，使它继承新的环境变量。

### Windows：推荐使用 PowerShell 持久设置

打开 PowerShell，逐行执行：

```powershell
[Environment]::SetEnvironmentVariable("OPENAI_API_KEY", "你的API密钥", "User")
[Environment]::SetEnvironmentVariable("OPENAI_BASE_URL", "https://你的中继地址/v1", "User")
```

这里的 `"User"` 不是让你填写用户名，而是 Windows 环境变量的作用范围，表示“当前用户”。执行后完全退出并重新打开 Codex App。

也可以通过图形界面设置：开始菜单搜索“环境变量” → 打开“编辑账户的环境变量” → 点击“新建” → 分别添加 `OPENAI_API_KEY` 和 `OPENAI_BASE_URL` → 确定 → 重启 Codex App。

只对当前 PowerShell 窗口临时设置时，使用：

```powershell
$env:OPENAI_API_KEY = "你的API密钥"
$env:OPENAI_BASE_URL = "https://你的中继地址/v1"
```

检查是否配置成功（不会显示密钥内容）：

```powershell
if ($env:OPENAI_API_KEY) { "API key 已设置" } else { "API key 未设置" }
if ($env:OPENAI_BASE_URL) { "Base URL 已设置" } else { "Base URL 未设置" }
```

### Linux：写入 shell 配置文件

在终端执行下面命令，将值追加到 Bash 配置文件：

```bash
printf '\nexport OPENAI_API_KEY="你的API密钥"\n' >> ~/.bashrc
printf 'export OPENAI_BASE_URL="https://你的中继地址/v1"\n' >> ~/.bashrc
source ~/.bashrc
```

如果使用 Zsh，把 `~/.bashrc` 替换为 `~/.zshrc`。临时设置只需在当前终端执行：

```bash
export OPENAI_API_KEY="你的API密钥"
export OPENAI_BASE_URL="https://你的中继地址/v1"
```

### macOS：写入 Zsh 配置文件

macOS 默认使用 Zsh，在终端执行下面命令：

```bash
printf '\nexport OPENAI_API_KEY="你的API密钥"\n' >> ~/.zshrc
printf 'export OPENAI_BASE_URL="https://你的中继地址/v1"\n' >> ~/.zshrc
source ~/.zshrc
```

只对当前终端临时设置：

```bash
export OPENAI_API_KEY="你的API密钥"
export OPENAI_BASE_URL="https://你的中继地址/v1"
```

设置后重新打开 Codex App；如果 App 已经运行，需要完全退出后再启动。

## 3. 在 Codex 中调用

使用 GPT Image：

```text
$third-party-imagegen 使用配置好的 OpenAI 兼容转发服务和 gpt-image-2.5，
生成一张白衣剑仙御剑飞过云海群山的竖版国风仙侠插画，尺寸 1024x1536，
电影级光影，高细节，无文字、无水印，保存到 outputs/jianxian.png。
```

使用 Grok Imagine：

```text
$third-party-imagegen 使用配置好的 OpenAI 兼容转发服务和 grok-imagine-image-2.0，
生成一张霓虹新艾利都街景，二次元游戏宣传图风格，尺寸 1536x1024，
无文字、无水印，保存到 outputs/new-eridu.png。
```

也可以使用：

```text
$third-party-imagegen 使用 grok-imagine-image-quality 生成一张绝区零女性角色群像海报，
高细节、霓虹都市背景、无文字、无水印，保存到 outputs/zzz-women.png。
```

若服务商使用精确别名，请使用服务商实际公布的模型 ID，例如：

```text
gpt-image-2.5-flare
gpt-image-2.5-sunburst
```

## 4. PowerShell 最小测试

```powershell
Test-Path Env:OPENAI_API_KEY
$env:OPENAI_BASE_URL

$body = @{
  model  = "grok-imagine-image-2.0"
  prompt = "A neon New Eridu street scene, cinematic anime game key art, no text, no watermark"
  size   = "1536x1024"
} | ConvertTo-Json

$result = Invoke-RestMethod `
  -Uri "$env:OPENAI_BASE_URL/images/generations" `
  -Method Post `
  -Headers @{ Authorization = "Bearer $env:OPENAI_API_KEY" } `
  -ContentType "application/json" `
  -Body $body

$bytes = [Convert]::FromBase64String($result.data[0].b64_json)
[IO.File]::WriteAllBytes("outputs\new-eridu-grok.png", $bytes)
```

将 `model` 改成 `gpt-image-2.5` 或 `grok-imagine-image-quality`，即可测试其他模型。

## 5. Cloudflare/WAF 与 Python 客户端兼容

部分转发服务会拦截 Python 默认的 `Python-urllib` 请求特征，返回 `403` 或 `error code: 1010`。本 Skill 默认发送浏览器兼容的 `User-Agent`，并且不会自动重试 403，避免重复计费。

如果服务商要求特定请求头，可以设置：

```powershell
$env:THIRD_PARTY_IMAGEGEN_USER_AGENT = "服务商要求的 User-Agent"
```

或者使用参数：

```powershell
--user-agent "服务商要求的 User-Agent"
```

## 6. 常见问题

- `OPENAI_API_KEY is not set`：设置中继服务环境变量并重启 Codex App。
- `404 model not found`：使用服务商实际注册的模型 ID。
- `503 ... only supported on /v1/images/generations and /v1/images/edits`：检查客户端是否错误调用了 `/v1/responses`。
- `403 error code 1010`：检查 WAF/Cloudflare 的 User-Agent 要求。
- 最小请求成功但其他脚本失败：转发层可能拒绝 `quality`、`output_format`、`moderation` 等额外字段。
- Grok 请求失败：确认中继服务已启用 `grok-imagine-image-2.0` 或 `grok-imagine-image-quality`，并确认请求使用的是精确模型名。

## 7. Skill 直接运行

```powershell
python "$env:USERPROFILE\.codex\skills\third-party-imagegen\scripts\generate_relay_image.py" `
  --model grok-imagine-image-2.0 `
  --prompt "霓虹新艾利都街景，二次元游戏宣传图风格，高细节，无文字，无水印" `
  --size 1536x1024 `
  --out "outputs\new-eridu-grok.png"
```

或者：

```powershell
python "$env:USERPROFILE\.codex\skills\third-party-imagegen\scripts\generate_relay_image.py" `
  --model grok-imagine-image-quality `
  --prompt "绝区零女性角色群像海报，霓虹都市背景，高细节，无文字，无水印" `
  --size 1536x1024 `
  --out "outputs\zzz-women-grok-quality.png"
```

参考：[Codex 图像生成](https://learn.chatgpt.com/docs/image-generation)、[OpenAI Image Generation API](https://developers.openai.com/api/docs/guides/image-generation)。
