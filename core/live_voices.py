"""Gemini Live voice catalog — Voices API fetch, parse, and in-memory cache.

Used by the customise overlay to populate the voice picker. All network I/O
belongs on a worker thread; callers receive structured results and must not rely
on exceptions for UI state.
"""
from __future__ import annotations

import threading
import time
from typing import Any, Callable

import httpx

from memory.config_manager import load_api_keys

_VOICES_URL = "https://generativelanguage.googleapis.com/v1beta/voices"
_CACHE_TTL_S = 30 * 60  # design: 15–60 min; 30 min default
_DEFAULT_TIMEOUT_S = 30.0
_PAGE_SIZE = 1000

_lock = threading.Lock()
_cache_voices: list[dict[str, str]] | None = None
_cache_fetched_at: float = 0.0

HttpGet = Callable[..., httpx.Response]


def _api_key() -> str:
    return (load_api_keys().get("gemini_api_key") or "").strip()


def _field(raw: dict, *keys: str) -> str:
    for key in keys:
        val = raw.get(key)
        if val is not None and str(val).strip():
            return str(val).strip()
    return ""


def parse_voices_payload(body: dict) -> list[dict[str, str]]:
    """Turn a ListVoices JSON body into sorted ``{id, label}`` entries."""
    out: list[dict[str, str]] = []
    seen: set[str] = set()
    for raw in body.get("voices") or []:
        if not isinstance(raw, dict):
            continue
        vid = _field(raw, "id")
        if not vid or vid in seen:
            continue
        seen.add(vid)
        label = _field(raw, "displayName", "display_name") or vid
        desc = _field(raw, "description")
        if desc and desc != label:
            label = f"{label} — {desc}"[:120]
        out.append({"id": vid, "label": label})
    out.sort(key=lambda e: (e["label"].lower(), e["id"]))
    return out


def _fetch_all_pages(
    api_key: str,
    *,
    http_get: HttpGet | None = None,
    timeout_s: float = _DEFAULT_TIMEOUT_S,
) -> tuple[list[dict[str, str]], dict[str, str] | None]:
    """Returns (voices, error) where error is None on success."""
    if not api_key:
        return [], {"code": "no_key", "message": "No Gemini API key configured."}

    get = http_get or _default_http_get
    headers = {"x-goog-api-key": api_key}
    voices: list[dict[str, str]] = []
    page_token = ""

    while True:
        params: dict[str, Any] = {"pageSize": _PAGE_SIZE}
        if page_token:
            params["pageToken"] = page_token
        try:
            resp = get(_VOICES_URL, headers=headers, params=params, timeout=timeout_s)
        except httpx.TimeoutException:
            return [], {"code": "timeout", "message": "Voice catalog request timed out."}
        except httpx.HTTPError as exc:
            return [], {
                "code": "network",
                "message": f"Could not reach the Voices API ({exc.__class__.__name__}).",
            }

        if resp.status_code == 401 or resp.status_code == 403:
            return [], {
                "code": "unauthorized",
                "message": "API key rejected when listing voices.",
            }
        if resp.status_code >= 400:
            return [], {
                "code": "http_error",
                "message": f"Voices API returned HTTP {resp.status_code}.",
            }

        try:
            body = resp.json()
        except ValueError:
            return [], {"code": "invalid_body", "message": "Voices API returned invalid JSON."}

        if not isinstance(body, dict):
            return [], {"code": "invalid_body", "message": "Voices API returned an unexpected body."}

        voices.extend(parse_voices_payload(body))
        page_token = _field(body, "nextPageToken", "next_page_token")
        if not page_token:
            break

    if not voices:
        return [], {"code": "empty", "message": "No voices returned from the API."}
    return voices, None


def _default_http_get(url: str, **kwargs) -> httpx.Response:
    with httpx.Client() as client:
        return client.get(url, **kwargs)


def list_live_voices(
    force_refresh: bool = False,
    *,
    http_get: HttpGet | None = None,
    timeout_s: float = _DEFAULT_TIMEOUT_S,
) -> dict[str, Any]:
    """Return ``{ok, voices, error}``. Never raises.

    ``voices`` is a list of ``{"id": str, "label": str}``. ``error`` is
    ``None`` on success, otherwise ``{"code": str, "message": str}``.
    """
    global _cache_voices, _cache_fetched_at

    now = time.monotonic()
    with _lock:
        if (
            not force_refresh
            and _cache_voices is not None
            and (now - _cache_fetched_at) < _CACHE_TTL_S
        ):
            return {"ok": True, "voices": list(_cache_voices), "error": None}

    voices, err = _fetch_all_pages(_api_key(), http_get=http_get, timeout_s=timeout_s)
    if err:
        return {"ok": False, "voices": [], "error": err}

    with _lock:
        _cache_voices = list(voices)
        _cache_fetched_at = time.monotonic()
    return {"ok": True, "voices": voices, "error": None}


def clear_live_voice_cache() -> None:
    """Drop cached catalog (tests and forced refresh)."""
    global _cache_voices, _cache_fetched_at
    with _lock:
        _cache_voices = None
        _cache_fetched_at = 0.0