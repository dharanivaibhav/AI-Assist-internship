"""Student Task Manager with Search and Filtering (Task 13).

Supports adding tasks, viewing tasks, loading fictional sample data,
searching task titles by partial keyword, and filtering by completion status
('all', 'pending', or 'completed').
"""

from typing import Dict, List

VALID_FILTERS = ("all", "pending", "completed")


class StudentTaskManager:
    """Manage student tasks with title search and status filtering."""

    def __init__(self) -> None:
        self._tasks: List[Dict[str, object]] = []
        self._next_id: int = 1

    def add_task(self, title: str, course: str = "General", completed: bool = False) -> Dict[str, object]:
        """Validate and add a new student task."""
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Task title must be a non-empty string.")
        if not isinstance(course, str) or not course.strip():
            raise ValueError("Course must be a non-empty string.")
        if not isinstance(completed, bool):
            raise ValueError("Completed flag must be a boolean.")

        task_record: Dict[str, object] = {
            "id": self._next_id,
            "title": title.strip(),
            "course": course.strip(),
            "completed": completed,
        }
        self._tasks.append(task_record)
        self._next_id += 1
        return dict(task_record)

    def complete_task(self, task_id: int) -> Dict[str, object]:
        """Mark an existing task as completed by ID."""
        if isinstance(task_id, bool) or not isinstance(task_id, int) or task_id <= 0:
            raise ValueError("Task ID must be a positive integer.")

        for task in self._tasks:
            if task["id"] == task_id:
                task["completed"] = True
                return dict(task)
        raise ValueError(f"Task with ID {task_id} was not found.")

    def view_tasks(self) -> List[Dict[str, object]]:
        """Return copies of all stored tasks."""
        return [dict(task) for task in self._tasks]

    @staticmethod
    def _validate_status_filter(status_filter: str) -> str:
        """Normalize and validate status filter ('all', 'pending', or 'completed')."""
        if not isinstance(status_filter, str):
            raise ValueError("Filter must be a string ('all', 'pending', or 'completed').")
        normalized = status_filter.strip().lower()
        if normalized not in VALID_FILTERS:
            allowed = ", ".join(VALID_FILTERS)
            raise ValueError(f"Invalid filter '{status_filter}'. Allowed values: {allowed}.")
        return normalized

    def filter_tasks(self, status_filter: str = "all") -> List[Dict[str, object]]:
        """Filter tasks by completion status ('all', 'pending', or 'completed')."""
        normalized_filter = self._validate_status_filter(status_filter)

        if normalized_filter == "all":
            return self.view_tasks()
        want_completed = normalized_filter == "completed"
        return [dict(task) for task in self._tasks if task["completed"] is want_completed]

    def search_tasks(self, keyword: str = "", status_filter: str = "all") -> List[Dict[str, object]]:
        """Search tasks by partial case-insensitive title match and optional status filter.

        Empty or whitespace-only keywords return all tasks matching the status filter.
        """
        if not isinstance(keyword, str):
            raise ValueError("Search keyword must be a string.")

        filtered_tasks = self.filter_tasks(status_filter)
        cleaned_keyword = keyword.strip().lower()
        if not cleaned_keyword:
            return filtered_tasks

        return [
            task
            for task in filtered_tasks
            if cleaned_keyword in str(task["title"]).lower()
        ]

    def load_sample_tasks(self) -> None:
        """Populate the manager with fictional sample student tasks."""
        sample_entries = [
            ("Submit Python Data Structures Lab", "CS101", False),
            ("Revise Python Unit Testing Notes", "CS101", True),
            ("Practice SQL Join Queries", "DB105", False),
            ("Draft Software Specification Document", "SE201", True),
            ("Prepare Weekly Internship Summary", "INT100", False),
        ]
        for title, course, is_done in sample_entries:
            self.add_task(title, course=course, completed=is_done)


def format_task_list(tasks: List[Dict[str, object]], heading: str) -> str:
    """Format a task list for readable terminal display."""
    lines = [f"=== {heading} ({len(tasks)}) ==="]
    if not tasks:
        lines.append("No matching tasks found.")
        return "\n".join(lines)

    for task in tasks:
        status_label = "COMPLETED" if task["completed"] else "PENDING"
        lines.append(f"[{status_label}] #{task['id']} ({task['course']}) {task['title']}")
    return "\n".join(lines)


def run_demo() -> None:
    """Execute a full demonstration of adding, viewing, searching, and filtering tasks."""
    manager = StudentTaskManager()
    manager.load_sample_tasks()
    manager.add_task("Review Security Checklist", course="SEC102")

    print(format_task_list(manager.view_tasks(), "All Tasks"))
    print()
    print(format_task_list(manager.search_tasks("python"), "Search: 'python'"))
    print()
    print(format_task_list(manager.filter_tasks("completed"), "Filter: Completed"))
    print()
    print(format_task_list(manager.search_tasks("   ", status_filter="pending"), "Empty Search + Pending"))

    try:
        manager.filter_tasks("archived")
    except ValueError as error:
        print(f"\nHandled invalid filter safely: {error}")


if __name__ == "__main__":
    run_demo()
