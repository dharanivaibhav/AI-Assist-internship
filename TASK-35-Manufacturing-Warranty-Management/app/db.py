"""SQLite database and failure trend analysis for Warranty Claims (TASK-35)."""

from contextlib import closing
import csv
from datetime import datetime
import io
import sqlite3
from typing import Any, Dict, List

VALID_STATUSES = ("Submitted", "Under Review", "Approved", "Replaced", "Rejected")
PRODUCT_MODELS = ("AgriFlow 5HP", "DeepLift 7.5HP", "AquaJet 3HP")


class WarrantyValidationError(ValueError):
    """Raised when dealer or warranty claim input fails validation."""


def init_db(db_path: str, seed_sample_data: bool = True) -> None:
    """Create dealers and warranty_claims tables."""
    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            conn.execute("PRAGMA foreign_keys = ON;")
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS dealers (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    dealer_code TEXT NOT NULL UNIQUE,
                    dealer_name TEXT NOT NULL,
                    city TEXT NOT NULL,
                    contact_phone TEXT NOT NULL
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS warranty_claims (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    serial_number TEXT NOT NULL UNIQUE,
                    dealer_id INTEGER NOT NULL,
                    customer_name TEXT NOT NULL,
                    product_model TEXT NOT NULL,
                    location TEXT NOT NULL,
                    purchase_date TEXT NOT NULL,
                    failure_date TEXT NOT NULL,
                    months_in_field REAL NOT NULL,
                    failure_description TEXT NOT NULL,
                    photo_filename TEXT NOT NULL DEFAULT '',
                    status TEXT NOT NULL DEFAULT 'Submitted',
                    estimated_cost_inr REAL NOT NULL DEFAULT 12000.0,
                    created_at TEXT NOT NULL,
                    FOREIGN KEY (dealer_id) REFERENCES dealers (id) ON DELETE CASCADE
                )
                """
            )
            if seed_sample_data and conn.execute("SELECT COUNT(*) FROM dealers").fetchone()[0] == 0:
                _seed_data(conn)


def _seed_data(conn: sqlite3.Connection) -> None:
    dealers = [
        ("CBE-D01", "Kongu Pump & Motors (Demo)", "Coimbatore", "+91-90000-00301"),
        ("CBE-D02", "Erode Agro Pumps (Demo)", "Erode", "+91-90000-00302"),
        ("CBE-D03", "Pollachi Farm Equipments (Demo)", "Pollachi", "+91-90000-00303"),
    ]
    conn.executemany(
        "INSERT INTO dealers (dealer_code, dealer_name, city, contact_phone) VALUES (?, ?, ?, ?)",
        dealers,
    )

    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    claims = [
        ("CBE-PUMP-001", 1, "Bharath Farms", "AgriFlow 5HP", "Coimbatore", "2026-01-10", "2026-10-05", 8.8, "Impeller housing crack along mounting rib", "", "Under Review", 15000.0, now_str),
        ("CBE-PUMP-002", 2, "Velan Irrigation", "AgriFlow 5HP", "Erode", "2026-01-22", "2026-11-12", 9.7, "Impeller casing crack after 9 months irrigation", "", "Approved", 16500.0, now_str),
        ("CBE-PUMP-003", 3, "Nila Coconut Farm", "DeepLift 7.5HP", "Pollachi", "2026-02-14", "2026-11-28", 9.4, "Housing hairline fracture near discharge port", "", "Submitted", 18000.0, now_str),
        ("CBE-PUMP-004", 1, "Sri Murugan Borewells", "AquaJet 3HP", "Coimbatore", "2026-03-01", "2026-12-02", 9.1, "Minor flange crack after continuous farm duty", "", "Replaced", 11000.0, now_str),
    ]
    conn.executemany(
        """
        INSERT INTO warranty_claims (
            serial_number, dealer_id, customer_name, product_model, location,
            purchase_date, failure_date, months_in_field, failure_description,
            photo_filename, status, estimated_cost_inr, created_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        claims,
    )


def register_dealer(
    db_path: str,
    dealer_code: str,
    dealer_name: str,
    city: str,
    contact_phone: str,
) -> int:
    """Register a new pump dealer."""
    for val, label in (
        (dealer_code, "Dealer code"),
        (dealer_name, "Dealer name"),
        (city, "City"),
        (contact_phone, "Contact phone"),
    ):
        if not isinstance(val, str) or not val.strip():
            raise WarrantyValidationError(f"{label} cannot be empty.")

    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            dup = conn.execute(
                "SELECT id FROM dealers WHERE LOWER(dealer_code) = LOWER(?)",
                (dealer_code.strip(),),
            ).fetchone()
            if dup is not None:
                raise WarrantyValidationError(f"Dealer code '{dealer_code.strip()}' already exists.")
            cursor = conn.execute(
                "INSERT INTO dealers (dealer_code, dealer_name, city, contact_phone) VALUES (?, ?, ?, ?)",
                (dealer_code.strip().upper(), dealer_name.strip(), city.strip(), contact_phone.strip()),
            )
            return int(cursor.lastrowid)


def list_dealers(db_path: str) -> List[Dict[str, Any]]:
    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        return [dict(r) for r in conn.execute("SELECT * FROM dealers ORDER BY id ASC").fetchall()]


def submit_warranty_claim(
    db_path: str,
    serial_number: str,
    dealer_id: int,
    customer_name: str,
    product_model: str,
    location: str,
    purchase_date: str,
    failure_date: str,
    failure_description: str,
    photo_filename: str = "",
    estimated_cost_inr: Any = 15000.0,
) -> int:
    """Validate dates, serial uniqueness, and record a warranty claim."""
    for val, label in (
        (serial_number, "Product serial number"),
        (customer_name, "Customer name"),
        (product_model, "Product model"),
        (location, "Location"),
        (failure_description, "Failure description"),
    ):
        if not isinstance(val, str) or not val.strip():
            raise WarrantyValidationError(f"{label} cannot be empty.")

    try:
        p_date = datetime.strptime(purchase_date.strip(), "%Y-%m-%d").date()
        f_date = datetime.strptime(failure_date.strip(), "%Y-%m-%d").date()
    except (AttributeError, ValueError) as error:
        raise WarrantyValidationError("Purchase and failure dates must use YYYY-MM-DD format.") from error

    if f_date < p_date:
        raise WarrantyValidationError("Failure date cannot be earlier than purchase date.")

    months_in_field = round((f_date - p_date).days / 30.4375, 1)

    try:
        cost_val = float(estimated_cost_inr)
    except (TypeError, ValueError) as error:
        raise WarrantyValidationError("Estimated claim cost must be numeric.") from error
    if cost_val <= 0:
        raise WarrantyValidationError("Estimated claim cost must be greater than zero.")

    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")

    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            dealer = conn.execute("SELECT id FROM dealers WHERE id = ?", (dealer_id,)).fetchone()
            if dealer is None:
                raise WarrantyValidationError("Selected dealer does not exist.")
            dup = conn.execute(
                "SELECT id FROM warranty_claims WHERE LOWER(serial_number) = LOWER(?)",
                (serial_number.strip(),),
            ).fetchone()
            if dup is not None:
                raise WarrantyValidationError(
                    f"Warranty claim for serial number '{serial_number.strip()}' already exists."
                )

            cursor = conn.execute(
                """
                INSERT INTO warranty_claims (
                    serial_number, dealer_id, customer_name, product_model, location,
                    purchase_date, failure_date, months_in_field, failure_description,
                    photo_filename, status, estimated_cost_inr, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'Submitted', ?, ?)
                """,
                (
                    serial_number.strip().upper(),
                    dealer_id,
                    customer_name.strip(),
                    product_model.strip(),
                    location.strip(),
                    purchase_date.strip(),
                    failure_date.strip(),
                    months_in_field,
                    failure_description.strip(),
                    photo_filename,
                    round(cost_val, 2),
                    now_str,
                ),
            )
            return int(cursor.lastrowid)


def list_claims(
    db_path: str,
    status_filter: str = "all",
    search_query: str = "",
) -> List[Dict[str, Any]]:
    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            """
            SELECT c.*, d.dealer_code, d.dealer_name
            FROM warranty_claims c
            INNER JOIN dealers d ON c.dealer_id = d.id
            ORDER BY c.id DESC
            """
        ).fetchall()

    q = (search_query or "").strip().lower()
    results = []
    for row in rows:
        item = dict(row)
        if status_filter != "all" and item["status"].lower() != status_filter.lower():
            continue
        if (
            q
            and q not in item["serial_number"].lower()
            and q not in item["product_model"].lower()
            and q not in item["location"].lower()
            and q not in item["customer_name"].lower()
        ):
            continue
        results.append(item)
    return results


def update_claim_status(db_path: str, claim_id: int, new_status: str) -> None:
    if new_status not in VALID_STATUSES:
        raise WarrantyValidationError("Invalid claim status.")
    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            cursor = conn.execute(
                "UPDATE warranty_claims SET status = ? WHERE id = ?",
                (new_status, claim_id),
            )
            if cursor.rowcount == 0:
                raise WarrantyValidationError("Warranty claim not found.")


def get_failure_analytics(db_path: str) -> Dict[str, Any]:
    """Compute failure trends by model, location, and failure month (non-engineering tracking)."""
    claims = list_claims(db_path)

    by_model: Dict[str, int] = {}
    by_location: Dict[str, int] = {}
    by_month: Dict[str, int] = {}
    total_cost = 0.0

    for c in claims:
        model = str(c["product_model"])
        loc = str(c["location"])
        month = str(c["failure_date"])[:7]
        by_model[model] = by_model.get(model, 0) + 1
        by_location[loc] = by_location.get(loc, 0) + 1
        by_month[month] = by_month.get(month, 0) + 1
        total_cost += float(c["estimated_cost_inr"])

    avg_months = (
        round(sum(float(c["months_in_field"]) for c in claims) / len(claims), 1)
        if claims
        else 0.0
    )

    return {
        "total_claims": len(claims),
        "total_cost_inr": round(total_cost, 2),
        "avg_months_to_fail": avg_months,
        "by_model": sorted(by_model.items(), key=lambda x: x[1], reverse=True),
        "by_location": sorted(by_location.items(), key=lambda x: x[1], reverse=True),
        "by_month": sorted(by_month.items()),
    }


def export_claims_csv(db_path: str) -> str:
    claims = list_claims(db_path)
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(
        [
            "serial_number",
            "dealer_code",
            "dealer_name",
            "customer_name",
            "product_model",
            "location",
            "purchase_date",
            "failure_date",
            "months_in_field",
            "status",
            "estimated_cost_inr",
            "failure_description",
        ]
    )
    for c in claims:
        writer.writerow(
            [
                c["serial_number"],
                c["dealer_code"],
                c["dealer_name"],
                c["customer_name"],
                c["product_model"],
                c["location"],
                c["purchase_date"],
                c["failure_date"],
                c["months_in_field"],
                c["status"],
                c["estimated_cost_inr"],
                c["failure_description"],
            ]
        )
    return out.getvalue()
