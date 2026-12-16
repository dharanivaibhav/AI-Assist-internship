"""Profiling and benchmarking script for Task 17."""

import cProfile
import io
import pstats
import time
from typing import Callable, Dict, Tuple

from performance_demo import analyze_tasks_fast, analyze_tasks_slow, generate_sample_data


def profile_function(fn: Callable, *args) -> Tuple[Dict[str, object], str]:
    """Profile a single function call using cProfile and return (result, report)."""
    profiler = cProfile.Profile()
    profiler.enable()
    result = fn(*args)
    profiler.disable()

    stream = io.StringIO()
    stats = pstats.Stats(profiler, stream=stream).sort_stats("cumulative")
    stats.print_stats(10)
    return result, stream.getvalue()


def measure_average_time(fn: Callable, tasks, target_ids, runs: int = 3) -> float:
    """Measure average wall-clock execution time in seconds across multiple runs."""
    timings = []
    for _ in range(runs):
        start = time.perf_counter()
        fn(tasks, target_ids)
        elapsed = time.perf_counter() - start
        timings.append(elapsed)
    return sum(timings) / len(timings)


def run_benchmark() -> None:
    """Execute profiling and timing comparison on identical sample inputs."""
    tasks, target_ids = generate_sample_data(num_tasks=6000, num_targets=2500)

    slow_result, slow_profile = profile_function(analyze_tasks_slow, tasks, target_ids)
    fast_result, fast_profile = profile_function(analyze_tasks_fast, tasks, target_ids)

    assert slow_result == fast_result, "Optimized output does not match baseline!"

    slow_avg = measure_average_time(analyze_tasks_slow, tasks, target_ids, runs=3)
    fast_avg = measure_average_time(analyze_tasks_fast, tasks, target_ids, runs=10)
    speedup = slow_avg / fast_avg if fast_avg > 0 else float("inf")
    reduction_pct = ((slow_avg - fast_avg) / slow_avg) * 100 if slow_avg > 0 else 0.0

    print("=== BENCHMARK SUMMARY ===")
    print(f"Dataset: {len(tasks)} tasks, {len(target_ids)} target IDs")
    print(f"Baseline average time (3 runs):  {slow_avg:.6f} s")
    print(f"Optimized average time (10 runs): {fast_avg:.6f} s")
    print(f"Speedup factor: {speedup:.2f}x faster ({reduction_pct:.2f}% time reduction)")
    print(f"Matched unique tasks: {fast_result['matched_count']}")
    print("Equivalence check: PASS (slow_result == fast_result)")

    print("\n=== cProfile: BASELINE (analyze_tasks_slow) ===")
    print(slow_profile)

    print("=== cProfile: OPTIMIZED (analyze_tasks_fast) ===")
    print(fast_profile)


if __name__ == "__main__":
    run_benchmark()
