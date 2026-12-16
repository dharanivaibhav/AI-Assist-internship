"""
====================================================================
CONTROLLED INCIDENT REPRODUCTION — CONTAINS INTENTIONAL BUGS
====================================================================
Harmless local Task Management API demonstrating unhandled 500 errors when
requests omit required fields (`title`) or query missing task IDs.
"""

from pathlib import Path
import sys
from typing import Optional
from flask import Flask, jsonify, request

PARENT_DIR = Path(__file__).resolve().parent.parent
if str(PARENT_DIR) not in sys.path:
    sys.path.insert(0, str(PARENT_DIR))

import database  # noqa: E402
from logger_config import configure_logger  # noqa: E402


def create_buggy_app(db_path: str, log_file: Optional[str] = None) -> Flask:
    """Create the sample Flask app containing the controlled incident bugs."""
    database.init_db(db_path)
    app = Flask(__name__)
    app.config["PROPAGATE_EXCEPTIONS"] = False
    logger = configure_logger("incident.buggy_app", log_file=log_file)

    @app.get("/tasks")
    def list_tasks():
        tasks = database.get_all_tasks(db_path)
        logger.info("Listed %d tasks", len(tasks))
        return jsonify({"tasks": tasks}), 200

    @app.post("/tasks")
    def create_task():
        payload = request.get_json(silent=True)
        logger.info("POST /tasks received payload=%s", payload)
        try:
            # CONTROLLED BUG 1: Assumes payload is a dict and payload.get("title") is a str.
            # Missing/null title raises AttributeError -> 500 Internal Server Error.
            title = payload.get("title").strip()
            priority = payload.get("priority", "medium").strip().lower()
            created = database.insert_task(db_path, title, priority)
            logger.info("Created task id=%s", created["id"])
            return jsonify({"task": created}), 201
        except Exception as error:
            logger.exception("Unhandled error in POST /tasks: %s", error)
            return jsonify({"error": "Internal server error"}), 500

    @app.get("/tasks/<int:task_id>")
    def get_task(task_id: int):
        logger.info("GET /tasks/%s requested", task_id)
        try:
            task = database.get_task_by_id(db_path, task_id)
            # CONTROLLED BUG 2: Does not check `if task is None:` before indexing.
            # Missing ID raises TypeError ('NoneType' object is not subscriptable) -> 500.
            summary = f"#{task['id']}: {task['title']}"
            return jsonify({"task": task, "summary": summary}), 200
        except Exception as error:
            logger.exception("Unhandled error in GET /tasks/%s: %s", task_id, error)
            return jsonify({"error": "Internal server error"}), 500

    return app
