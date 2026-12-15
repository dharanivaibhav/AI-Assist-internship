"""Student Task Manager with Search Tasks feature (Task 12 demo).

Demonstrates a realistic small feature added on a Git feature branch
(`feature/search-tasks`) before writing commit messages and a pull request.
"""

from typing import Dict, List


def create_sample_tasks() -> List[Dict[str, object]]:
    """Return an initial list of sample student tasks."""
    return [
        {"id": 1, "title": "Complete Python Lab 4", "course": "CS101", "completed": False},
        {"id": 2, "title": "Review Git branch workflow", "course": "SE201", "completed": True},
        {"id": 3, "title": "Write SQL join exercises", "course": "DB105", "completed": False},
        {"id": 4, "title": "Prepare Python unit tests", "course": "CS101", "completed": False},
    ]


def add_task(tasks: List[Dict[str, object]], title: str, course: str = "General") -> Dict[str, object]:
    """Validate and append a new student task."""
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Task title must be a non-empty string.")
    if not isinstance(course, str) or not course.strip():
        raise ValueError("Course name must be a non-empty string.")

    next_id = max((int(task["id"]) for task in tasks), default=0) + 1
    new_task = {
        "id": next_id,
        "title": title.strip(),
        "course": course.strip(),
        "completed": False,
    }
    tasks.append(new_task)
    return dict(new_task)


def complete_task(tasks: List[Dict[str, object]], task_id: int) -> Dict[str, object]:
    """Mark a task as completed by its ID."""
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            return dict(task)
    raise ValueError(f"Task ID {task_id} not found.")


def search_tasks(tasks: List[Dict[str, object]], keyword: str) -> List[Dict[str, object]]:
    """Search tasks by case-insensitive partial match on title or course.

    If keyword is blank or whitespace-only, returns copies of all tasks.
    """
    if not isinstance(keyword, str):
        raise ValueError("Search keyword must be a string.")

    cleaned_keyword = keyword.strip().lower()
    if not cleaned_keyword:
        return [dict(task) for task in tasks]

    return [
        dict(task)
        for task in tasks
        if cleaned_keyword in str(task["title"]).lower()
        or cleaned_keyword in str(task["course"]).lower()
    ]


def display_tasks(tasks: List[Dict[str, object]], heading: str) -> None:
    """Print a formatted task list to the terminal."""
    print(f"\n=== {heading} ===")
    if not tasks:
        print("No matching tasks found.")
        return
    for task in tasks:
        status = "DONE" if task["completed"] else "TODO"
        print(f"[{status}] #{task['id']} ({task['course']}) - {task['title']}")


if __name__ == "__main__":
    student_tasks = create_sample_tasks()
    add_task(student_tasks, "Practice pull request reviews", "SE201")
    complete_task(student_tasks, 1)

    display_tasks(student_tasks, "All Student Tasks")
    python_matches = search_tasks(student_tasks, "python")
    display_tasks(python_matches, "Search Results for 'python'")
    empty_query_matches = search_tasks(student_tasks, "   ")
    display_tasks(empty_query_matches, "Search Results for Blank Query (All Tasks)")
