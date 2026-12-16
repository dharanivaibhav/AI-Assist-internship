# Performance Analysis & Optimization Notes (Task 17)

## 1. Why the Baseline Function Was Slow
Profiling `analyze_tasks_slow(tasks, target_ids)` with `cProfile` on `6,000` tasks and `2,500` target IDs showed `11,908` function calls taking `0.916 s` (and `1.606758 s` average unprofiled wall time):

1. **`is_target_student` (`0.526 s` across 6,000 calls):**
   Scanned the `target_ids` list linearly from start to finish on every task — $O(N \times M)$ time complexity.
2. **`has_duplicate_task` (`0.363 s` across 3,000 calls):**
   Scanned the growing `matched_tasks` list linearly for every matching task to deduplicate `task_id` — $O(K^2)$ quadratic growth.
3. **`count_tags_slow` (`0.002 s`):**
   Re-scanned `matched_tasks` once per distinct tag instead of counting in a single pass, and built unnecessary shallow dict copies of every task even though only `matched_task_ids` and `tag_counts` were needed in the summary.

---

## 2. AI-Assisted Optimizations Applied
1. **Hash Set for Target Lookup:** Converted `target_ids` once via `target_set = set(target_ids)` so membership checks run in $O(1)$ average time instead of $O(M)$.
2. **Hash Set for Deduplication:** Replaced `has_duplicate_task(...)` with `seen_task_ids = set()`, making duplicate detection $O(1)$ average time.
3. **Single-Pass Aggregation with `collections.Counter`:** Counted tags inside the main loop in one pass, removing the extra `count_tags_slow` passes and avoiding intermediate dict copies.

---

## 3. Verification Discipline
- Only optimizations that preserved exact output equality (`slow_result == fast_result`) and improved measured runtime were retained.
- Every number reported in `benchmark_results.txt` and `before_after_comparison.md` comes directly from running `benchmark.py` and `test_performance.py`.
