"""Automated pytest suite for Pharmacy Expiry Management System (TASK-32)."""

from datetime import date, timedelta
import sys
from pathlib import Path
import pytest

APP_DIR = Path(__file__).resolve().parent.parent / "app"
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from app import create_app  # noqa: E402
import db  # noqa: E402


@pytest.fixture()
def client(tmp_path):
    db_file = str(tmp_path / "pharmacy_test.db")
    flask_app = create_app(
        {
            "TESTING": True,
            "DATABASE_PATH": db_file,
            "SEED_DATA": True,
        }
    )
    with flask_app.test_client() as c:
        yield c, db_file


def test_all_three_screens_render_successfully(client):
    c, _ = client
    assert c.get("/").status_code == 200
    assert c.get("/inventory").status_code == 200
    assert c.get("/operations").status_code == 200


def test_add_batch_validation_and_duplicate_rejection(client):
    c, db_file = client
    future_date = (date.today() + timedelta(days=15)).isoformat()

    bad_empty = c.post(
        "/inventory/add",
        data={
            "store_name": "Store 1 - RS Puram",
            "medicine_name": "   ",
            "batch_no": "NEW-01",
            "quantity": "10",
            "reorder_level": "5",
            "unit_price_inr": "20",
            "expiry_date": future_date,
        },
    )
    assert bad_empty.status_code == 400

    ok_res = c.post(
        "/inventory/add",
        data={
            "store_name": "Store 1 - RS Puram",
            "medicine_name": "Metformin 500mg",
            "batch_no": "MET-999",
            "quantity": "50",
            "reorder_level": "15",
            "unit_price_inr": "12.5",
            "expiry_date": future_date,
        },
        follow_redirects=True,
    )
    assert ok_res.status_code == 200
    assert b"Metformin 500mg" in ok_res.data

    with pytest.raises(db.PharmacyValidationError, match="already exists"):
        db.add_inventory_item(
            db_file,
            "Store 1 - RS Puram",
            "Metformin 500mg",
            "MET-999",
            50,
            15,
            12.5,
            future_date,
        )


def test_store_transfer_and_temperature_alerts(client):
    c, db_file = client
    items = db.list_inventory(db_file)
    src = items[0]
    dest_store = "Store 5 - Singanallur" if src["store_name"] != "Store 5 - Singanallur" else "Store 1 - RS Puram"

    tr_id = db.create_transfer_request(db_file, src["id"], dest_store, 5)
    db.approve_transfer(db_file, tr_id)
    updated_src = [i for i in db.list_inventory(db_file) if i["id"] == src["id"]][0]
    assert updated_src["quantity"] == src["quantity"] - 5

    alert_res = db.log_temperature(db_file, "Store 3 - Peelamedu", "Fridge-X", 10.5)
    assert alert_res["is_alert"] is True
    normal_res = db.log_temperature(db_file, "Store 3 - Peelamedu", "Fridge-X", 4.5)
    assert normal_res["is_alert"] is False


def test_csv_import_and_export(client):
    c, db_file = client
    csv_path = Path(__file__).resolve().parent.parent / "data" / "sample_inventory.csv"
    inserted, errors = db.import_inventory_csv(db_file, csv_path.read_text(encoding="utf-8"))
    assert inserted == 5
    assert errors == []

    export_res = c.get("/inventory/export-csv")
    assert export_res.status_code == 200
    assert b"AMX-104" in export_res.data
