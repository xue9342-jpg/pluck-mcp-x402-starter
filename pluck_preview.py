#!/usr/bin/env python3
"""Call Pluck's free /api/v1 preview mirrors and print a compact JSON report.

Usage:
    python pluck_preview.py https://plucklive.com

The preview mirrors are free; the paid x402 endpoints live under /api/x402/*
and require a Base USDC payment. This starter only uses the free mirrors.
"""
from __future__ import annotations

import json
import sys
import time

import requests

BASE = "https://plucklive.com"


def get(path: str, params: dict) -> dict:
    last = None
    for attempt in range(4):
        response = requests.get(BASE + path, params=params, timeout=30)
        if response.status_code == 429:
            last = response
            time.sleep(2 + attempt * 3)
            continue
        response.raise_for_status()
        return response.json()
    if last is not None:
        last.raise_for_status()
    raise RuntimeError("request failed")


def main() -> int:
    target = sys.argv[1] if len(sys.argv) > 1 else "https://plucklive.com"
    markdown = get("/api/v1/url-markdown", {"url": target})
    time.sleep(1)
    try:
        shopify = get("/api/v1/shopify-extract", {"url": target})
    except Exception as exc:  # the free mirrors are rate-limited
        shopify = {"error": f"shopify-extract unavailable: {exc}"}
    report = {
        "target": target,
        "url_markdown": {
            "title": markdown.get("title"),
            "wordCount": markdown.get("wordCount"),
            "latencyMs": markdown.get("latencyMs"),
            "jsonLdTypes": markdown.get("jsonLdTypes", []),
            "headings": markdown.get("headings", [])[:5],
            "markdown_preview": (markdown.get("markdown") or "")[:280],
        },
        "shopify_extract": {
            "title": shopify.get("title"),
            "brand": shopify.get("brand"),
            "priceUsd": shopify.get("priceUsd"),
            "currency": shopify.get("currency"),
            "sourceUrl": shopify.get("sourceUrl"),
        },
    }
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
