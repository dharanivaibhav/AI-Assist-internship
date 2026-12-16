"""Flask web application for Manufacturing Warranty Claim Management (TASK-35)."""

import os
from pathlib import Path
import secrets
from typing import Any, Dict, Optional
from flask import Flask, Response, flash, redirect, render_template, request, send_from_directory, url_for
from werkzeug.utils import secure_filename

import db

ALLOWED_PHOTO_EXTS = {".png", ".jpg", ".jpeg", ".webp"}


def create_app(test_config: Optional[Dict[str, Any]] = None) -> Flask:
    app = Flask(__name__)
    base_dir = Path(__file__).resolve().parent.parent
    default_db = str(base_dir / "data" / "warranty.db")
    default_uploads = str(Path(__file__).resolve().parent / "uploads")

    app.config.from_mapping(
        SECRET_KEY=os.environ.get("FLASK_SECRET_KEY") or secrets.token_hex(32),
        DATABASE_PATH=default_db,
        UPLOAD_FOLDER=default_uploads,
        SEED_DATA=True,
    )
    if test_config:
        app.config.update(test_config)

    db_path = str(app.config["DATABASE_PATH"])
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    Path(app.config["UPLOAD_FOLDER"]).mkdir(parents=True, exist_ok=True)
    db.init_db(db_path, seed_sample_data=bool(app.config["SEED_DATA"]))

    @app.get("/")
    def dealer_claim_form():
        """Screen 1: Dealer Registration & Warranty Claim Submission."""
        dealers = db.list_dealers(db_path)
        return render_template(
            "claim_form.html",
            active_page="submit",
            dealers=dealers,
            models=db.PRODUCT_MODELS,
        )

    @app.post("/dealers/register")
    def register_dealer():
        try:
            db.register_dealer(
                db_path,
                dealer_code=request.form.get("dealer_code", ""),
                dealer_name=request.form.get("dealer_name", ""),
                city=request.form.get("city", ""),
                contact_phone=request.form.get("contact_phone", ""),
            )
            flash("Dealer registered successfully.", "success")
        except db.WarrantyValidationError as error:
            flash(str(error), "error")
            return redirect(url_for("dealer_claim_form")), 400
        return redirect(url_for("dealer_claim_form"))

    @app.post("/claims/submit")
    def submit_claim():
        saved_photo = ""
        uploaded = request.files.get("damage_photo")
        if uploaded and uploaded.filename:
            safe_name = secure_filename(uploaded.filename)
            ext = Path(safe_name).suffix.lower()
            if ext not in ALLOWED_PHOTO_EXTS:
                flash("Photo must be a .png, .jpg, .jpeg, or .webp image.", "error")
                return redirect(url_for("dealer_claim_form")), 400
            serial_prefix = secure_filename(request.form.get("serial_number", "claim"))
            saved_photo = f"{serial_prefix}_{safe_name}"
            uploaded.save(os.path.join(app.config["UPLOAD_FOLDER"], saved_photo))

        try:
            db.submit_warranty_claim(
                db_path,
                serial_number=request.form.get("serial_number", ""),
                dealer_id=int(request.form.get("dealer_id", "0")),
                customer_name=request.form.get("customer_name", ""),
                product_model=request.form.get("product_model", ""),
                location=request.form.get("location", ""),
                purchase_date=request.form.get("purchase_date", ""),
                failure_date=request.form.get("failure_date", ""),
                failure_description=request.form.get("failure_description", ""),
                photo_filename=saved_photo,
                estimated_cost_inr=request.form.get("estimated_cost_inr", "15000"),
            )
            flash("Warranty claim submitted successfully.", "success")
            return redirect(url_for("claims_tracking"))
        except (ValueError, db.WarrantyValidationError) as error:
            flash(str(error), "error")
            return redirect(url_for("dealer_claim_form")), 400

    @app.get("/claims")
    def claims_tracking():
        """Screen 2: Claim Tracking Dashboard."""
        status_filter = request.args.get("status", "all")
        search_query = request.args.get("q", "")
        claims = db.list_claims(db_path, status_filter, search_query)
        return render_template(
            "claims_tracking.html",
            active_page="claims",
            claims=claims,
            statuses=db.VALID_STATUSES,
            status_filter=status_filter,
            search_query=search_query,
        )

    @app.post("/claims/<int:claim_id>/status")
    def update_status(claim_id: int):
        new_status = request.form.get("status", "")
        try:
            db.update_claim_status(db_path, claim_id, new_status)
            flash("Claim status updated.", "success")
        except db.WarrantyValidationError as error:
            flash(str(error), "error")
            return redirect(url_for("claims_tracking")), 400
        return redirect(url_for("claims_tracking"))

    @app.get("/uploads/<path:filename>")
    def uploaded_photo(filename: str):
        return send_from_directory(app.config["UPLOAD_FOLDER"], filename)

    @app.get("/factory")
    def factory_analysis():
        """Screen 3: Factory Failure Analysis and Weekly Report."""
        analytics = db.get_failure_analytics(db_path)
        weekly_claims = db.list_claims(db_path)[:10]
        return render_template(
            "factory_analysis.html",
            active_page="factory",
            analytics=analytics,
            weekly_claims=weekly_claims,
        )

    @app.get("/factory/export-csv")
    def export_csv():
        csv_data = db.export_claims_csv(db_path)
        return Response(
            csv_data,
            mimetype="text/csv",
            headers={"Content-Disposition": "attachment; filename=warranty_weekly_failure_report.csv"},
        )

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5035, debug=False)
