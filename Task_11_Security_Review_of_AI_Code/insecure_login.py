"""
====================================================================
WARNING: EDUCATIONAL ONLY — INTENTIONALLY INSECURE DEMONSTRATION
====================================================================
This file demonstrates common security flaws found in unreviewed
AI-generated Python login backends:
  1. SQL Injection via string interpolation in SQL queries.
  2. Plain-text password storage in SQLite.
  3. Missing server-side input validation and unsafe error handling.

DO NOT use this file in production or deploy it on a public network.
Use `secure_login.py` for the corrected implementation.
"""

import sqlite3
from flask import Flask, jsonify, request

app = Flask(__name__)
DB_PATH = ":memory:"


def get_insecure_connection() -> sqlite3.Connection:
    """Create an in-memory SQLite database with fictional plain-text accounts."""
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT
        )
        """
    )
    # FLAW 2: Storing fictional sample passwords in plain text.
    conn.execute(
        "INSERT OR IGNORE INTO users (username, password) VALUES ('demo_student', 'SamplePass123')"
    )
    conn.commit()
    return conn


_shared_conn = get_insecure_connection()


@app.post("/login")
def insecure_login():
    """Intentionally flawed login endpoint for security review practice."""
    data = request.get_json(silent=True) or {}

    # FLAW 3: No server-side type, length, or blank-value validation.
    username = data.get("username", "")
    password = data.get("password", "")

    # FLAW 1: SQL Injection — untrusted user input concatenated directly into SQL.
    query = (
        f"SELECT id, username FROM users "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    row = _shared_conn.execute(query).fetchone()

    if row:
        return jsonify({"message": "Login successful (insecure demo)", "user": row[1]}), 200
    return jsonify({"error": "Login failed"}), 401


if __name__ == "__main__":
    print("EDUCATIONAL DEMO ONLY: Running intentionally insecure login example.")
    app.run(host="127.0.0.1", port=5011, debug=False)
