---
name: third-party-imagegen
description: Generate images through a user-configured OpenAI-compatible relay when the user requests gpt-image-2 or gpt-image-2.5 instead of Codex's built-in image generator.
---

# Third-Party ImageGen

Use this skill when the user explicitly requests a third-party OpenAI-compatible relay, a custom `OPENAI_BASE_URL`, or a specific relay image model such as `gpt-image-2` or `gpt-image-2.5`.

## Requirements

- `OPENAI_API_KEY` must be set in the process environment. Never ask the user to paste it into chat.
- `OPENAI_BASE_URL` must point to the relay's API root, normally ending in `/v1`.
- The relay must expose `POST /v1/images/generations` and return either `data[].b64_json` or `data[].url`.
- Supported model families are `gpt-image-2`, `gpt-image-2.5`, and provider-specific `gpt-image-2.5-*` aliases.

The Codex conversation model and the image model are separate. Do not assume that selecting `gpt-5.6-sol` selects the image model.

## Workflow

1. Use the relay only when the user asks for it or names one of its models. Otherwise use the built-in image generation workflow.
2. Confirm that `OPENAI_API_KEY` and `OPENAI_BASE_URL` are present without printing their values.
3. Ask for or infer the requested image prompt, size, and output path. Prefer `1024x1024`, `1024x1536`, or `1536x1024` for a first request.
4. Run `scripts/generate_relay_image.py`. It intentionally sends a minimal request containing `model`, `prompt`, and `size`; this is important for relays that reject optional fields such as `quality`, `moderation`, or `output_format`.
5. The script sends a normal browser-compatible `User-Agent` because some WAF/Cloudflare configurations reject Python's default `Python-urllib` fingerprint. Override it with `--user-agent` or `THIRD_PARTY_IMAGEGEN_USER_AGENT` if the relay documents a required value.
6. Add `--quality` only when the user explicitly requests it and the relay documents support for it.
7. Never overwrite an existing output unless the user explicitly asks for replacement or `--force` is used.
8. Inspect the generated file when practical and report the absolute path, model, endpoint family, and any relay error.

## Invocation examples

In chat, prefer an explicit request such as:

```text
$third-party-imagegen Use the configured OpenAI-compatible relay and model gpt-image-2.5. Generate a white-robed sword immortal flying over a sea of clouds. Save it to outputs/jianxian.png.
```

For a direct local run:

```powershell
python "$env:USERPROFILE\.codex\skills\third-party-imagegen\scripts\generate_relay_image.py" `
  --model gpt-image-2.5 `
  --prompt "A white-robed sword immortal flying over a sea of clouds, Chinese xianxia fantasy art, no text, no watermark" `
  --size 1024x1536 `
  --out "outputs\jianxian.png"
```

## Troubleshooting

- `OPENAI_API_KEY is not set`: configure the environment variable and restart Codex App.
- `404 model not found`: use the exact model ID exposed by the relay, such as `gpt-image-2.5-flare` or `gpt-image-2.5-sunburst`.
- `403 error code 1010`: the relay's WAF/Cloudflare layer rejected the client fingerprint. The script already uses a browser-compatible User-Agent; try the relay's documented User-Agent via `--user-agent` or `THIRD_PARTY_IMAGEGEN_USER_AGENT`. Do not blindly retry 403 responses because a successful retry could duplicate a billed request.
- Other `403 request blocked` responses: check relay permissions, model access, quota, or content policy.
- Minimal request succeeds but the bundled `imagegen` CLI fails: the relay likely rejects optional request fields. Keep using this skill's minimal script or widen the relay's Images API parameter compatibility.

Do not modify the system `imagegen` skill or its bundled script; this skill exists to provide a relay-specific minimal request path.
