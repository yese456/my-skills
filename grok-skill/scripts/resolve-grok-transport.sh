#!/usr/bin/env bash
set -euo pipefail

say() {
  printf '%s\n' "$*"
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

grok_bin="$(resolve_binary || true)"

if [[ -z "$grok_bin" ]]; then
  say "transport=grok-build"
  say "status=not-installed"
  say "grok_build=unset"
  say "version=unset"
  say "auth_source=unset"
  exit 1
fi

version="$($grok_bin --version 2>&1 || true)"
help_text="$($grok_bin --help 2>&1 || true)"

if [[ "$help_text" != *"Grok Build"* ]] || [[ "$help_text" != *"--single"* ]]; then
  say "transport=grok-build"
  say "status=not-grok-build"
  say "grok_build=$grok_bin"
  say "version=${version:-unset}"
  say "auth_source=unset"
  exit 1
fi

grok_home="${GROK_HOME:-${HOME}/.grok}"
auth_source="unset"
status="auth-required"

if [[ -n "${XAI_API_KEY:-}" ]]; then
  auth_source="XAI_API_KEY"
  status="ready"
elif [[ -f "$grok_home/auth.json" ]]; then
  auth_source="cached-login"
  status="ready"
fi

say "transport=grok-build"
say "status=$status"
say "grok_build=$grok_bin"
say "version=${version:-unset}"
say "auth_source=$auth_source"

[[ "$status" == "ready" ]]
