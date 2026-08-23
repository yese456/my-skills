#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'EOF'
Usage: consult-grok-build.sh [options]

Read the consultation prompt from stdin, or pass --prompt-file PATH.

Options:
  --cwd PATH                 Required Codex project directory for Grok Build
  --model MODEL              Override the configured model
  --output-format FORMAT     plain or json (default: plain)
  --prompt-file PATH         Read the prompt from a file instead of stdin
  --enable-web-search        Allow Grok Build web search/fetch tools
  --enable-subagents         Allow Grok Build parallel child sessions
  --dry-run                  Validate and print the command shape without calling Grok
  -h, --help                 Show this help
EOF
}

fail() {
  printf 'error: %s\n' "$*" >&2
  exit 1
}

resolve_binary() {
  local requested="${GROK_BUILD_BIN:-grok}"

  if [[ "$requested" == */* ]]; then
    [[ -x "$requested" ]] || return 1
    printf '%s\n' "$requested"
    return
  fi

  command -v "$requested" 2>/dev/null
}

cwd=""
model=""
output_format="plain"
prompt_file=""
enable_web_search="false"
enable_subagents="false"
dry_run="false"

while (( $# > 0 )); do
  case "$1" in
    --cwd)
      (( $# >= 2 )) || fail "--cwd requires a value"
      cwd="$2"
      shift 2
      ;;
    --model)
      (( $# >= 2 )) || fail "--model requires a value"
      model="$2"
      shift 2
      ;;
    --output-format)
      (( $# >= 2 )) || fail "--output-format requires a value"
      output_format="$2"
      shift 2
      ;;
    --prompt-file)
      (( $# >= 2 )) || fail "--prompt-file requires a value"
      prompt_file="$2"
      shift 2
      ;;
    --enable-web-search)
      enable_web_search="true"
      shift
      ;;
    --enable-subagents)
      enable_subagents="true"
      shift
      ;;
    --dry-run)
      dry_run="true"
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      fail "unknown option: $1"
      ;;
  esac
done

[[ -n "$cwd" ]] || fail "--cwd is required; pass the absolute Codex project directory"
[[ "$cwd" == /* ]] || fail "--cwd must be an absolute path: $cwd"
[[ -d "$cwd" ]] || fail "working directory does not exist: $cwd"
cwd="$(cd "$cwd" && pwd -P)"
case "$output_format" in
  plain|json) ;;
  *) fail "output format must be plain or json" ;;
esac

grok_bin="$(resolve_binary || true)"
[[ -n "$grok_bin" ]] || fail "Grok Build CLI not found; install the official 'grok' command"

help_text="$($grok_bin --help 2>&1 || true)"
[[ "$help_text" == *"Grok Build"* ]] || fail "resolved command is not the official Grok Build CLI: $grok_bin"

prompt_source="/dev/stdin"
if [[ -n "$prompt_file" ]]; then
  [[ -r "$prompt_file" ]] || fail "prompt file is not readable: $prompt_file"
  [[ -s "$prompt_file" ]] || fail "prompt file is empty: $prompt_file"
  prompt_source="$prompt_file"
else
  [[ ! -t 0 ]] || fail "pass a prompt on stdin or with --prompt-file"
fi

grok_home="${GROK_HOME:-${HOME}/.grok}"
auth_source="unset"
if [[ -n "${XAI_API_KEY:-}" ]]; then
  auth_source="XAI_API_KEY"
elif [[ -f "$grok_home/auth.json" ]]; then
  auth_source="cached-login"
fi

args=(
  --prompt-file "$prompt_source"
  --cwd "$cwd"
  --output-format "$output_format"
  --permission-mode dontAsk
  --allow Read
  --deny Bash
  --deny Edit
  --verbatim
)

if [[ "$enable_web_search" != "true" ]]; then
  args+=(--disable-web-search)
fi
if [[ "$enable_subagents" != "true" ]]; then
  args+=(--no-subagents)
fi
if [[ -n "$model" ]]; then
  args+=(--model "$model")
fi

if [[ "$dry_run" == "true" ]]; then
  if [[ "$prompt_source" == "/dev/stdin" ]]; then
    prompt="$(</dev/stdin)"
  else
    prompt="$(<"$prompt_source")"
  fi
  [[ -n "$prompt" ]] || fail "prompt is empty"

  printf 'transport=grok-build\n'
  printf 'grok_build=%s\n' "$grok_bin"
  printf 'auth_source=%s\n' "$auth_source"
  printf 'cwd=%s\n' "$cwd"
  printf 'output_format=%s\n' "$output_format"
  printf 'web_search=%s\n' "$enable_web_search"
  printf 'subagents=%s\n' "$enable_subagents"
  printf 'model=%s\n' "${model:-configured-default}"
  printf 'prompt_bytes=%s\n' "${#prompt}"
  printf 'command=%q' "$grok_bin"
  for arg in "${args[@]}"; do
    if [[ "$arg" == "$prompt_source" ]]; then
      printf ' %q' '<prompt-source>'
      continue
    fi
    printf ' %q' "$arg"
  done
  printf '\n'
  exit 0
fi

[[ "$auth_source" != "unset" ]] || fail "Grok Build authentication required; run 'grok login' or set XAI_API_KEY"

exec "$grok_bin" "${args[@]}"
