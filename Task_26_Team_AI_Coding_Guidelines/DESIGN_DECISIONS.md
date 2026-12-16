# Design Decisions (Task 26)

## 1. Why a Written Team AI Coding Policy Is Useful
- **Choice Made:** Maintain an explicit, version-controlled set of policy files (`guidelines/`) inside the repository rather than relying on informal verbal advice.
- **Alternative Considered:** Ad-hoc verbal guidance during code reviews only.
- **Trade-Off:** Writing and maintaining policy docs takes upfront effort and periodic updates as AI tools evolve, **but** it gives every developer (especially new interns) consistent rules on security, secrets, licensing, and disclosure before mistakes reach a Pull Request.

## 2. Why Human Code Review Is Required for AI-Generated Code
- **Choice Made:** Require human understanding, local test execution, and peer review approval for every AI-assisted PR before merging.
- **Alternative Considered:** Allowing AI-generated PRs to merge automatically whenever basic syntax checks pass.
- **Trade-Off:** Human review slows down instant merges slightly, **but** AI tools regularly miss subtle business logic, authorization flaws (like missing `user_id` filters), licence conflicts, and Python edge cases—making human oversight essential for reliability and accountability.
