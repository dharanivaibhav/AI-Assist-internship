# Software Specification: Student Task Management System (Task 14)

## 1. Problem Statement
Students track coursework, lab submissions, and study goals across multiple subjects. Without a structured specification before coding, small task-tracking tools often suffer from inconsistent field names, missing update/delete operations, weak validation, and unclear error handling.

---

## 2. Project Objectives
- Define a complete, unambiguous specification for a **Student Task Management System** prior to writing code.
- Implement all CRUD (Create, Read, Update, Delete) and Search capabilities in beginner-friendly Python backed by SQLite.
- Verify the final implementation against every specification rule using automated unit tests and a formal gap analysis.

---

## 3. Functional Requirements
- **FR-1 (Add Task):** Create a new task with `title`, optional `description`, and initial `status` (default `"pending"`), automatically assigning `task_id` and `created_date`.
- **FR-2 (View All Tasks):** Retrieve all stored tasks ordered by `task_id` ascending.
- **FR-3 (Get Task by ID):** Retrieve a single task by `task_id`, raising an error if it does not exist.
- **FR-4 (Update Task):** Update one or more fields (`title`, `description`, `status`) on an existing task without overwriting unspecified fields.
- **FR-5 (Delete Task):** Permanently remove a task by `task_id` and return the deleted record.
- **FR-6 (Search Tasks):** Search tasks by case-insensitive partial keyword matching across both `title` and `description`. Blank search strings return all tasks.

---

## 4. Non-Functional Requirements
- **NFR-1 (Portability):** Uses Python 3 standard library only (`sqlite3`, `datetime`, `unittest`) with zero external dependencies.
- **NFR-2 (Data Integrity):** Uses parameterized SQL queries (`?`) and closes SQLite connections cleanly after every operation.
- **NFR-3 (Predictable Errors):** Raises clear domain exceptions (`ValidationError` / `TaskNotFoundError`) instead of failing silently.
- **NFR-4 (Maintainability):** Clean, single-purpose methods with docstrings and type annotations.

---

## 5. Input Validation Rules
1. `title`: Required `str`; stripped non-empty; length **1 to 120** characters.
2. `description`: Optional `str` (defaults to `""`); if provided, must be a `str` with stripped length **<= 500** characters.
3. `status`: Must be one of `("pending", "in_progress", "completed")` (case-insensitive, normalized to lowercase).
4. `task_id`: Must be a positive integer (`int > 0`, explicitly rejecting `bool`).
5. `keyword` (search): Must be a `str` (empty/whitespace-only returns all tasks).

---

## 6. Error Handling Requirements
- **Validation Errors:** Invalid types, empty titles, overly long titles/descriptions, invalid statuses, or non-positive/boolean IDs must raise `ValidationError` (subclass of `ValueError`).
- **Missing Record Errors:** Attempting to get, update, or delete a non-existent `task_id` must raise `TaskNotFoundError` (subclass of `LookupError`).
- **Update Guard:** Calling `update_task` with no fields to update (`title=None, description=None, status=None`) must raise `ValidationError`.

---

## 7. Testing Requirements
Automated `unittest` cases must verify:
- Adding tasks with defaults and custom values.
- Viewing all tasks and fetching by ID.
- Partial and full task updates.
- Deleting tasks and confirming removal.
- Searching by partial keyword in both `title` and `description`, plus blank search input.
- Every validation and missing-task error rule (`title` > 120 chars, `description` > 500 chars, invalid status, boolean/negative ID, missing ID, empty update).
