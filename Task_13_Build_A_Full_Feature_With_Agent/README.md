# Task 13: Build a Full Feature With an Agent

## Project Overview
This project implements a **Student Task Manager with Search and Filters** built through a structured, plan-first AI agent workflow: analyze requirements -> draft an implementation plan -> implement -> review changes -> test -> document results.

## Features
- Add tasks with a validated title, course name, and completion state.
- View all tasks in a formatted list or as Python dictionaries.
- Search tasks by partial, case-insensitive title keywords.
- Filter tasks by status: `all`, `pending`, or `completed`.
- Combine search keywords with status filters cleanly.
- Handle empty search inputs (returns all tasks matching the filter) and invalid filter values (raises `ValueError`).
- Load fictional sample student tasks for immediate testing and demonstration.

## Technologies
- **Python 3** (standard library only; zero external dependencies)
- **unittest** for automated unit testing

## Installation
From inside `Task_13_Build_A_Full_Feature_With_Agent`:
```powershell
cd Task_13_Build_A_Full_Feature_With_Agent
# Optional virtual environment; no third-party packages are required
pip install -r requirements.txt
```

## Execution
Run the demonstration script:
```powershell
python -B main.py
```

## Testing
Run all 7 unit tests in [`tests/test_main.py`](./tests/test_main.py):
```powershell
python -B -m unittest discover -s tests -v
```
Observed result: **7 / 7 tests passed (`OK`)**.

## Agent-Assisted Development Process
1. **Plan First:** Created [`agent_plan.md`](./agent_plan.md) detailing requirements, files, edge cases, and testing strategy before writing code.
2. **Implement:** Built `StudentTaskManager` in [`main.py`](./main.py) and unit tests in [`tests/test_main.py`](./tests/test_main.py).
3. **Review & Verify:** Executed tests and the demo script, reviewed code changes in [`diff_review.md`](./diff_review.md) and [`implementation_notes.md`](./implementation_notes.md), and captured honest reflections in [`agent_review_notes.md`](./agent_review_notes.md).

## What I Learned
- Writing an explicit implementation plan before coding prevents missed edge cases such as blank searches and invalid filter strings.
- Reviewing the generated code caught subtle Python pitfalls like `isinstance(True, int)` and mutable reference leaks.

## What I Would Improve Next Time
- Add an optional `--interactive` CLI menu mode and optional JSON persistence while keeping `StudentTaskManager` decoupled from I/O.
