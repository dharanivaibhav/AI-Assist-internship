"""Automated pytest suite for Manufacturing Warranty Claim Management (TASK-35)."""

import io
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
    db_file = str(tmp_path / "warranty_test.db")
    uploads_dir = str(tmp_path / "uploads")
    flask_app = create_app(
        {
            "TESTING": True,
            "DATABASE_PATH": db_file,
            "UPLOAD_FOLDER": uploads_dir,
            "SEED_DATA": True,
        }
    )
    with flask_app.test_client() as c:
        yield c, db_file, uploads_dir


def test_all_three_screens_render_with_disclaimer(client):
    c, _, _ = client
    assert c.get("/").status_code == 200
    assert c.get("/claims").status_code == 200
    factory_res = c.get("/factory")
    assert factory_res.status_code == 200
    assert b"does <strong>not</strong> perform FEA/CFD" in factory_res.data


def test_submit_claim_with_photo_and_reject_duplicate_or_invalid_dates(client):
    c, db_file, uploads_dir = client

    bad_date_order = c.post(
        "/claims/submit",
        data={
            "serial_number": "CBE-NEW-01",
            "dealer_id": "1",
            "customer_name": "Farm One",
            "product_model": "AgriFlow 5HP",
            "location": "Coimbatore",
            "purchase_date": "2026-10-10",
            "failure_date": "2026-09-01",
            "failure_description": "Crack near housing",
        },
    )
    assert bad_date_order.status_code == 400

    ok_submit = c.post(
        "/claims/submit",
        data={
            "serial_number": "CBE-NEW-02",
            "dealer_id": "1",
            "customer_name": "Farm Two",
            "product_model": "AgriFlow 5HP",
            "location": "Coimbatore",
            "purchase_date": "2026-01-10",
            "failure_date": "2026-10-10",
            "failure_description": "Impeller casing crack",
            "estimated_cost_inr": "14000",
            "damage_photo": (io.BytesIO(b"fake-png-bytes"), "crack.png"),
        },
        content_type="multipart/form-data",
        follow_redirects=True,
    )
    assert ok_submit.status_code == 200
    assert b"CBE-NEW-02" in ok_submit.data
    assert Path(uploads_dir, "CBE-NEW-02_crack.png").exists()

    with pytest.raises(db.WarrantyValidationError, match="already exists"):
        db.submit_warranty_claim(
            db_file, "CBE-NEW-02", 1, "Farm Two", "AgriFlow 5HP", "Coimbatore", "2026-01-10", "2026-10-10", "Dup"
        )


def test_status_update_analytics_and_csv_export(client):
    c, db_file, _ = client
    claims = db.list_claims(db_file)
    target_id = claims[0]["id"]

    c.post(f"/claims/{target_id}/status", data={"status": "Approved"}, follow_redirects=True)
    updated = [item for item in db.list_claims(db_file) if item["id"] == target_id][0]
    assert updated["status"] == "Approved"

    analytics = db.get_failure_analytics(db_file)
    assert analytics["total_claims"] == 4
    assert len(analytics["by_model"]) >= 1
    assert len(analytics["by_location"]) >= 1
    assert len(analytics["by_month"]) >= 1

    csv_res = c.get("/factory/export-csv")
    assert csv_res.status_code == 200
    assert b"CBE-PUMP-001" in csv_res.data
