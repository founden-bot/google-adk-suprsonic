from __future__ import annotations

import json
from unittest.mock import MagicMock

import pytest

from google_adk_suprsonic import CLIENT_NAME, suprsonic_tool, suprsonic_tools


def _fake_client() -> MagicMock:
    client = MagicMock()
    res = MagicMock()
    res.success = True
    res.data = {"results": [{"title": "Suprsonic", "url": "https://suprsonic.ai"}]}
    res.error = None
    client.run.return_value = res
    return client


def test_suprsonic_tools_filtering_and_call() -> None:
    client = _fake_client()
    tools = suprsonic_tools(["search", "scrape", "call"], client=client)
    assert len(tools) == 3
    out = json.loads(tools[0](query="google adk mcp"))
    assert out["results"][0]["title"] == "Suprsonic"
    client.run.assert_called_once_with(
        "search", query="google adk mcp", mode="serp", vertical="web", country="us"
    )


def test_suprsonic_call_dispatches_any_capability() -> None:
    client = _fake_client()
    call_fn = suprsonic_tool("call", client=client)
    out = json.loads(call_fn("invoice-parse", json.dumps({"url": "https://example.com/inv.pdf"})))
    assert "results" in out
    client.run.assert_called_once_with("invoice-parse", url="https://example.com/inv.pdf")


def test_unknown_tool_raises_key_error() -> None:
    client = _fake_client()
    with pytest.raises(KeyError):
        suprsonic_tool("nonexistent_tool", client=client)


def test_client_name_has_google_adk_prefix() -> None:
    assert CLIENT_NAME.startswith("google-adk-suprsonic-py/")
