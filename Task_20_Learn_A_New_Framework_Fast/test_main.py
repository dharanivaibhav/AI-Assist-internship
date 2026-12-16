"""Automated API tests for the FastAPI Task Management REST API (Task 20)."""

import unittest
from fastapi.testclient import TestClient

import main


class TestFastAPITaskAPI(unittest.TestCase):
    """Test all HTTP endpoints, validation errors, and Swagger docs."""

    def setUp(self):
        main.reset_tasks(seed=True)
        self.client = TestClient(main.app)

    def test_welcome_and_swagger_endpoints(self):
        welcome = self.client.get("/")
        self.assertEqual(welcome.status_code, 200)
        self.assertIn("Welcome", welcome.json()["message"])

        docs = self.client.get("/docs")
        self.assertEqual(docs.status_code, 200)
        self.assertIn("Swagger UI", docs.text)

        openapi = self.client.get("/openapi.json")
        self.assertEqual(openapi.status_code, 200)
        self.assertIn("/tasks", openapi.json()["paths"])

    def test_get_all_and_get_by_id(self):
        all_res = self.client.get("/tasks")
        self.assertEqual(all_res.status_code, 200)
        self.assertEqual(len(all_res.json()), 2)

        single_res = self.client.get("/tasks/1")
        self.assertEqual(single_res.status_code, 200)
        self.assertEqual(single_res.json()["id"], 1)

    def test_create_update_and_delete_task(self):
        create_res = self.client.post(
            "/tasks",
            json={
                "title": "  Learn FastAPI routing  ",
                "description": "Practice PUT and DELETE",
                "priority": "high",
            },
        )
        self.assertEqual(create_res.status_code, 201)
        created = create_res.json()
        self.assertEqual(created["id"], 3)
        self.assertEqual(created["title"], "Learn FastAPI routing")
        self.assertFalse(created["completed"])

        update_res = self.client.put(
            "/tasks/3",
            json={"completed": True, "priority": "low"},
        )
        self.assertEqual(update_res.status_code, 200)
        self.assertTrue(update_res.json()["completed"])
        self.assertEqual(update_res.json()["priority"], "low")

        delete_res = self.client.delete("/tasks/3")
        self.assertEqual(delete_res.status_code, 200)
        self.assertEqual(delete_res.json()["deleted_task"]["id"], 3)

        after_delete = self.client.get("/tasks/3")
        self.assertEqual(after_delete.status_code, 404)

    def test_invalid_inputs_and_not_found_handling(self):
        # Empty / whitespace-only task name -> 422 validation error
        blank_res = self.client.post("/tasks", json={"title": "   "})
        self.assertEqual(blank_res.status_code, 422)

        # Missing required title -> 422 validation error
        missing_res = self.client.post("/tasks", json={"description": "No title"})
        self.assertEqual(missing_res.status_code, 422)

        # Invalid priority value -> 422 validation error
        bad_priority_res = self.client.post(
            "/tasks",
            json={"title": "Valid", "priority": "urgent"},
        )
        self.assertEqual(bad_priority_res.status_code, 422)

        # Invalid task IDs (negative / non-integer)
        self.assertEqual(self.client.get("/tasks/0").status_code, 400)
        self.assertEqual(self.client.get("/tasks/-5").status_code, 400)
        self.assertEqual(self.client.get("/tasks/abc").status_code, 422)

        # Empty PUT update body -> 400
        self.assertEqual(self.client.put("/tasks/1", json={}).status_code, 400)

        # Non-existent ID -> 404
        self.assertEqual(self.client.get("/tasks/999").status_code, 404)
        self.assertEqual(self.client.put("/tasks/999", json={"completed": True}).status_code, 404)
        self.assertEqual(self.client.delete("/tasks/999").status_code, 404)


if __name__ == "__main__":
    unittest.main(verbosity=2)
