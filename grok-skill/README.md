# Grok Skill

让 Codex 通过本机安装的官方 Grok Build CLI 获取架构、代码、故障和方案决策的第二意见。

- 中文说明：[`README_ZH.md`](./README_ZH.md)
- English: [`README_EN.md`](./README_EN.md)
- xAI 官方文档：https://docs.x.ai/build/overview

快速自检：

```bash
./scripts/resolve-grok-transport.sh
./scripts/smoke-grok-config.sh
```

单次咨询：

```bash
printf '%s\n' '请审查这个方案并列出主要风险。' | \
  ./scripts/consult-grok-build.sh --cwd /absolute/project/path
```

本 skill 只使用官方 `grok` 命令，以及 Grok Build 自己的登录缓存或 `XAI_API_KEY`。

`--cwd` 必须显式传入 Codex 当前项目目录的绝对路径，确保 Grok Build 使用同一个项目目录。Web 搜索与子代理默认关闭，可分别用 `--enable-web-search` 和 `--enable-subagents` 按需启用。
