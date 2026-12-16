"""Task CRUD, input validation, and user isolation tests (Task 30)."""

import sys
from pathlib import Path
import pytest

PROJECT_DIR = Path(__file__).resolve().parent.parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from app import create_app  # noqa: E402
import models  # noqa: E402


@pytest.fixture()
def planner_app(tmp_path):
    db_file = str(tmp_path / "planner_tasks.db")
    flask_app = create_app(
        {
            "TESTING": True,
            "SECRET_KEY": "test-only-ephemeral-key",
            "DATABASE_PATH": db_file,
        }
    )
    return flask_app, db_file


def _register_client(flask_app, username: str, password: str):
    client = flask_app.test_client()
    res = client.post(
        "/register",
        data={"username": username, "password": password, "confirm_password": password},
    )
    assert res.status_code == 302
    return client


def test_task_create_edit_toggle_and_delete(planner_app):
    flask_app, db_file = planner_app
    client = _register_client(flask_app, "planner_user", "SecurePass#1")

    add_res = client.post(
        "/tasks/add",
        data={
            "title": "Finish Capstone Docs",
            "description": "Review README and deployment guide",
            "priority": "high",
            "due_date": "2026-12-22",
        },
        follow_redirects=True,
    )
    assert add_res.status_code == 200
    assert b"Finish Capstone Docs" in add_res.data

    tasks = models.list_tasks(db_file, 1)
    assert len(tasks) == 1
    task_id = tasks[0]["id"]
    assert tasks[0]["priority"] == "high"
    assert tasks[0]["due_date"] == "2026-12-22"

    edit_res = client.post(
        f"/tasks/{task_id}/edit",
        data={
            "title": "Finish Capstone & Tests",
            "description": "Updated checklist",
            "priority": "medium",
            "due_date": "2026-12-23",
            "completed": "on",
        },
        follow_redirects=True,
    )
    assert edit_res.status_code == 200
    updated = models.get_task(db_file, task_id, 1)
    assert updated["title"] == "Finish Capstone & Tests"
    assert updated["priority"] == "medium"
    assert updated["completed"] is True

    toggle_res = client.post(f"/tasks/{task_id}/toggle", follow_redirects=True)
    assert toggle_res.status_code == 200
    assert models.get_task(db_file, task_id, 1)["completed"] is False

    del_res = client.post(f"/tasks/{task_id}/delete", follow_redirects=True)
    assert del_res.status_code == 200
    assert models.list_tasks(db_file, 1) == []


def test_task_input_validation_errors(planner_app):
    flask_app, _ = planner_app
    client = _register_client(flask_app, "validator_user", "SecurePass#1")

    blank_title = client.post("/tasks/add", data={"title": "   ", "priority": "medium"})
    assert blank_title.status_code == 400
    assert b"Task title cannot be empty" in blank_title.data

    bad_priority = client.post("/tasks/add", data={"title": "Study", "priority": "urgent"})
    assert bad_priority.status_code == 400

    bad_date = client.post("/tasks/add", data={"title": "Study", "due_date": "2026-99-99"})
    assert bad_date.status_code == 400


def test_user_data_isolation_enforced(planner_app):
    flask_app, db_file = planner_app
    user_a = _register_client(flask_app, "owner_alpha", "SecurePass#1")
    user_a.post("/tasks/add", data={"title": "Alpha Secret Plan", "priority": "high"})
    alpha_task_id = models.list_tasks(db_file, 1)[0]["id"]

    user_b = _register_client(flask_app, "owner_beta", "SecurePass#2")
    assert b"Alpha Secret Plan" not in user_b.get("/dashboard").data
    assert user_b.get(f"/tasks/{alpha_task_id}/edit").status_code == 404
    assert user_b.post(f"/tasks/{alpha_task_id}/toggle").status_code == 404
    assert user_b.post(f"/tasks/{alpha_task_id}/delete").status_code == 404
