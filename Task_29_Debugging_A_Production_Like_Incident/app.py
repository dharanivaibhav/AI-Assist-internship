"""Main entry point exposing the fixed Task Management API (Task 29)."""

from pathlib import Path
from fixed_version.fixed_app import create_fixed_app

DEFAULT_DB = str(Path(__file__).resolve().parent / "instance" / "tasks_incident_demo.db")


def create_app():
    Path(DEFAULT_DB).parent.mkdir(parents=True, exist_ok=True)
    return create_fixed_app(db_path=DEFAULT_DB)


if __name__ == "__main__":
    app = create_app()
    app.run(host="127.0.0.1", port=5029, debug=False)
