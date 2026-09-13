---
name: third-party-imagegen
description: Generate images through a user-configured OpenAI-compatible relay when the user requests gpt-image-2, gpt-image-2.5, grok-imagine-image-2.0, or grok-imagine-image-quality instead of Codex's built-in image generator.
---

# Third-Party ImageGen

Use this skill when the user explicitly requests a third-party OpenAI-compatible relay, a custom `OPENAI_BASE_URL`, or one of the supported relay image models: `gpt-image-2`, `gpt-image-2.5`, `grok-imagine-image-2.0`, or `grok-imagine-image-quality`.

## Requirements

- `OPENAI_API_KEY` must be set in the process environment. Never ask the user to paste it into chat.
- `OPENAI_BASE_URL` must point to the relay's API root, normally ending in `/v1`.
- The relay must expose `POST /v1/images/generations` and return either `data[].b64_json` or `data[].url`.
- Supported models are `gpt-image-2`, `gpt-image-2.5`, provider-specific `gpt-image-2.5-*` aliases, `grok-imagine-image-2.0`, and `grok-imagine-image-quality`.
- The two Grok model IDs are routed by the configured relay to the upstream xAI image adapter. This skill sends the same minimal Images API request shape for all supported models; it does not call `/v1/responses`.

The Codex conversation model and the image model are separate. Do not assume that selecting a chat model in the Codex model picker selects the image model or changes the API route.

## Workflow

1. Use the relay only when the user asks for it or names one of the supported models. Otherwise use the built-in image generation workflow.
2. Confirm that `OPENAI_API_KEY` and `OPENAI_BASE_URL` are present without printing their values.
3. Ask for or infer the requested image prompt, size, and output path. Prefer `1024x1024`, `1024x1536`, or `1536x1024` for a first request.
4. Run `scripts/generate_relay_image.py`. It intentionally sends a minimal request containing `model`, `prompt`, and `size`; this is important for relays that reject optional fields such as `quality`, `moderation`, or `output_format`.
5. The script sends a normal browser-compatible `User-Agent` because some WAF/Cloudflare configurations reject Python's default `Python-urllib` fingerprint. Override it with `--user-agent` or `THIRD_PARTY_IMAGEGEN_USER_AGENT` if the relay documents a required value.
6. Add `--quality` only when the user explicitly requests it and the relay documents support for it. Do not infer that `grok-imagine-image-quality` is a `quality` parameter; it is a model ID.
7. Never overwrite an existing output unless the user explicitly asks for replacement or `--force` is used.
8. Inspect the generated file when practical and report the absolute path, model, endpoint family, and any relay error.

## Invocation examples

In chat, prefer an explicit request such as:

```text
$third-party-imagegen Use the configured OpenAI-compatible relay and model grok-imagine-image-2.0. Generate a neon New Eridu street scene. Save it to outputs/new-eridu.png.
```

For a direct local run:

```powershell
python "$env:USERPROFILE\.codex\skills\third-party-imagegen\scripts\generate_relay_image.py" `
  --model grok-imagine-image-2.0 `
  --prompt "A neon New Eridu street scene, cinematic anime game key art, no text, no watermark" `
  --size 1536x1024 `
  --out "outputs\new-eridu.png"
```

## Troubleshooting

- `OPENAI_API_KEY is not set`: configure the relay key and restart Codex App.
- `404 model not found`: use the exact model ID exposed by the relay, including `grok-imagine-image-2.0` or `grok-imagine-image-quality` if those are the IDs published by the relay.
- `503 ... only supported on /v1/images/generations and /v1/images/edits`: the request was sent to the wrong route, commonly `/v1/responses`; use this skill's script or configure the client to call `/images/generations`.
- `403 error code 1010`: the relay's WAF/Cloudflare layer rejected the client fingerprint. The script already uses a browser-compatible User-Agent; try a relay-approved User-Agent with `--user-agent` or `THIRD_PARTY_IMAGEGEN_USER_AGENT`. Do not blindly retry 403 responses because a successful retry could duplicate a billed request.
- Other `403 request blocked` responses: check relay permissions, model access, quota, or content policy.
- Minimal request succeeds but the bundled `imagegen` CLI fails: the relay likely rejects optional request fields. Keep using this skill's minimal script or widen the relay's Images API parameter compatibility.

Do not modify the system `imagegen` skill or its bundled script; this skill exists to provide a relay-specific minimal request path.
