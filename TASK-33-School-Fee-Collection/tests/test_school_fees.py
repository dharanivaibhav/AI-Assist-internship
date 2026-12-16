"""Automated pytest suite for School Fee Collection Portal (TASK-33)."""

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
    db_file = str(tmp_path / "school_test.db")
    flask_app = create_app({"TESTING": True, "DATABASE_PATH": db_file, "SEED_DATA": True})
    with flask_app.test_client() as c:
        yield c, db_file


def test_all_three_screens_render(client):
    c, _ = client
    assert c.get("/").status_code == 200
    assert c.get("/pay/1").status_code == 200
    assert c.get("/admin").status_code == 200


def test_dpdp_parental_consent_required_and_duplicate_rejected(client):
    c, db_file = client
    no_consent = c.post(
        "/admin/add-student",
        data={
            "admission_no": "CBSE-9001",
            "student_name": "Kiran Raj",
            "class_grade": "Class 6A",
            "parent_name": "Rajesh",
            "parent_contact": "+91-90000-00901",
            "term_name": "Term 2",
            "fee_amount_inr": "11500",
            "due_date": "2026-12-25",
        },
    )
    assert no_consent.status_code == 400

    ok_add = c.post(
        "/admin/add-student",
        data={
            "admission_no": "CBSE-9001",
            "student_name": "Kiran Raj",
            "class_grade": "Class 6A",
            "parent_name": "Rajesh",
            "parent_contact": "+91-90000-00901",
            "parental_consent": "on",
            "term_name": "Term 2",
            "fee_amount_inr": "11500",
            "due_date": "2026-12-25",
        },
        follow_redirects=True,
    )
    assert ok_add.status_code == 200
    assert b"CBSE-9001" in ok_add.data

    with pytest.raises(db.FeeValidationError, match="already exists"):
        db.add_student_fee(
            db_file, "CBSE-9001", "Kiran Raj", "Class 6A", "Rajesh", "+91-90000-00901", True, "Term 2", 11500, "2026-12-25"
        )


def test_simulated_upi_payment_generates_receipt_and_notice(client):
    c, db_file = client
    pending_before = db.list_student_fees(db_file, status_filter="Pending")
    target = pending_before[0]

    pay_res = c.post(f"/pay/{target['id']}/simulate", follow_redirects=True)
    assert pay_res.status_code == 200
    assert b"Official Demo Fee Receipt" in pay_res.data
    assert db.get_student_fee(db_file, target["id"])["status"] == "Paid"


def test_csv_import_export_and_same_day_reminders(client):
    c, db_file = client
    csv_path = Path(__file__).resolve().parent.parent / "data" / "sample_students.csv"
    inserted, errors = db.import_fees_csv(db_file, csv_path.read_text(encoding="utf-8"))
    assert inserted == 3
    assert errors == []

    rem_res = c.post("/admin/remind-all", follow_redirects=True)
    assert rem_res.status_code == 200

    exp_res = c.get("/admin/export-csv")
    assert exp_res.status_code == 200
    assert b"CBSE-1004" in exp_res.data
