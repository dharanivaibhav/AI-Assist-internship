"""Flask web application for College Placement Management Portal (TASK-34)."""

import os
from pathlib import Path
import secrets
from typing import Any, Dict, Optional
from flask import Flask, flash, redirect, render_template, request, url_for

import db


def create_app(test_config: Optional[Dict[str, Any]] = None) -> Flask:
    app = Flask(__name__)
    default_db = str(Path(__file__).resolve().parent.parent / "data" / "placement.db")
    app.config.from_mapping(
        SECRET_KEY=os.environ.get("FLASK_SECRET_KEY") or secrets.token_hex(32),
        DATABASE_PATH=default_db,
        SEED_DATA=True,
    )
    if test_config:
        app.config.update(test_config)

    db_path = str(app.config["DATABASE_PATH"])
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    db.init_db(db_path, seed_sample_data=bool(app.config["SEED_DATA"]))

    @app.get("/")
    def student_profile_dashboard():
        """Screen 1: Student Profile Dashboard (registration & self-service profile updates)."""
        q = request.args.get("q", "")
        students = db.list_students(db_path, q)
        selected_id = request.args.get("student_id", type=int)
        selected_student = db.get_student(db_path, selected_id) if selected_id else (students[0] if students else None)
        return render_template(
            "student_profile.html",
            active_page="student",
            students=students,
            selected=selected_student,
            search_query=q,
        )

    @app.post("/students/register")
    def register_student():
        try:
            new_id = db.register_student(
                db_path,
                roll_no=request.form.get("roll_no", ""),
                name=request.form.get("name", ""),
                department=request.form.get("department", ""),
                cgpa=request.form.get("cgpa", ""),
                arrears=request.form.get("arrears", "0"),
                skills=request.form.get("skills", ""),
                certifications=request.form.get("certifications", ""),
                projects=request.form.get("projects", ""),
                github_url=request.form.get("github_url", ""),
            )
            flash("Student profile registered (pending staff academic verification).", "success")
            return redirect(url_for("student_profile_dashboard", student_id=new_id))
        except db.PlacementValidationError as error:
            flash(str(error), "error")
            return redirect(url_for("student_profile_dashboard")), 400

    @app.post("/students/<int:student_id>/update")
    def update_student(student_id: int):
        try:
            db.update_student_profile(
                db_path,
                student_id=student_id,
                name=request.form.get("name", ""),
                department=request.form.get("department", ""),
                cgpa=request.form.get("cgpa", ""),
                arrears=request.form.get("arrears", "0"),
                skills=request.form.get("skills", ""),
                certifications=request.form.get("certifications", ""),
                projects=request.form.get("projects", ""),
                github_url=request.form.get("github_url", ""),
            )
            flash("Profile updated! (Note: CGPA/arrears changes require staff re-verification.)", "success")
        except db.PlacementValidationError as error:
            flash(str(error), "error")
            return redirect(url_for("student_profile_dashboard", student_id=student_id)), 400
        return redirect(url_for("student_profile_dashboard", student_id=student_id))

    @app.get("/drives")
    def drives_shortlist():
        """Screen 2: Company Drive & One-Click Student Shortlisting."""
        companies = db.list_companies(db_path)
        drives = db.list_drives(db_path)
        drive_id = request.args.get("drive_id", type=int) or (drives[0]["id"] if drives else None)
        shortlist = db.shortlist_for_drive(db_path, drive_id) if drive_id else None
        return render_template(
            "drives_shortlist.html",
            active_page="drives",
            companies=companies,
            drives=drives,
            shortlist=shortlist,
        )

    @app.post("/companies/register")
    def register_company():
        try:
            db.register_company(
                db_path,
                company_name=request.form.get("company_name", ""),
                industry=request.form.get("industry", ""),
                location=request.form.get("location", ""),
            )
            flash("Company registered.", "success")
        except db.PlacementValidationError as error:
            flash(str(error), "error")
            return redirect(url_for("drives_shortlist")), 400
        return redirect(url_for("drives_shortlist"))

    @app.post("/drives/create")
    def create_drive():
        try:
            drive_id = db.create_drive(
                db_path,
                company_id=int(request.form.get("company_id", "0")),
                role_title=request.form.get("role_title", ""),
                drive_date=request.form.get("drive_date", ""),
                min_cgpa=request.form.get("min_cgpa", "7.0"),
                max_arrears=request.form.get("max_arrears", "0"),
                required_skills=request.form.get("required_skills", "Python, SQL"),
            )
            flash("Placement drive created and shortlist ready!", "success")
            return redirect(url_for("drives_shortlist", drive_id=drive_id))
        except (ValueError, db.PlacementValidationError) as error:
            flash(str(error), "error")
            return redirect(url_for("drives_shortlist")), 400

    @app.post("/drives/<int:drive_id>/attendance/<int:student_id>")
    def toggle_attendance(drive_id: int, student_id: int):
        attended = request.form.get("attended") == "1"
        db.mark_drive_attendance(db_path, drive_id, student_id, attended)
        flash("Drive attendance updated.", "success")
        return redirect(url_for("drives_shortlist", drive_id=drive_id))

    @app.get("/admin")
    def admin_dashboard():
        """Screen 3: Placement Admin Dashboard & Staff Academic Verification."""
        stats = db.get_placement_stats(db_path)
        students = db.list_students(db_path)
        drives = db.list_drives(db_path)
        return render_template(
            "admin_dashboard.html",
            active_page="admin",
            stats=stats,
            students=students,
            drives=drives,
        )

    @app.post("/admin/verify/<int:student_id>")
    def verify_student(student_id: int):
        verified = request.form.get("verified") == "1"
        try:
            db.set_academic_verification(db_path, student_id, verified)
            flash("Academic verification status updated.", "success")
        except db.PlacementValidationError as error:
            flash(str(error), "error")
            return redirect(url_for("admin_dashboard")), 400
        return redirect(url_for("admin_dashboard"))

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5034, debug=False)
