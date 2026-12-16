"""Reproduce the controlled Task 29 incident and capture real structured logs."""

import os
from pathlib import Path
import tempfile

from buggy_app import create_buggy_app


def reproduce() -> None:
    log_path = str(Path(__file__).resolve().parent / "incident_logs.log")
    with tempfile.TemporaryDirectory() as tmp_dir:
        db_path = os.path.join(tmp_dir, "incident.db")
        app = create_buggy_app(db_path=db_path, log_file=log_path)
        client = app.test_client()

        # 1. Valid request succeeds
        res_ok = client.post("/tasks", json={"title": "Verify backup logs", "priority": "high"})
        print("1. Valid POST /tasks ->", res_ok.status_code, res_ok.get_json())

        # 2. Trigger Bug 1: missing 'title' field in JSON body
        res_bug1 = client.post("/tasks", json={"priority": "high"})
        print("2. Missing title POST /tasks ->", res_bug1.status_code, res_bug1.get_json())

        # 3. Trigger Bug 2: non-existent task ID lookup
        res_bug2 = client.get("/tasks/999")
        print("3. Missing task GET /tasks/999 ->", res_bug2.status_code, res_bug2.get_json())

        # Close file handlers cleanly before exiting temp dir
        for handler in list(app.logger.handlers):
            handler.close()

    import logging
    logger = logging.getLogger("incident.buggy_app")
    for handler in list(logger.handlers):
        handler.close()
        logger.removeHandler(handler)

    print(f"Captured real incident logs in: {log_path}")


if __name__ == "__main__":
    reproduce()
