# AI Suggestions and Code Notes

## Project
**Daily Task Manager** — a beginner-friendly Python command-line program for adding, viewing, completing, and deleting daily tasks.

## AI assistance process
I used an AI assistant to brainstorm improvements, review the program structure, and suggest beginner-friendly features. I reviewed the suggestions and accepted the ones listed below.

## Accepted AI suggestions

1. **Save tasks in a JSON file.**  
   Comment: The `load_tasks()` and `save_tasks()` functions read and write `tasks.json`. This means tasks remain saved when the program is closed and opened again.

2. **Split the program into small functions.**  
   Comment: Functions such as `add_task()`, `show_tasks()`, `complete_task()`, and `delete_task()` keep each operation separate. This makes the program easier to read, test, and update.

3. **Validate user input.**  
   Comment: The program checks for an empty task title and catches `ValueError` when the user enters a non-numeric task ID. This prevents common input errors from crashing the program.

4. **Give every task a unique ID.**  
   Comment: `add_task()` calculates the next available ID. The user can then complete or delete a specific task by entering that ID.

5. **Handle a missing or invalid saved file safely.**  
   Comment: `load_tasks()` starts with an empty task list if `tasks.json` does not exist, and handles unreadable or invalid JSON data with a helpful message.

## Suggestions not included
- A graphical interface: not included because the goal is to keep this first version small and easy to run.
- Cloud synchronization: not included because it would require an online service and account setup.

## How the code works
- `load_tasks()` loads previously saved tasks.
- `show_tasks()` displays each task and whether it is pending or completed.
- `add_task()` adds a new task.
- `complete_task()` marks a selected task as completed.
- `delete_task()` removes a selected task.
- `save_tasks()` stores changes in `tasks.json`.
- `main()` displays the menu and connects the features.

## Testing notes
Test these cases:
1. Add a task such as `Complete Python assignment`.
2. View tasks and confirm the task appears as Pending.
3. Mark that task as completed and confirm its status changes.
4. Add another task and delete it.
5. Exit and run the program again; confirm the first task is still saved.
6. Try an empty task title and a non-numeric task ID; confirm the program displays an error message instead of crashing.

## Files to submit
- `main.py` — the Python program.
- `NOTES.md` — AI suggestions accepted and explanations of what the code does.
- `README.md` — project overview and run instructions.
