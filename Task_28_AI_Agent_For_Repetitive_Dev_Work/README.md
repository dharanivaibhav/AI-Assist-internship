# Task 28: AI-Assisted Changelog Generator Agent

A Python CLI agent that reads Git commit history, organizes commits into release categories, optionally enhances summaries via an AI API with explicit consent and local fallback, and enforces human approval before finalizing drafts.

---

## Project Objective
Automate repetitive release-note drafting safely—keeping API keys in `.env`, avoiding unapproved external data sharing, handling invalid Git/AI states, and keeping a human in control.

## Technologies
- **Python 3.14.4**, **Git CLI** (`subprocess.run` without `shell=True`)
- **requests 2.34.2**, **python-dotenv 1.2.4**, **Pytest 9.2.0**, **Markdown**

## Features & Architecture Overview
- [`git_history.py`](./git_history.py) — Validates Git refs, reads `git log` between refs (or sample JSON), handles empty history & non-Git directories.
- [`changelog_generator.py`](./changelog_generator.py) — Groups commits into `Features`, `Bug fixes`, `Documentation`, `Refactoring`, `Tests`, and `Other changes` and renders Markdown.
- [`ai_service.py`](./ai_service.py) — Optional AI overview requiring `--use-ai` + `AI_API_KEY`, with automatic `local-fallback` mode and timeout/HTTP error handling.
- [`app.py`](./app.py) — CLI orchestrator with draft file saving and interactive human approval (`--interactive-approve`), never committing or pushing automatically.

## Installation & Environment Configuration
```powershell
cd Task_28_AI_Agent_For_Repetitive_Dev_Work
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```
*(Leave `AI_API_KEY=` blank to use safe local rule-based fallback mode.)*

## Run Commands & Example Output
```powershell
# Run on included fictional sample commits
python -B app.py --input-json examples/sample_commits.json

# Run against a local Git repository range (last 5 commits)
python -B app.py --repo .. --limit 5

# Save draft and prompt for human approval
python -B app.py --input-json examples/sample_commits.json --output DRAFT_CHANGELOG.md --interactive-approve
```
Sample generated output is saved in [`examples/SAMPLE_CHANGELOG.md`](./examples/SAMPLE_CHANGELOG.md).

## Test Commands
```powershell
python -B -m pytest -p no:cacheprovider -v
```

## Human Review, Time Savings & Limitations
- [`documentation/HOW_IT_WORKS.md`](./documentation/HOW_IT_WORKS.md)
- [`documentation/HUMAN_REVIEW_PROCESS.md`](./documentation/HUMAN_REVIEW_PROCESS.md)
- [`documentation/TIME_SAVINGS_ANALYSIS.md`](./documentation/TIME_SAVINGS_ANALYSIS.md) *(blank timing template — no fabricated results)*
- [`documentation/LIMITATIONS.md`](./documentation/LIMITATIONS.md)
- [`documentation/AI_USAGE_LOG.md`](./documentation/AI_USAGE_LOG.md)
- [`DESIGN_DECISIONS.md`](./DESIGN_DECISIONS.md)

## What I Learned
- Designing an automation agent with a deterministic local fallback and an explicit consent gate (`--use-ai`) prevents accidental data leaks and keeps the tool useful offline.
- Validating Git refs before passing them to `subprocess.run` prevents CLI flag injection.

## One Thing I Would Do Differently Next Time
- Support reading a `.changelog-ignore` config file to filter out noisy merge or formatting-only commits automatically.
