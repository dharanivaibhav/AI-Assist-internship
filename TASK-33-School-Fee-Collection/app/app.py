"""Flask web portal for CBSE School Fee Collection (TASK-33)."""

import os
from pathlib import Path
import secrets
from typing import Any, Dict, Optional
from flask import Flask, Response, abort, flash, redirect, render_template, request, url_for

import db


def create_app(test_config: Optional[Dict[str, Any]] = None) -> Flask:
    app = Flask(__name__)
    default_db = str(Path(__file__).resolve().parent.parent / "data" / "school_fees.db")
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
    def student_dashboard():
        """Screen 1: Student & Parent Fee Dashboard."""
        status_filter = request.args.get("status", "all")
        search_query = request.args.get("q", "")
        fees = db.list_student_fees(db_path, status_filter, search_query)
        notices = db.list_notices(db_path)
        return render_template(
            "student_dashboard.html",
            active_page="student",
            fees=fees,
            notices=notices,
            status_filter=status_filter,
            search_query=search_query,
        )

    @app.get("/pay")
    def pay_selector():
        """Screen 2 fallback: opens first record or prompts selection."""
        fees = db.list_student_fees(db_path)
        selected = fees[0] if fees else None
        return render_template(
            "payment_receipt.html",
            active_page="payment",
            fee=selected,
            all_fees=fees,
        )

    @app.get("/pay/<int:fee_id>")
    def pay_screen(fee_id: int):
        """Screen 2: Fee Payment (Demo UPI Link) & Printable Receipt."""
        fee = db.get_student_fee(db_path, fee_id)
        if fee is None:
            abort(404)
        all_fees = db.list_student_fees(db_path)
        return render_template(
            "payment_receipt.html",
            active_page="payment",
            fee=fee,
            all_fees=all_fees,
        )

    @app.post("/pay/<int:fee_id>/simulate")
    def simulate_payment(fee_id: int):
        try:
            updated = db.simulate_upi_payment(db_path, fee_id)
            flash(f"Simulated UPI payment succeeded! Receipt {updated['receipt_no']} generated.", "success")
        except db.FeeValidationError as error:
            flash(str(error), "error")
            return redirect(url_for("student_dashboard")), 404
        return redirect(url_for("pay_screen", fee_id=fee_id))

    @app.get("/admin")
    def admin_dashboard():
        """Screen 3: Office Admin Fee Collection Report & Parent Notices."""
        summary = db.get_admin_summary(db_path)
        pending_list = db.list_student_fees(db_path, status_filter="Pending")
        notifications = db.list_notifications(db_path)
        notices = db.list_notices(db_path)
        return render_template(
            "admin_report.html",
            active_page="admin",
            summary=summary,
            pending_list=pending_list,
            notifications=notifications,
            notices=notices,
        )

    @app.post("/admin/add-student")
    def admin_add_student():
        try:
            db.add_student_fee(
                db_path,
                admission_no=request.form.get("admission_no", ""),
                student_name=request.form.get("student_name", ""),
                class_grade=request.form.get("class_grade", ""),
                parent_name=request.form.get("parent_name", ""),
                parent_contact=request.form.get("parent_contact", ""),
                parental_consent=request.form.get("parental_consent") == "on",
                term_name=request.form.get("term_name", "Term 2"),
                fee_amount_inr=request.form.get("fee_amount_inr", ""),
                due_date=request.form.get("due_date", ""),
            )
            flash("Student fee record added (with parental consent recorded).", "success")
        except db.FeeValidationError as error:
            flash(str(error), "error")
            return redirect(url_for("admin_dashboard")), 400
        return redirect(url_for("admin_dashboard"))

    @app.post("/admin/notice")
    def admin_publish_notice():
        try:
            db.publish_notice(
                db_path,
                title=request.form.get("title", ""),
                message=request.form.get("message", ""),
            )
            flash("Parent notice published immediately.", "success")
        except db.FeeValidationError as error:
            flash(str(error), "error")
            return redirect(url_for("admin_dashboard")), 400
        return redirect(url_for("admin_dashboard"))

    @app.post("/admin/remind-all")
    def admin_send_reminders():
        count = db.send_same_day_pending_reminders(db_path)
        flash(f"Created {count} simulated same-day parent reminder(s).", "success")
        return redirect(url_for("admin_dashboard"))

    @app.post("/admin/import-csv")
    def admin_import_csv():
        uploaded = request.files.get("csv_file")
        if uploaded is None or not uploaded.filename:
            flash("Select a CSV file to import.", "error")
            return redirect(url_for("admin_dashboard")), 400
        try:
            text = uploaded.read().decode("utf-8")
            inserted, errors = db.import_fees_csv(db_path, text)
            flash(f"Imported {inserted} student fee record(s).", "success")
            for err in errors[:3]:
                flash(err, "error")
        except (UnicodeDecodeError, db.FeeValidationError) as error:
            flash(str(error), "error")
            return redirect(url_for("admin_dashboard")), 400
        return redirect(url_for("admin_dashboard"))

    @app.get("/admin/export-csv")
    def admin_export_csv():
        csv_text = db.export_fees_csv(db_path)
        return Response(
            csv_text,
            mimetype="text/csv",
            headers={"Content-Disposition": "attachment; filename=school_fee_report.csv"},
        )

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5033, debug=False)
