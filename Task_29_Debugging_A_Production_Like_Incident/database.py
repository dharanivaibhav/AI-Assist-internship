"""SQLite data layer for the Task 29 Task Management API."""

from contextlib import closing
import sqlite3
from typing import Any, Dict, List, Optional


def init_db(db_path: str) -> None:
    """Create tasks table if it does not exist."""
    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    priority TEXT NOT NULL DEFAULT 'medium',
                    completed INTEGER NOT NULL DEFAULT 0
                )
                """
            )


def insert_task(db_path: str, title: str, priority: str = "medium") -> Dict[str, Any]:
    """Insert a task row and return it as a dictionary."""
    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        with conn:
            cursor = conn.execute(
                "INSERT INTO tasks (title, priority, completed) VALUES (?, ?, 0)",
                (title, priority),
            )
            row = conn.execute(
                "SELECT id, title, priority, completed FROM tasks WHERE id = ?",
                (cursor.lastrowid,),
            ).fetchone()
            return {
                "id": int(row["id"]),
                "title": str(row["title"]),
                "priority": str(row["priority"]),
                "completed": bool(row["completed"]),
            }


def get_all_tasks(db_path: str) -> List[Dict[str, Any]]:
    """Return all tasks ordered by ID."""
    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT id, title, priority, completed FROM tasks ORDER BY id ASC"
        ).fetchall()
    return [
        {
            "id": int(r["id"]),
            "title": str(r["title"]),
            "priority": str(r["priority"]),
            "completed": bool(r["completed"]),
        }
        for r in rows
    ]


def get_task_by_id(db_path: str, task_id: int) -> Optional[Dict[str, Any]]:
    """Fetch a single task by ID, or return None if missing."""
    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        row = conn.execute(
            "SELECT id, title, priority, completed FROM tasks WHERE id = ?",
            (task_id,),
        ).fetchone()
    if row is None:
        return None
    return {
        "id": int(row["id"]),
        "title": str(row["title"]),
        "priority": str(row["priority"]),
        "completed": bool(row["completed"]),
    }


def mark_task_complete(db_path: str, task_id: int) -> Optional[Dict[str, Any]]:
    """Mark an existing task completed and return it, or None if missing."""
    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            cursor = conn.execute(
                "UPDATE tasks SET completed = 1 WHERE id = ?",
                (task_id,),
            )
            if cursor.rowcount == 0:
                return None
    return get_task_by_id(db_path, task_id)
