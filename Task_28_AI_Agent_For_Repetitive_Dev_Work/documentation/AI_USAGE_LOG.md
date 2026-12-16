# AI Usage Log (Task 28)

- **AI-Assisted Parts:** Initial modular layout (`git_history.py`, `changelog_generator.py`, `ai_service.py`, `app.py`) and mocked `pytest` cases.
- **Human Review & Safeguards Added:**
  1. Added `validate_git_ref()` to prevent Git CLI flag injection (`--...`).
  2. Added an explicit `allow_external_ai` consent gate (`--use-ai`) so commit data is never sent externally automatically even if `AI_API_KEY` exists in `.env`.
  3. Added deterministic `local-fallback` mode and verified all tests via `pytest`.
