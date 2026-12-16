"""Feature B: Task Creation & Validation (AI-Assisted Implementation - Task 25)."""

from typing import Dict, Iterable, List, Optional
from flask import Flask, jsonify, request

ALLOWED_PRIORITIES = ("low", "medium", "high")
TITLE_MAX_LEN = 100
DUE_DAYS_RANGE = (1, 365)


class TaskValidationError(ValueError):
    """Raised when incoming task parameters fail validation."""


def _validate_title(title: object, existing_titles: Optional[Iterable[str]]) -> str:
    if not isinstance(title, str) or not title.strip():
        raise TaskValidationError("Task title must be a non-empty string.")
    cleaned = title.strip()
    if len(cleaned) > TITLE_MAX_LEN:
        raise TaskValidationError(f"Task title must be at most {TITLE_MAX_LEN} characters.")
    if existing_titles is not None:
        normalized_existing = {str(item).strip().lower() for item in existing_titles}
        if cleaned.lower() in normalized_existing:
            raise TaskValidationError(f"Task '{cleaned}' already exists.")
    return cleaned


def _validate_priority(priority: object) -> str:
    if not isinstance(priority, str) or not priority.strip():
        raise TaskValidationError("Priority must be a non-empty string.")
    normalized = priority.strip().lower()
    if normalized not in ALLOWED_PRIORITIES:
        raise TaskValidationError("Priority must be one of: low, medium, high.")
    return normalized


def _validate_due_days(due_days: object) -> int:
    if isinstance(due_days, bool) or not isinstance(due_days, int):
        raise TaskValidationError("due_days must be an integer.")
    min_days, max_days = DUE_DAYS_RANGE
    if not min_days <= due_days <= max_days:
        raise TaskValidationError(f"due_days must be between {min_days} and {max_days}.")
    return due_days


def create_validated_task(
    title: str,
    priority: str = "medium",
    due_days: int = 7,
    existing_titles: Optional[Iterable[str]] = None,
) -> Dict[str, object]:
    """Validate inputs via modular helpers and return a normalized task dictionary."""
    return {
        "title": _validate_title(title, existing_titles),
        "priority": _validate_priority(priority),
        "due_days": _validate_due_days(due_days),
        "completed": False,
    }


def create_app() -> Flask:
    """Create a Flask app exposing POST /tasks for Feature B."""
    app = Flask(__name__)
    tasks_store: List[Dict[str, object]] = []

    @app.post("/tasks")
    def create_task_route():
        body = request.get_json(silent=True)
        if not isinstance(body, dict):
            return jsonify({"error": "Request body must be JSON."}), 400
        try:
            task = create_validated_task(
                title=body.get("title"),
                priority=body.get("priority", "medium"),
                due_days=body.get("due_days", 7),
                existing_titles=[item["title"] for item in tasks_store],
            )
        except TaskValidationError as error:
            return jsonify({"error": str(error)}), 400
        tasks_store.append(task)
        return jsonify({"task": task}), 201

    return app


if __name__ == "__main__":
    sample = create_validated_task("AI-Assisted Task", priority="low", due_days=5)
    print("AI-Assisted Feature B sample:", sample)
