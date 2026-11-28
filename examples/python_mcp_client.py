"""Zero-dependency Python 3 client for PhuTnd Apify MCP Standby endpoints."""

from __future__ import annotations

import argparse
import json
import os
import ssl
import sys
import urllib.error
import urllib.request

try:
    import certifi  # type: ignore
except ImportError:
    certifi = None

ACTOR_SLUGS = (
    "ai-seo-site-readiness-mcp",
    "sec-edgar-filings-mcp",
    "us-federal-register-mcp",
    "vuln-supply-chain-mcp",
    "bulk-email-verifier-mcp",
    "website-contact-extractor-mcp",
    "fast-web-markdown-rag-mcp",
    "google-news-rss-mcp",
)


def _ssl_ctx() -> ssl.SSLContext:
    if certifi is not None:
        return ssl.create_default_context(cafile=certifi.where())
    return ssl.create_default_context()


def mcp_call(actor_slug: str, method: str, params: dict | None, token: str) -> dict:
    """Send a JSON-RPC 2.0 request to the live Apify Standby /mcp endpoint."""
    url = f"https://phutnd--{actor_slug}.apify.actor/mcp"
    body = {"jsonrpc": "2.0", "id": 1, "method": method}
    if params is not None:
        body["params"] = params

    req = urllib.request.Request(
        url,
        data=json.dumps(body).encode("utf-8"),
        method="POST",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
    )
    with urllib.request.urlopen(req, context=_ssl_ctx(), timeout=45.0) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def main() -> int:
    parser = argparse.ArgumentParser(description="Call PhuTnd Apify MCP Standby Servers")
    parser.add_argument("--actor", required=True, choices=ACTOR_SLUGS, help="Actor short slug")
    parser.add_argument("--list", action="store_true", help="List available MCP tools")
    parser.add_argument("--call", type=str, help="MCP tool name to invoke")
    parser.add_argument("--args", type=str, default="{}", help="JSON arguments for --call")
    args = parser.parse_args()

    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        print("ERROR: Set APIFY_TOKEN environment variable first.", file=sys.stderr)
        return 1

    if args.list:
        resp = mcp_call(args.actor, "tools/list", None, token)
        print(json.dumps(resp, indent=2))
        return 0

    if args.call:
        tool_args = json.loads(args.args)
        resp = mcp_call(args.actor, "tools/call", {"name": args.call, "arguments": tool_args}, token)
        print(json.dumps(resp, indent=2))
        return 0

    resp = mcp_call(args.actor, "initialize", {}, token)
    print(json.dumps(resp, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
