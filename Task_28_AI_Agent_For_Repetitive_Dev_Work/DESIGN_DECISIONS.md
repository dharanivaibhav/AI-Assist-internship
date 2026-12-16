# Design Decisions (Task 28)

## 1. Why Changelog Generation Was Selected as the Repetitive Task
- **Choice Made:** Automate reading `git log`, grouping commits into release categories, and drafting Markdown release notes.
- **Alternative Considered:** Automating boilerplate file scaffolding or bulk code formatting.
- **Trade-Off:** Changelog drafting is tedious and repetitive across releases, yet easy to inspect in seconds—making it an ideal candidate for an agent with a clear local rule-based fallback.

## 2. Why Human Approval Is Required Instead of Auto-Publishing
- **Choice Made:** Emit a `DRAFT — Pending human review` document, require `--interactive-approve` (or manual review) to finalize, and forbid automatic `git commit` or `git push`.
- **Alternative Considered:** Automatically committing `CHANGELOG.md` and pushing a release tag immediately.
- **Trade-Off:** Adding a human checkpoint costs 1–2 minutes per release, **but** it prevents misclassified commits, leaked internal notes, or inaccurate AI summaries from reaching public release notes.
