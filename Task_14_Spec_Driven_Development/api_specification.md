# Function & API Specification (Task 14)

All operations are exposed through `StudentTaskSystem(db_path=":memory:")` in `main.py`.

## Exceptions
- `ValidationError(ValueError)`: Raised on invalid arguments or constraint violations.
- `TaskNotFoundError(LookupError)`: Raised when `task_id` does not match any stored task.

---

## Methods

### `add_task(title: str, description: str = "", status: str = "pending") -> dict`
- **Purpose:** Validate fields, insert a new row in SQLite, and return the created task dict.
- **Raises:** `ValidationError` on invalid `title`, `description`, or `status`.

### `view_tasks() -> list[dict]`
- **Purpose:** Return all tasks ordered by `task_id ASC`.

### `get_task(task_id: int) -> dict`
- **Purpose:** Fetch a single task by `task_id`.
- **Raises:** `ValidationError` on invalid `task_id`; `TaskNotFoundError` if missing.

### `update_task(task_id: int, title: Optional[str] = None, description: Optional[str] = None, status: Optional[str] = None) -> dict`
- **Purpose:** Update any combination of `title`, `description`, and `status` on an existing task.
- **Raises:** `ValidationError` if `task_id` is invalid, no update fields are passed, or any provided field fails validation; `TaskNotFoundError` if missing.

### `delete_task(task_id: int) -> dict`
- **Purpose:** Delete an existing task and return the deleted task dict.
- **Raises:** `ValidationError` on invalid `task_id`; `TaskNotFoundError` if missing.

### `search_tasks(keyword: str = "") -> list[dict]`
- **Purpose:** Return tasks where `keyword` (case-insensitive) appears in `title` or `description`. Blank keywords return all tasks.
- **Raises:** `ValidationError` if `keyword` is not a `str`.
