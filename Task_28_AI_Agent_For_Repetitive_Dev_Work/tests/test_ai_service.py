"""Tests for ai_service.py local fallback, privacy gate, and error handling (Task 28)."""

import sys
from pathlib import Path
from unittest.mock import MagicMock
import pytest
import requests

PROJECT_DIR = Path(__file__).resolve().parent.parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

import ai_service  # noqa: E402
import changelog_generator as cg  # noqa: E402


SAMPLE_GROUPED = cg.group_commits(
    [{"hash": "a1b2c3d", "message": "feat: add search filter", "date": "2026-12-15"}]
)


def test_local_fallback_when_no_key_or_not_approved():
    mock_post = MagicMock()
    text, mode = ai_service.generate_changelog_overview(
        SAMPLE_GROUPED,
        allow_external_ai=False,
        api_key="test-placeholder-key",
        http_post=mock_post,
    )
    assert mode == "local-fallback"
    assert "1 features" in text
    assert mock_post.call_count == 0

    text2, mode2 = ai_service.generate_changelog_overview(
        SAMPLE_GROUPED,
        allow_external_ai=True,
        api_key="",
        http_post=mock_post,
    )
    assert mode2 == "local-fallback"
    assert mock_post.call_count == 0


def test_mocked_ai_enhancement_succeeds_with_approval():
    resp = MagicMock()
    resp.status_code = 200
    resp.json.return_value = {
        "choices": [{"message": {"content": "Added a search filter to improve task lookup."}}]
    }
    mock_post = MagicMock(return_value=resp)

    text, mode = ai_service.generate_changelog_overview(
        SAMPLE_GROUPED,
        allow_external_ai=True,
        api_key="test-placeholder-key",
        http_post=mock_post,
    )
    assert mode == "ai-assisted"
    assert "search filter" in text
    assert mock_post.call_count == 1


def test_ai_service_handles_timeout_and_http_error():
    timeout_post = MagicMock(side_effect=requests.Timeout("Timed out"))
    with pytest.raises(ai_service.AIServiceError, match="timed out"):
        ai_service.generate_changelog_overview(
            SAMPLE_GROUPED,
            allow_external_ai=True,
            api_key="test-placeholder-key",
            http_post=timeout_post,
        )

    err_resp = MagicMock(status_code=500)
    err_post = MagicMock(return_value=err_resp)
    with pytest.raises(ai_service.AIServiceError, match="HTTP 500"):
        ai_service.generate_changelog_overview(
            SAMPLE_GROUPED,
            allow_external_ai=True,
            api_key="test-placeholder-key",
            http_post=err_post,
        )
