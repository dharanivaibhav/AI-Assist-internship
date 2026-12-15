"""Secure Flask + SQLite login backend (corrected version for Task 11).

Fixes the vulnerabilities shown in `insecure_login.py`:
  1. Uses parameterized SQL queries (`?` placeholders) to prevent SQL injection.
  2. Hashes passwords with Werkzeug (`generate_password_hash` / `check_password_hash`).
  3. Validates usernames and passwords on the server side before querying SQLite.
  4. Uses fictional sample accounts and never logs or returns passwords/hashes.
"""

from contextlib import closing
import os
import re
import sqlite3
from typing import Optional, Tuple
from flask import Flask, jsonify, request
from werkzeug.security import check_password_hash, generate_password_hash

USERNAME_PATTERN = re.compile(r"^[A-Za-z0-9_]{3,30}$")
MIN_PASSWORD_LENGTH = 8
MAX_PASSWORD_LENGTH = 128
DEFAULT_DB_PATH = os.path.join(os.path.dirname(__file__), "secure_users.db")

FICTIONAL_SAMPLE_USERS = (
    ("demo_student", "SamplePass#123"),
    ("lab_learner", "StudySafe#456"),
)


class InputValidationError(ValueError):
    """Raised when username or password fails server-side validation."""


def validate_username(username: object) -> str:
    """Validate username format on the server side.

    Rules: must be a string of 3-30 alphanumeric or underscore characters.
    """
    if not isinstance(username, str):
        raise InputValidationError("Username must be a string.")

    cleaned_username = username.strip()
    if not USERNAME_PATTERN.match(cleaned_username):
        raise InputValidationError(
            "Username must be 3 to 30 characters and contain only letters, numbers, or '_'."
        )
    return cleaned_username


def validate_password(password: object) -> str:
    """Validate password type and length on the server side."""
    if not isinstance(password, str):
        raise InputValidationError("Password must be a string.")

    if not password.strip():
        raise InputValidationError("Password cannot be blank.")

    if len(password) < MIN_PASSWORD_LENGTH or len(password) > MAX_PASSWORD_LENGTH:
        raise InputValidationError(
            f"Password must be between {MIN_PASSWORD_LENGTH} and {MAX_PASSWORD_LENGTH} characters."
        )
    return password


def init_database(db_path: str, seed_sample_users: bool = True) -> None:
    """Create the users table and optionally insert fictional hashed accounts."""
    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL UNIQUE,
                    password_hash TEXT NOT NULL
                )
                """
            )
            if seed_sample_users:
                for sample_user, sample_password in FICTIONAL_SAMPLE_USERS:
                    password_hash = generate_password_hash(sample_password)
                    conn.execute(
                        "INSERT OR IGNORE INTO users (username, password_hash) VALUES (?, ?)",
                        (sample_user, password_hash),
                    )


def register_user(db_path: str, username: object, password: object) -> Tuple[int, str]:
    """Validate inputs, hash password, and store a new user safely."""
    clean_username = validate_username(username)
    valid_password = validate_password(password)
    password_hash = generate_password_hash(valid_password)

    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            existing = conn.execute(
                "SELECT id FROM users WHERE username = ?",
                (clean_username,),
            ).fetchone()
            if existing is not None:
                raise InputValidationError("Username is already registered.")

            cursor = conn.execute(
                "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                (clean_username, password_hash),
            )
            return int(cursor.lastrowid), clean_username


def authenticate_user(db_path: str, username: object, password: object) -> Optional[str]:
    """Verify credentials using parameterized SQL and Werkzeug password hash checks.

    Returns the authenticated username on success, or None if authentication fails.
    """
    clean_username = validate_username(username)
    valid_password = validate_password(password)

    with closing(sqlite3.connect(db_path)) as conn:
        row = conn.execute(
            "SELECT username, password_hash FROM users WHERE username = ?",
            (clean_username,),
        ).fetchone()

    if row is None:
        return None

    stored_username, stored_hash = row
    if check_password_hash(stored_hash, valid_password):
        return str(stored_username)
    return None


def create_app(db_path: str = DEFAULT_DB_PATH, seed_sample_users: bool = True) -> Flask:
    """Create and configure a Flask application backed by the given SQLite path."""
    init_database(db_path, seed_sample_users=seed_sample_users)
    app = Flask(__name__)
    app.config["DB_PATH"] = db_path

    @app.get("/health")
    def health():
        return jsonify({"status": "ok"}), 200

    @app.post("/register")
    def handle_register():
        payload = request.get_json(silent=True)
        if not isinstance(payload, dict):
            return jsonify({"error": "Request body must be a JSON object."}), 400

        try:
            user_id, created_username = register_user(
                app.config["DB_PATH"],
                payload.get("username"),
                payload.get("password"),
            )
        except InputValidationError as error:
            return jsonify({"error": str(error)}), 400

        return (
            jsonify(
                {
                    "message": "User registered successfully.",
                    "user": {"id": user_id, "username": created_username},
                }
            ),
            201,
        )

    @app.post("/login")
    def handle_login():
        payload = request.get_json(silent=True)
        if not isinstance(payload, dict):
            return jsonify({"error": "Request body must be a JSON object."}), 400

        try:
            authenticated_user = authenticate_user(
                app.config["DB_PATH"],
                payload.get("username"),
                payload.get("password"),
            )
        except InputValidationError as error:
            return jsonify({"error": str(error)}), 400

        if authenticated_user is None:
            # Generic failure message avoids revealing whether the username exists.
            return jsonify({"error": "Invalid username or password."}), 401

        return (
            jsonify(
                {
                    "message": "Login successful.",
                    "user": {"username": authenticated_user},
                }
            ),
            200,
        )

    return app


if __name__ == "__main__":
    flask_app = create_app()
    flask_app.run(host="127.0.0.1", port=5012, debug=False)
