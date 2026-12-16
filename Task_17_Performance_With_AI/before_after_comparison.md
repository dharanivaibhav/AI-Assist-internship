# Before-and-After Performance Comparison (Task 17)

All measurements were collected on identical deterministic inputs (`6,000` tasks, `2,500` target student IDs) via `python -B benchmark.py`.

| Metric | Baseline (`analyze_tasks_slow`) | Optimized (`analyze_tasks_fast`) | Improvement |
| --- | --- | --- | --- |
| **Algorithmic Complexity** | $O(N \cdot M + K^2)$ nested linear scans | $O(N + M)$ hash-set lookups + single pass | Linear scaling |
| **Average Wall-Clock Time** | `1.606758 s` (3 runs) | `0.004414 s` (10 runs) | **364.03x faster** (`99.73%` reduction) |
| **`cProfile` Total Time** | `0.916 s` (`11,908` calls) | `0.009 s` (`5,809` calls) | ~`101.8x` faster under profiler |
| **Matched Unique Tasks** | `2,900` | `2,900` | Identical |
| **Tag Counts** | `{'python': 725, 'git': 725, 'security': 725, 'api': 725}` | `{'python': 725, 'git': 725, 'security': 725, 'api': 725}` | Identical |
| **Equivalence Check** | `slow_result == fast_result` | `True` | Verified |
