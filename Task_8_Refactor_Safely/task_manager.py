"""Clean, refactored Daily Task Manager application.

Demonstrates Single Responsibility Principle, reusable validation and lookup
helpers, meaningful variable names, clear error handling, and separation of
business logic from display formatting.
"""

from typing import Dict, List, Optional

VALID_PRIORITIES = ("low", "medium", "high")
DEFAULT_PRIORITY = "medium"
DEFAULT_CATEGORY = "general"

_tasks: List[Dict[str, object]] = []
_next_task_id = 0


def validate_title(title: str) -> str:
    """Validate and normalize a task title."""
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Task title must be a non-empty string.")
    return title.strip()


def validate_priority(priority: Optional[str]) -> str:
    """Validate and normalize a task priority level."""
    if priority is None:
        return DEFAULT_PRIORITY
    if not isinstance(priority, str):
        raise ValueError("Priority must be a string ('low', 'medium', or 'high').")

    normalized_priority = priority.strip().lower()
    if normalized_priority not in VALID_PRIORITIES:
        raise ValueError(
            f"Invalid priority '{priority}'. Allowed values: {', '.join(VALID_PRIORITIES)}."
        )
    return normalized_priority


def validate_category(category: Optional[str]) -> str:
    """Validate and normalize a task category."""
    if category is None:
        return DEFAULT_CATEGORY
    if not isinstance(category, str):
        raise ValueError("Category must be a string.")

    cleaned_category = category.strip().lower()
    return cleaned_category if cleaned_category else DEFAULT_CATEGORY


def validate_task_id(task_id: int) -> int:
    """Validate that a task ID is a positive integer."""
    if isinstance(task_id, bool) or not isinstance(task_id, int) or task_id <= 0:
        raise ValueError("Task ID must be a positive integer.")
    return task_id


def find_task_index(task_id: int) -> int:
    """Return the index of a task by ID or raise ValueError if not found."""
    validated_id = validate_task_id(task_id)
    for index, task in enumerate(_tasks):
        if task["id"] == validated_id:
            return index
    raise ValueError(f"Task with ID {validated_id} was not found.")


def build_task_record(task_id: int, title: str, priority: str, category: str) -> Dict[str, object]:
    """Create a normalized task dictionary."""
    return {
        "id": task_id,
        "title": title,
        "priority": priority,
        "category": category,
        "done": False,
    }


def add_task(
    title: str,
    priority: Optional[str] = DEFAULT_PRIORITY,
    category: Optional[str] = DEFAULT_CATEGORY,
) -> Dict[str, object]:
    """Add a new daily task and return the created task record."""
    global _next_task_id

    clean_title = validate_title(title)
    clean_priority = validate_priority(priority)
    clean_category = validate_category(category)

    _next_task_id += 1
    new_task = build_task_record(_next_task_id, clean_title, clean_priority, clean_category)
    _tasks.append(new_task)
    return dict(new_task)


def complete_task(task_id: int) -> Dict[str, object]:
    """Mark an existing task as completed and return the updated record."""
    task_index = find_task_index(task_id)
    _tasks[task_index]["done"] = True
    return dict(_tasks[task_index])


def delete_task(task_id: int) -> Dict[str, object]:
    """Delete a task by ID and return the removed record."""
    task_index = find_task_index(task_id)
    removed_task = _tasks.pop(task_index)
    return dict(removed_task)


def update_task_priority(task_id: int, new_priority: str) -> Dict[str, object]:
    """Update the priority of an existing task and return the updated record."""
    if new_priority is None:
        raise ValueError("New priority cannot be None.")
    validated_priority = validate_priority(new_priority)
    task_index = find_task_index(task_id)
    _tasks[task_index]["priority"] = validated_priority
    return dict(_tasks[task_index])


def list_tasks(priority: Optional[str] = None) -> List[Dict[str, object]]:
    """Return copies of all tasks, optionally filtered by priority."""
    if priority is None:
        return [dict(task) for task in _tasks]

    target_priority = validate_priority(priority)
    return [dict(task) for task in _tasks if task["priority"] == target_priority]


def get_pending_tasks() -> List[Dict[str, object]]:
    """Return copies of all incomplete tasks."""
    return [dict(task) for task in _tasks if not task["done"]]


def get_daily_summary() -> Dict[str, object]:
    """Calculate task completion and priority breakdown counts."""
    total_count = len(_tasks)
    completed_count = sum(1 for task in _tasks if task["done"])
    pending_count = total_count - completed_count
    priority_counts = {
        level: sum(1 for task in _tasks if task["priority"] == level)
        for level in ("high", "medium", "low")
    }

    return {
        "total": total_count,
        "completed": completed_count,
        "pending": pending_count,
        "by_priority": priority_counts,
    }


def clear_tasks() -> List[Dict[str, object]]:
    """Remove all tasks and reset the task ID counter."""
    global _next_task_id
    _tasks.clear()
    _next_task_id = 0
    return []


def format_task_line(task: Dict[str, object]) -> str:
    """Format a single task dictionary into a readable display string."""
    status_label = "DONE" if task["done"] else "TODO"
    priority_label = str(task["priority"]).upper()
    return f"[{status_label}] #{task['id']} ({priority_label}) [{task['category']}] {task['title']}"


def show_all() -> None:
    """Print all daily tasks to standard output."""
    current_tasks = list_tasks()
    if not current_tasks:
        print("No tasks for today.")
        return

    for task in current_tasks:
        print(format_task_line(task))


if __name__ == "__main__":
    clear_tasks()
    add_task("Review pull request", "high", "work")
    add_task("Buy groceries", "low", "personal")
    add_task("Write unit tests", "medium", "work")
    complete_task(1)
    print("=== Daily Tasks (Refactored Version) ===")
    show_all()
    print("Summary:", get_daily_summary())
