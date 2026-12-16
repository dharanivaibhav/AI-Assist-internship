"""Task CRUD and per-user ownership isolation tests (Task 23)."""

import sys
from pathlib import Path
import pytest

PROJECT_DIR = Path(__file__).resolve().parent.parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from app import create_app  # noqa: E402
import models  # noqa: E402


@pytest.fixture()
def app_and_db(tmp_path):
    db_file = str(tmp_path / "tasks_test.db")
    flask_app = create_app(
        {
            "TESTING": True,
            "SECRET_KEY": "test-only-ephemeral-key",
            "DATABASE_PATH": db_file,
        }
    )
    return flask_app, db_file


def _register_and_login(flask_app, username: str, password: str):
    client = flask_app.test_client()
    res = client.post(
        "/register",
        data={"username": username, "password": password, "confirm_password": password},
    )
    assert res.status_code == 302
    return client


def test_task_crud_lifecycle(app_and_db):
    flask_app, db_file = app_and_db
    client = _register_and_login(flask_app, "alice_student", "SecurePass#1")

    add_res = client.post(
        "/tasks/add",
        data={"title": "Write Flask tests", "description": "Cover CRUD routes"},
        follow_redirects=True,
    )
    assert add_res.status_code == 200
    assert b"Write Flask tests" in add_res.data

    tasks = models.get_tasks_for_user(db_file, 1)
    assert len(tasks) == 1
    task_id = tasks[0]["id"]

    toggle_res = client.post(f"/tasks/{task_id}/toggle", follow_redirects=True)
    assert toggle_res.status_code == 200
    assert models.get_task_for_user(db_file, task_id, 1)["completed"] is True

    edit_res = client.post(
        f"/tasks/{task_id}/edit",
        data={"title": "Write Flask & SQLite tests", "description": "Updated notes"},
        follow_redirects=True,
    )
    assert edit_res.status_code == 200
    assert b"Write Flask &amp; SQLite tests" in edit_res.data or b"Write Flask & SQLite tests" in edit_res.data

    del_res = client.post(f"/tasks/{task_id}/delete", follow_redirects=True)
    assert del_res.status_code == 200
    assert models.get_tasks_for_user(db_file, 1) == []


def test_empty_task_title_rejected(app_and_db):
    flask_app, _ = app_and_db
    client = _register_and_login(flask_app, "bob_student", "SecurePass#2")

    bad_add = client.post("/tasks/add", data={"title": "   ", "description": "Invalid"})
    assert bad_add.status_code == 400
    assert b"Task title cannot be empty" in bad_add.data


def test_users_cannot_access_other_users_tasks(app_and_db):
    flask_app, db_file = app_and_db
    alice_client = _register_and_login(flask_app, "alice_owner", "SecurePass#1")
    alice_client.post("/tasks/add", data={"title": "Alice private task", "description": "Only Alice"})
    alice_task_id = models.get_tasks_for_user(db_file, 1)[0]["id"]

    bob_client = _register_and_login(flask_app, "bob_other", "SecurePass#2")
    bob_dash = bob_client.get("/dashboard")
    assert b"Alice private task" not in bob_dash.data
    assert bob_client.get(f"/tasks/{alice_task_id}/edit").status_code == 404
    assert bob_client.post(f"/tasks/{alice_task_id}/toggle").status_code == 404
    assert bob_client.post(f"/tasks/{alice_task_id}/delete").status_code == 404
