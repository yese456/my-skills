---
name: grok-skill
description: Consult the locally installed official Grok Build CLI for architecture review, code review, debugging, research, risk analysis, and independent second opinions. Use when the user asks Codex to ask Grok, consult Grok Build, get a Grok review, or compare Codex's judgment with Grok's; invoke the local official `grok` command and its native authentication and headless workflow.
---

# Grok Build + Codex 协作

把本机安装的官方 Grok Build 当作第二意见引擎。由 Codex 收集证据、限定问题、调用 Grok Build，再独立核验并整合结论。不要让 Grok Build 直接替代 Codex 执行任务。

## 解析本机 Grok Build

先运行：

```bash
scripts/resolve-grok-transport.sh
```

只接受 `transport=grok-build` 且 `status=ready`。默认查找 PATH 中的 `grok`；用户明确指定其他位置时，设置 `GROK_BUILD_BIN`。

认证只使用 Grok Build 官方支持的方式：

- 本机 `grok login` 产生的缓存认证；
- 当前进程中的 `XAI_API_KEY`。

不要读取、打印或复制 `~/.grok/auth.json` 的内容。只使用 Grok Build 原生配置与认证。

如果未安装，报告 `grok-build-not-installed`，给出官方安装文档并停止调用。

官方安装入口是 `curl -fsSL https://x.ai/cli/install.sh | bash`；受管环境也可使用官方 npm 包 `npm install -g @xai-official/grok`。安装属于外部写入，必须先取得用户授权。

如果未认证，报告 `grok-build-auth-required`，建议用户在交互终端运行 `grok login`，或为当前进程设置 `XAI_API_KEY`。不要擅自启动浏览器登录。

Grok Build 即使执行只读评审，也会在 `${GROK_HOME:-$HOME/.grok}` 写入会话、缓存和日志。受限或只读沙箱中若出现 `FS_OTHER` / `Read-only file system`，报告 `grok-home-read-only`，并仅申请 Grok Home 的必要写权限后重试；不要误判为认证或网络失败。工作区仍应保持只读权限。

## 整理咨询输入

把输入压缩成四块：

1. 目标：只写一个需要判断的问题。
2. 约束：列出平台、兼容性、性能、成本和上线边界。
3. 证据：只附相关代码、diff、日志、接口返回或已核实事实。
4. 输出：要求直接结论、主要风险、推荐方案和不确定项。

使用这个模板：

```text
你是独立的资深架构与代码审查助手。请基于证据判断，不要假设缺失事实。

目标：
<一个明确问题>

上下文与证据：
<相关文件片段、日志、接口返回、关键 diff>

约束：
<平台、兼容性、性能、成本、上线边界>

请输出：
1. 直接结论
2. 主要风险（按严重度排序）
3. 推荐方案及理由
4. 不确定项与需要补证的地方
```

不要发送密钥、Cookie、token、数据库密码、个人隐私或与判断无关的大段上下文。先对敏感数据脱敏。

## 调用 Grok Build

优先使用封装脚本，把提示词从标准输入传入：

```bash
scripts/consult-grok-build.sh --cwd /absolute/project/path <<'PROMPT'
<整理后的咨询提示词>
PROMPT
```

始终把 Codex 当前项目目录的绝对路径显式传给 `--cwd`。封装脚本不推测项目位置；缺少 `--cwd` 或传入相对路径时直接失败。Grok Build 收到的 `--cwd` 就是它的项目目录，因此显式传入后会与 Codex 当前项目目录一致。不要把 skill 自身目录误传为项目目录。

封装脚本使用官方 headless 单次调用 `grok -p`，默认：

- 使用本机已有登录或 `XAI_API_KEY`；
- 使用纯文本输出；
- 禁用子代理和 Web 搜索；
- 允许只读文件访问；
- 禁止 Bash 与编辑工具；
- 不自动批准有副作用的工具。

需要结构化原始输出时加 `--output-format json`。确实需要 Grok 自行联网研究时加 `--enable-web-search`，并在最终答复中说明启用了联网。跨模块架构分析、全仓审查或适合并行拆分的问题可加 `--enable-subagents`；简单第二意见保持默认关闭。需要指定模型时加 `--model <model-id>`；否则让本机 Grok Build 配置选择默认模型。

不要使用 `--always-approve`、`--permission-mode bypassPermissions` 或允许写入/执行命令的规则。Grok Build 的角色是审阅和判断，不是修改工作区。

直接调用时使用等价形态：

```bash
grok -p "<prompt>" \
  --cwd /absolute/project/path \
  --output-format plain \
  --permission-mode dontAsk \
  --allow Read \
  --deny Bash \
  --deny Edit \
  --disable-web-search \
  --no-subagents \
  --verbatim
```

## 核验和整合

收到 Grok 输出后：

1. 把它当作外部建议，不当作事实来源。
2. 对照本地代码、测试、日志或权威资料核验关键结论。
3. 明确区分 Grok 的判断、Codex 的核验结果和仍未确定的部分。
4. 只有用户明确要求时才完整转述 Grok 原文；默认给出精炼整合。

最终答复写清楚：

- 使用了本机 Grok Build，以及检测到的版本；
- 认证来源是本机登录还是 `XAI_API_KEY`，但不暴露凭据；
- 是否启用了 Grok Web 搜索；
- 是否启用了 Grok 子代理；
- Grok 的关键结论；
- Codex 的核验与最终判断。

调用失败时保留真实类型：未安装、未认证、Grok Home 只读、权限被拒、模型不可用、429、服务错误或超时。不要把失败包装成成功，也不要自动切换调用方式。

## 相关资源

- `references/transport.md`：Grok Build 检测、认证和安全调用约定。
- `scripts/resolve-grok-transport.sh`：只读检测本机 Grok Build 状态。
- `scripts/smoke-grok-config.sh`：运行不联网的配置自检。
- `scripts/consult-grok-build.sh`：执行受限的 headless 单次咨询。

## 维护一致性

在修改本 skill 后，全目录检查术语和配置来源。文档、脚本、元数据与示例只使用官方名称 `Grok Build`、命令 `grok` 和原生认证方式；不要为了说明迁移历史而重新写入已废弃的集成名称或兼容配置。完成修改后，针对用户要求移除的标识执行大小写不敏感的零命中扫描，并重新运行 skill 校验与脚本语法检查。

官方文档：

- https://docs.x.ai/build/overview
- https://docs.x.ai/build/cli/headless-scripting
- https://docs.x.ai/build/features/permissions
