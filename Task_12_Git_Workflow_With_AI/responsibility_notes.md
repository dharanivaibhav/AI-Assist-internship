# Developer Responsibility Notes for AI-Assisted Git Workflows (Task 12)

AI coding tools can generate code, commit messages, and pull request descriptions in seconds, **but the human developer remains 100% accountable for every line merged into `main`.**

---

## Why You Must Understand, Test, and Review Every Line

1. **AI Can Hallucinate in Commit & PR Summaries:**
   If you paste an unreviewed AI-generated PR description claiming *"All 25 unit tests pass and SQL injection is patched"* when no tests were actually run, reviewers lose trust and bugs reach production.
2. **Hidden Edge Cases & Regressions:**
   AI may generate a `search_tasks` function that crashes on `None` or mutates the caller's list in place. Only reading and testing the code reveals those issues.
3. **Security & Privacy Risks:**
   Always inspect `git diff` before staging to make sure no temporary credentials, debug prints, `.env` files, or `__pycache__` artifacts slipped into the commit.
4. **Code Ownership in Team Reviews:**
   During code review, teammates will ask *you* why a function was designed a certain way. If you cannot explain a block of AI-generated code, do not merge it until you understand and simplify it.

---

## Practical Pre-Merge Rule of Thumb
Before clicking **Merge Pull Request**:
- Read the entire diff line-by-line.
- Run the program and tests after your final edit.
- Verify the commit message and PR description match the *actual* diff.
