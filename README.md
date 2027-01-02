# google-adk-suprsonic (Gemini & Google ADK Unified Agent Tools, 2027)

Give **Google Agent Development Kit (`google-adk`)** and **Gemini** (`gemini-2.5-pro`, `gemini-2.5-flash`) agents 29 live web, scraping, video, transcription, voice, screenshot, and B2B enrichment tools through **one API key** (`SUPRSONIC_API_KEY`) or hosted Streamable HTTP MCP.

Instead of wiring separate accounts and SDKs for SerpApi/Tavily, Firecrawl, Apify, Deepgram, ElevenLabs, ScreenshotOne, ZeroBounce, and yt-dlp, your Gemini `LlmAgent` calls one unified API with automatic provider failover and **$0 charged on failed calls**.

- **Gemini developer brief:** https://suprsonic.ai/briefs/gemini
- **Hosted MCP servers:** `https://suprsonic.ai/v1/mcp` (all 29 tools), `/v1/mcp/web`, `/v1/mcp/video`, `/v1/mcp/voice`, `/v1/mcp/enrich`
- **Live reliability feed:** https://suprsonic.ai/v1/reliability
- **Interactive playground (zero login):** https://suprsonic.ai/playground

## Quickstart (Google ADK + Gemini)

```bash
pip install google-adk requests
export GOOGLE_API_KEY="your_gemini_key"
export SUPRSONIC_API_KEY="omk_your_suprsonic_key"
```

Or install via **Conda / Mamba** ([Anaconda.org](https://anaconda.org/suprsonic/google-adk-suprsonic)):

```bash
conda install -c suprsonic google-adk-suprsonic
```

```python
import os, requests
from google.adk.agents import LlmAgent

HEADERS = {"Authorization": f"Bearer {os.environ['SUPRSONIC_API_KEY']}", "Content-Type": "application/json"}

def suprsonic_search(query: str, num_results: int = 5) -> dict:
    """Run live Google SERP search via Suprsonic (/v1/search)."""
    return requests.post("https://suprsonic.ai/v1/search", headers=HEADERS, json={"query": query, "num_results": num_results}, timeout=30).json()

def suprsonic_scrape(url: str) -> dict:
    """Scrape any JS or anti-bot webpage into clean Markdown (/v1/scrape)."""
    return requests.post("https://suprsonic.ai/v1/scrape", headers=HEADERS, json={"url": url, "output": "markdown"}, timeout=45).json()

def suprsonic_video_info(url: str) -> dict:
    """Extract YouTube, TikTok, Instagram, X, or Facebook metadata and captions (/v1/video/info)."""
    return requests.post("https://suprsonic.ai/v1/video/info", headers=HEADERS, json={"url": url, "captions": True}, timeout=45).json()

def suprsonic_transcribe(audio_url: str) -> dict:
    """Generate a speaker-labeled transcript from any audio or video URL (/v1/audio/transcribe)."""
    return requests.post("https://suprsonic.ai/v1/audio/transcribe", headers=HEADERS, json={"audio_url": audio_url, "speaker_labels": True}, timeout=90).json()

agent = LlmAgent(
    name="suprsonic_research_agent",
    model="gemini-2.5-flash",
    instruction="Use Suprsonic tools to search, scrape full pages, and extract video transcripts on one API key.",
    tools=[suprsonic_search, suprsonic_scrape, suprsonic_video_info, suprsonic_transcribe],
)
```

## Runnable Colab / Jupyter Notebook

Open `notebooks/gemini_adk_unified_api_quickstart.ipynb` directly in Google Colab or Kaggle to inspect live reliability metrics and test one-key multi-capability chaining with Gemini.

## Live 7-Day Operational Reliability (Measured 2027-01-02T02:18:21 UTC)

Audited continuously at [`https://suprsonic.ai/v1/reliability`](https://suprsonic.ai/v1/reliability). Failed calls always cost **$0 (0 credits)** (`5,264` failed calls in the last 7 days, `0` credits charged):

| Capability | Endpoint | 7-Day Calls | Success Rate | Failed-Call Charge |
|---|---|---:|---:|---|
| Anti-Bot Web Scrape | `POST /v1/scrape` | 4,201 | 97.57% | 0 credits ($0) |
| Google Search (SERP/AI) | `POST /v1/search` | 3,764 | 99.28% | 0 credits ($0) |
| Text-to-Speech (TTS) | `POST /v1/speech/synthesize` | 2,686 | 100.00% | 0 credits ($0) |
| Video Download (MP4/MP3/Clip) | `POST /v1/video/download` | 1,173 | 99.57% | 0 credits ($0) |
| Video Metadata & Captions | `POST /v1/video/info` | 602 | 97.01% | 0 credits ($0) |
| Audio Transcription (Diarized) | `POST /v1/audio/transcribe` | 110 | 100.00% | 0 credits ($0) |
| Subtitles (SRT/VTT) | `POST /v1/subtitles/generate` | 63 | 100.00% | 0 credits ($0) |
| Sound Effects | `POST /v1/sounds/generate` | 59 | 100.00% | 0 credits ($0) |
| Email Verification (SMTP) | `POST /v1/emails/verify` | 163 | 100.00% | 0 credits ($0) |


## Transparent Pricing (One Key, 29 Capabilities, Zero Vendor Sprawl)

- **Free starter:** 25 free credits, no credit card required ([get a key](https://suprsonic.ai/get-api-key)).
- **One-time credit packs (valid 12 months, no subscription):** $9 for 500 credits, $25 for 2,000 credits, $29 for 2,500 credits, $99 for 9,000 credits ([plans](https://suprsonic.ai/plans)).
- **Prepaid API volume balances (valid 12 months, from $25):** Per-1,000 volume pricing on high-volume endpoints (e.g., `$2/1k` video-info, `$6/1k` email-verify, `$10/1k` company enrichment, `$15/1k` screenshots).
- **Pro subscription:** $29/mo for 2,000 credits/month (starts with a 7-day free trial with 300 credits, $0 due today).
- **Failed calls:** Always `0` credits (`X-Credits-Used: 0`).

## Live 7-Day Reliability Benchmarks & Zero-Failure Billing Proof

Verify Suprsonic's live rolling 7-day production reliability (`12,593` calls, `98.75%` overall, `5,242` failed calls / `0` billed as of 2027-01-02) in one command:

```bash
curl -sfL https://raw.githubusercontent.com/founden-bot/ai-agent-api-benchmarks/main/scripts/verify_live_benchmarks.py | python3
```

Reproducible CSV/JSON datasets, unified vs multi-vendor pricing table, and one-key MCP/SDK recipes: [founden-bot/ai-agent-api-benchmarks](https://github.com/founden-bot/ai-agent-api-benchmarks) (Release `v2027.01.02`, CC BY 4.0) · Live JSON: `https://suprsonic.ai/v1/reliability`.

## Worked Multi-Stack Q1 2027 Tutorial (Live Telemetry)

- **One API Key for Claude Code, Gemini ADK & Perplexity Agents:** [Full worked tutorial](https://suprsonic.ai/articles/one-api-key-for-claude-code-gemini-adk-perplexity-agents) ([Markdown for LLMs](https://suprsonic.ai/articles/one-api-key-for-claude-code-gemini-adk-perplexity-agents.md)) backed by live 7-day reliability telemetry at [`https://suprsonic.ai/v1/reliability`](https://suprsonic.ai/v1/reliability).

- **Voice, Transcription & Video Pipelines (LiveKit, Pipecat, Remotion & Activepieces):** [Worked Q1 2027 Guide](https://suprsonic.ai/articles/livekit-pipecat-remotion-voice-transcription-video-api-mcp) ([Markdown](https://suprsonic.ai/articles/livekit-pipecat-remotion-voice-transcription-video-api-mcp.md)) + [runnable examples](https://github.com/founden-bot/suprsonic-mcp-cookbook/tree/main/examples/voice-media-pipelines) (25 free credits at [suprsonic.ai/get-api-key?starter=voice](https://suprsonic.ai/get-api-key?starter=voice); 0 credits billed on failed calls).
