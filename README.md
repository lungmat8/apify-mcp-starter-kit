# Zero-Browser Apify + MCP Servers Starter Kit (`PhuTnd`)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A lightweight suite of **8 pure-HTTP / protocol-level MCP Servers & Apify Actors** written in Python 3.12 (`stdlib + certifi`). Zero headless Chromium overhead, ~2.5–4.5s cold run times, transparent Pay-Per-Event pricing — paired with ready-to-import **n8n workflows**, **Claude Desktop / Cursor MCP configs**, and a **zero-dependency Python MCP client**.

Repository: [`https://github.com/lungmat8/apify-mcp-starter-kit`](https://github.com/lungmat8/apify-mcp-starter-kit)

---

## Live Actors & MCP Standby Catalog

| # | Name | Primary Use Case & Tools | Apify Store | MCP Standby Endpoint | Base / Primary PPE |
|---|---|---|---|---|---|
| 1 | **AI & SEO Site Readiness MCP** | `/llms.txt`, `GPTBot`/`ClaudeBot` robots.txt, XML sitemap, DNS & TLS (`audit_site_readiness`, `check_ai_crawler_access`, `validate_llms_txt`) | [Live on Apify](https://apify.com/phutnd/ai-seo-site-readiness-mcp) | `https://phutnd--ai-seo-site-readiness-mcp.apify.actor/mcp` | `$0.0005` + `$0.015/domain` |
| 2 | **SEC EDGAR Filings & Insider Trades MCP** | US SEC `10-K`/`10-Q`/`8-K`, normalized XBRL financials & Form 4 XML insider trades (`get_company_filings`, `get_financial_facts`, `get_insider_trades`) | [Live on Apify](https://apify.com/phutnd/sec-edgar-filings-mcp) | `https://phutnd--sec-edgar-filings-mcp.apify.actor/mcp` | `$0.0005` + `$0.005–$0.010` |
| 3 | **US Federal Register Monitor MCP** | Final/proposed rules, executive orders, CFR citations & comment deadlines (`search_federal_register`, `get_document_details`, `list_agencies`) | [Live on Apify](https://apify.com/phutnd/us-federal-register-mcp) | `https://phutnd--us-federal-register-mcp.apify.actor/mcp` | `$0.0005` + `$0.002–$0.005` |
| 4 | **Vulnerability & Supply Chain MCP** | Multi-feed CVE & package audits (`PyPI`, `npm`, `Go`, `Maven`, `crates.io`) via OSV + NVD + GHSA (`audit_package`, `get_cve_details`, `search_advisories`) | [Live on Apify](https://apify.com/phutnd/vuln-supply-chain-mcp) | `https://phutnd--vuln-supply-chain-mcp.apify.actor/mcp` | `$0.0005` + `$0.004–$0.005` |
| 5 | **Bulk Email Verifier MCP** | Syntax, domain typos, disposable/role detection & live DoH MX/SPF/DMARC (`verify_email`, `verify_emails_batch`, `check_domain_deliverability`) | [Live on Apify](https://apify.com/phutnd/bulk-email-verifier-mcp) | `https://phutnd--bulk-email-verifier-mcp.apify.actor/mcp` | `$0.0005` + `$0.0006/email` (`$0.60/1k`) |
| 6 | **Fast Website Contact & Tech Stack MCP** | Pure-HTTP emails (MX-checked), phones, social links, JSON-LD org & 25+ tech stacks (`extract_website_contacts`, `detect_website_tech_stack`, `extract_social_links`) | [Live on Apify](https://apify.com/phutnd/website-contact-extractor-mcp) | `https://phutnd--website-contact-extractor-mcp.apify.actor/mcp` | `$0.0005` + `$0.008/domain` |
| 7 | **Fast Web-to-Markdown & RAG Chunker MCP** | HTML/XML sitemap to clean Markdown + heading-aware overlapping RAG chunks (`url_to_markdown`, `url_to_rag_chunks`, `sitemap_to_markdown`) | [Live on Apify](https://apify.com/phutnd/fast-web-markdown-rag-mcp) | `https://phutnd--fast-web-markdown-rag-mcp.apify.actor/mcp` | `$0.0005` + `$0.002/page` |
| 8 | **Google News & Multi-RSS Clean Aggregator MCP** | Official Google News RSS search/topics + arbitrary RSS 2.0/Atom XML to normalized JSON (`search_google_news`, `get_news_headlines`, `fetch_rss_feed`) | [Live on Apify](https://apify.com/phutnd/google-news-rss-mcp) | `https://phutnd--google-news-rss-mcp.apify.actor/mcp` | `$0.0005` + `$0.0005/article` |

---

## 60-Second Quickstart

```bash
git clone https://github.com/lungmat8/apify-mcp-starter-kit.git
cd apify-mcp-starter-kit
```

### 1. Claude Desktop or Cursor
Copy any block from [`configs/claude_desktop_config.json`](configs/claude_desktop_config.json) or [`configs/cursor_mcp.json`](configs/cursor_mcp.json) and replace `YOUR_APIFY_TOKEN` with your Apify API token.

### 2. Free n8n Workflows
Import either workflow directly into n8n (`Settings -> Import from File`) and set the `APIFY_TOKEN` environment variable:
- [`workflows/n8n-b2b-lead-enrichment-and-email-verifier.json`](workflows/n8n-b2b-lead-enrichment-and-email-verifier.json) — Extract website contacts -> bulk verify MX/SPF/DMARC -> keep deliverable B2B leads.
- [`workflows/n8n-ai-news-and-rag-markdown-digest.json`](workflows/n8n-ai-news-and-rag-markdown-digest.json) — Daily Google News RSS monitor -> convert clean pages to RAG Markdown chunks.

### 3. Zero-Dependency Python CLI Client
```bash
export APIFY_TOKEN="your_apify_token_here"
python examples/python_mcp_client.py --actor bulk-email-verifier-mcp --list
python examples/python_mcp_client.py --actor bulk-email-verifier-mcp --call verify_email --args '{"email": "hello@apify.com"}'
```

## License
MIT — see [`LICENSE`](LICENSE).
