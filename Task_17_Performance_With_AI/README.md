# Task 17: Performance With AI

## Project Overview
This project demonstrates how to profile slow Python code, identify algorithmic bottlenecks, apply AI-assisted optimizations safely, and verify both **speedup** and **output correctness** using repeatable benchmarks and unit tests.

## Objective
Profile an intentionally inefficient baseline function (`analyze_tasks_slow`), optimize it (`analyze_tasks_fast`) using sets and single-pass `Counter` aggregation, and confirm identical outputs on identical inputs.

## Tools Used
- **Python 3.14.4** (standard library only)
- **`cProfile` & `pstats`** for function-level CPU call profiling
- **`time.perf_counter()`** for wall-clock benchmarking
- **`collections.Counter` & `set`** for $O(1)$ average lookups and single-pass counting
- **`unittest`** for equivalence and performance regression tests

## Files Included
- [`performance_demo.py`](./performance_demo.py) — Deterministic data generator, slow baseline, and optimized implementation.
- [`benchmark.py`](./benchmark.py) — Runs `cProfile` and `perf_counter()` benchmarks on identical inputs.
- [`test_performance.py`](./test_performance.py) — 4 `unittest` cases verifying output equivalence and speedup.
- [`profiling_results.txt`](./profiling_results.txt) — Captured `cProfile` call tables before and after optimization.
- [`benchmark_results.txt`](./benchmark_results.txt) — Captured benchmark timings and test results.
- [`optimization_notes.md`](./optimization_notes.md) — Root-cause analysis of bottlenecks and applied fixes.
- [`before_after_comparison.md`](./before_after_comparison.md) — Side-by-side summary table.

## How to Execute the Program
From inside `Task_17_Performance_With_AI`:
```powershell
# Run equivalence check demo
python -B performance_demo.py

# Run full cProfile + timing benchmark
python -B benchmark.py

# Run automated unit tests
python -B -m unittest test_performance.py -v
```

## How Profiling Works
`benchmark.py` wraps each implementation in `cProfile.Profile()`, collects cumulative execution times per function using `pstats.Stats`, and also averages unprofiled `time.perf_counter()` runs across identical generated inputs (`6,000` tasks, `2,500` target IDs).

## Before-and-After Performance Comparison
- **Baseline (`analyze_tasks_slow`):** `1.606758 s` average (`cProfile`: `0.916 s`, `11,908` calls)
- **Optimized (`analyze_tasks_fast`):** `0.004414 s` average (`cProfile`: `0.009 s`, `5,809` calls)
- **Measured Improvement:** **364.03x faster** (`99.73%` reduction in execution time) with `slow_result == fast_result` (`2,900` matched unique tasks).

## Test Results
All **4 / 4** unit tests in [`test_performance.py`](./test_performance.py) passed (`0.318s`), verifying standard, empty, duplicate-ID, and speedup scenarios.

## What I Learned
- Profiling first with `cProfile` pinpoints the exact functions consuming CPU time (`is_target_student` and `has_duplicate_task`) instead of guessing.
- Replacing $O(N \times M)$ and $O(K^2)$ list scans with Python `set` lookups delivers huge speedups without sacrificing readability.
- Every performance optimization must be paired with equivalence tests to ensure speed never breaks correctness.
