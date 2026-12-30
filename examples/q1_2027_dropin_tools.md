# Google ADK + Suprsonic Q1 2027 Drop-In Migration & Hosted MCP Guide

Give Google ADK (Gemini) agents live Google SERP/Maps search, anti-bot Markdown scraping, screenshots, B2B company/email enrichment, and video download/transcription on one Suprsonic API key (`google-adk-suprsonic` + `suprsonic>=0.3.27`).

## Install

```bash
pip install "suprsonic>=0.3.27" google-adk-suprsonic
uvx suprsonic login   # 25 free credits, no card
```

## 1-Line Drop-In Python Clients Inside ADK Function Tools

```python
from suprsonic import GoogleSearch, TavilyClient, FirecrawlApp

def search_google(query: str) -> dict:
    """Drop-in SerpAPI replacement ($3/1k from prepaid balance)."""
    return GoogleSearch({"engine": "google", "q": query, "num": 5}).get_dict()

def scrape_markdown(url: str) -> dict:
    """Drop-in Firecrawl replacement ($1/1k fast, $5/1k JS anti-bot)."""
    return FirecrawlApp().scrape_url(url, params={"formats": ["markdown"]})
```

## Pricing (Zero Failed-Call Billing)

- 25 free credits on signup (no card): https://suprsonic.ai/get-api-key
- Drop-in switch guides: https://suprsonic.ai/switch
- Prepaid packs (valid 12 months, automatic Stripe invoice PDF): $9 (500 cr), $29 (2,500 cr), $99 (9,000 cr) or $29/mo Pro (7-day free trial) at https://suprsonic.ai/plans.
