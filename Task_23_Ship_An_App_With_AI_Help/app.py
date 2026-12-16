"""Flask Student Task Management Web Application (Task 23)."""

from functools import wraps
import os
from pathlib import Path
import secrets
from typing import Any, Dict, Optional
from dotenv import load_dotenv
from flask import Flask, abort, flash, redirect, render_template, request, session, url_for

import models

load_dotenv()


def create_app(test_config: Optional[Dict[str, Any]] = None) -> Flask:
    """Create and configure the Flask Student Task Manager application."""
    app = Flask(__name__)

    default_db = str(Path(__file__).resolve().parent / "instance" / "student_tasks.db")
    secret_key = os.environ.get("FLASK_SECRET_KEY") or secrets.token_hex(32)
    db_path = os.environ.get("DATABASE_PATH", default_db)

    app.config.from_mapping(
        SECRET_KEY=secret_key,
        DATABASE_PATH=db_path,
    )
    if test_config:
        app.config.update(test_config)

    db_parent = Path(app.config["DATABASE_PATH"]).parent
    db_parent.mkdir(parents=True, exist_ok=True)
    models.init_db(app.config["DATABASE_PATH"])

    def login_required(view):
        @wraps(view)
        def wrapped(*args, **kwargs):
            if "user_id" not in session:
                flash("Please log in to access your tasks.", "error")
                return redirect(url_for("login"))
            return view(*args, **kwargs)

        return wrapped

    @app.get("/")
    def index():
        if "user_id" in session:
            return redirect(url_for("dashboard"))
        return render_template("index.html")

    @app.route("/register", methods=["GET", "POST"])
    def register():
        if request.method == "POST":
            username = request.form.get("username", "")
            password = request.form.get("password", "")
            confirm = request.form.get("confirm_password", "")

            if password != confirm:
                flash("Passwords do not match.", "error")
                return render_template("register.html"), 400

            try:
                user = models.create_user(app.config["DATABASE_PATH"], username, password)
            except models.ValidationError as error:
                flash(str(error), "error")
                return render_template("register.html"), 400

            session.clear()
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            flash("Account created successfully! Welcome.", "success")
            return redirect(url_for("dashboard"))

        return render_template("register.html")

    @app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "POST":
            username = request.form.get("username", "")
            password = request.form.get("password", "")

            user = models.authenticate_user(app.config["DATABASE_PATH"], username, password)
            if user is None:
                flash("Invalid username or password.", "error")
                return render_template("login.html"), 401

            session.clear()
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            flash("Logged in successfully.", "success")
            return redirect(url_for("dashboard"))

        return render_template("login.html")

    @app.post("/logout")
    def logout():
        session.clear()
        flash("You have been logged out.", "success")
        return redirect(url_for("login"))

    @app.get("/dashboard")
    @login_required
    def dashboard():
        tasks = models.get_tasks_for_user(app.config["DATABASE_PATH"], int(session["user_id"]))
        return render_template(
            "dashboard.html",
            username=session.get("username", "Student"),
            tasks=tasks,
        )

    @app.post("/tasks/add")
    @login_required
    def add_task():
        title = request.form.get("title", "")
        description = request.form.get("description", "")
        try:
            models.create_task(app.config["DATABASE_PATH"], int(session["user_id"]), title, description)
            flash("Task added successfully.", "success")
        except models.ValidationError as error:
            flash(str(error), "error")
            tasks = models.get_tasks_for_user(app.config["DATABASE_PATH"], int(session["user_id"]))
            return (
                render_template(
                    "dashboard.html",
                    username=session.get("username", "Student"),
                    tasks=tasks,
                ),
                400,
            )
        return redirect(url_for("dashboard"))

    @app.route("/tasks/<int:task_id>/edit", methods=["GET", "POST"])
    @login_required
    def edit_task(task_id: int):
        user_id = int(session["user_id"])
        task = models.get_task_for_user(app.config["DATABASE_PATH"], task_id, user_id)
        if task is None:
            abort(404)

        if request.method == "POST":
            title = request.form.get("title", "")
            description = request.form.get("description", "")
            completed = request.form.get("completed") == "on"
            try:
                models.update_task_for_user(
                    app.config["DATABASE_PATH"],
                    task_id,
                    user_id,
                    title,
                    description,
                    completed,
                )
                flash("Task updated successfully.", "success")
                return redirect(url_for("dashboard"))
            except models.ValidationError as error:
                flash(str(error), "error")
                return render_template("edit_task.html", task=task), 400

        return render_template("edit_task.html", task=task)

    @app.post("/tasks/<int:task_id>/toggle")
    @login_required
    def toggle_task(task_id: int):
        updated = models.toggle_task_for_user(
            app.config["DATABASE_PATH"], task_id, int(session["user_id"])
        )
        if updated is None:
            abort(404)
        flash("Task status updated.", "success")
        return redirect(url_for("dashboard"))

    @app.post("/tasks/<int:task_id>/delete")
    @login_required
    def delete_task(task_id: int):
        deleted = models.delete_task_for_user(
            app.config["DATABASE_PATH"], task_id, int(session["user_id"])
        )
        if not deleted:
            abort(404)
        flash("Task deleted.", "success")
        return redirect(url_for("dashboard"))

    return app


app = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("FLASK_PORT", "5023"))
    app.run(host="127.0.0.1", port=port, debug=False)
