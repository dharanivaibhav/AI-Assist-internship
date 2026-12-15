"""Student Task Management System (Task 14 - Spec-Driven Development).

Implements the written specification in `specification.md`, `data_model.md`,
and `api_specification.md` using Python 3 standard library + SQLite.
"""

from datetime import datetime, timezone
import sqlite3
from typing import Dict, List, Optional

ALLOWED_STATUSES = ("pending", "in_progress", "completed")
MAX_TITLE_LENGTH = 120
MAX_DESCRIPTION_LENGTH = 500


class ValidationError(ValueError):
    """Raised when input arguments violate specification rules."""


class TaskNotFoundError(LookupError):
    """Raised when a requested task_id does not exist."""


class StudentTaskSystem:
    """SQLite-backed Student Task Management System matching the formal spec."""

    def __init__(self, db_path: str = ":memory:") -> None:
        self.db_path = db_path
        self._conn = sqlite3.connect(db_path)
        self._conn.row_factory = sqlite3.Row
        self._create_table()

    def __enter__(self) -> "StudentTaskSystem":
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        self.close()

    def close(self) -> None:
        """Close the underlying SQLite connection."""
        if self._conn is not None:
            self._conn.close()
            self._conn = None  # type: ignore[assignment]

    def _create_table(self) -> None:
        with self._conn:
            self._conn.execute(
                """
                CREATE TABLE IF NOT EXISTS tasks (
                    task_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    description TEXT NOT NULL DEFAULT '',
                    status TEXT NOT NULL DEFAULT 'pending',
                    created_date TEXT NOT NULL
                )
                """
            )

    @staticmethod
    def _validate_title(title: object) -> str:
        if not isinstance(title, str) or not title.strip():
            raise ValidationError("Task title must be a non-empty string.")
        cleaned = title.strip()
        if len(cleaned) > MAX_TITLE_LENGTH:
            raise ValidationError(f"Task title must be at most {MAX_TITLE_LENGTH} characters.")
        return cleaned

    @staticmethod
    def _validate_description(description: object) -> str:
        if description is None:
            return ""
        if not isinstance(description, str):
            raise ValidationError("Task description must be a string.")
        cleaned = description.strip()
        if len(cleaned) > MAX_DESCRIPTION_LENGTH:
            raise ValidationError(
                f"Task description must be at most {MAX_DESCRIPTION_LENGTH} characters."
            )
        return cleaned

    @staticmethod
    def _validate_status(status: object) -> str:
        if not isinstance(status, str) or not status.strip():
            raise ValidationError("Status must be a non-empty string.")
        normalized = status.strip().lower()
        if normalized not in ALLOWED_STATUSES:
            allowed = ", ".join(ALLOWED_STATUSES)
            raise ValidationError(f"Invalid status '{status}'. Allowed values: {allowed}.")
        return normalized

    @staticmethod
    def _validate_task_id(task_id: object) -> int:
        if isinstance(task_id, bool) or not isinstance(task_id, int) or task_id <= 0:
            raise ValidationError("task_id must be a positive integer.")
        return task_id

    @staticmethod
    def _row_to_dict(row: sqlite3.Row) -> Dict[str, object]:
        return {
            "task_id": int(row["task_id"]),
            "title": str(row["title"]),
            "description": str(row["description"]),
            "status": str(row["status"]),
            "created_date": str(row["created_date"]),
        }

    def add_task(
        self,
        title: str,
        description: str = "",
        status: str = "pending",
    ) -> Dict[str, object]:
        """Create a new task and persist it in SQLite."""
        clean_title = self._validate_title(title)
        clean_description = self._validate_description(description)
        clean_status = self._validate_status(status)
        created_date = datetime.now(timezone.utc).strftime("%Y-%m-%d")

        with self._conn:
            cursor = self._conn.execute(
                """
                INSERT INTO tasks (title, description, status, created_date)
                VALUES (?, ?, ?, ?)
                """,
                (clean_title, clean_description, clean_status, created_date),
            )
            new_id = int(cursor.lastrowid)

        return self.get_task(new_id)

    def view_tasks(self) -> List[Dict[str, object]]:
        """Return all tasks ordered by task_id ascending."""
        rows = self._conn.execute(
            "SELECT task_id, title, description, status, created_date FROM tasks ORDER BY task_id ASC"
        ).fetchall()
        return [self._row_to_dict(row) for row in rows]

    def get_task(self, task_id: int) -> Dict[str, object]:
        """Fetch a single task by task_id or raise TaskNotFoundError."""
        valid_id = self._validate_task_id(task_id)
        row = self._conn.execute(
            "SELECT task_id, title, description, status, created_date FROM tasks WHERE task_id = ?",
            (valid_id,),
        ).fetchone()
        if row is None:
            raise TaskNotFoundError(f"Task with ID {valid_id} was not found.")
        return self._row_to_dict(row)

    def update_task(
        self,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None,
        status: Optional[str] = None,
    ) -> Dict[str, object]:
        """Update title, description, and/or status of an existing task."""
        valid_id = self._validate_task_id(task_id)
        if title is None and description is None and status is None:
            raise ValidationError("At least one field (title, description, or status) must be provided.")

        existing = self.get_task(valid_id)
        updated_title = existing["title"] if title is None else self._validate_title(title)
        updated_description = (
            existing["description"] if description is None else self._validate_description(description)
        )
        updated_status = existing["status"] if status is None else self._validate_status(status)

        with self._conn:
            self._conn.execute(
                """
                UPDATE tasks
                SET title = ?, description = ?, status = ?
                WHERE task_id = ?
                """,
                (updated_title, updated_description, updated_status, valid_id),
            )

        return self.get_task(valid_id)

    def delete_task(self, task_id: int) -> Dict[str, object]:
        """Delete a task by task_id and return the deleted record."""
        existing = self.get_task(task_id)
        with self._conn:
            self._conn.execute("DELETE FROM tasks WHERE task_id = ?", (existing["task_id"],))
        return existing

    def search_tasks(self, keyword: str = "") -> List[Dict[str, object]]:
        """Search tasks case-insensitively across title and description."""
        if not isinstance(keyword, str):
            raise ValidationError("Search keyword must be a string.")

        cleaned = keyword.strip().lower()
        if not cleaned:
            return self.view_tasks()

        escaped = cleaned.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
        pattern = f"%{escaped}%"
        rows = self._conn.execute(
            """
            SELECT task_id, title, description, status, created_date
            FROM tasks
            WHERE LOWER(title) LIKE ? ESCAPE '\\' OR LOWER(description) LIKE ? ESCAPE '\\'
            ORDER BY task_id ASC
            """,
            (pattern, pattern),
        ).fetchall()
        return [self._row_to_dict(row) for row in rows]


def run_demo() -> None:
    """Demonstrate all CRUD and search capabilities against an in-memory DB."""
    with StudentTaskSystem(":memory:") as system:
        t1 = system.add_task("Read SQLite Guide", "Study parameterized queries", "in_progress")
        t2 = system.add_task("Write Unit Tests", "Cover CRUD and validation rules", "pending")
        system.add_task("Submit Spec Assignment", "Verify gap analysis table", "completed")

        print("=== Initial Tasks ===")
        for task in system.view_tasks():
            print(task)

        system.update_task(t1["task_id"], status="completed")
        print("\n=== Search 'sqlite' ===")
        for task in system.search_tasks("sqlite"):
            print(task)

        deleted = system.delete_task(t2["task_id"])
        print(f"\nDeleted task #{deleted['task_id']}: {deleted['title']}")
        print(f"Remaining count: {len(system.view_tasks())}")


if __name__ == "__main__":
    run_demo()
