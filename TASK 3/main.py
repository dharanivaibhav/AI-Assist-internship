import json
from pathlib import Path

# Store tasks in a JSON file so they remain available after the program closes.
DATA_FILE = Path("tasks.json")


def load_tasks():
    """Load saved tasks. Return an empty list if no file exists yet."""
    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        print("Could not read the saved task file. Starting with an empty list.")
        return []


def save_tasks(tasks):
    """Save the current task list to the JSON file."""
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)


def show_tasks(tasks):
    """Display all tasks with their status."""
    if not tasks:
        print("\nNo tasks added yet.")
        return

    print("\n--- Your Tasks ---")
    for task in tasks:
        status = "Completed" if task["completed"] else "Pending"
        print(f'{task["id"]}. {task["title"]} [{status}]')


def add_task(tasks):
    """Add a task after checking that the title is not empty."""
    title = input("Enter task title: ").strip()

    if not title:
        print("Task title cannot be empty.")
        return

    # Use the next available ID so each task can be selected reliably.
    next_id = max((task["id"] for task in tasks), default=0) + 1
    tasks.append({"id": next_id, "title": title, "completed": False})
    save_tasks(tasks)
    print("Task added successfully.")


def complete_task(tasks):
    """Mark a selected task as completed."""
    show_tasks(tasks)
    if not tasks:
        return

    try:
        task_id = int(input("Enter the task ID to complete: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            save_tasks(tasks)
            print("Task marked as completed.")
            return

    print("Task ID not found.")


def delete_task(tasks):
    """Delete a task selected by its ID."""
    show_tasks(tasks)
    if not tasks:
        return

    try:
        task_id = int(input("Enter the task ID to delete: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            print("Task deleted.")
            return

    print("Task ID not found.")


def main():
    tasks = load_tasks()

    while True:
        print("\n===== Daily Task Manager =====")
        print("1. View tasks")
        print("2. Add a task")
        print("3. Mark task as completed")
        print("4. Delete a task")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Thank you for using Daily Task Manager!")
            break
        else:
            print("Invalid option. Please choose from 1 to 5.")


if __name__ == "__main__":
    main()
