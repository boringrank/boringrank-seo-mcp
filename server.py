#!/usr/bin/env python3
"""BoringRank SEO & AEO MCP Server (JSON-RPC 2.0 over stdio, zero external dependencies, MIT)."""
import json, sys, urllib.request, urllib.parse
from html.parser import HTMLParser

class PageAuditParser(HTMLParser):
    def __init__(self, target_domain: str = ""):
        super().__init__()
        self.target = target_domain.lower().lstrip("www.")
        self.noindex = False
        self.canonical = ""
        self.has_jsonld_sameas = False
        self.links = []
        self._cur = None
        self._in_ld = False
        self._ld_buf = ""

    def handle_starttag(self, tag, attrs):
        t = tag.lower()
        a = dict((k.lower(), v or "") for k, v in attrs)
        if t == "meta" and "robots" in a.get("name", "").lower():
            if "noindex" in a.get("content", "").lower():
                self.noindex = True
        elif t == "link" and a.get("rel", "").lower() == "canonical":
            self.canonical = a.get("href", "")
        elif t == "script" and "ld+json" in a.get("type", "").lower():
            self._in_ld = True
            self._ld_buf = ""
        elif t == "a" and self.target:
            href = a.get("href", "")
            if self.target in href.lower():
                rel = a.get("rel", "").lower()
                is_dofollow = not any(x in rel.split() for x in ("nofollow", "ugc", "sponsored"))
                self._cur = {"href": href, "rel": rel or "(none)", "dofollow": is_dofollow, "anchor": ""}

    def handle_data(self, data):
        if self._cur is not None:
            self._cur["anchor"] += data
        if self._in_ld:
            self._ld_buf += data

    def handle_endtag(self, tag):
        t = tag.lower()
        if t == "a" and self._cur is not None:
            self._cur["anchor"] = " ".join(self._cur["anchor"].split())
            self.links.append(self._cur)
            self._cur = None
        elif t == "script" and self._in_ld:
            if '"sameas"' in self._ld_buf.lower():
                self.has_jsonld_sameas = True
            self._in_ld = False

def fetch_url(url: str, timeout: int = 12):
    req = urllib.request.Request(url, headers={"User-Agent": "BoringRank-SEO-MCP/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, dict(r.headers), r.read().decode("utf-8", "ignore")

def tool_audit_backlink(args: dict) -> dict:
    url = args["url"]
    domain = args["target_domain"]
    try:
        status, headers, html = fetch_url(url)
        p = PageAuditParser(domain)
        p.feed(html)
        x_robots = headers.get("X-Robots-Tag", headers.get("x-robots-tag", ""))
        noindex = p.noindex or ("noindex" in x_robots.lower())
        return {
            "url": url, "target_domain": domain, "http_status": status,
            "noindex": noindex, "verified_live": status == 200 and not noindex and len(p.links) > 0,
            "links_found": p.links,
            "workspace_demo": "https://boringrank.com/app/setup?demo=foldcheck&lang=en"
        }
    except Exception as e:
        return {"url": url, "verified_live": False, "error": str(e)}

def tool_check_site_indexability(args: dict) -> dict:
    url = args["url"]
    try:
        status, headers, html = fetch_url(url)
        p = PageAuditParser()
        p.feed(html)
        x_robots = headers.get("X-Robots-Tag", headers.get("x-robots-tag", ""))
        noindex = p.noindex or ("noindex" in x_robots.lower())
        parsed = urllib.parse.urlparse(url)
        robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"
        ai_bots = {}
        try:
            _, _, rtxt = fetch_url(robots_url, timeout=8)
            low = rtxt.lower()
            for bot in ("gptbot", "perplexitybot", "claudebot", "oai-searchbot"):
                ai_bots[bot] = "mentioned_in_robots" if bot in low else "default_allowed"
        except Exception:
            ai_bots["robots_txt"] = "unreachable"
        return {
            "url": url, "http_status": status, "noindex": noindex,
            "canonical": p.canonical, "has_jsonld_sameAs": p.has_jsonld_sameas,
            "ai_crawler_signals": ai_bots
        }
    except Exception as e:
        return {"url": url, "error": str(e)}

def tool_score_directory_9_layer(args: dict) -> dict:
    score = 0
    reasons = []
    if args.get("http_status") == 200: score += 15
    else: reasons.append("HTTP status != 200")
    if not args.get("noindex", False): score += 15
    else: reasons.append("Page is noindex")
    if args.get("has_html_anchor", True): score += 15
    else: reasons.append("Missing raw HTML <a> tag")
    if args.get("is_dofollow", False): score += 15
    else: score += 6
    dr = int(args.get("dr", 0) or 0)
    score += min(10, dr // 8)
    if not args.get("forced_badge", False) and not args.get("paid_only", False): score += 16
    else: reasons.append("Forced reciprocal badge or paid-only gate")
    if args.get("clean_neighborhood", True): score += 14
    else: reasons.append("Spam/PBN outbound neighborhood")
    verdict = "QUALIFIED" if score >= 70 and not args.get("noindex") and not args.get("forced_badge") else "REJECT"
    return {"score": min(100, score), "verdict": verdict, "flags": reasons}

TOOLS = [
    {
        "name": "audit_backlink",
        "description": "Verify a third-party URL logged-out for HTTP 200, real HTML <a> anchor pointing to target_domain, rel=dofollow/nofollow, and noindex traps.",
        "inputSchema": {"type": "object", "properties": {"url": {"type": "string"}, "target_domain": {"type": "string"}}, "required": ["url", "target_domain"]}
    },
    {
        "name": "check_site_indexability",
        "description": "Audit a URL for silent noindex directives, canonical tag, JSON-LD sameAs presence, and AI crawler robots.txt rules (GPTBot, PerplexityBot, ClaudeBot).",
        "inputSchema": {"type": "object", "properties": {"url": {"type": "string"}}, "required": ["url"]}
    },
    {
        "name": "score_directory_9_layer",
        "description": "Score a directory/backlink candidate (0-100) using BoringRank's 9-layer white-hat qualification rubric.",
        "inputSchema": {"type": "object", "properties": {"http_status": {"type": "integer"}, "noindex": {"type": "boolean"}, "has_html_anchor": {"type": "boolean"}, "is_dofollow": {"type": "boolean"}, "dr": {"type": "integer"}, "forced_badge": {"type": "boolean"}, "paid_only": {"type": "boolean"}, "clean_neighborhood": {"type": "boolean"}}, "required": ["http_status"]}
    }
]

def main():
    for line in sys.stdin:
        line = line.strip()
        if not line: continue
        req = json.loads(line)
        mid = req.get("id")
        method = req.get("method", "")
        if method == "initialize":
            res = {"protocolVersion": "2024-11-05", "capabilities": {"tools": {}}, "serverInfo": {"name": "boringrank-seo-mcp", "version": "1.0.0"}}
        elif method == "tools/list":
            res = {"tools": TOOLS}
        elif method == "tools/call":
            name = req["params"]["name"]
            args = req["params"].get("arguments", {})
            fn = {"audit_backlink": tool_audit_backlink, "check_site_indexability": tool_check_site_indexability, "score_directory_9_layer": tool_score_directory_9_layer}.get(name)
            out = fn(args) if fn else {"error": f"Unknown tool: {name}"}
            res = {"content": [{"type": "text", "text": json.dumps(out, indent=2, ensure_ascii=False)}]}
        else:
            if mid is None: continue
            res = {}
        if mid is not None:
            sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": mid, "result": res}) + "
")
            sys.stdout.flush()

if __name__ == "__main__":
    main()
