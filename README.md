# google-adk-suprsonic

Give **Google Agent Development Kit (`google-adk`)** and **Gemini** agents 28 live web, verification, voice, and media tools through **one API key** (`SUPRSONIC_API_KEY`).

Instead of wiring separate credentials and billing accounts for SerpApi/Tavily, Firecrawl, ZeroBounce, People Data Labs, BuiltWith, ElevenLabs, Deepgram, ScreenshotOne, and yt-dlp, your Gemini `LlmAgent` calls one unified API with automatic failover and $0 charged on failed calls.

## Install

```bash
pip install google-adk-suprsonic google-adk
```

Get an API key with **25 free credits** (no card required): [suprsonic.ai/get-api-key](https://suprsonic.ai/get-api-key?utm_source=pypi&utm_medium=google-adk-suprsonic)

```bash
uvx suprsonic login   # 1-click browser login (saves ~/.config/suprsonic/key with 25 free credits)
# Or set an existing key:
export SUPRSONIC_API_KEY=omk_your_key
```

## Quickstart with Google ADK & Gemini

```python
from google.adk.agents import LlmAgent
from google_adk_suprsonic import suprsonic_tools

research_agent = LlmAgent(
    name="web_researcher",
    model="gemini-2.5-flash",
    instruction="Use Suprsonic tools to search the live web, scrape pages to Markdown, enrich companies, and verify emails.",
    tools=suprsonic_tools(["search", "scrape", "enrich_company", "verify_email"]),
)
```

Need explicit `google.adk.tools.FunctionTool` objects? Use `suprsonic_adk_tools(...)`:

```python
from google_adk_suprsonic import suprsonic_adk_tools

tools = suprsonic_adk_tools(["search", "scrape", "research", "screenshot", "tts", "stt"])
```

Call any of the **28 Suprsonic capabilities** (including `invoice-parse`, `documents`, `bg-remove`, `file-convert`, `research`, `video-download`, `video-clip`, `ad-breakdown`, `sound-generate`, `code-execute`) using `suprsonic_call` or pass `only=None` to attach the full toolset.

## Hosted MCP Option (Zero Local Tool Code)

Prefer connecting Google ADK or **Gemini CLI** via Model Context Protocol?

- **Hosted Streamable HTTP MCP (27+ live tools):** `https://suprsonic.ai/v1/mcp` or focused servers `/v1/mcp/web`, `/v1/mcp/enrich`, `/v1/mcp/voice`, `/v1/mcp/video` ([MCP docs](https://suprsonic.ai/mcp))
- **Official MCP Registry OCI Docker Containers (1-click in-chat device login, no env var needed):** `docker run --rm -i suprsonicai/mcp-server` (or `web-mcp-server`, `video-mcp-server`, `voice-mcp-server`, `enrichment-mcp-server`)
- **Official Gemini CLI Extension:** `gemini extensions install https://github.com/founden-bot/suprsonic-gemini-extension`

## One Key vs. 8 Separate Vendor Subscriptions

| Capability | Suprsonic (Prepaid) | Typical Separate Vendor |
|---|---|---|
| Google SERP / News / Shopping / Maps | From $3/1k calls (1-2 credits) | SerpApi ($75+/mo) |
| Web Scrape to LLM Markdown (JS / Anti-bot) | From $1/1k calls (1-3 credits) | Firecrawl ($19-$99/mo) |
| Email Verification (MX + SMTP + Disposable) | $6/1k calls (1 credit) | ZeroBounce ($16+/mo) |
| Company Enrichment + Tech Stack / WHOIS | $10/1k / $2/1k | PDL / BuiltWith ($149+/mo) |
| Voice TTS + Speaker-Diarized STT / Subtitles | 1-3 credits | ElevenLabs + Deepgram |
| Video Download, Clipping & Ad Breakdown | 3-8 credits | Custom proxies + GPU pipeline |

## Transparent Pricing (No Subscriptions Required)

- **Free start:** 25 free credits on email confirmation (no card required).
- **One-time credit packs (valid for 12 months):** [$9 Starter Pack (500 credits)](https://suprsonic.ai/get-api-key?buy_pack=starter_500&utm_source=pypi&utm_medium=google-adk-suprsonic), $25 Builder Pack (2,000 credits), $29 Developer Pack (2,500 credits), up to $250 Growth Pack (23,000 credits).
- **Recurring API plans:** [Start Pro $29/mo (7-day / 300-credit free trial)](https://suprsonic.ai/app/subscription?plan=pro&sent_by=google_adk_readme&screen_hint=signup) with optional auto-top-up ([suprsonic.ai/plans](https://suprsonic.ai/plans)).
- **Keyless pay-per-call (x402 / Stripe MPP):** 28 endpoints at `$0.01-$0.18/call` with no signup ([suprsonic.ai/pay-per-call](https://suprsonic.ai/pay-per-call)).

## Also Available For

- **TypeScript Google ADK:** `npm install google-adk-suprsonic`
- **n8n Verified Community Node:** `npm install n8n-nodes-suprsonic` ([suprsonic.ai/integrations/n8n](https://suprsonic.ai/integrations/n8n))
- **Official Make.com App:** [suprsonic.ai/integrations/make](https://suprsonic.ai/integrations/make)
- **Hosted MCP Server:** [suprsonic.ai/mcp](https://suprsonic.ai/mcp)

## Try Live (Zero Login), Starter Templates & Pricing

- **Zero-login browser playground:** [suprsonic.ai/playground](https://suprsonic.ai/playground?utm_source=pypi&utm_medium=google-adk-suprsonic)
- **Ready-to-run starter template:** [https://github.com/founden-bot/suprsonic-mcp-cookbook/tree/main/starters/google-adk-gemini](https://github.com/founden-bot/suprsonic-mcp-cookbook/tree/main/starters/google-adk-gemini)
- **Hosted Streamable HTTP MCP (all 29 tools):** `https://suprsonic.ai/v1/mcp` or focused servers `/v1/mcp/web`, `/v1/mcp/enrich`, `/v1/mcp/voice`, `/v1/mcp/video`, plus keyless x402 `/api/pay/mcp`
- **Pricing ($0 on failed calls):** 25 free credits (no card) at [suprsonic.ai/get-api-key](https://suprsonic.ai/get-api-key?utm_source=pypi&utm_medium=google-adk-suprsonic), prepaid packs (valid for 12 months) from [$9 Starter Pack (500 credits)](https://suprsonic.ai/get-api-key?buy_pack=starter_500&utm_source=pypi&utm_medium=google-adk-suprsonic), [Pro $29/mo (7-day / 300-credit free trial)](https://suprsonic.ai/app/subscription?plan=pro&sent_by=google_adk_readme&screen_hint=signup), or [$290 Pro Annual Pass (24,000 credits)](https://suprsonic.ai/get-api-key?buy_pack=annual_pro_290&utm_source=pypi&utm_medium=google-adk-suprsonic).

## Q1 2027 Live Production Benchmark (Search, Scrape, Enrichment, Speech, Image)

Measured across 100,000+ live production calls (`2026-12-02` to `2027-01-01 UTC`, verifiable live via `curl -s https://suprsonic.ai/api/v1/reliability`; `5,257` failed calls in the last 7 days billed **`$0` / 0 credits**):

| Capability | Endpoint | 30-Day Success | p50 Latency | Credits / Call | Volume Balance Rate |
|---|---|---:|---:|---:|---|
| Google SERP Search | `POST /v1/search` (`serp`) | 99.9% | 1,236 ms | 1 | $3 / 1,000 calls |
| Web Scrape (Markdown) | `POST /v1/scrape` (`fast` / `standard`) | 86.5% / 85.2% | 1,975 ms / 2,047 ms | 1 / 2 | $1 / 1k or $5 / 1k |
| Company Enrichment | `POST /v1/companies/find` | 98.8% | 6,354 ms | 2 | $10 / 1,000 calls |
| Speech (TTS / STT) | `POST /v1/speech/synthesize` / `transcribe` | 97.4% / 96.9% | 3,179 ms / 606 ms | 2 | Credit packs / plans |
| AI Image Generation | `POST /v1/images/generate` | 100.0% | 8,004 ms | 1 to 5 | Credit packs / plans |

- **Copy-paste 5-API starter pipeline (Python & TypeScript):** [suprsonic-mcp-cookbook/starters/q1-2027-five-api-pipeline](https://github.com/founden-bot/suprsonic-mcp-cookbook/tree/main/starters/q1-2027-five-api-pipeline)
- **Zero-login live playground:** [suprsonic.ai/playground](https://suprsonic.ai/playground)
- **1-Click OAuth MCP Install:** [Install in Cursor](https://suprsonic.ai/mcp?client=cursor) | [Install in VS Code](https://suprsonic.ai/mcp?client=vscode) | [Claude Code & Codex](https://suprsonic.ai/mcp)
- **Funding & Auto-Top-Up:** 25 free credits on [suprsonic.ai/get-api-key](https://suprsonic.ai/get-api-key), prepaid Stripe packs from $9 (valid 12 months, optional Auto-Top-Up at 50 credits) on [suprsonic.ai/plans](https://suprsonic.ai/plans), or [Start 7-day Pro Trial ($0 today, 300 credits)](https://suprsonic.ai/app/subscription?plan=pro&sent_by=playground&screen_hint=signup). CLI refill: `npx suprsonic credits` / `suprsonic credits`.
