# Grok Build 本机调用约定

## 唯一 transport

只使用 xAI 官方 Grok Build CLI，命令名为 `grok`。

解析顺序：

1. 使用用户显式设置的 `GROK_BUILD_BIN`；
2. 否则使用 PATH 中的 `grok`；
3. 用 `grok --version` 和 `grok --help` 确认它是 Grok Build CLI。

## 认证

Grok Build 支持：

- `grok login` 保存的本机认证；
- `XAI_API_KEY`，适用于 CI 或 headless 环境。

检测认证时只判断 `XAI_API_KEY` 是否存在，或 `${GROK_HOME:-$HOME/.grok}/auth.json` 是否存在。不要读取或输出认证文件内容，不要打印 key 的任何片段。

## 本地写入要求

只读咨询仍会在 `${GROK_HOME:-$HOME/.grok}` 创建会话、缓存和日志。沙箱可以保持项目工作区只读，但必须允许 Grok Home 写入。若命令返回 `FS_OTHER` 或 `Read-only file system`：

1. 记录失败类型 `grok-home-read-only`；
2. 为 Grok CLI 申请最小必要的本地会话写权限；
3. 保持 `--deny Bash`、`--deny Edit` 和工作区只读约束；
4. 用同一提示词重试。

## 安全调用基线

咨询型调用使用 `grok -p`，并采用以下限制：

- `--permission-mode dontAsk`：headless 时不等待交互授权；
- `--allow Read`：只批准读取证据；
- `--deny Bash` 和 `--deny Edit`：阻止执行命令和修改文件；
- `--disable-web-search`：默认不联网；
- `--no-subagents`：保持单一第二意见；
- `--verbatim`：原样发送整理后的咨询提示词。

始终用 `--cwd` 显式传入 Codex 当前项目目录的绝对路径。封装脚本拒绝缺失、相对或不存在的目录，确保 Grok Build 与 Codex 使用同一项目根目录。

只有任务确实需要实时研究时才移除 `--disable-web-search`。只有跨模块分析、全仓审查或可并行拆分的复杂问题才移除 `--no-subagents`。不要使用 `--always-approve` 或 `bypassPermissions`。

## 能力开关矩阵

| 场景 | Web 搜索 | 子代理 |
| --- | --- | --- |
| 简单第二意见 | 关闭 | 关闭 |
| 本地代码审查 | 关闭 | 按规模启用 |
| 跨模块或全仓分析 | 关闭 | 启用 |
| 需要最新外部资料 | 启用 | 按复杂度启用 |

无论能力组合如何，都显式传入 Codex 当前项目目录的绝对 `--cwd`，并保持 Bash 与编辑工具禁止。

## 输出格式

- 默认使用 `plain`，便于 Codex阅读和整合；
- 需要机器处理元数据时使用 `json`；
- 只有调用方能正确处理 NDJSON 时才使用 streaming 格式。

## 状态与失败

`resolve-grok-transport.sh` 输出以下状态之一：

- `ready`：CLI 和认证信号都存在；
- `auth-required`：CLI 存在，但没有检测到登录缓存或 `XAI_API_KEY`；
- `not-installed`：没有找到 CLI；
- `not-grok-build`：指定命令未表现为官方 Grok Build CLI。

CLI 存在且已认证但无法创建本地会话时，调用层应额外报告 `grok-home-read-only`。

真实调用仍可能因登录过期、模型不可用、429、服务错误或网络超时而失败。保留原始失败类型，不要自动切换 transport。
