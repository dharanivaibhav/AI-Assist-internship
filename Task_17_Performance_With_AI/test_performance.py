"""Unit tests verifying correctness and speedup of Task 17 optimizations."""

import time
import unittest

from performance_demo import analyze_tasks_fast, analyze_tasks_slow, generate_sample_data


class TestPerformanceOptimization(unittest.TestCase):
    """Ensure baseline and optimized functions produce identical results faster."""

    def test_outputs_match_on_standard_sample_data(self):
        tasks, target_ids = generate_sample_data(num_tasks=600, num_targets=250)
        slow = analyze_tasks_slow(tasks, target_ids)
        fast = analyze_tasks_fast(tasks, target_ids)
        self.assertEqual(slow, fast)

    def test_outputs_match_on_empty_and_no_match_cases(self):
        self.assertEqual(analyze_tasks_slow([], [1, 2]), analyze_tasks_fast([], [1, 2]))

        tasks, _ = generate_sample_data(num_tasks=100, num_targets=10)
        self.assertEqual(analyze_tasks_slow(tasks, [999999]), analyze_tasks_fast(tasks, [999999]))

    def test_outputs_match_with_duplicate_task_and_target_ids(self):
        tasks = [
            {"task_id": 1, "student_id": 10, "tag": "python", "completed": False},
            {"task_id": 1, "student_id": 10, "tag": "python", "completed": False},
            {"task_id": 2, "student_id": 20, "tag": "sql", "completed": True},
            {"task_id": 3, "student_id": 10, "tag": "sql", "completed": True},
        ]
        targets = [10, 10, 20]
        self.assertEqual(analyze_tasks_slow(tasks, targets), analyze_tasks_fast(tasks, targets))

    def test_optimized_version_is_measurably_faster(self):
        tasks, target_ids = generate_sample_data(num_tasks=3000, num_targets=1200)

        t0 = time.perf_counter()
        slow = analyze_tasks_slow(tasks, target_ids)
        slow_elapsed = time.perf_counter() - t0

        t1 = time.perf_counter()
        fast = analyze_tasks_fast(tasks, target_ids)
        fast_elapsed = time.perf_counter() - t1

        self.assertEqual(slow, fast)
        self.assertLess(fast_elapsed, slow_elapsed)


if __name__ == "__main__":
    unittest.main(verbosity=2)
