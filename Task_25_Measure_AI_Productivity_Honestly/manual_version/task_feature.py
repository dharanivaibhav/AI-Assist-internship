"""Feature A: Task Creation & Validation (Manual Implementation Baseline - Task 25)."""

from typing import Dict, Iterable, Optional
from flask import Flask, jsonify, request

VALID_PRIORITIES = ("low", "medium", "high")
MAX_TITLE_LENGTH = 100
MIN_DUE_DAYS = 1
MAX_DUE_DAYS = 365


class TaskValidationError(ValueError):
    """Raised when task fields fail validation rules."""


def create_validated_task(
    title: str,
    priority: str = "medium",
    due_days: int = 7,
    existing_titles: Optional[Iterable[str]] = None,
) -> Dict[str, object]:
    """Validate inputs and build a normalized task dictionary."""
    if not isinstance(title, str) or not title.strip():
        raise TaskValidationError("Task title must be a non-empty string.")
    clean_title = title.strip()
    if len(clean_title) > MAX_TITLE_LENGTH:
        raise TaskValidationError(f"Task title must be at most {MAX_TITLE_LENGTH} characters.")

    if not isinstance(priority, str) or not priority.strip():
        raise TaskValidationError("Priority must be a non-empty string.")
    clean_priority = priority.strip().lower()
    if clean_priority not in VALID_PRIORITIES:
        raise TaskValidationError("Priority must be one of: low, medium, high.")

    if isinstance(due_days, bool) or not isinstance(due_days, int):
        raise TaskValidationError("due_days must be an integer.")
    if due_days < MIN_DUE_DAYS or due_days > MAX_DUE_DAYS:
        raise TaskValidationError(f"due_days must be between {MIN_DUE_DAYS} and {MAX_DUE_DAYS}.")

    if existing_titles is not None:
        lowered_existing = {str(item).strip().lower() for item in existing_titles}
        if clean_title.lower() in lowered_existing:
            raise TaskValidationError(f"Task '{clean_title}' already exists.")

    return {
        "title": clean_title,
        "priority": clean_priority,
        "due_days": due_days,
        "completed": False,
    }


def create_app() -> Flask:
    """Create a Flask app exposing POST /tasks for Feature A."""
    app = Flask(__name__)
    stored_tasks = []

    @app.post("/tasks")
    def add_task_endpoint():
        payload = request.get_json(silent=True)
        if not isinstance(payload, dict):
            return jsonify({"error": "Request body must be JSON."}), 400
        try:
            task = create_validated_task(
                title=payload.get("title"),
                priority=payload.get("priority", "medium"),
                due_days=payload.get("due_days", 7),
                existing_titles=[t["title"] for t in stored_tasks],
            )
        except TaskValidationError as error:
            return jsonify({"error": str(error)}), 400
        stored_tasks.append(task)
        return jsonify({"task": task}), 201

    return app


if __name__ == "__main__":
    sample = create_validated_task("Manual Baseline Task", priority="high", due_days=3)
    print("Manual Feature A sample:", sample)
