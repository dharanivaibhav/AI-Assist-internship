# Agent Limitations (Task 28)

1. **Commit-Message Quality Dependence:** Vague commits like `"wip"` or `"updates"` cannot be categorized accurately and fall under `Other changes`.
2. **No Code-Diff Inspection:** The agent reads commit *subjects* (`%s`), not full code diffs, so hidden breaking changes inside a poorly named commit require human inspection.
3. **AI Summarization Risks:** External LLMs (when `--use-ai` is enabled) can over-generalize or hallucinate impact unless constrained and checked by a human reviewer.
4. **Privacy Boundary:** Even with `--use-ai`, developers must ensure private commit messages do not contain confidential customer names or secrets before sending them externally.
