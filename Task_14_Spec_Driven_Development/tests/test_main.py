"""Unit tests verifying Task 14 implementation against formal specifications."""

import re
import sys
import unittest
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from main import StudentTaskSystem, TaskNotFoundError, ValidationError  # noqa: E402


class TestStudentTaskSystem(unittest.TestCase):
    """Verify all functional, validation, and error-handling specifications."""

    def setUp(self):
        self.system = StudentTaskSystem(":memory:")

    def tearDown(self):
        self.system.close()

    def test_add_task_assigns_defaults_and_iso_date(self):
        created = self.system.add_task("  Prepare Lab Report  ")
        self.assertEqual(created["task_id"], 1)
        self.assertEqual(created["title"], "Prepare Lab Report")
        self.assertEqual(created["description"], "")
        self.assertEqual(created["status"], "pending")
        self.assertRegex(str(created["created_date"]), r"^\d{4}-\d{2}-\d{2}$")

    def test_view_and_get_tasks(self):
        self.assertEqual(self.system.view_tasks(), [])
        t1 = self.system.add_task("Task One", "First task", "in_progress")
        t2 = self.system.add_task("Task Two", "Second task", "completed")

        all_tasks = self.system.view_tasks()
        self.assertEqual(len(all_tasks), 2)
        self.assertEqual(all_tasks[0]["task_id"], t1["task_id"])
        self.assertEqual(self.system.get_task(t2["task_id"])["title"], "Task Two")

    def test_update_task_partial_and_full(self):
        created = self.system.add_task("Initial Title", "Initial notes", "pending")
        updated = self.system.update_task(created["task_id"], status="COMPLETED")
        self.assertEqual(updated["title"], "Initial Title")
        self.assertEqual(updated["description"], "Initial notes")
        self.assertEqual(updated["status"], "completed")

    def test_delete_task_removes_record(self):
        t1 = self.system.add_task("Temporary Task")
        deleted = self.system.delete_task(t1["task_id"])
        self.assertEqual(deleted["task_id"], t1["task_id"])
        self.assertEqual(self.system.view_tasks(), [])
        with self.assertRaises(TaskNotFoundError):
            self.system.get_task(t1["task_id"])

    def test_search_tasks_matches_title_and_description_and_handles_blank(self):
        self.system.add_task("SQLite Practice", "Write parameterized queries")
        self.system.add_task("Python Assignment", "Cover SQLite testing 100%")
        self.system.add_task("Git Guide", "Feature branch workflow 1000")

        sqlite_matches = self.system.search_tasks("sqlite")
        self.assertEqual(len(sqlite_matches), 2)
        self.assertEqual(len(self.system.search_tasks("   ")), 3)

        literal_percent_matches = self.system.search_tasks("100%")
        self.assertEqual(len(literal_percent_matches), 1)
        self.assertEqual(literal_percent_matches[0]["title"], "Python Assignment")

    def test_validation_rules_and_not_found_errors(self):
        with self.assertRaises(ValidationError):
            self.system.add_task("   ")
        with self.assertRaises(ValidationError):
            self.system.add_task("A" * 121)
        with self.assertRaises(ValidationError):
            self.system.add_task("Valid", description="B" * 501)
        with self.assertRaises(ValidationError):
            self.system.add_task("Valid", status="cancelled")
        with self.assertRaises(ValidationError):
            self.system.get_task(True)  # type: ignore[arg-type]
        with self.assertRaises(ValidationError):
            self.system.search_tasks(123)  # type: ignore[arg-type]

        t1 = self.system.add_task("Valid Task")
        with self.assertRaises(ValidationError):
            self.system.update_task(t1["task_id"])
        with self.assertRaises(TaskNotFoundError):
            self.system.update_task(999, status="completed")
        with self.assertRaises(TaskNotFoundError):
            self.system.delete_task(999)


if __name__ == "__main__":
    unittest.main(verbosity=2)
