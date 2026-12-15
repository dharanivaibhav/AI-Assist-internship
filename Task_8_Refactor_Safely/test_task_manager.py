"""Unit tests for the Daily Task Manager (Task 8).

By default, tests run against the refactored module (`task_manager`).
Set environment variable TASK_MANAGER_TARGET=messy to run the exact same
suite against `messy_task_manager` to verify identical behavior before and
after refactoring.
"""

import os
import unittest

TARGET_MODULE = os.environ.get("TASK_MANAGER_TARGET", "clean").strip().lower()
if TARGET_MODULE == "messy":
    import messy_task_manager as tm
else:
    import task_manager as tm


class TestDailyTaskManager(unittest.TestCase):
    """Verify core task operations, summary reporting, and invalid-input handling."""

    def setUp(self):
        tm.clear_tasks()

    def test_add_task_success(self):
        task = tm.add_task("  Prepare standup notes  ", "HIGH", "Work")
        self.assertEqual(task["id"], 1)
        self.assertEqual(task["title"], "Prepare standup notes")
        self.assertEqual(task["priority"], "high")
        self.assertEqual(task["category"], "work")
        self.assertFalse(task["done"])

    def test_add_task_uses_defaults_when_optional_args_omitted(self):
        task = tm.add_task("Read documentation")
        self.assertEqual(task["priority"], "medium")
        self.assertEqual(task["category"], "general")

    def test_complete_task_marks_task_done(self):
        created = tm.add_task("Finish assignment", "medium")
        updated = tm.complete_task(created["id"])
        self.assertTrue(updated["done"])
        self.assertEqual(tm.get_pending_tasks(), [])

    def test_delete_task_removes_task(self):
        first = tm.add_task("Task one", "low")
        second = tm.add_task("Task two", "high")
        removed = tm.delete_task(first["id"])
        self.assertEqual(removed["title"], "Task one")
        remaining = tm.list_tasks()
        self.assertEqual(len(remaining), 1)
        self.assertEqual(remaining[0]["id"], second["id"])

    def test_update_task_priority(self):
        task = tm.add_task("Refactor module", "low")
        updated = tm.update_task_priority(task["id"], "high")
        self.assertEqual(updated["priority"], "high")

    def test_list_tasks_filtered_by_priority(self):
        tm.add_task("Urgent bugfix", "high")
        tm.add_task("Team sync", "medium")
        tm.add_task("Clean desk", "low")
        high_tasks = tm.list_tasks(priority="HIGH")
        self.assertEqual(len(high_tasks), 1)
        self.assertEqual(high_tasks[0]["title"], "Urgent bugfix")

    def test_get_daily_summary(self):
        tm.add_task("Task A", "high")
        tm.add_task("Task B", "medium")
        tm.add_task("Task C", "low")
        tm.complete_task(1)

        summary = tm.get_daily_summary()
        self.assertEqual(summary["total"], 3)
        self.assertEqual(summary["completed"], 1)
        self.assertEqual(summary["pending"], 2)
        self.assertEqual(
            summary["by_priority"],
            {"high": 1, "medium": 1, "low": 1},
        )

    def test_wrong_input_empty_or_invalid_title_raises_error(self):
        with self.assertRaises(ValueError):
            tm.add_task("   ")
        with self.assertRaises(ValueError):
            tm.add_task(123)  # type: ignore[arg-type]

    def test_wrong_input_invalid_priority_raises_error(self):
        with self.assertRaises(ValueError):
            tm.add_task("Valid title", "urgent")
        with self.assertRaises(ValueError):
            tm.list_tasks(priority="critical")

    def test_wrong_input_invalid_or_missing_task_id_raises_error(self):
        with self.assertRaises(ValueError):
            tm.complete_task(999)
        with self.assertRaises(ValueError):
            tm.delete_task(-1)
        with self.assertRaises(ValueError):
            tm.update_task_priority(True, "high")  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main(verbosity=2)
