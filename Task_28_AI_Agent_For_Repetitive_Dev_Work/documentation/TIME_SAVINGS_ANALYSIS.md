# Time-Savings Analysis & Measurement Template (Task 28)

> **Honesty Rule:** No live timed trials comparing manual changelog writing vs. running this agent have been collected yet. Use the blank template below to record real timings when you run your comparison.

## How to Measure Time Savings Honestly
1. Pick a real release range of 15–25 commits (e.g., `v1.0..HEAD`).
2. **Manual Baseline:** Time how many minutes it takes to run `git log`, read every commit, group them into 6 Markdown categories, and write a release summary.
3. **Agent-Assisted Run:** Time how many minutes it takes to run `python -B app.py --from-ref ... --output DRAFT_CHANGELOG.md`, review the draft, fix any miscategorized commits, and approve it.
4. Record the real numbers below—never ignore human review time!

## Measurement Template

| Trial | Commit Count | Manual Time (min) | Agent Run + Review Time (min) | Time Difference | Miscategorized Commits Fixed |
| --- | --- | --- | --- | --- | --- |
| Trial 1 | `[Pending]` | `[Pending]` | `[Pending]` | `[Pending]` | `[Pending]` |
| Trial 2 | `[Pending]` | `[Pending]` | `[Pending]` | `[Pending]` | `[Pending]` |
