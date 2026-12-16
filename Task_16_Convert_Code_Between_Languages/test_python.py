"""Unit tests for the Python Daily Task Manager (Task 16)."""

from pathlib import Path
import unittest

import task_manager as tm


class TestPythonTaskManager(unittest.TestCase):
    """Verify Python task manager operations, invalid inputs, and scripted replay."""

    def test_add_and_format_tasks(self):
        tasks = tm.create_initial_tasks()
        self.assertEqual(tm.format_tasks(tasks), ["No tasks available."])

        t1 = tm.add_task(tasks, "  Write Python code  ")
        self.assertEqual(t1["id"], 1)
        self.assertEqual(t1["title"], "Write Python code")
        self.assertFalse(t1["completed"])
        self.assertEqual(tm.format_tasks(tasks), ["1. [TODO] #1 Write Python code"])

    def test_empty_or_non_string_task_name_raises_error(self):
        tasks = tm.create_initial_tasks()
        with self.assertRaises(tm.TaskManagerError):
            tm.add_task(tasks, "   ")
        with self.assertRaises(tm.TaskManagerError):
            tm.add_task(tasks, None)  # type: ignore[arg-type]

    def test_complete_and_delete_task(self):
        tasks = tm.create_initial_tasks()
        tm.add_task(tasks, "First")
        tm.add_task(tasks, "Second")

        completed = tm.complete_task(tasks, "1")
        self.assertTrue(completed["completed"])

        removed = tm.delete_task(tasks, "2")
        self.assertEqual(removed["title"], "Second")
        self.assertEqual(len(tasks), 1)

    def test_invalid_numeric_inputs_raise_error(self):
        tasks = tm.create_initial_tasks()
        tm.add_task(tasks, "Only Task")

        for bad_num in ("", "abc", "0", "-2", "99"):
            with self.assertRaises(tm.TaskManagerError):
                tm.complete_task(tasks, bad_num)

    def test_sample_inputs_replay(self):
        sample_path = Path(__file__).resolve().parent / "sample_inputs.txt"
        lines = iter(sample_path.read_text(encoding="utf-8").splitlines())
        output_log = []

        def reader(prompt: str) -> str:
            try:
                val = next(lines)
                output_log.append(f"{prompt}{val}")
                return val
            except StopIteration as err:
                raise EOFError from err

        final_tasks = tm.run_session(read_input=reader, emit=output_log.append)
        self.assertEqual(len(final_tasks), 1)
        self.assertEqual(final_tasks[0]["title"], "Review Python syntax")
        self.assertTrue(final_tasks[0]["completed"])
        joined = "\n".join(output_log)
        self.assertIn("Error: Task name cannot be empty.", joined)
        self.assertIn("Invalid choice '9'.", joined)
        self.assertIn("Error: Invalid task number 'abc'.", joined)
        self.assertIn("Error: Task number 99 is out of range (1-2).", joined)


if __name__ == "__main__":
    unittest.main(verbosity=2)
