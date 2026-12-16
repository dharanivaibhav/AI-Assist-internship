"""Authentication tests for Student Task Management Web App (Task 23)."""

from contextlib import closing
import sqlite3
import sys
from pathlib import Path
import pytest

PROJECT_DIR = Path(__file__).resolve().parent.parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from app import create_app  # noqa: E402


@pytest.fixture()
def client(tmp_path):
    db_file = str(tmp_path / "auth_test.db")
    flask_app = create_app(
        {
            "TESTING": True,
            "SECRET_KEY": "test-only-ephemeral-key",
            "DATABASE_PATH": db_file,
        }
    )
    with flask_app.test_client() as test_client:
        yield test_client, db_file


def test_register_hashes_password_and_logs_in(client):
    test_client, db_file = client
    res = test_client.post(
        "/register",
        data={
            "username": "student_alice",
            "password": "StudySafe#123",
            "confirm_password": "StudySafe#123",
        },
        follow_redirects=True,
    )
    assert res.status_code == 200
    assert b"student_alice" in res.data

    with closing(sqlite3.connect(db_file)) as conn:
        row = conn.execute(
            "SELECT password_hash FROM users WHERE username = ?",
            ("student_alice",),
        ).fetchone()
    assert row is not None
    assert row[0] != "StudySafe#123"
    assert ":" in row[0]


def test_register_validation_and_duplicate_username(client):
    test_client, _ = client
    mismatch = test_client.post(
        "/register",
        data={"username": "learner1", "password": "Password#1", "confirm_password": "Password#2"},
    )
    assert mismatch.status_code == 400
    assert b"Passwords do not match" in mismatch.data

    short_pw = test_client.post(
        "/register",
        data={"username": "learner1", "password": "123", "confirm_password": "123"},
    )
    assert short_pw.status_code == 400

    first = test_client.post(
        "/register",
        data={"username": "learner1", "password": "Password#1", "confirm_password": "Password#1"},
    )
    assert first.status_code == 302

    dup = test_client.post(
        "/register",
        data={"username": "learner1", "password": "Password#1", "confirm_password": "Password#1"},
    )
    assert dup.status_code == 400
    assert b"already taken" in dup.data


def test_login_wrong_password_and_logout(client):
    test_client, _ = client
    test_client.post(
        "/register",
        data={"username": "demo_user", "password": "ValidPass#99", "confirm_password": "ValidPass#99"},
    )
    test_client.post("/logout")

    bad_login = test_client.post(
        "/login",
        data={"username": "demo_user", "password": "WrongPassword"},
    )
    assert bad_login.status_code == 401
    assert b"Invalid username or password" in bad_login.data

    good_login = test_client.post(
        "/login",
        data={"username": "demo_user", "password": "ValidPass#99"},
        follow_redirects=True,
    )
    assert good_login.status_code == 200
    assert b"demo_user" in good_login.data

    test_client.post("/logout")
    protected = test_client.get("/dashboard", follow_redirects=False)
    assert protected.status_code == 302
    assert "/login" in protected.headers["Location"]
