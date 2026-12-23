# BoringRank SEO & AEO MCP Server

> **Model Context Protocol (MCP) Server for white-hat backlink verification, technical `noindex` & AI-crawler (`GPTBot`/`PerplexityBot`/`ClaudeBot`) readiness checks, and 9-layer directory qualification scoring.**

![BoringRank 29-Site Audit & Agent](https://raw.githubusercontent.com/boringrank/.github/main/assets/boringrank-agent-live.png)

- **Live Zero-Signup Interactive Workspace Demo:** [https://boringrank.com/app/setup?demo=foldcheck&lang=en](https://boringrank.com/app/setup?demo=foldcheck&lang=en)
- **BoringRank Grounded SEO Agent:** [https://boringrank.com/agent?lang=en](https://boringrank.com/agent?lang=en)
- **Companion Open-Source Audit Benchmark:** [boringrank/backlink-9-layer-audit-kit](https://github.com/boringrank/backlink-9-layer-audit-kit)

---

## Why We Built This MCP Server

On December 4, 2026, BoringRank checked **363 source URL and target site pairs** while signed out. We found a matching link in **131 checks** (90 classified as dofollow and 41 as nofollow). In 207 checks the page loaded without a matching link in the returned HTML. The other 25 checks returned errors or failed.

Those 363 checks included **142 records previously marked live**. We found the link again in 125 cases. In 13 cases the page loaded but the link was missing from the HTML. Two pages returned 404 and two checks were inconclusive. JavaScript and redirects can affect the result, so a missing match needs a browser check.

[Read the study and counting rules](https://boringrank.com/cases) · [Check a public listing](https://boringrank.com/backlink-check)

These results describe one sample on one date. They do not measure a 30-day retention rate, search index coverage or a ranking improvement.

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
