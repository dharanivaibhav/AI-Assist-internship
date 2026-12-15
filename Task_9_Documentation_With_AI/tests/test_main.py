"""Unit and API tests for the Student Task Management API (Task 9)."""

import unittest
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

import main  # noqa: E402


class TestStudentTaskAPI(unittest.TestCase):
    """Verify service functions and HTTP endpoints for valid and invalid inputs."""

    def setUp(self):
        main.reset_tasks()
        self.client = main.app.test_client()

    def test_health_endpoint(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.get_json(),
            {"status": "ok", "service": "student-task-api"},
        )

    def test_create_and_get_task_success(self):
        create_response = self.client.post(
            "/tasks",
            json={
                "student_name": "Aarav Patel",
                "title": "Submit Python Lab 3",
                "course": "CS101",
                "priority": "high",
                "due_date": "2026-12-20",
            },
        )
        self.assertEqual(create_response.status_code, 201)
        body = create_response.get_json()
        self.assertEqual(body["task"]["id"], 1)
        self.assertEqual(body["task"]["priority"], "high")
        self.assertFalse(body["task"]["completed"])

        get_response = self.client.get("/tasks/1")
        self.assertEqual(get_response.status_code, 200)
        self.assertEqual(get_response.get_json()["task"]["title"], "Submit Python Lab 3")

    def test_list_tasks_with_status_and_student_filters(self):
        main.create_task("Aarav Patel", "Read Chapter 4", course="Math", priority="low")
        main.create_task("Meera Nair", "Prepare Slides", course="AI", priority="high")
        main.mark_task_completed(1)

        completed_res = self.client.get("/tasks?status=completed")
        self.assertEqual(completed_res.status_code, 200)
        self.assertEqual(completed_res.get_json()["count"], 1)

        student_res = self.client.get("/tasks?student_name=meera%20nair")
        self.assertEqual(student_res.status_code, 200)
        self.assertEqual(student_res.get_json()["count"], 1)
        self.assertEqual(student_res.get_json()["tasks"][0]["title"], "Prepare Slides")

    def test_complete_and_delete_task_endpoints(self):
        main.create_task("Riya Sharma", "Complete Quiz")

        complete_res = self.client.patch("/tasks/1/complete")
        self.assertEqual(complete_res.status_code, 200)
        self.assertTrue(complete_res.get_json()["task"]["completed"])

        delete_res = self.client.delete("/tasks/1")
        self.assertEqual(delete_res.status_code, 200)
        self.assertEqual(delete_res.get_json()["task"]["id"], 1)

        list_res = self.client.get("/tasks")
        self.assertEqual(list_res.get_json()["count"], 0)

    def test_invalid_input_returns_400(self):
        missing_title_res = self.client.post(
            "/tasks",
            json={"student_name": "Aarav Patel", "title": "   "},
        )
        self.assertEqual(missing_title_res.status_code, 400)
        self.assertIn("error", missing_title_res.get_json())

        invalid_priority_res = self.client.post(
            "/tasks",
            json={"student_name": "Aarav Patel", "title": "Study", "priority": "urgent"},
        )
        self.assertEqual(invalid_priority_res.status_code, 400)

        invalid_filter_res = self.client.get("/tasks?status=archived")
        self.assertEqual(invalid_filter_res.status_code, 400)

    def test_nonexistent_task_returns_404(self):
        self.assertEqual(self.client.get("/tasks/999").status_code, 404)
        self.assertEqual(self.client.patch("/tasks/999/complete").status_code, 404)
        self.assertEqual(self.client.delete("/tasks/999").status_code, 404)


if __name__ == "__main__":
    unittest.main(verbosity=2)
