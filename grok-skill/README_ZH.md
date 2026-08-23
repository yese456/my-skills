# Grok Skill 配置说明

这个 skill 让 Codex 调用本机官方 Grok Build CLI，把 Grok 作为架构设计、代码审查、故障判断、研究和方案取舍的第二意见来源。

## 前置条件

安装官方 CLI 后确认：

```bash
grok --version
```

认证二选一：

```bash
grok login
```

或在 CI/headless 环境设置：

```bash
export XAI_API_KEY="xai-..."
```

不要把 key 或 `~/.grok/auth.json` 提交到仓库。

## 自检

```bash
./scripts/resolve-grok-transport.sh
./scripts/smoke-grok-config.sh
```

成功时会显示 `transport=grok-build`、`status=ready`、CLI 版本和不含凭据的认证来源。自检不发送网络请求。

## 调用

```bash
printf '%s\n' '请评审这个架构方案，输出结论、风险、推荐路径和不确定项。' | \
  ./scripts/consult-grok-build.sh --cwd /absolute/project/path
```

可选参数：

- `--model <model-id>`：指定模型；
- `--output-format json`：返回 JSON；
- `--enable-web-search`：允许 Grok Build 联网研究；
- `--enable-subagents`：允许 Grok Build 使用并行子代理；
- `--prompt-file <path>`：从文件读取提示词；
- `--dry-run`：只验证命令形态，不调用 Grok。

默认调用禁止 Bash 和编辑工具，并禁用 Web 搜索与子代理。所有检测、认证和调用均通过官方 Grok Build 完成。

`--cwd` 是必填参数，必须传入 Codex 当前项目目录的绝对路径。Grok Build 会把这个目录作为自己的项目目录；脚本拒绝相对路径，避免从 skill 目录或其他 shell 目录误启动。

官方文档：

- https://docs.x.ai/build/overview
- https://docs.x.ai/build/cli/headless-scripting
- https://docs.x.ai/build/features/permissions
