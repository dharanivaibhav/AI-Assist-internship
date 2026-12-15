"""Unit tests for the secure Flask + SQLite login backend (Task 11)."""

from contextlib import closing
import os
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

import secure_login  # noqa: E402


class TestSecureLogin(unittest.TestCase):
    """Verify secure authentication, hashing, validation, and SQLi resistance."""

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = os.path.join(self.temp_dir.name, "test_users.db")
        self.app = secure_login.create_app(db_path=self.db_path, seed_sample_users=True)
        self.client = self.app.test_client()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_valid_login_with_fictional_seeded_user(self):
        response = self.client.post(
            "/login",
            json={"username": "demo_student", "password": "SamplePass#123"},
        )
        self.assertEqual(response.status_code, 200)
        body = response.get_json()
        self.assertEqual(body["user"]["username"], "demo_student")
        self.assertNotIn("password", str(body).lower())

    def test_register_stores_hashed_password_not_plaintext(self):
        reg_response = self.client.post(
            "/register",
            json={"username": "new_learner", "password": "TestPassword#99"},
        )
        self.assertEqual(reg_response.status_code, 201)

        with closing(sqlite3.connect(self.db_path)) as conn:
            row = conn.execute(
                "SELECT password_hash FROM users WHERE username = ?",
                ("new_learner",),
            ).fetchone()
        self.assertIsNotNone(row)
        self.assertNotEqual(row[0], "TestPassword#99")
        self.assertIn(":", row[0])

    def test_authentication_failures_return_401_generic_message(self):
        wrong_pass_res = self.client.post(
            "/login",
            json={"username": "demo_student", "password": "WrongPassword!1"},
        )
        self.assertEqual(wrong_pass_res.status_code, 401)
        self.assertEqual(wrong_pass_res.get_json()["error"], "Invalid username or password.")

        unknown_user_res = self.client.post(
            "/login",
            json={"username": "ghost_user", "password": "SomePassword!1"},
        )
        self.assertEqual(unknown_user_res.status_code, 401)
        self.assertEqual(unknown_user_res.get_json()["error"], "Invalid username or password.")

    def test_sql_injection_payload_is_blocked(self):
        sqli_username_res = self.client.post(
            "/login",
            json={"username": "' OR '1'='1", "password": "SamplePass#123"},
        )
        self.assertEqual(sqli_username_res.status_code, 400)

        sqli_password_res = self.client.post(
            "/login",
            json={"username": "demo_student", "password": "' OR '1'='1"},
        )
        self.assertEqual(sqli_password_res.status_code, 401)

    def test_invalid_inputs_return_400(self):
        invalid_payloads = [
            {"username": "ab", "password": "ValidPass#123"},
            {"username": "demo_student", "password": "short"},
            {"username": "demo_student", "password": "        "},
            {"username": 12345, "password": "ValidPass#123"},
        ]
        for payload in invalid_payloads:
            res = self.client.post("/login", json=payload)
            self.assertEqual(res.status_code, 400)
            self.assertIn("error", res.get_json())

        malformed_res = self.client.post("/login", data="not-json", content_type="text/plain")
        self.assertEqual(malformed_res.status_code, 400)


if __name__ == "__main__":
    unittest.main(verbosity=2)
