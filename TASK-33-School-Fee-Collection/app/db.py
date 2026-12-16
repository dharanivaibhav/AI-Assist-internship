"""SQLite database and business logic for School Fee Collection Portal (TASK-33)."""

from contextlib import closing
import csv
from datetime import datetime
import io
import sqlite3
from typing import Any, Dict, List, Optional, Tuple
from urllib.parse import quote


class FeeValidationError(ValueError):
    """Raised when student fee, consent, notice, or CSV input is invalid."""


def init_db(db_path: str, seed_sample_data: bool = True) -> None:
    """Create minimal DPDP-aligned fee, notice, and notification tables."""
    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            conn.execute("PRAGMA foreign_keys = ON;")
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS student_fees (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    admission_no TEXT NOT NULL UNIQUE,
                    student_name TEXT NOT NULL,
                    class_grade TEXT NOT NULL,
                    parent_name TEXT NOT NULL,
                    parent_contact TEXT NOT NULL,
                    parental_consent INTEGER NOT NULL DEFAULT 0,
                    term_name TEXT NOT NULL,
                    fee_amount_inr REAL NOT NULL,
                    due_date TEXT NOT NULL,
                    status TEXT NOT NULL DEFAULT 'Pending',
                    receipt_no TEXT NOT NULL DEFAULT '',
                    paid_at TEXT NOT NULL DEFAULT ''
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS notices (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    message TEXT NOT NULL,
                    published_at TEXT NOT NULL
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS parent_notifications (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    admission_no TEXT NOT NULL,
                    parent_contact TEXT NOT NULL,
                    channel TEXT NOT NULL,
                    message_text TEXT NOT NULL,
                    sent_at TEXT NOT NULL
                )
                """
            )

            if seed_sample_data:
                if conn.execute("SELECT COUNT(*) FROM student_fees").fetchone()[0] == 0:
                    _seed_data(conn)


def _seed_data(conn: sqlite3.Connection) -> None:
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    sample_fees = [
        ("CBSE-1001", "Ananya Rao", "Class 7A", "Ramesh Rao", "+91-90000-00101", 1, "Term 2", 12000.0, "2026-12-10", "Pending", "", ""),
        ("CBSE-1002", "Vikram Das", "Class 9B", "Sunita Das", "+91-90000-00102", 1, "Term 2", 13500.0, "2026-12-10", "Paid", "RCPT-2026-1002", "2026-12-08 10:15"),
        ("CBSE-1003", "Priya Nair", "Class 5C", "Mohan Nair", "+91-90000-00103", 1, "Term 2", 10500.0, "2026-12-22", "Pending", "", ""),
    ]
    conn.executemany(
        """
        INSERT INTO student_fees (
            admission_no, student_name, class_grade, parent_name, parent_contact,
            parental_consent, term_name, fee_amount_inr, due_date, status, receipt_no, paid_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        sample_fees,
    )
    conn.execute(
        "INSERT INTO notices (title, message, published_at) VALUES (?, ?, ?)",
        (
            "Term 2 Fee Reminder",
            "Parents may pay Term 2 fees using the mobile-friendly UPI demo link and download an instant receipt.",
            now_str,
        ),
    )
    conn.execute(
        """
        INSERT INTO parent_notifications (admission_no, parent_contact, channel, message_text, sent_at)
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            "CBSE-1001",
            "+91-90000-00101",
            "SMS/Basic-Phone Demo",
            "[SIMULATED NOTICE] Term 2 fee of Rs.12000 for Ananya Rao (CBSE-1001) is pending.",
            now_str,
        ),
    )


def build_demo_upi_link(fee_record: Dict[str, Any]) -> str:
    """Build a safe demonstration-only UPI intent URI (never processes real money)."""
    note = quote(f"{fee_record['term_name']} Fee {fee_record['admission_no']}")
    amount = f"{float(fee_record['fee_amount_inr']):.2f}"
    return (
        f"upi://pay?pa=cbse-school-demo@upi&pn=CBSE%20School%20Demo"
        f"&am={amount}&cu=INR&tn={note}&tr=DEMO-{fee_record['admission_no']}"
    )


def add_student_fee(
    db_path: str,
    admission_no: str,
    student_name: str,
    class_grade: str,
    parent_name: str,
    parent_contact: str,
    parental_consent: bool,
    term_name: str,
    fee_amount_inr: Any,
    due_date: str,
    status: str = "Pending",
) -> int:
    """Validate DPDP consent and minimal fields, then insert a student fee record."""
    if not parental_consent:
        raise FeeValidationError(
            "Parental consent is required under DPDP data protection rules before storing student records."
        )
    for val, label in (
        (admission_no, "Admission number"),
        (student_name, "Student name"),
        (class_grade, "Class/Grade"),
        (parent_name, "Parent name"),
        (parent_contact, "Parent contact"),
        (term_name, "Term name"),
    ):
        if not isinstance(val, str) or not val.strip():
            raise FeeValidationError(f"{label} cannot be empty.")

    try:
        amount = float(fee_amount_inr)
    except (TypeError, ValueError) as error:
        raise FeeValidationError("Fee amount must be numeric.") from error
    if amount <= 0:
        raise FeeValidationError("Fee amount must be greater than zero.")

    try:
        datetime.strptime(due_date.strip(), "%Y-%m-%d")
    except (AttributeError, ValueError) as error:
        raise FeeValidationError("Due date must follow YYYY-MM-DD format.") from error

    norm_status = "Paid" if str(status).strip().lower() == "paid" else "Pending"
    rcpt = f"RCPT-2026-{admission_no.strip().upper()}" if norm_status == "Paid" else ""
    paid_at = datetime.now().strftime("%Y-%m-%d %H:%M") if norm_status == "Paid" else ""

    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            dup = conn.execute(
                "SELECT id FROM student_fees WHERE LOWER(admission_no) = LOWER(?)",
                (admission_no.strip(),),
            ).fetchone()
            if dup is not None:
                raise FeeValidationError(
                    f"Admission number '{admission_no.strip()}' already exists."
                )
            cursor = conn.execute(
                """
                INSERT INTO student_fees (
                    admission_no, student_name, class_grade, parent_name, parent_contact,
                    parental_consent, term_name, fee_amount_inr, due_date, status, receipt_no, paid_at
                ) VALUES (?, ?, ?, ?, ?, 1, ?, ?, ?, ?, ?, ?)
                """,
                (
                    admission_no.strip().upper(),
                    student_name.strip(),
                    class_grade.strip(),
                    parent_name.strip(),
                    parent_contact.strip(),
                    term_name.strip(),
                    round(amount, 2),
                    due_date.strip(),
                    norm_status,
                    rcpt,
                    paid_at,
                ),
            )
            return int(cursor.lastrowid)


def list_student_fees(
    db_path: str,
    status_filter: str = "all",
    search_query: str = "",
) -> List[Dict[str, Any]]:
    """List student fee records filtered by status and search query."""
    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("SELECT * FROM student_fees ORDER BY status DESC, id ASC").fetchall()

    q = (search_query or "").strip().lower()
    results = []
    for row in rows:
        item = dict(row)
        item["parental_consent"] = bool(item["parental_consent"])
        if status_filter != "all" and item["status"].lower() != status_filter.lower():
            continue
        if (
            q
            and q not in item["student_name"].lower()
            and q not in item["admission_no"].lower()
            and q not in item["class_grade"].lower()
        ):
            continue
        item["upi_demo_link"] = build_demo_upi_link(item)
        results.append(item)
    return results


def get_student_fee(db_path: str, fee_id: int) -> Optional[Dict[str, Any]]:
    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        row = conn.execute("SELECT * FROM student_fees WHERE id = ?", (fee_id,)).fetchone()
    if row is None:
        return None
    item = dict(row)
    item["parental_consent"] = bool(item["parental_consent"])
    item["upi_demo_link"] = build_demo_upi_link(item)
    return item


def simulate_upi_payment(db_path: str, fee_id: int) -> Dict[str, Any]:
    """Simulate a successful UPI payment and generate a receipt number."""
    record = get_student_fee(db_path, fee_id)
    if record is None:
        raise FeeValidationError("Student fee record not found.")
    if record["status"] == "Paid":
        return record

    receipt_no = f"RCPT-{datetime.now().strftime('%Y%m%d')}-{fee_id:04d}"
    paid_at = datetime.now().strftime("%Y-%m-%d %H:%M")

    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            conn.execute(
                "UPDATE student_fees SET status = 'Paid', receipt_no = ?, paid_at = ? WHERE id = ?",
                (receipt_no, paid_at, fee_id),
            )
            conn.execute(
                """
                INSERT INTO parent_notifications (admission_no, parent_contact, channel, message_text, sent_at)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    record["admission_no"],
                    record["parent_contact"],
                    "SMS/Basic-Phone Demo",
                    f"[SIMULATED RECEIPT] Payment of Rs.{record['fee_amount_inr']:.0f} received for {record['student_name']}. Receipt: {receipt_no}.",
                    paid_at,
                ),
            )
    return get_student_fee(db_path, fee_id)  # type: ignore[return-value]


def publish_notice(db_path: str, title: str, message: str) -> int:
    if not isinstance(title, str) or not title.strip() or not isinstance(message, str) or not message.strip():
        raise FeeValidationError("Notice title and message cannot be empty.")
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            cursor = conn.execute(
                "INSERT INTO notices (title, message, published_at) VALUES (?, ?, ?)",
                (title.strip(), message.strip(), now_str),
            )
            return int(cursor.lastrowid)


def send_same_day_pending_reminders(db_path: str) -> int:
    """Create simulated same-day reminder notifications for all pending fee records."""
    pending = list_student_fees(db_path, status_filter="Pending")
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            for item in pending:
                msg = (
                    f"[SIMULATED SAME-DAY REMINDER] Dear {item['parent_name']}, {item['term_name']} fee "
                    f"Rs.{item['fee_amount_inr']:.0f} for {item['student_name']} ({item['admission_no']}) is pending."
                )
                conn.execute(
                    """
                    INSERT INTO parent_notifications (admission_no, parent_contact, channel, message_text, sent_at)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (item["admission_no"], item["parent_contact"], "SMS/Basic-Phone Demo", msg, now_str),
                )
    return len(pending)


def list_notices(db_path: str) -> List[Dict[str, Any]]:
    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        return [dict(r) for r in conn.execute("SELECT * FROM notices ORDER BY id DESC").fetchall()]


def list_notifications(db_path: str) -> List[Dict[str, Any]]:
    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        return [
            dict(r)
            for r in conn.execute("SELECT * FROM parent_notifications ORDER BY id DESC LIMIT 12").fetchall()
        ]


def import_fees_csv(db_path: str, csv_text: str) -> Tuple[int, List[str]]:
    reader = csv.DictReader(io.StringIO(csv_text))
    required = {
        "admission_no",
        "student_name",
        "class_grade",
        "parent_name",
        "parent_contact",
        "parental_consent",
        "term_name",
        "fee_amount_inr",
        "due_date",
    }
    if not reader.fieldnames or not required.issubset(set(reader.fieldnames)):
        raise FeeValidationError("CSV missing required student fee columns.")

    inserted = 0
    errors: List[str] = []
    for idx, row in enumerate(reader, start=2):
        try:
            consent = str(row.get("parental_consent", "0")).strip().lower() in ("1", "true", "yes")
            add_student_fee(
                db_path,
                admission_no=row.get("admission_no", ""),
                student_name=row.get("student_name", ""),
                class_grade=row.get("class_grade", ""),
                parent_name=row.get("parent_name", ""),
                parent_contact=row.get("parent_contact", ""),
                parental_consent=consent,
                term_name=row.get("term_name", ""),
                fee_amount_inr=row.get("fee_amount_inr", ""),
                due_date=row.get("due_date", ""),
                status=row.get("status", "Pending"),
            )
            inserted += 1
        except FeeValidationError as error:
            errors.append(f"Row {idx}: {error}")
    return inserted, errors


def export_fees_csv(db_path: str) -> str:
    items = list_student_fees(db_path)
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(
        ["admission_no", "student_name", "class_grade", "term_name", "fee_amount_inr", "due_date", "status", "receipt_no", "paid_at"]
    )
    for item in items:
        writer.writerow(
            [
                item["admission_no"],
                item["student_name"],
                item["class_grade"],
                item["term_name"],
                item["fee_amount_inr"],
                item["due_date"],
                item["status"],
                item["receipt_no"],
                item["paid_at"],
            ]
        )
    return out.getvalue()


def get_admin_summary(db_path: str) -> Dict[str, Any]:
    items = list_student_fees(db_path)
    paid = [i for i in items if i["status"] == "Paid"]
    pending = [i for i in items if i["status"] != "Paid"]
    total_count = len(items)
    pending_pct = round((len(pending) / total_count) * 100, 1) if total_count > 0 else 0.0
    return {
        "total_students": total_count,
        "paid_count": len(paid),
        "pending_count": len(pending),
        "pending_pct": pending_pct,
        "collected_inr": round(sum(i["fee_amount_inr"] for i in paid), 2),
        "pending_inr": round(sum(i["fee_amount_inr"] for i in pending), 2),
    }
