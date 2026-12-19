# BoringRank SEO & AEO MCP Server

> **Model Context Protocol (MCP) Server for white-hat backlink verification, technical `noindex` & AI-crawler (`GPTBot`/`PerplexityBot`/`ClaudeBot`) readiness checks, and 9-layer directory qualification scoring.**

![BoringRank 29-Site Audit & Agent](https://raw.githubusercontent.com/boringrank/.github/main/assets/boringrank-agent-live.png)

- **Live Zero-Signup Interactive Workspace Demo:** [https://boringrank.com/app/setup?demo=foldcheck&lang=en](https://boringrank.com/app/setup?demo=foldcheck&lang=en)
- **BoringRank Grounded SEO Agent:** [https://boringrank.com/agent?lang=en](https://boringrank.com/agent?lang=en)
- **Companion Open-Source Audit Benchmark:** [boringrank/backlink-9-layer-audit-kit](https://github.com/boringrank/backlink-9-layer-audit-kit)

---

## Why We Built This MCP Server

When we audited **403 backlink submissions** across our own **29 live production websites** (Nov 27, 2026), only **49 (12.2%)** were actually live with `HTTP 200` + a real HTML `<a>` link. Across **1,950+ free startup directories** audited logged-out, **43.1%** failed basic link verification, and across **10,300+ crawled sites**, **70** carried silent `noindex` directives blocking Google and AI answer engines.

After introducing BoringRank's **9-layer screening + automated HTML re-verification** (Dec 4, 2026 re-check of 363 tracked records), verified live links jumped to **142 live links (43 verified true dofollow)**. This MCP server brings those exact white-hat verification primitives directly into **Claude Desktop, Cursor, Windsurf, and any MCP-compatible AI agent**.

---

## Exposed MCP Tools

| Tool Name | What It Does |
|---|---|
| `audit_backlink(url, target_domain)` | Performs a logged-out `HTTP 200` fetch, parses raw HTML `<a href>` tags pointing to `target_domain`, extracts exact anchor text & `rel` (`dofollow` vs `nofollow`/`ugc`/`sponsored`), and checks for `noindex` traps. |
| `check_site_indexability(url)` | Checks `HTTP status`, `<meta name="robots">`, `X-Robots-Tag`, canonical tag, JSON-LD `sameAs` presence, and `robots.txt` rules for AI crawlers (`GPTBot`, `PerplexityBot`, `ClaudeBot`, `OAI-SearchBot`). |
| `score_directory_9_layer(...)` | Scores any directory/backlink candidate (`0-100`) using BoringRank's open-source 9-layer white-hat qualification rubric (rejecting forced reciprocal footer badges, paywall traps, and non-indexable pages). |

---

## Quick Start (Zero API Key Required)

```bash
git clone https://github.com/boringrank/boringrank-seo-mcp.git
cd boringrank-seo-mcp
python3 server.py
```

### Claude Desktop / Cursor MCP Config

```json
{
  "mcpServers": {
    "boringrank-seo": {
      "command": "python3",
      "args": ["/path/to/boringrank-seo-mcp/server.py"]
    }
  }
}
```

---

## License
MIT License — Copyright (c) 2026 [BoringRank](https://boringrank.com)
