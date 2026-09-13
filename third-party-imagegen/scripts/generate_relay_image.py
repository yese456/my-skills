"""Generate one image through an OpenAI-compatible Images API relay."""

from __future__ import annotations

import argparse
import base64
import json
import os
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

DEFAULT_USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 Chrome/131.0 Safari/537.36"
)
SUPPORTED_EXACT_MODELS = {
    "gpt-image-2",
    "gpt-image-2.5",
    "grok-imagine-image-2.0",
    "grok-imagine-image-quality",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", default="gpt-image-2.5")
    parser.add_argument("--prompt", required=True)
    parser.add_argument("--size", default="1024x1024")
    parser.add_argument("--quality", choices=("low", "medium", "high", "xhigh", "max", "auto"))
    parser.add_argument(
        "--user-agent",
        default=os.getenv("THIRD_PARTY_IMAGEGEN_USER_AGENT", DEFAULT_USER_AGENT),
        help="HTTP User-Agent for relays protected by a WAF or Cloudflare",
    )
    parser.add_argument("--out", default="outputs/relay-image.png")
    parser.add_argument("--force", action="store_true")
    return parser.parse_args()


def validate_model(model: str) -> None:
    if model in SUPPORTED_EXACT_MODELS or model.startswith("gpt-image-2.5-"):
        return
    supported = ", ".join(sorted(SUPPORTED_EXACT_MODELS))
    raise SystemExit(
        f"--model must be one of: {supported}, or a gpt-image-2.5-* relay alias"
    )


def main() -> int:
    args = parse_args()
    validate_model(args.model)
    api_key = os.getenv("OPENAI_API_KEY")
    base_url = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
    if not api_key:
        raise SystemExit("OPENAI_API_KEY is not set")

    output = Path(args.out).expanduser().resolve()
    if output.exists() and not args.force:
        raise SystemExit(f"Output already exists; use --force to replace it: {output}")
    output.parent.mkdir(parents=True, exist_ok=True)

    payload = {"model": args.model, "prompt": args.prompt, "size": args.size}
    if args.quality is not None:
        payload["quality"] = args.quality

    endpoint = f"{base_url}/images/generations"
    request = Request(
        endpoint,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": args.user_agent,
        },
        method="POST",
    )
    try:
        with urlopen(request, timeout=180) as response:
            result = json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:2000]
        if exc.code == 403 and "1010" in detail:
            detail += (
                "\nHint: the relay/WAF rejected the client fingerprint. "
                "Try a relay-approved User-Agent with --user-agent or "
                "THIRD_PARTY_IMAGEGEN_USER_AGENT; the script will not retry a 403 automatically."
            )
        raise SystemExit(f"Relay returned HTTP {exc.code}: {detail}") from exc
    except URLError as exc:
        raise SystemExit(f"Could not reach relay: {exc.reason}") from exc

    data = result.get("data") or []
    if not data:
        raise SystemExit(f"The relay returned no image data: {json.dumps(result)[:2000]}")
    item = data[0]
    b64_json = item.get("b64_json")
    image_url = item.get("url")
    if b64_json:
        output.write_bytes(base64.b64decode(b64_json))
    elif image_url:
        image_request = Request(image_url, headers={"Authorization": f"Bearer {api_key}"})
        with urlopen(image_request, timeout=180) as response:
            output.write_bytes(response.read())
    else:
        raise SystemExit("The relay response contained neither data[].b64_json nor data[].url")

    print(f"Generated {output}")
    print(f"Model: {args.model}")
    print(f"Endpoint: {endpoint}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
