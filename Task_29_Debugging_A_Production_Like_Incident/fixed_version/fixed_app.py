"""Fixed Task Management Flask API resolving the Task 29 incident bugs."""

from pathlib import Path
import sys
from typing import Optional
from flask import Flask, jsonify, request

PARENT_DIR = Path(__file__).resolve().parent.parent
if str(PARENT_DIR) not in sys.path:
    sys.path.insert(0, str(PARENT_DIR))

import database  # noqa: E402
from logger_config import configure_logger  # noqa: E402

VALID_PRIORITIES = ("low", "medium", "high")


def create_fixed_app(db_path: str, log_file: Optional[str] = None) -> Flask:
    """Create the fixed Flask Task Management API with proper validation and 400/404 handling."""
    database.init_db(db_path)
    app = Flask(__name__)
    logger = configure_logger("incident.fixed_app", log_file=log_file)

    @app.get("/tasks")
    def list_tasks():
        tasks = database.get_all_tasks(db_path)
        logger.info("Listed %d tasks", len(tasks))
        return jsonify({"tasks": tasks}), 200

    @app.post("/tasks")
    def create_task():
        payload = request.get_json(silent=True)
        if not isinstance(payload, dict):
            logger.warning("POST /tasks rejected non-JSON or non-object request body")
            return jsonify({"error": "Request body must be a JSON object."}), 400

        raw_title = payload.get("title")
        if not isinstance(raw_title, str) or not raw_title.strip():
            logger.warning("POST /tasks rejected missing or blank title")
            return jsonify({"error": "Field 'title' must be a non-empty string."}), 400

        raw_priority = payload.get("priority", "medium")
        if not isinstance(raw_priority, str) or raw_priority.strip().lower() not in VALID_PRIORITIES:
            logger.warning("POST /tasks rejected invalid priority=%r", raw_priority)
            return jsonify({"error": "Field 'priority' must be 'low', 'medium', or 'high'."}), 400

        created = database.insert_task(db_path, raw_title.strip(), raw_priority.strip().lower())
        logger.info("Created task id=%s", created["id"])
        return jsonify({"task": created}), 201

    @app.get("/tasks/<int:task_id>")
    def get_task(task_id: int):
        task = database.get_task_by_id(db_path, task_id)
        if task is None:
            logger.warning("GET /tasks/%s not found", task_id)
            return jsonify({"error": f"Task with ID {task_id} was not found."}), 404

        summary = f"#{task['id']}: {task['title']}"
        logger.info("GET /tasks/%s succeeded", task_id)
        return jsonify({"task": task, "summary": summary}), 200

    @app.patch("/tasks/<int:task_id>/complete")
    def complete_task(task_id: int):
        updated = database.mark_task_complete(db_path, task_id)
        if updated is None:
            logger.warning("PATCH /tasks/%s/complete not found", task_id)
            return jsonify({"error": f"Task with ID {task_id} was not found."}), 404

        logger.info("Completed task id=%s", task_id)
        return jsonify({"task": updated}), 200

    return app
