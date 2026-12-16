"""Regression tests verifying fixed_app.py resolves the Task 29 incident bugs."""

import logging
import sys
from pathlib import Path
import pytest

PROJECT_DIR = Path(__file__).resolve().parent.parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from fixed_version.fixed_app import create_fixed_app  # noqa: E402


@pytest.fixture()
def fixed_client(tmp_path):
    db_path = str(tmp_path / "fixed_test.db")
    app = create_fixed_app(db_path=db_path)
    with app.test_client() as client:
        yield client
    logger = logging.getLogger("incident.fixed_app")
    for h in list(logger.handlers):
        h.close()
        logger.removeHandler(h)


def test_valid_task_crud_succeeds(fixed_client):
    create_res = fixed_client.post("/tasks", json={"title": "  Check logs  ", "priority": "HIGH"})
    assert create_res.status_code == 201
    created = create_res.get_json()["task"]
    assert created["title"] == "Check logs"
    assert created["priority"] == "high"

    get_res = fixed_client.get(f"/tasks/{created['id']}")
    assert get_res.status_code == 200
    assert get_res.get_json()["summary"] == f"#{created['id']}: Check logs"

    done_res = fixed_client.patch(f"/tasks/{created['id']}/complete")
    assert done_res.status_code == 200
    assert done_res.get_json()["task"]["completed"] is True


def test_regression_missing_or_invalid_title_returns_400_not_500(fixed_client):
    for bad_body in ({}, {"priority": "high"}, {"title": None}, {"title": "   "}, {"title": 123}):
        res = fixed_client.post("/tasks", json=bad_body)
        assert res.status_code == 400
        assert "error" in res.get_json()

    non_json = fixed_client.post("/tasks", data="not-json", content_type="text/plain")
    assert non_json.status_code == 400


def test_regression_invalid_priority_returns_400(fixed_client):
    res = fixed_client.post("/tasks", json={"title": "Valid", "priority": "urgent"})
    assert res.status_code == 400


def test_regression_missing_task_id_returns_404_not_500(fixed_client):
    res = fixed_client.get("/tasks/999")
    assert res.status_code == 404
    assert "not found" in res.get_json()["error"].lower()

    patch_res = fixed_client.patch("/tasks/999/complete")
    assert patch_res.status_code == 404
