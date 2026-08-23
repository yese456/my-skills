# Grok Skill Configuration

This skill lets Codex consult the locally installed official Grok Build CLI for architecture, code review, debugging, research, and tradeoff decisions.

## Prerequisites

Install the official CLI and verify it:

```bash
grok --version
```

Authenticate with either:

```bash
grok login
```

or, for CI/headless environments:

```bash
export XAI_API_KEY="xai-..."
```

Never commit the key or `~/.grok/auth.json`.

## Check the local setup

```bash
./scripts/resolve-grok-transport.sh
./scripts/smoke-grok-config.sh
```

A ready setup reports `transport=grok-build`, `status=ready`, the CLI version, and a credential-free authentication source. These checks do not send a network request.

## Run one consultation

```bash
printf '%s\n' 'Review this architecture and return a conclusion, risks, recommendation, and uncertainties.' | \
  ./scripts/consult-grok-build.sh --cwd /absolute/project/path
```

Options:

- `--model <model-id>` selects a model;
- `--output-format json` returns JSON;
- `--enable-web-search` allows Grok Build web research;
- `--enable-subagents` allows Grok Build parallel child sessions;
- `--prompt-file <path>` reads the prompt from a file;
- `--dry-run` validates the command without calling Grok.

The default call denies Bash and edit tools, and disables web search and subagents. Detection, authentication, and invocation all use the official Grok Build workflow.

`--cwd` is required and must be the absolute path of the current Codex project. Grok Build uses that path as its project directory; relative paths are rejected to prevent accidental execution from the skill directory or an unrelated shell directory.

Official documentation:

- https://docs.x.ai/build/overview
- https://docs.x.ai/build/cli/headless-scripting
- https://docs.x.ai/build/features/permissions
