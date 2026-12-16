"""Daily Task Manager implemented following AGENTS.md rules (Task 19)."""

from typing import Dict, List, Optional

VALID_PRIORITIES = ("low", "medium", "high")
DEFAULT_PRIORITY = "medium"


class TaskValidationError(ValueError):
    """Raised when task input violates validation rules."""


class TaskNotFoundError(LookupError):
    """Raised when a requested task ID does not exist."""


class DailyTaskManager:
    """Manage daily tasks cleanly under AGENTS.md project standards."""

    def __init__(self) -> None:
        self._tasks: List[Dict[str, object]] = []
        self._next_id: int = 1

    @staticmethod
    def _validate_title(title: object) -> str:
        if not isinstance(title, str) or not title.strip():
            raise TaskValidationError("Task title must be a non-empty string.")
        return title.strip()

    @staticmethod
    def _validate_priority(priority: object) -> str:
        if priority is None:
            return DEFAULT_PRIORITY
        if not isinstance(priority, str):
            raise TaskValidationError("Priority must be a string ('low', 'medium', or 'high').")
        normalized = priority.strip().lower()
        if normalized not in VALID_PRIORITIES:
            allowed = ", ".join(VALID_PRIORITIES)
            raise TaskValidationError(f"Invalid priority '{priority}'. Allowed values: {allowed}.")
        return normalized

    @staticmethod
    def _validate_task_id(task_id: object) -> int:
        if isinstance(task_id, bool) or not isinstance(task_id, int) or task_id <= 0:
            raise TaskValidationError("Task ID must be a positive integer.")
        return task_id

    def add_task(self, title: str, priority: Optional[str] = DEFAULT_PRIORITY) -> Dict[str, object]:
        """Validate and add a new daily task."""
        clean_title = self._validate_title(title)
        clean_priority = self._validate_priority(priority)
        record: Dict[str, object] = {
            "id": self._next_id,
            "title": clean_title,
            "priority": clean_priority,
            "completed": False,
        }
        self._tasks.append(record)
        self._next_id += 1
        return dict(record)

    def list_tasks(self, priority: Optional[str] = None) -> List[Dict[str, object]]:
        """Return copies of all tasks, optionally filtered by priority."""
        if priority is None:
            return [dict(task) for task in self._tasks]
        target_priority = self._validate_priority(priority)
        return [dict(task) for task in self._tasks if task["priority"] == target_priority]

    def complete_task(self, task_id: int) -> Dict[str, object]:
        """Mark an existing task as completed."""
        valid_id = self._validate_task_id(task_id)
        for task in self._tasks:
            if task["id"] == valid_id:
                task["completed"] = True
                return dict(task)
        raise TaskNotFoundError(f"Task with ID {valid_id} was not found.")

    def delete_task(self, task_id: int) -> Dict[str, object]:
        """Delete an existing task by ID and return the removed record."""
        valid_id = self._validate_task_id(task_id)
        for index, task in enumerate(self._tasks):
            if task["id"] == valid_id:
                return dict(self._tasks.pop(index))
        raise TaskNotFoundError(f"Task with ID {valid_id} was not found.")

    def search_tasks(self, keyword: str = "") -> List[Dict[str, object]]:
        """Search tasks by case-insensitive partial title match."""
        if not isinstance(keyword, str):
            raise TaskValidationError("Search keyword must be a string.")
        cleaned_keyword = keyword.strip().lower()
        if not cleaned_keyword:
            return self.list_tasks()
        return [
            dict(task)
            for task in self._tasks
            if cleaned_keyword in str(task["title"]).lower()
        ]

    def get_summary(self) -> Dict[str, int]:
        """Return total, completed, and pending task counts."""
        total = len(self._tasks)
        completed = sum(1 for task in self._tasks if task["completed"])
        return {
            "total": total,
            "completed": completed,
            "pending": total - completed,
        }


def run_demo() -> None:
    """Run a sample Daily Task Manager workflow using fictional tasks."""
    manager = DailyTaskManager()
    manager.add_task("Review AGENTS.md guidelines", "high")
    manager.add_task("Write unittest coverage", "medium")
    manager.add_task("Organize study notes", "low")
    manager.complete_task(1)

    print("=== Daily Task Manager (AGENTS.md Compliant) ===")
    for task in manager.list_tasks():
        status = "DONE" if task["completed"] else "TODO"
        print(f"[{status}] #{task['id']} ({task['priority']}) {task['title']}")

    print("Search 'agents':", manager.search_tasks("agents"))
    print("Summary:", manager.get_summary())


if __name__ == "__main__":
    run_demo()
