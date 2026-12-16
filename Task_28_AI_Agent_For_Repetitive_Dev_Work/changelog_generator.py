"""Commit categorization and Markdown changelog draft generator (Task 28)."""

import re
from typing import Dict, Iterable, List, Optional

CATEGORY_ORDER = (
    "Features",
    "Bug fixes",
    "Documentation",
    "Refactoring",
    "Tests",
    "Other changes",
)

PREFIX_TO_CATEGORY = (
    (re.compile(r"^(feat|feature)(\([^)]+\))?:\s*", re.IGNORECASE), "Features"),
    (re.compile(r"^(fix|bugfix|hotfix)(\([^)]+\))?:\s*", re.IGNORECASE), "Bug fixes"),
    (re.compile(r"^(docs|doc|readme)(\([^)]+\))?:\s*", re.IGNORECASE), "Documentation"),
    (re.compile(r"^(refactor|clean|cleanup)(\([^)]+\))?:\s*", re.IGNORECASE), "Refactoring"),
    (re.compile(r"^(test|tests|testing)(\([^)]+\))?:\s*", re.IGNORECASE), "Tests"),
)


def categorize_commit(message: str) -> Dict[str, str]:
    """Classify a commit message into a standard changelog category."""
    cleaned = message.strip()
    for pattern, category in PREFIX_TO_CATEGORY:
        match = pattern.match(cleaned)
        if match:
            summary = cleaned[match.end():].strip() or cleaned
            return {"category": category, "summary": summary}

    lowered = cleaned.lower()
    if lowered.startswith(("add ", "implement ")):
        return {"category": "Features", "summary": cleaned}
    if lowered.startswith(("fix ", "resolve ")):
        return {"category": "Bug fixes", "summary": cleaned}
    if lowered.startswith(("doc ", "update readme")):
        return {"category": "Documentation", "summary": cleaned}

    return {"category": "Other changes", "summary": cleaned}


def group_commits(commits: Iterable[Dict[str, str]]) -> Dict[str, List[Dict[str, str]]]:
    """Group a list of commits into ordered changelog categories."""
    grouped: Dict[str, List[Dict[str, str]]] = {cat: [] for cat in CATEGORY_ORDER}
    for commit in commits:
        msg = str(commit.get("message", "")).strip()
        if not msg:
            continue
        parsed = categorize_commit(msg)
        grouped[parsed["category"]].append(
            {
                "hash": str(commit.get("hash", ""))[:7],
                "summary": parsed["summary"],
                "date": str(commit.get("date", "")),
            }
        )
    return grouped


def render_changelog_markdown(
    grouped_commits: Dict[str, List[Dict[str, str]]],
    title: str = "Changelog Draft",
    ai_summary: Optional[str] = None,
    mode_label: str = "local-rules",
    approved: bool = False,
) -> str:
    """Render categorized commits and optional summary into Markdown."""
    status_line = "APPROVED by human reviewer" if approved else "DRAFT — Pending human review"
    lines = [f"# {title}", "", f"> **Status:** {status_line} | **Mode:** {mode_label}", ""]

    if ai_summary:
        lines.extend(["## Release Overview", "", ai_summary.strip(), ""])

    has_entries = any(grouped_commits.get(cat) for cat in CATEGORY_ORDER)
    if not has_entries:
        lines.append("No commits found for the selected range.")
        return "\n".join(lines) + "\n"

    for category in CATEGORY_ORDER:
        entries = grouped_commits.get(category, [])
        if not entries:
            continue
        lines.append(f"## {category}")
        for entry in entries:
            hash_part = f" (`{entry['hash']}`)" if entry.get("hash") else ""
            date_part = f" — {entry['date']}" if entry.get("date") else ""
            lines.append(f"- {entry['summary']}{hash_part}{date_part}")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"
