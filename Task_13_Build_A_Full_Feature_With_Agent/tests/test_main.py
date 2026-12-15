"""Unit tests for Student Task Manager with Search and Filters (Task 13)."""

import sys
import unittest
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from main import StudentTaskManager  # noqa: E402


class TestStudentTaskManager(unittest.TestCase):
    """Verify task management, search, filtering, and invalid-input handling."""

    def setUp(self):
        self.manager = StudentTaskManager()
        self.manager.load_sample_tasks()

    def test_add_and_view_tasks(self):
        initial_count = len(self.manager.view_tasks())
        added = self.manager.add_task("Build Search Feature", course="SE201")
        self.assertEqual(added["title"], "Build Search Feature")
        self.assertFalse(added["completed"])
        self.assertEqual(len(self.manager.view_tasks()), initial_count + 1)

    def test_partial_keyword_search_is_case_insensitive(self):
        matches = self.manager.search_tasks("PYTHON")
        self.assertEqual(len(matches), 2)
        titles = [task["title"] for task in matches]
        self.assertIn("Submit Python Data Structures Lab", titles)
        self.assertIn("Revise Python Unit Testing Notes", titles)

    def test_empty_search_returns_all_matching_filter(self):
        all_from_empty = self.manager.search_tasks("   ")
        self.assertEqual(len(all_from_empty), 5)

        pending_from_empty = self.manager.search_tasks("", status_filter="pending")
        self.assertEqual(len(pending_from_empty), 3)
        self.assertTrue(all(not task["completed"] for task in pending_from_empty))

    def test_filter_completed_pending_and_all(self):
        completed = self.manager.filter_tasks("completed")
        pending = self.manager.filter_tasks("pending")
        all_tasks = self.manager.filter_tasks("ALL")

        self.assertEqual(len(completed), 2)
        self.assertEqual(len(pending), 3)
        self.assertEqual(len(all_tasks), 5)

    def test_combined_search_and_filter(self):
        pending_python = self.manager.search_tasks("python", status_filter="pending")
        self.assertEqual(len(pending_python), 1)
        self.assertEqual(pending_python[0]["title"], "Submit Python Data Structures Lab")

    def test_complete_task_updates_status(self):
        updated = self.manager.complete_task(1)
        self.assertTrue(updated["completed"])
        self.assertEqual(len(self.manager.filter_tasks("completed")), 3)

    def test_invalid_inputs_raise_value_error(self):
        with self.assertRaises(ValueError):
            self.manager.add_task("   ")
        with self.assertRaises(ValueError):
            self.manager.filter_tasks("archived")
        with self.assertRaises(ValueError):
            self.manager.filter_tasks(123)  # type: ignore[arg-type]
        with self.assertRaises(ValueError):
            self.manager.search_tasks(None)  # type: ignore[arg-type]
        with self.assertRaises(ValueError):
            self.manager.complete_task(True)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main(verbosity=2)
