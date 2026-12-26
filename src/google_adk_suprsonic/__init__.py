"""Suprsonic unified API tools for Google Agent Development Kit (google-adk) and Gemini agents."""

from __future__ import annotations

import json
from collections.abc import Callable, Sequence
from importlib.metadata import PackageNotFoundError, version
from typing import Any

from suprsonic import Suprsonic
from suprsonic.integrations import _resolve_client, make_tool_functions

__all__ = [
    "CLIENT_NAME",
    "SUPRSONIC_KEY_URL",
    "SUPRSONIC_TOP_UP_URL",
    "SUPRSONIC_PRO_TRIAL_URL",
    "suprsonic_tools",
    "suprsonic_tool",
    "suprsonic_adk_tools",
]

try:
    __version__ = version("google-adk-suprsonic")
except PackageNotFoundError:
    __version__ = "0.1.0"

CLIENT_NAME = f"google-adk-suprsonic-py/{__version__}"
SUPRSONIC_KEY_URL = "https://suprsonic.ai/get-api-key?utm_source=pypi&utm_medium=google-adk-suprsonic"
SUPRSONIC_TOP_UP_URL = (
    "https://suprsonic.ai/get-api-key?buy_pack=starter_500&utm_source=pypi&utm_medium=google-adk-suprsonic"
)
SUPRSONIC_PRO_TRIAL_URL = (
    "https://suprsonic.ai/app/subscription?plan=pro&sent_by=google_adk_sdk&screen_hint=signup"
)


def _all_callables(
    api_key: str | None = None,
    *,
    client: Suprsonic | None = None,
    base_url: str = "https://suprsonic.ai",
) -> dict[str, Callable[..., str]]:
    sdk = _resolve_client(api_key, client=client, base_url=base_url, client_name=CLIENT_NAME)
    funcs = make_tool_functions(client=sdk, base_url=base_url, client_name=CLIENT_NAME)

    def suprsonic_call(capability: str, params_json: str = "{}") -> str:
        """Call any of Suprsonic's 28 unified API capabilities by name (such as invoice-parse, documents, bg-remove, file-convert, sound-generate, research, video-clip, ad-breakdown, or code-execute).

        Args:
            capability: Suprsonic capability slug (see https://suprsonic.ai/apis).
            params_json: JSON object string of parameters for that capability.
        """
        params = json.loads(params_json) if params_json else {}
        if not isinstance(params, dict):
            return json.dumps({"error": "params_json must decode to a JSON object"})
        res = sdk.run(capability, **params)
        payload = res.data if res.success else {"error": res.error or "Request failed"}
        return json.dumps(payload, ensure_ascii=False)

    funcs["suprsonic_call"] = suprsonic_call
    return funcs


def suprsonic_tool(
    name: str,
    api_key: str | None = None,
    *,
    client: Suprsonic | None = None,
    base_url: str = "https://suprsonic.ai",
) -> Callable[..., str]:
    """Return one Suprsonic tool function by short capability name or full function name (e.g. 'search' or 'suprsonic_search')."""
    funcs = _all_callables(api_key, client=client, base_url=base_url)
    normalized = name if name in funcs else f"suprsonic_{name.replace('-', '_')}"
    if normalized not in funcs:
        available = ", ".join(sorted(funcs))
        raise KeyError(f"Unknown Suprsonic tool {name!r}. Available: {available}")
    return funcs[normalized]


def suprsonic_tools(
    only: Sequence[str] | None = None,
    api_key: str | None = None,
    *,
    client: Suprsonic | None = None,
    base_url: str = "https://suprsonic.ai",
) -> list[Callable[..., str]]:
    """Return typed Python tool callables ready for google.adk.agents.LlmAgent(tools=...)."""
    funcs = _all_callables(api_key, client=client, base_url=base_url)
    if only is None:
        return list(funcs.values())
    selected: list[Callable[..., str]] = []
    for item in only:
        key = item if item in funcs else f"suprsonic_{item.replace('-', '_')}"
        if key not in funcs:
            available = ", ".join(sorted(funcs))
            raise KeyError(f"Unknown Suprsonic tool {item!r}. Available: {available}")
        selected.append(funcs[key])
    return selected


def suprsonic_adk_tools(
    only: Sequence[str] | None = None,
    api_key: str | None = None,
    *,
    client: Suprsonic | None = None,
    base_url: str = "https://suprsonic.ai",
) -> list[Any]:
    """Return google.adk.tools.FunctionTool instances for explicit ADK tool registration."""
    try:
        from google.adk.tools import FunctionTool  # type: ignore[import-not-found]
    except ImportError as exc:
        raise ImportError(
            "Install google-adk to wrap as FunctionTool: pip install 'google-adk-suprsonic[adk]'"
        ) from exc
    return [FunctionTool(func=fn) for fn in suprsonic_tools(only, api_key, client=client, base_url=base_url)]
