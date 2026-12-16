# How the Changelog Generator Agent Works (Task 28)

1. **Input Reading (`git_history.py`):**
   - Validates Git references (`validate_git_ref`) to reject flag injection (`--...`) or malformed characters.
   - Executes `git log` via `subprocess.run` without `shell=True`, or loads sample commits from JSON (`load_commits_from_json`).
2. **Categorization (`changelog_generator.py`):**
   - Sorts commits into six categories (`Features`, `Bug fixes`, `Documentation`, `Refactoring`, `Tests`, `Other changes`) based on Conventional Commit prefixes and common action verbs.
3. **Optional Summary (`ai_service.py`):**
   - Defaults to `local-fallback` mode unless both `AI_API_KEY` is configured **and** the user passes `--use-ai`.
4. **Draft Output & Approval (`app.py`):**
   - Prints and optionally writes a Markdown draft marked `DRAFT — Pending human review` and prompts for explicit human approval (`--interactive-approve`) without ever running `git commit` or `git push`.
