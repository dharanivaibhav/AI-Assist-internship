"""Automated pytest suite for College Placement Management Portal (TASK-34)."""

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
    db_file = str(tmp_path / "placement_test.db")
    flask_app = create_app({"TESTING": True, "DATABASE_PATH": db_file, "SEED_DATA": True})
    with flask_app.test_client() as c:
        yield c, db_file


def test_all_three_screens_render(client):
    c, _ = client
    assert c.get("/").status_code == 200
    assert c.get("/drives").status_code == 200
    assert c.get("/admin").status_code == 200


def test_shortlisting_logic_and_ineligibility_reasons(client):
    _, db_file = client
    result = db.shortlist_for_drive(db_file, 1)
    eligible_rolls = {s["roll_no"] for s in result["eligible"]}
    ineligible_map = {s["roll_no"]: " | ".join(s["reasons"]) for s in result["ineligible"]}

    # Aarav (8.4, 0, Python+SQL, verified) and Diya (8.9, 0, Python+SQL, verified)
    assert eligible_rolls == {"23CS101", "23IT106"}
    # Meera missing SQL; Rohan CGPA 6.5 < 7.0; Ananya 1 active arrear; Kabir pending verification
    assert "Missing skill(s): SQL" in ineligible_map["23CS102"]
    assert "CGPA 6.5 < 7.0" in ineligible_map["23IT103"]
    assert "1 active arrear(s)" in ineligible_map["23EC104"]
    assert "pending staff verification" in ineligible_map["23CS105"]


def test_student_academic_edit_resets_verification_until_staff_approves(client):
    c, db_file = client
    student = [s for s in db.list_students(db_file) if s["roll_no"] == "23CS101"][0]
    assert student["academic_verified"] is True

    upd = c.post(
        f"/students/{student['id']}/update",
        data={
            "name": "Aarav Patel",
            "department": "CSE",
            "cgpa": "8.7",
            "arrears": "0",
            "skills": "Python, SQL, Flask",
            "github_url": "https://github.com/demo/aarav",
        },
        follow_redirects=True,
    )
    assert upd.status_code == 200
    assert db.get_student(db_file, student["id"])["academic_verified"] is False

    c.post(f"/admin/verify/{student['id']}", data={"verified": "1"})
    assert db.get_student(db_file, student["id"])["academic_verified"] is True


def test_invalid_inputs_and_attendance_tracking(client):
    c, db_file = client
    bad_cgpa = c.post(
        "/students/register",
        data={"roll_no": "23CS999", "name": "Bad CGPA", "department": "CSE", "cgpa": "12.5", "arrears": "0"},
    )
    assert bad_cgpa.status_code == 400

    c.post("/drives/1/attendance/6", data={"attended": "1"})
    shortlist = db.shortlist_for_drive(db_file, 1)
    diya = [s for s in shortlist["eligible"] if s["roll_no"] == "23IT106"][0]
    assert diya["attended"] is True
