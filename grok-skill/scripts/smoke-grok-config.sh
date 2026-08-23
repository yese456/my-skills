#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

say() {
  printf '%s\n' "$*"
}

fail() {
  say "结果: 失败 ($*)"
  exit 1
}

resolve_output="$($ROOT_DIR/scripts/resolve-grok-transport.sh 2>&1)" || {
  say "Grok Build 配置自检"
  say "$resolve_output"
  fail "本机 Grok Build 未就绪"
}

say "Grok Build 配置自检"
say "$resolve_output"

transport=""
status=""
while IFS= read -r line; do
  case "$line" in
    transport=*) transport="${line#transport=}" ;;
    status=*) status="${line#status=}" ;;
  esac
done <<<"$resolve_output"

[[ "$transport" == "grok-build" ]] || fail "transport 不正确"
[[ "$status" == "ready" ]] || fail "CLI 或认证未就绪"

say "结果: 通过（仅完成本地检测，未发送网络请求）"
