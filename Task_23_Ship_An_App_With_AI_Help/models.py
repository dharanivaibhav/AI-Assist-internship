"""SQLite models, validation helpers, and data access for Student Task Manager (Task 23)."""

from contextlib import closing
from datetime import datetime, timezone
import re
import sqlite3
from typing import Any, Dict, List, Optional
from werkzeug.security import check_password_hash, generate_password_hash

USERNAME_REGEX = re.compile(r"^[A-Za-z0-9_]{3,30}$")
MIN_PASSWORD_LEN = 8
MAX_PASSWORD_LEN = 128
MAX_TITLE_LEN = 120
MAX_DESC_LEN = 500


class ValidationError(ValueError):
    """Raised when user or task input fails server-side validation."""


def init_db(db_path: str) -> None:
    """Create users and tasks tables if they do not exist."""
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
                    completed INTEGER NOT NULL DEFAULT 0,
                    created_at TEXT NOT NULL,
                    FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
                )
                """
            )


def validate_username(username: Any) -> str:
    """Ensure username is 3-30 alphanumeric or underscore characters."""
    if not isinstance(username, str) or not USERNAME_REGEX.match(username.strip()):
        raise ValidationError(
            "Username must be 3-30 characters using only letters, numbers, or '_'."
        )
    return username.strip()


def validate_password(password: Any) -> str:
    """Ensure password is a non-blank string between 8 and 128 characters."""
    if not isinstance(password, str) or not password.strip():
        raise ValidationError("Password cannot be blank.")
    if len(password) < MIN_PASSWORD_LEN or len(password) > MAX_PASSWORD_LEN:
        raise ValidationError(
            f"Password must be between {MIN_PASSWORD_LEN} and {MAX_PASSWORD_LEN} characters."
        )
    return password


def validate_task_title(title: Any) -> str:
    """Ensure task title is non-empty and within 120 characters."""
    if not isinstance(title, str) or not title.strip():
        raise ValidationError("Task title cannot be empty.")
    cleaned = title.strip()
    if len(cleaned) > MAX_TITLE_LEN:
        raise ValidationError(f"Task title cannot exceed {MAX_TITLE_LEN} characters.")
    return cleaned


def validate_task_description(description: Any) -> str:
    """Normalize optional task description up to 500 characters."""
    if description is None:
        return ""
    if not isinstance(description, str):
        raise ValidationError("Task description must be text.")
    cleaned = description.strip()
    if len(cleaned) > MAX_DESC_LEN:
        raise ValidationError(f"Task description cannot exceed {MAX_DESC_LEN} characters.")
    return cleaned


def create_user(db_path: str, username: str, password: str) -> Dict[str, Any]:
    """Register a new user with a salted password hash."""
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
                raise ValidationError("Username is already taken.")

            cursor = conn.execute(
                "INSERT INTO users (username, password_hash, created_at) VALUES (?, ?, ?)",
                (clean_username, password_hash, created_at),
            )
            return {"id": int(cursor.lastrowid), "username": clean_username}


def authenticate_user(db_path: str, username: str, password: str) -> Optional[Dict[str, Any]]:
    """Return user metadata dict if credentials match, otherwise None."""
    if not isinstance(username, str) or not isinstance(password, str):
        return None
    cleaned_username = username.strip()
    if not cleaned_username or not password:
        return None

    with closing(sqlite3.connect(db_path)) as conn:
        row = conn.execute(
            "SELECT id, username, password_hash FROM users WHERE username = ?",
            (cleaned_username,),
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
        "completed": bool(row["completed"]),
        "created_at": str(row["created_at"]),
    }


def create_task(db_path: str, user_id: int, title: str, description: str = "") -> Dict[str, Any]:
    """Create a task owned by user_id."""
    clean_title = validate_task_title(title)
    clean_desc = validate_task_description(description)
    created_at = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        with conn:
            cursor = conn.execute(
                """
                INSERT INTO tasks (user_id, title, description, completed, created_at)
                VALUES (?, ?, ?, 0, ?)
                """,
                (user_id, clean_title, clean_desc, created_at),
            )
            row = conn.execute(
                "SELECT id, user_id, title, description, completed, created_at FROM tasks WHERE id = ?",
                (cursor.lastrowid,),
            ).fetchone()
            return _row_to_task(row)


def get_tasks_for_user(db_path: str, user_id: int) -> List[Dict[str, Any]]:
    """Return all tasks belonging only to user_id."""
    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            """
            SELECT id, user_id, title, description, completed, created_at
            FROM tasks
            WHERE user_id = ?
            ORDER BY id DESC
            """,
            (user_id,),
        ).fetchall()
    return [_row_to_task(row) for row in rows]


def get_task_for_user(db_path: str, task_id: int, user_id: int) -> Optional[Dict[str, Any]]:
    """Return a task only if it exists AND belongs to user_id."""
    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        row = conn.execute(
            """
            SELECT id, user_id, title, description, completed, created_at
            FROM tasks
            WHERE id = ? AND user_id = ?
            """,
            (task_id, user_id),
        ).fetchone()
    return _row_to_task(row) if row is not None else None


def update_task_for_user(
    db_path: str,
    task_id: int,
    user_id: int,
    title: str,
    description: str,
    completed: bool,
) -> Optional[Dict[str, Any]]:
    """Update a task if owned by user_id; returns updated task or None."""
    clean_title = validate_task_title(title)
    clean_desc = validate_task_description(description)

    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        with conn:
            cursor = conn.execute(
                """
                UPDATE tasks
                SET title = ?, description = ?, completed = ?
                WHERE id = ? AND user_id = ?
                """,
                (clean_title, clean_desc, 1 if completed else 0, task_id, user_id),
            )
            if cursor.rowcount == 0:
                return None
            row = conn.execute(
                "SELECT id, user_id, title, description, completed, created_at FROM tasks WHERE id = ?",
                (task_id,),
            ).fetchone()
            return _row_to_task(row)


def toggle_task_for_user(db_path: str, task_id: int, user_id: int) -> Optional[Dict[str, Any]]:
    """Toggle completed status for a task owned by user_id."""
    task = get_task_for_user(db_path, task_id, user_id)
    if task is None:
        return None
    return update_task_for_user(
        db_path,
        task_id,
        user_id,
        str(task["title"]),
        str(task["description"]),
        not bool(task["completed"]),
    )


def delete_task_for_user(db_path: str, task_id: int, user_id: int) -> bool:
    """Delete a task only if owned by user_id."""
    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            cursor = conn.execute(
                "DELETE FROM tasks WHERE id = ? AND user_id = ?",
                (task_id, user_id),
            )
            return cursor.rowcount > 0
