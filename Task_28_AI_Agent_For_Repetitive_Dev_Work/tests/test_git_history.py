"""Tests for git_history.py validation, error handling, and JSON loading (Task 28)."""

import subprocess
import sys
from pathlib import Path
import pytest

PROJECT_DIR = Path(__file__).resolve().parent.parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

import git_history  # noqa: E402


def test_validate_git_ref_blocks_unsafe_flags():
    assert git_history.validate_git_ref("HEAD~5") == "HEAD~5"
    assert git_history.validate_git_ref("v1.0.0") == "v1.0.0"

    for bad_ref in ("", "--exec=evil", "main..dev", "bad ref"):
        with pytest.raises(git_history.GitHistoryError):
            git_history.validate_git_ref(bad_ref)


def test_parse_git_log_output_and_empty():
    raw = "a1b2c3d4e5\x1ffeat: add login\x1f2026-12-10\n"
    parsed = git_history.parse_git_log_output(raw)
    assert parsed == [{"hash": "a1b2c3d", "message": "feat: add login", "date": "2026-12-10"}]
    assert git_history.parse_git_log_output("") == []


def test_read_git_commits_handles_errors_and_empty_repo(tmp_path):
    not_repo = subprocess.CompletedProcess(
        args=[], returncode=128, stdout="", stderr="fatal: not a git repository"
    )
    with pytest.raises(git_history.GitHistoryError, match="not a Git repository"):
        git_history.read_git_commits(repo_path=str(tmp_path), runner=lambda *a, **kw: not_repo)

    bad_ref = subprocess.CompletedProcess(
        args=[], returncode=128, stdout="", stderr="fatal: bad revision 'no-such-tag'"
    )
    with pytest.raises(git_history.GitHistoryError, match="Invalid or unknown Git reference"):
        git_history.read_git_commits(
            repo_path=str(tmp_path), to_ref="no-such-tag", runner=lambda *a, **kw: bad_ref
        )

    empty_repo = subprocess.CompletedProcess(
        args=[], returncode=128, stdout="", stderr="fatal: your current branch 'main' does not have any commits yet"
    )
    assert git_history.read_git_commits(repo_path=str(tmp_path), runner=lambda *a, **kw: empty_repo) == []


def test_load_commits_from_sample_json():
    sample_path = PROJECT_DIR / "examples" / "sample_commits.json"
    commits = git_history.load_commits_from_json(str(sample_path))
    assert len(commits) == 6
    assert commits[0]["hash"] == "a1b2c3d"
