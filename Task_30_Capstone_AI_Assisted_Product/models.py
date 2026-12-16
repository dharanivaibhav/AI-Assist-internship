"""SQLite models, validation, auth, and productivity queries (Task 30)."""

from contextlib import closing
from datetime import datetime, timezone
import re
import sqlite3
from typing import Any, Dict, List, Optional
from werkzeug.security import check_password_hash, generate_password_hash

USERNAME_REGEX = re.compile(r"^[A-Za-z0-9_]{3,30}$")
VALID_PRIORITIES = ("low", "medium", "high")
VALID_STATUS_FILTERS = ("all", "pending", "completed")
MIN_PASSWORD_LEN = 8
MAX_PASSWORD_LEN = 128
MAX_TITLE_LEN = 120
MAX_DESC_LEN = 500


class ValidationError(ValueError):
    """Raised when user input violates domain validation rules."""


def init_db(db_path: str) -> None:
    """Create users and tasks tables with foreign-key enforcement."""
    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            conn.execute("PRAGMA foreign_keys = ON;")
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL UNIQUE,
                    password_hash TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    title TEXT NOT NULL,
                    description TEXT NOT NULL DEFAULT '',
                    priority TEXT NOT NULL DEFAULT 'medium',
                    due_date TEXT NOT NULL DEFAULT '',
                    completed INTEGER NOT NULL DEFAULT 0,
                    created_at TEXT NOT NULL,
                    FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
                )
                """
            )


def validate_username(username: Any) -> str:
    if not isinstance(username, str) or not USERNAME_REGEX.match(username.strip()):
        raise ValidationError(
            "Username must be 3-30 characters and contain only letters, numbers, or '_'."
        )
    return username.strip()


def validate_password(password: Any) -> str:
    if not isinstance(password, str) or not password.strip():
        raise ValidationError("Password cannot be blank.")
    if len(password) < MIN_PASSWORD_LEN or len(password) > MAX_PASSWORD_LEN:
        raise ValidationError(
            f"Password must be between {MIN_PASSWORD_LEN} and {MAX_PASSWORD_LEN} characters."
        )
    return password


def validate_title(title: Any) -> str:
    if not isinstance(title, str) or not title.strip():
        raise ValidationError("Task title cannot be empty.")
    cleaned = title.strip()
    if len(cleaned) > MAX_TITLE_LEN:
        raise ValidationError(f"Task title cannot exceed {MAX_TITLE_LEN} characters.")
    return cleaned


def validate_description(description: Any) -> str:
    if description is None:
        return ""
    if not isinstance(description, str):
        raise ValidationError("Task description must be text.")
    cleaned = description.strip()
    if len(cleaned) > MAX_DESC_LEN:
        raise ValidationError(f"Task description cannot exceed {MAX_DESC_LEN} characters.")
    return cleaned


def validate_priority(priority: Any) -> str:
    if not isinstance(priority, str) or not priority.strip():
        return "medium"
    normalized = priority.strip().lower()
    if normalized not in VALID_PRIORITIES:
        raise ValidationError("Priority must be one of: low, medium, high.")
    return normalized


def validate_due_date(due_date: Any) -> str:
    if due_date is None:
        return ""
    if not isinstance(due_date, str):
        raise ValidationError("Due date must be a string in YYYY-MM-DD format.")
    cleaned = due_date.strip()
    if not cleaned:
        return ""
    try:
        datetime.strptime(cleaned, "%Y-%m-%d")
    except ValueError as error:
        raise ValidationError("Due date must follow YYYY-MM-DD format (e.g., 2026-12-20).") from error
    return cleaned


def create_user(db_path: str, username: str, password: str) -> Dict[str, Any]:
    """Register a user with salted password hashing."""
    clean_username = validate_username(username)
    valid_password = validate_password(password)
    password_hash = generate_password_hash(valid_password)
    created_at = datetime.now(timezone.utc).isoformat()

    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            existing = conn.execute(
                "SELECT id FROM users WHERE username = ?",
                (clean_username,),
            ).fetchone()
            if existing is not None:
                raise ValidationError("Username is already registered.")
            cursor = conn.execute(
                "INSERT INTO users (username, password_hash, created_at) VALUES (?, ?, ?)",
                (clean_username, password_hash, created_at),
            )
            return {"id": int(cursor.lastrowid), "username": clean_username}


def authenticate_user(db_path: str, username: str, password: str) -> Optional[Dict[str, Any]]:
    """Verify credentials safely, returning user info or None."""
    if not isinstance(username, str) or not isinstance(password, str):
        return None
    clean_username = username.strip()
    if not clean_username or not password:
        return None

    with closing(sqlite3.connect(db_path)) as conn:
        row = conn.execute(
            "SELECT id, username, password_hash FROM users WHERE username = ?",
            (clean_username,),
        ).fetchone()

    if row is None:
        return None
    user_id, stored_username, stored_hash = row
    if check_password_hash(stored_hash, password):
        return {"id": int(user_id), "username": str(stored_username)}
    return None


def _row_to_task(row: sqlite3.Row) -> Dict[str, Any]:
    return {
        "id": int(row["id"]),
        "user_id": int(row["user_id"]),
        "title": str(row["title"]),
        "description": str(row["description"]),
        "priority": str(row["priority"]),
        "due_date": str(row["due_date"]),
        "completed": bool(row["completed"]),
        "created_at": str(row["created_at"]),
    }


def create_task(
    db_path: str,
    user_id: int,
    title: str,
    description: str = "",
    priority: str = "medium",
    due_date: str = "",
) -> Dict[str, Any]:
    """Create a validated task owned by user_id."""
    clean_title = validate_title(title)
    clean_desc = validate_description(description)
    clean_priority = validate_priority(priority)
    clean_due = validate_due_date(due_date)
    created_at = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        with conn:
            cursor = conn.execute(
                """
                INSERT INTO tasks (user_id, title, description, priority, due_date, completed, created_at)
                VALUES (?, ?, ?, ?, ?, 0, ?)
                """,
                (user_id, clean_title, clean_desc, clean_priority, clean_due, created_at),
            )
            row = conn.execute(
                """
                SELECT id, user_id, title, description, priority, due_date, completed, created_at
                FROM tasks WHERE id = ?
                """,
                (cursor.lastrowid,),
            ).fetchone()
            return _row_to_task(row)


def list_tasks(
    db_path: str,
    user_id: int,
    status_filter: str = "all",
    search_query: str = "",
    priority_filter: str = "all",
) -> List[Dict[str, Any]]:
    """List tasks for user_id filtered by status, priority, and escaped keyword search."""
    status_norm = (status_filter or "all").strip().lower()
    if status_norm not in VALID_STATUS_FILTERS:
        status_norm = "all"

    priority_norm = (priority_filter or "all").strip().lower()
    if priority_norm not in ("all", *VALID_PRIORITIES):
        priority_norm = "all"

    sql = """
        SELECT id, user_id, title, description, priority, due_date, completed, created_at
        FROM tasks
        WHERE user_id = ?
    """
    params: List[Any] = [user_id]

    if status_norm == "completed":
        sql += " AND completed = 1"
    elif status_norm == "pending":
        sql += " AND completed = 0"

    if priority_norm != "all":
        sql += " AND priority = ?"
        params.append(priority_norm)

    cleaned_query = (search_query or "").strip().lower()
    if cleaned_query:
        escaped = cleaned_query.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
        pattern = f"%{escaped}%"
        sql += " AND (LOWER(title) LIKE ? ESCAPE '\\' OR LOWER(description) LIKE ? ESCAPE '\\')"
        params.extend([pattern, pattern])

    sql += " ORDER BY completed ASC, id DESC"

    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(sql, params).fetchall()
    return [_row_to_task(row) for row in rows]


def get_task(db_path: str, task_id: int, user_id: int) -> Optional[Dict[str, Any]]:
    """Fetch a task only if owned by user_id."""
    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        row = conn.execute(
            """
            SELECT id, user_id, title, description, priority, due_date, completed, created_at
            FROM tasks WHERE id = ? AND user_id = ?
            """,
            (task_id, user_id),
        ).fetchone()
    return _row_to_task(row) if row is not None else None


def update_task(
    db_path: str,
    task_id: int,
    user_id: int,
    title: str,
    description: str,
    priority: str,
    due_date: str,
    completed: bool,
) -> Optional[Dict[str, Any]]:
    """Update a task if owned by user_id."""
    clean_title = validate_title(title)
    clean_desc = validate_description(description)
    clean_priority = validate_priority(priority)
    clean_due = validate_due_date(due_date)

    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        with conn:
            cursor = conn.execute(
                """
                UPDATE tasks
                SET title = ?, description = ?, priority = ?, due_date = ?, completed = ?
                WHERE id = ? AND user_id = ?
                """,
                (
                    clean_title,
                    clean_desc,
                    clean_priority,
                    clean_due,
                    1 if completed else 0,
                    task_id,
                    user_id,
                ),
            )
            if cursor.rowcount == 0:
                return None
    return get_task(db_path, task_id, user_id)


def toggle_task(db_path: str, task_id: int, user_id: int) -> Optional[Dict[str, Any]]:
    """Toggle completed status for a task owned by user_id."""
    existing = get_task(db_path, task_id, user_id)
    if existing is None:
        return None
    return update_task(
        db_path,
        task_id,
        user_id,
        str(existing["title"]),
        str(existing["description"]),
        str(existing["priority"]),
        str(existing["due_date"]),
        not bool(existing["completed"]),
    )


def delete_task(db_path: str, task_id: int, user_id: int) -> bool:
    """Delete a task only if owned by user_id."""
    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            cursor = conn.execute(
                "DELETE FROM tasks WHERE id = ? AND user_id = ?",
                (task_id, user_id),
            )
            return cursor.rowcount > 0


def get_productivity_summary(db_path: str, user_id: int) -> Dict[str, Any]:
    """Compute productivity summary counts for user_id."""
    all_tasks = list_tasks(db_path, user_id)
    total = len(all_tasks)
    completed = sum(1 for task in all_tasks if task["completed"])
    pending = total - completed
    high_priority_pending = sum(
        1 for task in all_tasks if (not task["completed"] and task["priority"] == "high")
    )
    completion_rate = round((completed / total) * 100, 1) if total > 0 else 0.0

    return {
        "total": total,
        "completed": completed,
        "pending": pending,
        "completion_rate": completion_rate,
        "high_priority_pending": high_priority_pending,
    }
