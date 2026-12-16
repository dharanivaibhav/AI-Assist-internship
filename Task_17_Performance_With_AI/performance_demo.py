"""Performance optimization demo in Python (Task 17).

Compares an intentionally inefficient O(N * M) baseline implementation
against an optimized O(N + M) version using sets and single-pass counting,
using identical deterministic sample data.
"""

from collections import Counter
from typing import Dict, List, Tuple

SAMPLE_TAGS = ("python", "sql", "git", "testing", "security", "docs", "api", "review")


def generate_sample_data(
    num_tasks: int = 6000,
    num_targets: int = 2500,
) -> Tuple[List[Dict[str, object]], List[int]]:
    """Create deterministic sample student tasks and target student IDs."""
    tasks: List[Dict[str, object]] = []
    for index in range(num_tasks):
        tasks.append(
            {
                "task_id": (index % (num_tasks - 200)) + 1 if num_tasks > 200 else index + 1,
                "student_id": (index * 3) % 4000 + 1,
                "tag": SAMPLE_TAGS[index % len(SAMPLE_TAGS)],
                "completed": index % 2 == 0,
            }
        )

    target_ids = [(i * 2) % 4000 + 1 for i in range(num_targets)]
    return tasks, target_ids


def is_target_student(student_id: int, target_ids: List[int]) -> bool:
    """Baseline helper: O(M) linear scan over target_ids."""
    for target in target_ids:
        if target == student_id:
            return True
    return False


def has_duplicate_task(task_id: int, collected: List[Dict[str, object]]) -> bool:
    """Baseline helper: O(K) linear scan over already collected tasks."""
    for existing in collected:
        if existing["task_id"] == task_id:
            return True
    return False


def count_tags_slow(tasks: List[Dict[str, object]]) -> Dict[str, int]:
    """Baseline helper: scans the full list once per distinct tag."""
    distinct_tags: List[str] = []
    for task in tasks:
        tag = str(task["tag"])
        if tag not in distinct_tags:
            distinct_tags.append(tag)

    counts: Dict[str, int] = {}
    for tag in distinct_tags:
        total = 0
        for task in tasks:
            if task["tag"] == tag:
                total += 1
        counts[tag] = total
    return counts


def analyze_tasks_slow(
    tasks: List[Dict[str, object]],
    target_ids: List[int],
) -> Dict[str, object]:
    """Baseline (slow) implementation using nested linear scans."""
    matched_tasks: List[Dict[str, object]] = []
    for task in tasks:
        student_id = int(task["student_id"])
        task_id = int(task["task_id"])
        if is_target_student(student_id, target_ids) and not has_duplicate_task(task_id, matched_tasks):
            matched_tasks.append(dict(task))

    tag_counts = count_tags_slow(matched_tasks)
    return {
        "matched_count": len(matched_tasks),
        "matched_task_ids": [int(item["task_id"]) for item in matched_tasks],
        "tag_counts": tag_counts,
    }


def analyze_tasks_fast(
    tasks: List[Dict[str, object]],
    target_ids: List[int],
) -> Dict[str, object]:
    """Optimized implementation using hash sets and single-pass Counter aggregation."""
    target_set = set(target_ids)
    seen_task_ids = set()
    matched_task_ids: List[int] = []
    tag_counter: Counter = Counter()

    for task in tasks:
        student_id = int(task["student_id"])
        if student_id not in target_set:
            continue

        task_id = int(task["task_id"])
        if task_id in seen_task_ids:
            continue

        seen_task_ids.add(task_id)
        matched_task_ids.append(task_id)
        tag_counter[str(task["tag"])] += 1

    return {
        "matched_count": len(matched_task_ids),
        "matched_task_ids": matched_task_ids,
        "tag_counts": dict(tag_counter),
    }


if __name__ == "__main__":
    sample_tasks, sample_targets = generate_sample_data()
    slow_res = analyze_tasks_slow(sample_tasks, sample_targets)
    fast_res = analyze_tasks_fast(sample_tasks, sample_targets)
    assert slow_res == fast_res, "Mismatch between slow and fast outputs!"
    print(f"Sample tasks: {len(sample_tasks)}, Target IDs: {len(sample_targets)}")
    print(f"Matched unique tasks: {fast_res['matched_count']}")
    print(f"Tag counts: {fast_res['tag_counts']}")
    print("Outputs match identically: True")
