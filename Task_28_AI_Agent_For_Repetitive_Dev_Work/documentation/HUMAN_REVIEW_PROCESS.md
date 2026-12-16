# Human-in-the-Loop Review Process (Task 28)

1. **Inspect the Draft:** Review every bullet in the generated draft (`DRAFT_CHANGELOG.md`) against `git log` to ensure no internal or irrelevant commit slipped in.
2. **Verify Categories:** Re-classify commits whose prefixes were ambiguous (e.g., an unprefixed `Update login` commit placed under `Other changes`).
3. **Verify AI Summary (If `--use-ai` Was Used):** Confirm the AI summary did not invent features, version numbers, or breaking changes that are absent from the commits.
4. **Approve Explicitly:** Run with `--interactive-approve` and enter `y` only after verification, or edit the draft manually before publishing release notes.
