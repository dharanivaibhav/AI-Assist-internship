"""Main Flask application for the Student Productivity Planner (Task 30)."""

from functools import wraps
from pathlib import Path
from typing import Any, Dict, Optional
from flask import Flask, abort, flash, redirect, render_template, request, session, url_for

from config import Config
import models


def create_app(test_config: Optional[Dict[str, Any]] = None) -> Flask:
    """Create and configure the Student Productivity Planner Flask app."""
    app = Flask(__name__)
    app.config.from_object(Config)

    if test_config:
        app.config.update(test_config)

    db_path = str(app.config["DATABASE_PATH"])
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    models.init_db(db_path)

    def login_required(view):
        @wraps(view)
        def wrapped(*args, **kwargs):
            if "user_id" not in session:
                flash("Please log in to view your planner.", "error")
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
            flash("Welcome! Your planner account has been created.", "success")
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
            flash("Signed in successfully.", "success")
            return redirect(url_for("dashboard"))

        return render_template("login.html")

    @app.post("/logout")
    def logout():
        session.clear()
        flash("You have been signed out.", "success")
        return redirect(url_for("login"))

    @app.get("/dashboard")
    @login_required
    def dashboard():
        user_id = int(session["user_id"])
        status_filter = request.args.get("status", "all")
        priority_filter = request.args.get("priority", "all")
        search_query = request.args.get("q", "")

        tasks = models.list_tasks(
            app.config["DATABASE_PATH"],
            user_id,
            status_filter=status_filter,
            search_query=search_query,
            priority_filter=priority_filter,
        )
        summary = models.get_productivity_summary(app.config["DATABASE_PATH"], user_id)
        return render_template(
            "dashboard.html",
            username=session.get("username", "Student"),
            tasks=tasks,
            summary=summary,
            status_filter=status_filter,
            priority_filter=priority_filter,
            search_query=search_query,
        )

    @app.post("/tasks/add")
    @login_required
    def add_task():
        user_id = int(session["user_id"])
        title = request.form.get("title", "")
        description = request.form.get("description", "")
        priority = request.form.get("priority", "medium")
        due_date = request.form.get("due_date", "")

        try:
            models.create_task(
                app.config["DATABASE_PATH"],
                user_id,
                title=title,
                description=description,
                priority=priority,
                due_date=due_date,
            )
            flash("Task added to your planner.", "success")
            return redirect(url_for("dashboard"))
        except models.ValidationError as error:
            flash(str(error), "error")
            tasks = models.list_tasks(app.config["DATABASE_PATH"], user_id)
            summary = models.get_productivity_summary(app.config["DATABASE_PATH"], user_id)
            return (
                render_template(
                    "dashboard.html",
                    username=session.get("username", "Student"),
                    tasks=tasks,
                    summary=summary,
                    status_filter="all",
                    priority_filter="all",
                    search_query="",
                ),
                400,
            )

    @app.route("/tasks/<int:task_id>/edit", methods=["GET", "POST"])
    @login_required
    def edit_task(task_id: int):
        user_id = int(session["user_id"])
        task = models.get_task(app.config["DATABASE_PATH"], task_id, user_id)
        if task is None:
            abort(404)

        if request.method == "POST":
            title = request.form.get("title", "")
            description = request.form.get("description", "")
            priority = request.form.get("priority", "medium")
            due_date = request.form.get("due_date", "")
            completed = request.form.get("completed") == "on"
            try:
                models.update_task(
                    app.config["DATABASE_PATH"],
                    task_id,
                    user_id,
                    title=title,
                    description=description,
                    priority=priority,
                    due_date=due_date,
                    completed=completed,
                )
                flash("Task updated.", "success")
                return redirect(url_for("dashboard"))
            except models.ValidationError as error:
                flash(str(error), "error")
                return render_template("edit_task.html", task=task), 400

        return render_template("edit_task.html", task=task)

    @app.post("/tasks/<int:task_id>/toggle")
    @login_required
    def toggle_task(task_id: int):
        updated = models.toggle_task(
            app.config["DATABASE_PATH"], task_id, int(session["user_id"])
        )
        if updated is None:
            abort(404)
        flash("Task completion updated.", "success")
        return redirect(url_for("dashboard"))

    @app.post("/tasks/<int:task_id>/delete")
    @login_required
    def delete_task(task_id: int):
        deleted = models.delete_task(
            app.config["DATABASE_PATH"], task_id, int(session["user_id"])
        )
        if not deleted:
            abort(404)
        flash("Task deleted.", "success")
        return redirect(url_for("dashboard"))

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=Config.PORT, debug=False)
