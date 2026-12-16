"""Dashboard filtering, keyword search, and productivity summary tests (Task 30)."""

import sys
from pathlib import Path
import pytest

PROJECT_DIR = Path(__file__).resolve().parent.parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from app import create_app  # noqa: E402
import models  # noqa: E402


@pytest.fixture()
def seeded_dashboard(tmp_path):
    db_file = str(tmp_path / "planner_dash.db")
    flask_app = create_app(
        {
            "TESTING": True,
            "SECRET_KEY": "test-only-ephemeral-key",
            "DATABASE_PATH": db_file,
        }
    )
    client = flask_app.test_client()
    client.post(
        "/register",
        data={"username": "dash_user", "password": "SecurePass#1", "confirm_password": "SecurePass#1"},
    )
    models.create_task(db_file, 1, "Revise Python 100%", "Cover pytest fixtures", "high", "2026-12-20")
    t2 = models.create_task(db_file, 1, "Practice SQL Joins", "Database lab 1000", "medium", "2026-12-21")
    models.create_task(db_file, 1, "Organize Study Notes", "Clean desktop folders", "low", "")
    models.toggle_task(db_file, t2["id"], 1)
    return client, db_file


def test_productivity_summary_metrics(seeded_dashboard):
    _, db_file = seeded_dashboard
    summary = models.get_productivity_summary(db_file, 1)
    assert summary["total"] == 3
    assert summary["completed"] == 1
    assert summary["pending"] == 2
    assert summary["completion_rate"] == 33.3
    assert summary["high_priority_pending"] == 1


def test_dashboard_status_priority_and_search_filters(seeded_dashboard):
    client, _ = seeded_dashboard

    completed_view = client.get("/dashboard?status=completed")
    assert completed_view.status_code == 200
    assert b"Practice SQL Joins" in completed_view.data
    assert b"Revise Python 100%" not in completed_view.data

    pending_high = client.get("/dashboard?status=pending&priority=high")
    assert b"Revise Python 100%" in pending_high.data
    assert b"Organize Study Notes" not in pending_high.data

    # Literal '%' must NOT match '1000'
    percent_search = client.get("/dashboard?q=100%25")
    assert b"Revise Python 100%" in percent_search.data
    assert b"Practice SQL Joins" not in percent_search.data
