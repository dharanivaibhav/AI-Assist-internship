"""CLI entry point for the AI-Assisted Changelog Generator Agent (Task 28).

Supports reading commits from a Git repo or sample JSON file, optional AI
summarization with explicit user consent (--use-ai), local rule-based fallback,
draft file output, and a mandatory human review/approval step.
Never runs `git commit` or `git push`.
"""

import argparse
from pathlib import Path
import sys
from typing import Optional
from dotenv import load_dotenv

from ai_service import AIServiceError, build_local_fallback_summary, generate_changelog_overview
from changelog_generator import group_commits, render_changelog_markdown
from git_history import GitHistoryError, load_commits_from_json, read_git_commits

load_dotenv()


def build_changelog_draft(
    repo_path: str = ".",
    from_ref: Optional[str] = None,
    to_ref: str = "HEAD",
    max_count: int = 20,
    input_json: Optional[str] = None,
    title: str = "Changelog Draft",
    allow_external_ai: bool = False,
    approved: bool = False,
    output_path: Optional[str] = None,
) -> str:
    """Generate a changelog draft and optionally write it to output_path."""
    if input_json:
        commits = load_commits_from_json(input_json)
    else:
        commits = read_git_commits(
            repo_path=repo_path,
            from_ref=from_ref,
            to_ref=to_ref,
            max_count=max_count,
        )

    grouped = group_commits(commits)
    try:
        overview, mode_used = generate_changelog_overview(
            grouped,
            allow_external_ai=allow_external_ai,
        )
    except AIServiceError as error:
        print(f"Warning: {error} Falling back to local summary.", file=sys.stderr)
        overview = build_local_fallback_summary(grouped)
        mode_used = "local-fallback"

    markdown_text = render_changelog_markdown(
        grouped,
        title=title,
        ai_summary=overview,
        mode_label=mode_used,
        approved=approved,
    )

    if output_path:
        Path(output_path).write_text(markdown_text, encoding="utf-8")

    return markdown_text


def main() -> int:
    parser = argparse.ArgumentParser(description="AI-Assisted Changelog Generator Agent")
    parser.add_argument("--repo", default=".", help="Path to local Git repository")
    parser.add_argument("--from-ref", default=None, help="Starting Git ref (optional)")
    parser.add_argument("--to-ref", default="HEAD", help="Ending Git ref (default: HEAD)")
    parser.add_argument("--limit", type=int, default=15, help="Max commits to read")
    parser.add_argument("--input-json", default=None, help="Optional JSON file of commits")
    parser.add_argument("--output", default=None, help="Optional output Markdown path")
    parser.add_argument("--title", default="Changelog Draft", help="Changelog heading")
    parser.add_argument(
        "--use-ai",
        action="store_true",
        help="Explicitly allow sending commit summaries to configured external AI API",
    )
    parser.add_argument(
        "--interactive-approve",
        action="store_true",
        help="Prompt for human y/n approval before marking draft approved",
    )
    args = parser.parse_args()

    try:
        draft = build_changelog_draft(
            repo_path=args.repo,
            from_ref=args.from_ref,
            to_ref=args.to_ref,
            max_count=args.limit,
            input_json=args.input_json,
            title=args.title,
            allow_external_ai=args.use_ai,
            approved=False,
            output_path=args.output,
        )
    except GitHistoryError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print(draft)

    if args.interactive_approve:
        answer = input("Approve and finalize this changelog draft? [y/N]: ").strip().lower()
        if answer == "y":
            final_doc = build_changelog_draft(
                repo_path=args.repo,
                from_ref=args.from_ref,
                to_ref=args.to_ref,
                max_count=args.limit,
                input_json=args.input_json,
                title=args.title,
                allow_external_ai=args.use_ai,
                approved=True,
                output_path=args.output,
            )
            print("\n=== HUMAN APPROVED OUTPUT ===")
            print(final_doc)
        else:
            print("Draft kept in pending-review state. No automated commit/push performed.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
