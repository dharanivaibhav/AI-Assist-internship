# Design Decisions (Task 25)

## 1. Using Comparable Validation + Flask Endpoint Scope for Both Versions
- **Choice Made:** Keep `manual_version/task_feature.py` and `ai_assisted_version/task_feature.py` implementing the exact same validation rules and `POST /tasks` Flask contract.
- **Alternative Considered:** Implementing completely different features (e.g., login for manual vs. weather API for AI).
- **Trade-Off:** Comparing two unrelated features makes time and bug measurements meaningless because complexity differs. Identical scope ensures a fair, apples-to-apples comparison, even though doing the second feature right after the first can introduce a small learning/warm-up bias.

---

## 2. Keeping Human Time & Bug Measurements as Blank Templates Until Run Live
- **Choice Made:** Record only real observed outputs (`pytest` pass counts, AST line/function counts) while leaving human timing and bug-count rows clearly marked `[Pending]`.
- **Alternative Considered:** Estimating or inventing plausible development minutes (e.g., "45 min manual vs. 15 min AI").
- **Trade-Off:** Leaving `[Pending]` placeholders requires you to complete one timed manual+AI coding run before publishing final metrics, but it guarantees scientific honesty and avoids fake productivity claims.
