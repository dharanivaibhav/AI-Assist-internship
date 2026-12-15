# Task 14: Spec-Driven Development

## Project Overview
This project demonstrates **Spec-Driven Development (SDD)** by designing a complete software specification first—covering requirements, user stories, SQLite data model, API contracts, validation, and error handling—and then generating, testing, and auditing a **Student Task Management System** against that specification.

## What Is Specification-Driven Development?
Instead of jumping straight into coding, Spec-Driven Development writes down *what* the system must do (and how invalid inputs must fail) before generating code. The specification becomes the source of truth for both implementation and automated testing, making mismatches easy to detect in a gap analysis.

## Features
- Add tasks with validated `title` (1–120 chars), `description` (0–500 chars), `status` (`pending`, `in_progress`, `completed`), and automatic `created_date`.
- View all tasks and fetch a single task by `task_id`.
- Perform partial or full updates on `title`, `description`, or `status`.
- Delete tasks by `task_id`.
- Search tasks case-insensitively across `title` and `description` (with escaped SQL `LIKE` wildcards and blank-query support).

## Specification & Review Documents
- [`specification.md`](./specification.md) — Problem statement, objectives, functional/non-functional requirements, validation, errors, and test plan.
- [`user_stories.md`](./user_stories.md) — Student user stories and acceptance criteria.
- [`data_model.md`](./data_model.md) — SQLite `tasks` schema and dictionary representation.
- [`api_specification.md`](./api_specification.md) — Method signatures, exceptions, and expected behavior.
- [`gap_analysis.md`](./gap_analysis.md) — Requirement-by-requirement comparison table and wildcard-escaping fix.
- [`implementation_review.md`](./implementation_review.md) — Summary of the spec-to-code review and final verification.

## Installation
From inside `Task_14_Spec_Driven_Development`:
```powershell
cd Task_14_Spec_Driven_Development
# Uses Python 3 standard library only (sqlite3, datetime, unittest)
pip install -r requirements.txt
```

## Execution
Run the demo application:
```powershell
python -B main.py
```

## Testing
Run all unit tests from inside `Task_14_Spec_Driven_Development`:
```powershell
python -B -m unittest discover -s tests -v
```
Observed result: **6 / 6 tests passed (`OK`)**.

## What I Learned
- Writing specs and acceptance criteria before coding removes ambiguity around edge cases like field lengths, update semantics, and error types.
- Comparing the finished implementation line-by-line against the spec caught a real wildcard-escaping bug (`%` in `LIKE`) that basic happy-path testing would have missed.
