# Examples of Unacceptable AI Usage

1. **Pasting Secrets or Customer Data into Prompts:**
   Copying `.env` files, database passwords, production API keys, or real student/customer records into an AI chat window.
2. **Blindly Merging Unreviewed AI Code:**
   Accepting a generated Flask login route without checking for SQL injection (`f"SELECT ... '{user}'"`), plain-text passwords, or missing authorization checks.
3. **Committing `.env` Files or Hardcoded Keys:**
   Hardcoding an AI provider key directly inside `app.py` instead of reading `os.environ.get(...)` and keeping `.env` in `.gitignore`.
4. **Copying Unknown or Incompatible Licensed Code:**
   Accepting a large generated utility flagged as matching a GPL or "all rights reserved" repo into a permissive/proprietary project without checking licence compatibility or attribution.
5. **Fabricating Test Results or Reviews:**
   Claiming in a PR or README that *"All tests pass"* or *"Lighthouse scored 100"* without actually running them.
