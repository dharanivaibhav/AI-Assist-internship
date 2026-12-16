# AI Policy Review for `pallets/flask` (Task 27)

## Findings on Project AI Policy
- The Pallets / Flask ecosystem emphasizes **100% human contributor accountability** for every submitted line of code, test, or documentation.
- Open-source maintainers across the Python ecosystem strongly discourage unreviewed, automated "AI slop" pull requests because maintainer review time is scarce.
- Because `pallets/flask` does not invite unverified AI-generated PRs:
  1. AI is used strictly as a **local learning and drafting assistant** (to understand issue context, spot edge cases, or draft wording).
  2. Every proposed change must be **manually read, edited, and verified** against `pallets/flask`'s local `pytest` / Sphinx checks before submission.
  3. Any AI assistance is disclosed transparently if requested by the PR template, and no unexecuted tests or fake results are ever claimed.
