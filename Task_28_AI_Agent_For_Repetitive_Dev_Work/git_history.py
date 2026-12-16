"""Git commit history reader with validation and error handling (Task 28)."""

import json
from pathlib import Path
import re
import subprocess
from typing import Dict, List, Optional

SAFE_REF_PATTERN = re.compile(r"^[A-Za-z0-9._/\-~^]+$")
FIELD_SEP = "\x1f"


class GitHistoryError(RuntimeError):
    """Raised when Git history cannot be safely retrieved."""


def validate_git_ref(ref: str) -> str:
    """Validate a Git ref name to block flag injection or malformed characters."""
    if not isinstance(ref, str) or not ref.strip():
        raise GitHistoryError("Git reference must be a non-empty string.")
    cleaned = ref.strip()
    if cleaned.startswith("-") or ".." in cleaned or not SAFE_REF_PATTERN.match(cleaned):
        raise GitHistoryError(f"Invalid Git reference '{ref}'.")
    return cleaned


def parse_git_log_output(raw_output: str) -> List[Dict[str, str]]:
    """Parse formatted `git log` lines into structured commit dictionaries."""
    commits: List[Dict[str, str]] = []
    for line in raw_output.splitlines():
        if not line.strip():
            continue
        parts = line.split(FIELD_SEP)
        if len(parts) < 3:
            continue
        commits.append(
            {
                "hash": parts[0].strip()[:7],
                "message": parts[1].strip(),
                "date": parts[2].strip(),
            }
        )
    return commits


def read_git_commits(
    repo_path: str = ".",
    from_ref: Optional[str] = None,
    to_ref: str = "HEAD",
    max_count: int = 20,
    runner=subprocess.run,
) -> List[Dict[str, str]]:
    """Read commit history from a local Git repository safely without shell=True."""
    repo_dir = Path(repo_path)
    if not repo_dir.exists():
        raise GitHistoryError(f"Repository path does not exist: {repo_path}")

    valid_to = validate_git_ref(to_ref)
    if from_ref is not None:
        valid_from = validate_git_ref(from_ref)
        rev_range = f"{valid_from}..{valid_to}"
    else:
        rev_range = valid_to

    cmd = [
        "git",
        "-C",
        str(repo_dir),
        "log",
        rev_range,
        f"-n{int(max_count)}",
        "--date=short",
        f"--pretty=format:%H{FIELD_SEP}%s{FIELD_SEP}%ad",
    ]

    try:
        completed = runner(cmd, capture_output=True, text=True, check=False)
    except FileNotFoundError as error:
        raise GitHistoryError("Git executable was not found on PATH.") from error

    if completed.returncode != 0:
        stderr_msg = (completed.stderr or "").strip()
        lowered = stderr_msg.lower()
        if "not a git repository" in lowered:
            raise GitHistoryError("Target directory is not a Git repository.")
        if "unknown revision" in lowered or "bad revision" in lowered:
            raise GitHistoryError(f"Invalid or unknown Git reference range '{rev_range}'.")
        if "does not have any commits yet" in lowered:
            return []
        raise GitHistoryError(stderr_msg or "Failed to read Git commit history.")

    return parse_git_log_output(completed.stdout or "")


def load_commits_from_json(json_path: str) -> List[Dict[str, str]]:
    """Load sample or exported commit records from a JSON file."""
    path = Path(json_path)
    if not path.exists():
        raise GitHistoryError(f"Commit JSON file not found: {json_path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise GitHistoryError("Commit JSON must contain a list of commit objects.")
    return [
        {
            "hash": str(item.get("hash", ""))[:7],
            "message": str(item.get("message", "")).strip(),
            "date": str(item.get("date", "")).strip(),
        }
        for item in data
        if isinstance(item, dict) and str(item.get("message", "")).strip()
    ]
