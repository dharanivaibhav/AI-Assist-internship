"""Tests for changelog categorization, rendering, and draft generation (Task 28)."""

import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

import app as changelog_app  # noqa: E402
import changelog_generator as cg  # noqa: E402


def test_categorize_and_group_all_six_categories():
    commits = [
        {"hash": "1111111", "message": "feat(api): add health endpoint", "date": "2026-12-10"},
        {"hash": "2222222", "message": "fix: handle empty string", "date": "2026-12-11"},
        {"hash": "3333333", "message": "docs: update install guide", "date": "2026-12-12"},
        {"hash": "4444444", "message": "refactor: split helper", "date": "2026-12-13"},
        {"hash": "5555555", "message": "test: add regression check", "date": "2026-12-14"},
        {"hash": "6666666", "message": "chore: update gitignore", "date": "2026-12-15"},
    ]
    grouped = cg.group_commits(commits)
    assert len(grouped["Features"]) == 1
    assert grouped["Features"][0]["summary"] == "add health endpoint"
    assert len(grouped["Bug fixes"]) == 1
    assert len(grouped["Documentation"]) == 1
    assert len(grouped["Refactoring"]) == 1
    assert len(grouped["Tests"]) == 1
    assert len(grouped["Other changes"]) == 1


def test_render_empty_commit_history():
    grouped = cg.group_commits([])
    md = cg.render_changelog_markdown(grouped)
    assert "DRAFT — Pending human review" in md
    assert "No commits found for the selected range." in md


def test_build_changelog_draft_writes_file_without_external_ai(tmp_path):
    sample_json = PROJECT_DIR / "examples" / "sample_commits.json"
    out_file = tmp_path / "DRAFT_CHANGELOG.md"
    result = changelog_app.build_changelog_draft(
        input_json=str(sample_json),
        output_path=str(out_file),
        allow_external_ai=False,
        approved=False,
    )
    assert out_file.exists()
    assert "DRAFT — Pending human review" in result
    assert "local-fallback" in result
    assert "## Features" in result
