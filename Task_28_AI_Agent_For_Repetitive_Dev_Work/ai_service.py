"""Optional AI enhancement service with strict privacy and local fallback (Task 28)."""

import os
from typing import Callable, Dict, List, Optional, Tuple
import requests

DEFAULT_AI_URL = "https://api.openai.com/v1/chat/completions"
DEFAULT_AI_MODEL = "gpt-4o-mini"
DEFAULT_TIMEOUT = 8.0


class AIServiceError(RuntimeError):
    """Raised when an explicitly requested external AI call fails."""


def build_local_fallback_summary(grouped_commits: Dict[str, List[Dict[str, str]]]) -> str:
    """Generate a concise release overview locally without any external AI call."""
    counts = [
        f"{len(items)} {category.lower()}"
        for category, items in grouped_commits.items()
        if items
    ]
    if not counts:
        return "No commit changes found in this range."
    return "Local summary: " + ", ".join(counts) + "."


def generate_changelog_overview(
    grouped_commits: Dict[str, List[Dict[str, str]]],
    allow_external_ai: bool = False,
    api_key: Optional[str] = None,
    api_url: Optional[str] = None,
    model: Optional[str] = None,
    timeout: Optional[float] = None,
    http_post: Optional[Callable[..., requests.Response]] = None,
) -> Tuple[str, str]:
    """Return (summary_text, mode_used).

    Privacy rule: never sends commit data externally unless allow_external_ai=True
    AND a non-empty AI_API_KEY is available. Otherwise uses local fallback.
    """
    resolved_key = (api_key if api_key is not None else os.environ.get("AI_API_KEY", "")).strip()
    if not allow_external_ai or not resolved_key:
        return build_local_fallback_summary(grouped_commits), "local-fallback"

    resolved_url = api_url or os.environ.get("AI_API_URL", DEFAULT_AI_URL)
    resolved_model = model or os.environ.get("AI_MODEL", DEFAULT_AI_MODEL)
    resolved_timeout = timeout or float(os.environ.get("AI_TIMEOUT_SECONDS", str(DEFAULT_TIMEOUT)))
    poster = http_post or requests.post

    bullet_lines = []
    for category, items in grouped_commits.items():
        for item in items:
            bullet_lines.append(f"[{category}] {item['summary']}")

    if not bullet_lines:
        return build_local_fallback_summary(grouped_commits), "local-fallback"

    payload = {
        "model": resolved_model,
        "messages": [
            {
                "role": "system",
                "content": "Summarize these commit titles into 2 concise, neutral release-note sentences.",
            },
            {"role": "user", "content": "\n".join(bullet_lines)},
        ],
        "temperature": 0.2,
    }
    headers = {
        "Authorization": f"Bearer {resolved_key}",
        "Content-Type": "application/json",
    }

    try:
        response = poster(resolved_url, headers=headers, json=payload, timeout=resolved_timeout)
    except (requests.Timeout, requests.ConnectionError) as error:
        raise AIServiceError("AI service timed out or could not be reached.") from error
    except requests.RequestException as error:
        raise AIServiceError(f"AI request failed: {error}") from error

    if response.status_code >= 400:
        raise AIServiceError(f"AI service returned HTTP {response.status_code}.")

    try:
        data = response.json()
        content = data["choices"][0]["message"]["content"]
    except (ValueError, KeyError, IndexError, TypeError) as error:
        raise AIServiceError("Unexpected response payload from AI service.") from error

    if not isinstance(content, str) or not content.strip():
        raise AIServiceError("AI service returned an empty summary.")

    return content.strip(), "ai-assisted"
