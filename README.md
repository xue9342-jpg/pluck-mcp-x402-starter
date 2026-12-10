# Pluck MCP + x402 Preview Starter

A tiny, runnable starter for [Pluck](https://plucklive.com) — the ecommerce / TikTok Shop agent API suite. It calls two **free** `/api/v1/*` preview mirrors and prints a compact JSON report, and it shows the one-line MCP install for Pluck's official server.

- [Pluck](https://plucklive.com)
- [Pluck for agents](https://plucklive.com/agents)
- License: MIT

## MCP install

```bash
claude mcp add --transport http pluck https://plucklive.com/api/mcp
```

Or copy [`mcp.json`](./mcp.json) into a client that reads `mcpServers`:

```json
{
  "mcpServers": {
    "pluck": {
      "type": "http",
      "url": "https://plucklive.com/api/mcp"
    }
  }
}
```

## Run the preview starter

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python pluck_preview.py https://plucklive.com
```

The free preview mirrors are rate-limited; the script retries `429` responses with backoff. If `shopify-extract` is still limited, the report keeps the URL-to-Markdown result and records the error instead of failing.

## Live output (captured 2026-12-11)

```json
{
  "target": "https://plucklive.com",
  "url_markdown": {
    "title": "Pluck | TikTok Shop Compliance Guard & 23 Ecommerce Agent APIs",
    "wordCount": 10,
    "latencyMs": 168,
    "jsonLdTypes": ["SoftwareApplication", "Offer"],
    "headings": [],
    "markdown_preview": "Pluck | TikTok Shop Compliance Guard & 23 Ecommerce APIs"
  },
  "shopify_extract": {
    "title": "Pluck | TikTok Shop Compliance Guard & 23 Ecommerce Agent APIs",
    "brand": "Plucklive",
    "priceUsd": 0,
    "currency": "USD",
    "sourceUrl": "https://plucklive.com/"
  }
}
```

The full captured response is in [`samples/live-output.json`](./samples/live-output.json).

## Free preview vs paid x402

The `/api/v1/*` routes used here are free preview mirrors. The production utilities are pay-per-call under `/api/x402/*` on Base USDC (and Tempo MPP), priced from $0.002 to $0.05. The MCP server exposes the same tools to Claude Code / Cursor.

## Notes

- No API key is needed for the free preview mirrors.
- The script has no dependencies beyond `requests`.
- Built as an open-source example for a Pluck Taskmarket bounty.
