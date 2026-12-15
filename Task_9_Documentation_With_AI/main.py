"""Student Task Management API.

A lightweight Flask REST API for managing student assignments and study tasks.
Designed as an independent, beginner-friendly Python project with clear
docstrings and predictable JSON responses.
"""

from typing import Any, Dict, List, Optional
from flask import Flask, jsonify, request

VALID_PRIORITIES = ("low", "medium", "high")
VALID_STATUS_FILTERS = ("pending", "completed")
DEFAULT_COURSE = "General"
DEFAULT_PRIORITY = "medium"

app = Flask(__name__)

_tasks: List[Dict[str, Any]] = []
_next_task_id = 1


class TaskValidationError(ValueError):
    """Raised when incoming task input fails validation."""


class TaskNotFoundError(LookupError):
    """Raised when a requested task ID does not exist."""


def reset_tasks() -> None:
    """Clear all stored tasks and reset the auto-incrementing ID counter.

    Intended primarily for initializing a clean state during automated tests.
    """
    global _next_task_id
    _tasks.clear()
    _next_task_id = 1


def _normalize_required_text(value: Any, field_name: str) -> str:
    """Validate that a required field is a non-empty string.

    Args:
        value: Input value to validate.
        field_name: Name of the field used in error messages.

    Returns:
        Stripped non-empty string.

    Raises:
        TaskValidationError: If the value is missing, not a string, or blank.
    """
    if not isinstance(value, str) or not value.strip():
        raise TaskValidationError(f"Field '{field_name}' must be a non-empty string.")
    return value.strip()


def _normalize_priority(priority: Any) -> str:
    """Validate and normalize a task priority value.

    Args:
        priority: Priority string ('low', 'medium', or 'high') or None.

    Returns:
        Lowercase normalized priority string.

    Raises:
        TaskValidationError: If priority is not a valid allowed value.
    """
    if priority is None:
        return DEFAULT_PRIORITY
    if not isinstance(priority, str):
        raise TaskValidationError("Field 'priority' must be a string ('low', 'medium', or 'high').")

    cleaned = priority.strip().lower()
    if cleaned not in VALID_PRIORITIES:
        allowed = ", ".join(VALID_PRIORITIES)
        raise TaskValidationError(f"Invalid priority '{priority}'. Allowed values: {allowed}.")
    return cleaned


def create_task(
    student_name: str,
    title: str,
    course: Optional[str] = DEFAULT_COURSE,
    priority: Optional[str] = DEFAULT_PRIORITY,
    due_date: Optional[str] = None,
) -> Dict[str, Any]:
    """Create and store a new student task.

    Args:
        student_name: Full name or identifier of the student.
        title: Short description of the task or assignment.
        course: Subject or course name (defaults to 'General').
        priority: Task priority ('low', 'medium', or 'high'; defaults to 'medium').
        due_date: Optional due date string such as '2026-12-20'.

    Returns:
        A copy of the newly created task dictionary.

    Raises:
        TaskValidationError: If any input field fails validation.
    """
    global _next_task_id

    clean_student = _normalize_required_text(student_name, "student_name")
    clean_title = _normalize_required_text(title, "title")
    clean_priority = _normalize_priority(priority)

    if course is None:
        clean_course = DEFAULT_COURSE
    elif isinstance(course, str):
        clean_course = course.strip() or DEFAULT_COURSE
    else:
        raise TaskValidationError("Field 'course' must be a string.")

    if due_date is not None and (not isinstance(due_date, str) or not due_date.strip()):
        raise TaskValidationError("Field 'due_date' must be a non-empty string when provided.")

    task_record = {
        "id": _next_task_id,
        "student_name": clean_student,
        "title": clean_title,
        "course": clean_course,
        "priority": clean_priority,
        "due_date": due_date.strip() if isinstance(due_date, str) else None,
        "completed": False,
    }
    _tasks.append(task_record)
    _next_task_id += 1
    return dict(task_record)


def list_tasks(
    status: Optional[str] = None,
    student_name: Optional[str] = None,
) -> List[Dict[str, Any]]:
    """Return all stored tasks, optionally filtered by status or student name.

    Args:
        status: Optional filter ('pending' or 'completed').
        student_name: Optional case-insensitive student name filter.

    Returns:
        List of matching task dictionaries.

    Raises:
        TaskValidationError: If an unsupported status filter is supplied.
    """
    results = [dict(task) for task in _tasks]

    if status is not None:
        normalized_status = status.strip().lower()
        if normalized_status not in VALID_STATUS_FILTERS:
            allowed = ", ".join(VALID_STATUS_FILTERS)
            raise TaskValidationError(f"Invalid status filter '{status}'. Allowed values: {allowed}.")
        want_completed = normalized_status == "completed"
        results = [task for task in results if task["completed"] is want_completed]

    if student_name is not None and student_name.strip():
        target_student = student_name.strip().lower()
        results = [task for task in results if task["student_name"].lower() == target_student]

    return results


def get_task(task_id: int) -> Dict[str, Any]:
    """Fetch a single task by its numeric ID.

    Args:
        task_id: Positive integer task identifier.

    Returns:
        A copy of the matching task dictionary.

    Raises:
        TaskNotFoundError: If no task exists with the given ID.
    """
    for task in _tasks:
        if task["id"] == task_id:
            return dict(task)
    raise TaskNotFoundError(f"Task with ID {task_id} was not found.")


def mark_task_completed(task_id: int) -> Dict[str, Any]:
    """Mark an existing task as completed.

    Args:
        task_id: ID of the task to mark complete.

    Returns:
        Updated task dictionary with ``completed`` set to ``True``.

    Raises:
        TaskNotFoundError: If no task exists with the given ID.
    """
    for task in _tasks:
        if task["id"] == task_id:
            task["completed"] = True
            return dict(task)
    raise TaskNotFoundError(f"Task with ID {task_id} was not found.")


def remove_task(task_id: int) -> Dict[str, Any]:
    """Delete an existing task by ID.

    Args:
        task_id: ID of the task to remove.

    Returns:
        The deleted task dictionary.

    Raises:
        TaskNotFoundError: If no task exists with the given ID.
    """
    for index, task in enumerate(_tasks):
        if task["id"] == task_id:
            return dict(_tasks.pop(index))
    raise TaskNotFoundError(f"Task with ID {task_id} was not found.")


@app.get("/health")
def health_check():
    """Return service health metadata."""
    return jsonify({"status": "ok", "service": "student-task-api"}), 200


@app.get("/tasks")
def handle_list_tasks():
    """Handle GET /tasks with optional status and student_name query parameters."""
    status_filter = request.args.get("status")
    student_filter = request.args.get("student_name")
    try:
        tasks = list_tasks(status=status_filter, student_name=student_filter)
    except TaskValidationError as error:
        return jsonify({"error": str(error)}), 400
    return jsonify({"count": len(tasks), "tasks": tasks}), 200


@app.post("/tasks")
def handle_create_task():
    """Handle POST /tasks to create a new student task from JSON payload."""
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({"error": "Request body must be valid JSON object."}), 400

    try:
        task = create_task(
            student_name=payload.get("student_name"),
            title=payload.get("title"),
            course=payload.get("course"),
            priority=payload.get("priority"),
            due_date=payload.get("due_date"),
        )
    except TaskValidationError as error:
        return jsonify({"error": str(error)}), 400

    return jsonify({"message": "Task created successfully.", "task": task}), 201


@app.get("/tasks/<int:task_id>")
def handle_get_task(task_id: int):
    """Handle GET /tasks/<task_id> to retrieve a single task."""
    try:
        task = get_task(task_id)
    except TaskNotFoundError as error:
        return jsonify({"error": str(error)}), 404
    return jsonify({"task": task}), 200


@app.patch("/tasks/<int:task_id>/complete")
def handle_complete_task(task_id: int):
    """Handle PATCH /tasks/<task_id>/complete to mark a task as completed."""
    try:
        task = mark_task_completed(task_id)
    except TaskNotFoundError as error:
        return jsonify({"error": str(error)}), 404
    return jsonify({"message": "Task marked as completed.", "task": task}), 200


@app.delete("/tasks/<int:task_id>")
def handle_delete_task(task_id: int):
    """Handle DELETE /tasks/<task_id> to delete a task."""
    try:
        deleted_task = remove_task(task_id)
    except TaskNotFoundError as error:
        return jsonify({"error": str(error)}), 404
    return jsonify({"message": "Task deleted successfully.", "task": deleted_task}), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
