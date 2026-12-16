"""Equivalent pytest suite for Feature A (manual_version/task_feature.py)."""

import sys
from pathlib import Path
import pytest

PROJECT_DIR = Path(__file__).resolve().parent.parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from manual_version.task_feature import (  # noqa: E402
    TaskValidationError,
    create_app,
    create_validated_task,
)


def test_manual_valid_task_and_normalization():
    task = create_validated_task("  Prepare Manual Lab  ", priority="HIGH", due_days=14)
    assert task == {
        "title": "Prepare Manual Lab",
        "priority": "high",
        "due_days": 14,
        "completed": False,
    }


def test_manual_title_and_duplicate_validation():
    with pytest.raises(TaskValidationError):
        create_validated_task("   ")
    with pytest.raises(TaskValidationError):
        create_validated_task("A" * 101)
    with pytest.raises(TaskValidationError):
        create_validated_task("Write Tests", existing_titles=["write tests"])


def test_manual_priority_and_due_days_validation():
    with pytest.raises(TaskValidationError):
        create_validated_task("Valid", priority="urgent")
    with pytest.raises(TaskValidationError):
        create_validated_task("Valid", due_days=0)
    with pytest.raises(TaskValidationError):
        create_validated_task("Valid", due_days=400)
    with pytest.raises(TaskValidationError):
        create_validated_task("Valid", due_days=True)  # type: ignore[arg-type]


def test_manual_flask_endpoint():
    client = create_app().test_client()
    ok = client.post("/tasks", json={"title": "Task 1", "priority": "low", "due_days": 3})
    assert ok.status_code == 201
    assert ok.get_json()["task"]["title"] == "Task 1"

    dup = client.post("/tasks", json={"title": "task 1"})
    assert dup.status_code == 400
