"""Offline integrity tests for D:\\money\\distribution\\apify-mcp-starter-kit."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import unittest

KIT_DIR = Path(__file__).resolve().parent.parent

EXPECTED_SLUGS = (
    "ai-seo-site-readiness-mcp",
    "sec-edgar-filings-mcp",
    "us-federal-register-mcp",
    "vuln-supply-chain-mcp",
    "bulk-email-verifier-mcp",
    "website-contact-extractor-mcp",
    "fast-web-markdown-rag-mcp",
    "google-news-rss-mcp",
)


class StarterKitTests(unittest.TestCase):
    def test_mcp_client_configs_cover_all_8_actors(self) -> None:
        for rel in ("configs/claude_desktop_config.json", "configs/cursor_mcp.json"):
            data = json.loads((KIT_DIR / rel).read_text(encoding="utf-8"))
            servers = data.get("mcpServers") or {}
            self.assertEqual(len(servers), 8, rel)
            urls = " ".join(s.get("url", "") for s in servers.values())
            for slug in EXPECTED_SLUGS:
                self.assertIn(f"https://phutnd--{slug}.apify.actor/mcp", urls)

    def test_n8n_workflows_valid_and_env_token_only(self) -> None:
        w1 = json.loads((KIT_DIR / "workflows/n8n-b2b-lead-enrichment-and-email-verifier.json").read_text(encoding="utf-8"))
        w2 = json.loads((KIT_DIR / "workflows/n8n-ai-news-and-rag-markdown-digest.json").read_text(encoding="utf-8"))
        for wf in (w1, w2):
            self.assertGreaterEqual(len(wf.get("nodes") or []), 5)
            self.assertGreaterEqual(len(wf.get("connections") or {}), 4)
            raw = json.dumps(wf)
            self.assertIn("PhuTnd~", raw)
            self.assertIn("$env.APIFY_TOKEN", raw)

    def test_python_client_module_slugs_and_glama_manifest(self) -> None:
        spec = importlib.util.spec_from_file_location("python_mcp_client", KIT_DIR / "examples/python_mcp_client.py")
        assert spec and spec.loader
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        self.assertEqual(tuple(mod.ACTOR_SLUGS), EXPECTED_SLUGS)

        glama = json.loads((KIT_DIR / "glama.json").read_text(encoding="utf-8"))
        self.assertIn("lungmat8", glama.get("maintainers") or [])

    def test_zero_secrets_in_starter_kit(self) -> None:
        prefixes = ("apify_" + "api_", "gh" + "p_", "github_" + "pat_")
        for p in KIT_DIR.rglob("*"):
            if not p.is_file() or "__pycache__" in p.parts:
                continue
            txt = p.read_text(encoding="utf-8", errors="ignore")
            for bad in prefixes:
                self.assertNotIn(bad, txt, f"Secret prefix found in {p}")


if __name__ == "__main__":
    unittest.main()
