"""Authentication and route protection tests for Student Productivity Planner (Task 30)."""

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
def auth_client(tmp_path):
    db_file = str(tmp_path / "planner_auth.db")
    flask_app = create_app(
        {
            "TESTING": True,
            "SECRET_KEY": "test-only-ephemeral-key",
            "DATABASE_PATH": db_file,
        }
    )
    with flask_app.test_client() as client:
        yield client, db_file


def test_landing_page_and_registration_hashes_password(auth_client):
    client, db_file = auth_client
    home = client.get("/")
    assert home.status_code == 200
    assert b"Plan Your Academic Work With Clarity" in home.data

    reg = client.post(
        "/register",
        data={
            "username": "student_maya",
            "password": "PlannerPass#1",
            "confirm_password": "PlannerPass#1",
        },
        follow_redirects=True,
    )
    assert reg.status_code == 200
    assert b"student_maya" in reg.data

    with closing(sqlite3.connect(db_file)) as conn:
        row = conn.execute(
            "SELECT password_hash FROM users WHERE username = ?",
            ("student_maya",),
        ).fetchone()
    assert row is not None
    assert row[0] != "PlannerPass#1"
    assert ":" in row[0]


def test_invalid_registration_and_duplicate_username(auth_client):
    client, _ = auth_client
    mismatch = client.post(
        "/register",
        data={"username": "maya_1", "password": "Password#1", "confirm_password": "Password#2"},
    )
    assert mismatch.status_code == 400
    assert b"Passwords do not match" in mismatch.data

    short_pw = client.post(
        "/register",
        data={"username": "maya_1", "password": "abc", "confirm_password": "abc"},
    )
    assert short_pw.status_code == 400

    client.post(
        "/register",
        data={"username": "maya_1", "password": "Password#1", "confirm_password": "Password#1"},
    )
    dup = client.post(
        "/register",
        data={"username": "maya_1", "password": "Password#1", "confirm_password": "Password#1"},
    )
    assert dup.status_code == 400


def test_login_invalid_login_logout_and_protected_route(auth_client):
    client, _ = auth_client
    unauth = client.get("/dashboard", follow_redirects=False)
    assert unauth.status_code == 302
    assert "/login" in unauth.headers["Location"]

    client.post(
        "/register",
        data={"username": "student_raj", "password": "PlannerPass#2", "confirm_password": "PlannerPass#2"},
    )
    client.post("/logout")

    bad = client.post("/login", data={"username": "student_raj", "password": "WrongPassword"})
    assert bad.status_code == 401
    assert b"Invalid username or password" in bad.data

    good = client.post(
        "/login",
        data={"username": "student_raj", "password": "PlannerPass#2"},
        follow_redirects=True,
    )
    assert good.status_code == 200
    assert b"Add New Study Task" in good.data
