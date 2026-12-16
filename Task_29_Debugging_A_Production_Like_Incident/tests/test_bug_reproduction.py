"""Baseline incident reproduction tests confirming the controlled bugs in buggy_app.py."""

import logging
import sys
from pathlib import Path
import pytest

PROJECT_DIR = Path(__file__).resolve().parent.parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from incident_reproduction.buggy_app import create_buggy_app  # noqa: E402


@pytest.fixture()
def buggy_client(tmp_path):
    db_path = str(tmp_path / "buggy_test.db")
    app = create_buggy_app(db_path=db_path)
    with app.test_client() as client:
        yield client
    logger = logging.getLogger("incident.buggy_app")
    for h in list(logger.handlers):
        h.close()
        logger.removeHandler(h)


def test_buggy_app_crashes_with_500_on_missing_title(buggy_client):
    res = buggy_client.post("/tasks", json={"priority": "high"})
    assert res.status_code == 500
    assert res.get_json()["error"] == "Internal server error"


def test_buggy_app_crashes_with_500_on_missing_task_id(buggy_client):
    res = buggy_client.get("/tasks/999")
    assert res.status_code == 500
    assert res.get_json()["error"] == "Internal server error"
