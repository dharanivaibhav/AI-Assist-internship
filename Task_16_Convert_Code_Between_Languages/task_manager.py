"""Daily Task Manager in Python (Task 16).

Supports viewing, adding, completing, deleting tasks, and exiting via a CLI menu.
Handles string inputs, numeric inputs, invalid menu choices, and empty task names.
"""

import sys
from typing import Callable, Dict, List, Optional


class TaskManagerError(ValueError):
    """Raised when task input validation or lookup fails."""


def create_initial_tasks() -> List[Dict[str, object]]:
    """Return an empty list of tasks."""
    return []


def add_task(tasks: List[Dict[str, object]], title: str) -> Dict[str, object]:
    """Validate and add a new task to the list."""
    if not isinstance(title, str) or not title.strip():
        raise TaskManagerError("Task name cannot be empty.")

    next_id = max((int(task["id"]) for task in tasks), default=0) + 1
    task: Dict[str, object] = {
        "id": next_id,
        "title": title.strip(),
        "completed": False,
    }
    tasks.append(task)
    return dict(task)


def format_tasks(tasks: List[Dict[str, object]]) -> List[str]:
    """Format tasks for display."""
    if not tasks:
        return ["No tasks available."]

    lines: List[str] = []
    for index, task in enumerate(tasks, start=1):
        status = "DONE" if task["completed"] else "TODO"
        lines.append(f"{index}. [{status}] #{task['id']} {task['title']}")
    return lines


def parse_task_number(raw_value: str, total_tasks: int) -> int:
    """Convert a 1-based string input into a valid 0-based list index."""
    cleaned = raw_value.strip() if isinstance(raw_value, str) else ""
    if not cleaned:
        raise TaskManagerError("Task number cannot be empty.")

    try:
        number = int(cleaned)
    except ValueError as error:
        raise TaskManagerError(f"Invalid task number '{raw_value}'. Enter a whole number.") from error

    if number < 1 or number > total_tasks:
        raise TaskManagerError(f"Task number {number} is out of range (1-{total_tasks}).")
    return number - 1


def complete_task(tasks: List[Dict[str, object]], raw_number: str) -> Dict[str, object]:
    """Mark the selected task as completed."""
    if not tasks:
        raise TaskManagerError("No tasks to mark as completed.")
    idx = parse_task_number(raw_number, len(tasks))
    tasks[idx]["completed"] = True
    return dict(tasks[idx])


def delete_task(tasks: List[Dict[str, object]], raw_number: str) -> Dict[str, object]:
    """Delete the selected task and return it."""
    if not tasks:
        raise TaskManagerError("No tasks to delete.")
    idx = parse_task_number(raw_number, len(tasks))
    removed = tasks.pop(idx)
    return dict(removed)


def print_menu(emit: Callable[[str], None]) -> None:
    """Display menu options."""
    emit("\n--- Daily Task Manager (Python) ---")
    emit("1. View tasks")
    emit("2. Add task")
    emit("3. Mark task as completed")
    emit("4. Delete task")
    emit("5. Exit")


def run_session(
    read_input: Callable[[str], str] = input,
    emit: Callable[[str], None] = print,
    tasks: Optional[List[Dict[str, object]]] = None,
) -> List[Dict[str, object]]:
    """Run the interactive or scripted menu loop."""
    task_list = create_initial_tasks() if tasks is None else tasks

    while True:
        print_menu(emit)
        try:
            choice = read_input("Choose an option (1-5): ").strip()
        except EOFError:
            emit("End of input reached. Exiting.")
            break

        if choice == "1":
            for line in format_tasks(task_list):
                emit(line)
        elif choice == "2":
            try:
                title = read_input("Enter task name: ")
                created = add_task(task_list, title)
                emit(f"Added task #{created['id']}: {created['title']}")
            except TaskManagerError as error:
                emit(f"Error: {error}")
            except EOFError:
                emit("End of input reached. Exiting.")
                break
        elif choice == "3":
            if not task_list:
                emit("Error: No tasks to mark as completed.")
                continue
            try:
                raw_num = read_input("Enter task number to complete: ")
                updated = complete_task(task_list, raw_num)
                emit(f"Completed task #{updated['id']}: {updated['title']}")
            except TaskManagerError as error:
                emit(f"Error: {error}")
            except EOFError:
                emit("End of input reached. Exiting.")
                break
        elif choice == "4":
            if not task_list:
                emit("Error: No tasks to delete.")
                continue
            try:
                raw_num = read_input("Enter task number to delete: ")
                removed = delete_task(task_list, raw_num)
                emit(f"Deleted task #{removed['id']}: {removed['title']}")
            except TaskManagerError as error:
                emit(f"Error: {error}")
            except EOFError:
                emit("End of input reached. Exiting.")
                break
        elif choice == "5":
            emit("Exiting Daily Task Manager. Goodbye!")
            break
        else:
            emit(f"Invalid choice '{choice}'. Please enter a number from 1 to 5.")

    return task_list


if __name__ == "__main__":
    if not sys.stdin.isatty():
        lines = iter(sys.stdin.read().splitlines())

        def scripted_reader(prompt: str) -> str:
            try:
                value = next(lines)
                print(f"{prompt}{value}")
                return value
            except StopIteration as error:
                raise EOFError from error

        run_session(read_input=scripted_reader)
    else:
        run_session()
