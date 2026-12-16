"""Flask web application for Pharmacy Expiry Management System (TASK-32)."""

import os
from pathlib import Path
import secrets
from typing import Any, Dict, Optional
from flask import Flask, Response, flash, redirect, render_template, request, url_for

import db


def create_app(test_config: Optional[Dict[str, Any]] = None) -> Flask:
    """Create and configure the Pharmacy Expiry Management Flask app."""
    app = Flask(__name__)
    default_db = str(Path(__file__).resolve().parent.parent / "data" / "pharmacy.db")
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
    def dashboard():
        """Screen 1: Overall 5-store dashboard and weekly report."""
        summary = db.get_dashboard_summary(db_path)
        at_risk = [
            item
            for item in db.list_inventory(db_path)
            if item["expiry_status"] in ("Expired", "Near Expiry") or item["low_stock"]
        ]
        alerts = db.list_mock_whatsapp_alerts(db_path)
        return render_template(
            "dashboard.html",
            active_page="dashboard",
            summary=summary,
            at_risk_items=at_risk,
            alerts=alerts,
        )

    @app.get("/inventory")
    def inventory():
        """Screen 2: Medicine inventory and expiry board."""
        store_filter = request.args.get("store", "all")
        status_filter = request.args.get("status", "all")
        search_query = request.args.get("q", "")
        items = db.list_inventory(db_path, store_filter, status_filter, search_query)
        return render_template(
            "inventory.html",
            active_page="inventory",
            items=items,
            stores=db.STORES,
            store_filter=store_filter,
            status_filter=status_filter,
            search_query=search_query,
        )

    @app.post("/inventory/add")
    def add_inventory():
        try:
            db.add_inventory_item(
                db_path,
                store_name=request.form.get("store_name", ""),
                medicine_name=request.form.get("medicine_name", ""),
                batch_no=request.form.get("batch_no", ""),
                quantity=request.form.get("quantity", ""),
                reorder_level=request.form.get("reorder_level", "15"),
                unit_price_inr=request.form.get("unit_price_inr", ""),
                expiry_date=request.form.get("expiry_date", ""),
                cold_chain=request.form.get("cold_chain") == "on",
            )
            flash("Medicine batch added successfully.", "success")
            return redirect(url_for("inventory"))
        except db.PharmacyValidationError as error:
            flash(str(error), "error")
            items = db.list_inventory(db_path)
            return (
                render_template(
                    "inventory.html",
                    active_page="inventory",
                    items=items,
                    stores=db.STORES,
                    store_filter="all",
                    status_filter="all",
                    search_query="",
                ),
                400,
            )

    @app.post("/inventory/import-csv")
    def import_csv():
        uploaded = request.files.get("csv_file")
        if uploaded is None or not uploaded.filename:
            flash("Please choose a CSV file to upload.", "error")
            return redirect(url_for("inventory")), 400
        try:
            text = uploaded.read().decode("utf-8")
            inserted, errors = db.import_inventory_csv(db_path, text)
            flash(f"Imported {inserted} batch(es).", "success")
            for err in errors[:3]:
                flash(err, "error")
        except (UnicodeDecodeError, db.PharmacyValidationError) as error:
            flash(str(error), "error")
            return redirect(url_for("inventory")), 400
        return redirect(url_for("inventory"))

    @app.get("/inventory/export-csv")
    def export_csv():
        csv_data = db.export_inventory_csv(db_path)
        return Response(
            csv_data,
            mimetype="text/csv",
            headers={"Content-Disposition": "attachment; filename=pharmacy_weekly_report.csv"},
        )

    @app.get("/operations")
    def operations():
        """Screen 3: Store transfer and refrigerator temperature monitoring."""
        items = [i for i in db.list_inventory(db_path) if i["quantity"] > 0]
        transfers = db.list_transfers(db_path)
        temp_logs = db.list_temperature_logs(db_path)
        alerts = db.list_mock_whatsapp_alerts(db_path)
        return render_template(
            "transfers_temp.html",
            active_page="operations",
            items=items,
            stores=db.STORES,
            transfers=transfers,
            temp_logs=temp_logs,
            alerts=alerts,
        )

    @app.post("/transfers/request")
    def request_transfer():
        try:
            med_id = int(request.form.get("medicine_id", "0"))
            db.create_transfer_request(
                db_path,
                medicine_id=med_id,
                to_store=request.form.get("to_store", ""),
                quantity=request.form.get("quantity", ""),
                reason=request.form.get("reason", "Near-expiry balancing"),
            )
            flash("Store transfer request submitted.", "success")
        except (ValueError, db.PharmacyValidationError) as error:
            flash(str(error), "error")
            return redirect(url_for("operations")), 400
        return redirect(url_for("operations"))

    @app.post("/transfers/<int:transfer_id>/approve")
    def approve_transfer(transfer_id: int):
        try:
            db.approve_transfer(db_path, transfer_id)
            flash("Transfer approved and store quantities updated.", "success")
        except db.PharmacyValidationError as error:
            flash(str(error), "error")
            return redirect(url_for("operations")), 400
        return redirect(url_for("operations"))

    @app.post("/temperature/log")
    def log_temp():
        try:
            result = db.log_temperature(
                db_path,
                store_name=request.form.get("store_name", ""),
                fridge_name=request.form.get("fridge_name", ""),
                temperature_c=request.form.get("temperature_c", ""),
            )
            if result["is_alert"]:
                flash(
                    f"ALERT: {result['temperature_c']}°C is outside 2–8°C! Mock WhatsApp alert logged.",
                    "error",
                )
            else:
                flash(f"Temperature {result['temperature_c']}°C recorded (within 2–8°C).", "success")
        except db.PharmacyValidationError as error:
            flash(str(error), "error")
            return redirect(url_for("operations")), 400
        return redirect(url_for("operations"))

    @app.post("/alerts/mock-whatsapp")
    def trigger_mock_whatsapp():
        msg = db.send_mock_expiry_whatsapp_alert(db_path)
        flash(f"Simulated WhatsApp notification created: {msg}", "success")
        return redirect(url_for("dashboard"))

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5032, debug=False)
