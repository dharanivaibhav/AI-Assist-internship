"""Unit tests for DailyTaskManager obeying AGENTS.md testing rules (Task 19)."""

import unittest

from main import DailyTaskManager, TaskNotFoundError, TaskValidationError


class TestDailyTaskManager(unittest.TestCase):
    """Verify CRUD, search, summary, and strict error handling rules."""

    def setUp(self):
        self.manager = DailyTaskManager()

    def test_add_and_list_tasks(self):
        t1 = self.manager.add_task("  Draft project rules  ", "HIGH")
        t2 = self.manager.add_task("Check naming conventions")
        self.assertEqual(t1["title"], "Draft project rules")
        self.assertEqual(t1["priority"], "high")
        self.assertEqual(t2["priority"], "medium")
        self.assertEqual(len(self.manager.list_tasks()), 2)
        self.assertEqual(len(self.manager.list_tasks(priority="high")), 1)

    def test_complete_delete_and_summary(self):
        self.manager.add_task("Task One", "high")
        self.manager.add_task("Task Two", "low")
        self.manager.complete_task(1)
        self.assertEqual(self.manager.get_summary(), {"total": 2, "completed": 1, "pending": 1})

        removed = self.manager.delete_task(2)
        self.assertEqual(removed["title"], "Task Two")
        self.assertEqual(self.manager.get_summary(), {"total": 1, "completed": 1, "pending": 0})

    def test_search_tasks_handles_partial_and_blank_queries(self):
        self.manager.add_task("Write AGENTS.md")
        self.manager.add_task("Refactor helper functions")
        self.assertEqual(len(self.manager.search_tasks("agents")), 1)
        self.assertEqual(len(self.manager.search_tasks("   ")), 2)

    def test_error_handling_raises_project_exceptions(self):
        with self.assertRaises(TaskValidationError):
            self.manager.add_task("   ")
        with self.assertRaises(TaskValidationError):
            self.manager.add_task("Valid", "urgent")
        with self.assertRaises(TaskValidationError):
            self.manager.complete_task(True)  # type: ignore[arg-type]
        with self.assertRaises(TaskValidationError):
            self.manager.search_tasks(123)  # type: ignore[arg-type]
        with self.assertRaises(TaskNotFoundError):
            self.manager.complete_task(99)
        with self.assertRaises(TaskNotFoundError):
            self.manager.delete_task(99)


if __name__ == "__main__":
    unittest.main(verbosity=2)
