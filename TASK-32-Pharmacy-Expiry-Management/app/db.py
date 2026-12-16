"""SQLite database and domain logic for Pharmacy Expiry Management (TASK-32)."""

from contextlib import closing
import csv
from datetime import date, datetime, timedelta
import io
import sqlite3
from typing import Any, Dict, List, Optional, Tuple

STORES = (
    "Store 1 - RS Puram",
    "Store 2 - Gandhipuram",
    "Store 3 - Peelamedu",
    "Store 4 - Saibaba Colony",
    "Store 5 - Singanallur",
)

TEMP_MIN_C = 2.0
TEMP_MAX_C = 8.0


class PharmacyValidationError(ValueError):
    """Raised when inventory, transfer, CSV, or temperature input is invalid."""


def init_db(db_path: str, seed_sample_data: bool = True) -> None:
    """Initialize SQLite tables and optionally seed realistic sample records."""
    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            conn.execute("PRAGMA foreign_keys = ON;")
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS inventory (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    store_name TEXT NOT NULL,
                    medicine_name TEXT NOT NULL,
                    batch_no TEXT NOT NULL,
                    quantity INTEGER NOT NULL,
                    reorder_level INTEGER NOT NULL DEFAULT 15,
                    unit_price_inr REAL NOT NULL,
                    expiry_date TEXT NOT NULL,
                    cold_chain INTEGER NOT NULL DEFAULT 0,
                    UNIQUE(store_name, batch_no)
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS transfers (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    medicine_id INTEGER NOT NULL,
                    from_store TEXT NOT NULL,
                    to_store TEXT NOT NULL,
                    quantity INTEGER NOT NULL,
                    status TEXT NOT NULL DEFAULT 'Pending',
                    reason TEXT NOT NULL DEFAULT 'Near-expiry balancing',
                    created_at TEXT NOT NULL,
                    FOREIGN KEY (medicine_id) REFERENCES inventory (id) ON DELETE CASCADE
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS temperature_logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    store_name TEXT NOT NULL,
                    fridge_name TEXT NOT NULL,
                    temperature_c REAL NOT NULL,
                    is_alert INTEGER NOT NULL,
                    recorded_at TEXT NOT NULL
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS mock_whatsapp_alerts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    recipient TEXT NOT NULL,
                    category TEXT NOT NULL,
                    message_text TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )
                """
            )

            if seed_sample_data:
                existing_count = conn.execute("SELECT COUNT(*) FROM inventory").fetchone()[0]
                if existing_count == 0:
                    _seed_data(conn)


def _seed_data(conn: sqlite3.Connection) -> None:
    today = date.today()
    sample_batches = [
        ("Store 1 - RS Puram", "Amoxicillin 500mg", "AMX-101", 65, 20, 18.0, (today + timedelta(days=12)).isoformat(), 0),
        ("Store 2 - Gandhipuram", "Insulin Glargine Pen", "INS-204", 10, 15, 620.0, (today + timedelta(days=18)).isoformat(), 1),
        ("Store 3 - Peelamedu", "Paracetamol 650mg", "PCM-309", 180, 30, 4.5, (today + timedelta(days=140)).isoformat(), 0),
        ("Store 4 - Saibaba Colony", "Hep-B Vaccine Vial", "VAC-401", 8, 12, 410.0, (today - timedelta(days=3)).isoformat(), 1),
        ("Store 5 - Singanallur", "Atorvastatin 10mg", "ATR-502", 40, 25, 14.0, (today + timedelta(days=45)).isoformat(), 0),
        ("Store 1 - RS Puram", "Insulin Lispro Vial", "INS-108", 22, 10, 540.0, (today + timedelta(days=24)).isoformat(), 1),
    ]
    conn.executemany(
        """
        INSERT INTO inventory (
            store_name, medicine_name, batch_no, quantity, reorder_level,
            unit_price_inr, expiry_date, cold_chain
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        sample_batches,
    )

    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    sample_temps = [
        ("Store 1 - RS Puram", "Fridge-A1", 4.6, 0, now_str),
        ("Store 2 - Gandhipuram", "ColdChain-B1", 9.4, 1, now_str),
        ("Store 3 - Peelamedu", "Fridge-C1", 5.1, 0, now_str),
        ("Store 4 - Saibaba Colony", "ColdChain-D1", 1.4, 1, now_str),
        ("Store 5 - Singanallur", "Fridge-E1", 4.8, 0, now_str),
    ]
    conn.executemany(
        """
        INSERT INTO temperature_logs (store_name, fridge_name, temperature_c, is_alert, recorded_at)
        VALUES (?, ?, ?, ?, ?)
        """,
        sample_temps,
    )

    conn.execute(
        """
        INSERT INTO mock_whatsapp_alerts (recipient, category, message_text, created_at)
        VALUES (?, ?, ?, ?)
        """,
        (
            "+91-90000-00001 (Demo Owner)",
            "Cold-Chain Alert",
            "[MOCK WHATSAPP] Store 2 - Gandhipuram ColdChain-B1 reading 9.4°C is outside 2–8°C safe range!",
            now_str,
        ),
    )


def classify_expiry(expiry_date_str: str, ref_date: Optional[date] = None) -> Tuple[str, int]:
    """Return (status_label, days_remaining) for an ISO YYYY-MM-DD expiry date."""
    today = ref_date or date.today()
    exp_date = datetime.strptime(expiry_date_str, "%Y-%m-%d").date()
    days_left = (exp_date - today).days
    if days_left < 0:
        return "Expired", days_left
    if days_left <= 30:
        return "Near Expiry", days_left
    if days_left <= 60:
        return "Watch (31-60d)", days_left
    return "Healthy", days_left


def _validate_store(store_name: Any) -> str:
    if not isinstance(store_name, str) or store_name.strip() not in STORES:
        raise PharmacyValidationError("Please select a valid pharmacy store.")
    return store_name.strip()


def _validate_positive_int(value: Any, field_name: str, allow_zero: bool = False) -> int:
    try:
        parsed = int(value)
    except (TypeError, ValueError) as error:
        raise PharmacyValidationError(f"{field_name} must be a whole number.") from error
    if allow_zero and parsed < 0:
        raise PharmacyValidationError(f"{field_name} cannot be negative.")
    if not allow_zero and parsed <= 0:
        raise PharmacyValidationError(f"{field_name} must be greater than zero.")
    return parsed


def _validate_date(date_str: Any) -> str:
    if not isinstance(date_str, str) or not date_str.strip():
        raise PharmacyValidationError("Expiry date is required (YYYY-MM-DD).")
    cleaned = date_str.strip()
    try:
        datetime.strptime(cleaned, "%Y-%m-%d")
    except ValueError as error:
        raise PharmacyValidationError("Expiry date must use YYYY-MM-DD format.") from error
    return cleaned


def add_inventory_item(
    db_path: str,
    store_name: str,
    medicine_name: str,
    batch_no: str,
    quantity: Any,
    reorder_level: Any,
    unit_price_inr: Any,
    expiry_date: str,
    cold_chain: bool = False,
) -> int:
    """Validate and insert a medicine batch into SQLite."""
    valid_store = _validate_store(store_name)
    if not isinstance(medicine_name, str) or not medicine_name.strip():
        raise PharmacyValidationError("Medicine name cannot be empty.")
    if not isinstance(batch_no, str) or not batch_no.strip():
        raise PharmacyValidationError("Batch number cannot be empty.")

    valid_qty = _validate_positive_int(quantity, "Quantity", allow_zero=True)
    valid_reorder = _validate_positive_int(reorder_level, "Reorder level", allow_zero=True)
    try:
        valid_price = float(unit_price_inr)
    except (TypeError, ValueError) as error:
        raise PharmacyValidationError("Unit price must be numeric.") from error
    if valid_price <= 0:
        raise PharmacyValidationError("Unit price must be greater than zero.")

    valid_expiry = _validate_date(expiry_date)

    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            dup = conn.execute(
                "SELECT id FROM inventory WHERE store_name = ? AND LOWER(batch_no) = LOWER(?)",
                (valid_store, batch_no.strip()),
            ).fetchone()
            if dup is not None:
                raise PharmacyValidationError(
                    f"Batch '{batch_no.strip()}' already exists in {valid_store}."
                )
            cursor = conn.execute(
                """
                INSERT INTO inventory (
                    store_name, medicine_name, batch_no, quantity, reorder_level,
                    unit_price_inr, expiry_date, cold_chain
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    valid_store,
                    medicine_name.strip(),
                    batch_no.strip().upper(),
                    valid_qty,
                    valid_reorder,
                    round(valid_price, 2),
                    valid_expiry,
                    1 if cold_chain else 0,
                ),
            )
            return int(cursor.lastrowid)


def list_inventory(
    db_path: str,
    store_filter: str = "all",
    status_filter: str = "all",
    search_query: str = "",
) -> List[Dict[str, Any]]:
    """Return enriched inventory batches filtered by store, expiry status, and search."""
    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("SELECT * FROM inventory ORDER BY expiry_date ASC, id ASC").fetchall()

    results: List[Dict[str, Any]] = []
    q = (search_query or "").strip().lower()
    for row in rows:
        expiry_status, days_left = classify_expiry(str(row["expiry_date"]))
        qty = int(row["quantity"])
        reorder = int(row["reorder_level"])
        unit_price = float(row["unit_price_inr"])
        low_stock = qty <= reorder

        item = {
            "id": int(row["id"]),
            "store_name": str(row["store_name"]),
            "medicine_name": str(row["medicine_name"]),
            "batch_no": str(row["batch_no"]),
            "quantity": qty,
            "reorder_level": reorder,
            "unit_price_inr": unit_price,
            "stock_value_inr": round(qty * unit_price, 2),
            "expiry_date": str(row["expiry_date"]),
            "expiry_status": expiry_status,
            "days_left": days_left,
            "cold_chain": bool(row["cold_chain"]),
            "low_stock": low_stock,
        }

        if store_filter != "all" and item["store_name"] != store_filter:
            continue
        if status_filter == "expired" and expiry_status != "Expired":
            continue
        if status_filter == "near_expiry" and expiry_status != "Near Expiry":
            continue
        if status_filter == "low_stock" and not low_stock:
            continue
        if q and q not in item["medicine_name"].lower() and q not in item["batch_no"].lower():
            continue

        results.append(item)
    return results


def create_transfer_request(
    db_path: str,
    medicine_id: int,
    to_store: str,
    quantity: Any,
    reason: str = "Near-expiry balancing",
) -> int:
    """Create a store-to-store medicine transfer request."""
    valid_to = _validate_store(to_store)
    valid_qty = _validate_positive_int(quantity, "Transfer quantity")

    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        with conn:
            src = conn.execute("SELECT * FROM inventory WHERE id = ?", (medicine_id,)).fetchone()
            if src is None:
                raise PharmacyValidationError("Selected medicine batch does not exist.")
            if src["store_name"] == valid_to:
                raise PharmacyValidationError("Destination store must differ from source store.")
            if valid_qty > int(src["quantity"]):
                raise PharmacyValidationError(
                    f"Cannot transfer {valid_qty}; only {src['quantity']} units in stock."
                )

            cursor = conn.execute(
                """
                INSERT INTO transfers (medicine_id, from_store, to_store, quantity, status, reason, created_at)
                VALUES (?, ?, ?, ?, 'Pending', ?, ?)
                """,
                (
                    medicine_id,
                    src["store_name"],
                    valid_to,
                    valid_qty,
                    (reason or "Near-expiry balancing").strip(),
                    datetime.now().strftime("%Y-%m-%d %H:%M"),
                ),
            )
            return int(cursor.lastrowid)


def approve_transfer(db_path: str, transfer_id: int) -> None:
    """Complete a pending transfer by moving stock between stores."""
    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        with conn:
            tr = conn.execute("SELECT * FROM transfers WHERE id = ?", (transfer_id,)).fetchone()
            if tr is None:
                raise PharmacyValidationError("Transfer request not found.")
            if tr["status"] != "Pending":
                raise PharmacyValidationError("Transfer is already completed.")

            src = conn.execute("SELECT * FROM inventory WHERE id = ?", (tr["medicine_id"],)).fetchone()
            if src is None or int(tr["quantity"]) > int(src["quantity"]):
                raise PharmacyValidationError("Insufficient stock in source store to approve transfer.")

            new_src_qty = int(src["quantity"]) - int(tr["quantity"])
            conn.execute("UPDATE inventory SET quantity = ? WHERE id = ?", (new_src_qty, src["id"]))

            dest = conn.execute(
                "SELECT * FROM inventory WHERE store_name = ? AND batch_no = ?",
                (tr["to_store"], src["batch_no"]),
            ).fetchone()
            if dest is not None:
                conn.execute(
                    "UPDATE inventory SET quantity = quantity + ? WHERE id = ?",
                    (int(tr["quantity"]), dest["id"]),
                )
            else:
                conn.execute(
                    """
                    INSERT INTO inventory (
                        store_name, medicine_name, batch_no, quantity, reorder_level,
                        unit_price_inr, expiry_date, cold_chain
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        tr["to_store"],
                        src["medicine_name"],
                        src["batch_no"],
                        int(tr["quantity"]),
                        src["reorder_level"],
                        src["unit_price_inr"],
                        src["expiry_date"],
                        src["cold_chain"],
                    ),
                )

            conn.execute("UPDATE transfers SET status = 'Completed' WHERE id = ?", (transfer_id,))


def list_transfers(db_path: str) -> List[Dict[str, Any]]:
    """List all transfer requests joined with medicine names."""
    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            """
            SELECT t.*, i.medicine_name, i.batch_no
            FROM transfers t
            INNER JOIN inventory i ON t.medicine_id = i.id
            ORDER BY t.id DESC
            """
        ).fetchall()
    return [dict(row) for row in rows]


def log_temperature(
    db_path: str,
    store_name: str,
    fridge_name: str,
    temperature_c: Any,
) -> Dict[str, Any]:
    """Record a refrigerator temperature reading and trigger a mock WhatsApp alert if outside 2-8°C."""
    valid_store = _validate_store(store_name)
    if not isinstance(fridge_name, str) or not fridge_name.strip():
        raise PharmacyValidationError("Refrigerator name cannot be empty.")
    try:
        temp_val = round(float(temperature_c), 1)
    except (TypeError, ValueError) as error:
        raise PharmacyValidationError("Temperature must be a valid number in °C.") from error

    is_alert = 1 if (temp_val < TEMP_MIN_C or temp_val > TEMP_MAX_C) else 0
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")

    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            conn.execute(
                """
                INSERT INTO temperature_logs (store_name, fridge_name, temperature_c, is_alert, recorded_at)
                VALUES (?, ?, ?, ?, ?)
                """,
                (valid_store, fridge_name.strip(), temp_val, is_alert, now_str),
            )
            if is_alert:
                msg = (
                    f"[MOCK WHATSAPP] URGENT: {valid_store} ({fridge_name.strip()}) "
                    f"recorded {temp_val}°C, outside safe 2–8°C range!"
                )
                conn.execute(
                    """
                    INSERT INTO mock_whatsapp_alerts (recipient, category, message_text, created_at)
                    VALUES (?, ?, ?, ?)
                    """,
                    ("+91-90000-00001 (Demo Owner)", "Cold-Chain Alert", msg, now_str),
                )

    return {"store_name": valid_store, "temperature_c": temp_val, "is_alert": bool(is_alert)}


def list_temperature_logs(db_path: str) -> List[Dict[str, Any]]:
    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("SELECT * FROM temperature_logs ORDER BY id DESC LIMIT 20").fetchall()
    return [dict(row) for row in rows]


def list_mock_whatsapp_alerts(db_path: str) -> List[Dict[str, Any]]:
    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("SELECT * FROM mock_whatsapp_alerts ORDER BY id DESC LIMIT 10").fetchall()
    return [dict(row) for row in rows]


def send_mock_expiry_whatsapp_alert(db_path: str) -> str:
    """Create a mock WhatsApp alert summarizing near-expiry and expired batches."""
    items = list_inventory(db_path)
    at_risk = [item for item in items if item["expiry_status"] in ("Expired", "Near Expiry")]
    msg = (
        f"[MOCK WHATSAPP] Weekly Pharmacy Digest: {len(at_risk)} batch(es) expired or "
        f"expiring within 30 days across 5 stores."
    )
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            conn.execute(
                """
                INSERT INTO mock_whatsapp_alerts (recipient, category, message_text, created_at)
                VALUES (?, ?, ?, ?)
                """,
                ("+91-90000-00001 (Demo Owner)", "Expiry Digest", msg, now_str),
            )
    return msg


def import_inventory_csv(db_path: str, csv_text: str) -> Tuple[int, List[str]]:
    """Import medicine batches from CSV text, returning (inserted_count, error_messages)."""
    reader = csv.DictReader(io.StringIO(csv_text))
    required_cols = {
        "store_name",
        "medicine_name",
        "batch_no",
        "quantity",
        "reorder_level",
        "unit_price_inr",
        "expiry_date",
    }
    if not reader.fieldnames or not required_cols.issubset(set(reader.fieldnames)):
        raise PharmacyValidationError(
            "CSV must contain columns: store_name, medicine_name, batch_no, quantity, reorder_level, unit_price_inr, expiry_date."
        )

    inserted = 0
    errors: List[str] = []
    for line_no, row in enumerate(reader, start=2):
        try:
            cold_val = str(row.get("cold_chain", "0")).strip().lower() in ("1", "true", "yes")
            add_inventory_item(
                db_path,
                store_name=row.get("store_name", ""),
                medicine_name=row.get("medicine_name", ""),
                batch_no=row.get("batch_no", ""),
                quantity=row.get("quantity", ""),
                reorder_level=row.get("reorder_level", "15"),
                unit_price_inr=row.get("unit_price_inr", ""),
                expiry_date=row.get("expiry_date", ""),
                cold_chain=cold_val,
            )
            inserted += 1
        except PharmacyValidationError as error:
            errors.append(f"Row {line_no}: {error}")
    return inserted, errors


def export_inventory_csv(db_path: str) -> str:
    """Export current inventory with calculated expiry status to CSV string."""
    items = list_inventory(db_path)
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(
        [
            "store_name",
            "medicine_name",
            "batch_no",
            "quantity",
            "reorder_level",
            "unit_price_inr",
            "stock_value_inr",
            "expiry_date",
            "expiry_status",
            "cold_chain",
        ]
    )
    for item in items:
        writer.writerow(
            [
                item["store_name"],
                item["medicine_name"],
                item["batch_no"],
                item["quantity"],
                item["reorder_level"],
                item["unit_price_inr"],
                item["stock_value_inr"],
                item["expiry_date"],
                item["expiry_status"],
                1 if item["cold_chain"] else 0,
            ]
        )
    return output.getvalue()


def get_dashboard_summary(db_path: str) -> Dict[str, Any]:
    """Compute overall KPIs and per-store summaries for Screen 1."""
    items = list_inventory(db_path)
    temps = list_temperature_logs(db_path)

    expired_items = [i for i in items if i["expiry_status"] == "Expired"]
    near_expiry_items = [i for i in items if i["expiry_status"] == "Near Expiry"]
    low_stock_items = [i for i in items if i["low_stock"]]
    temp_alerts = [t for t in temps if t["is_alert"]]

    at_risk_value = round(
        sum(i["stock_value_inr"] for i in expired_items + near_expiry_items), 2
    )
    total_value = round(sum(i["stock_value_inr"] for i in items), 2)

    store_breakdown = []
    for store in STORES:
        s_items = [i for i in items if i["store_name"] == store]
        store_breakdown.append(
            {
                "store_name": store,
                "batches": len(s_items),
                "near_or_expired": sum(
                    1 for i in s_items if i["expiry_status"] in ("Expired", "Near Expiry")
                ),
                "low_stock": sum(1 for i in s_items if i["low_stock"]),
                "value_inr": round(sum(i["stock_value_inr"] for i in s_items), 2),
            }
        )

    return {
        "total_batches": len(items),
        "total_value_inr": total_value,
        "expired_count": len(expired_items),
        "near_expiry_count": len(near_expiry_items),
        "low_stock_count": len(low_stock_items),
        "at_risk_value_inr": at_risk_value,
        "temp_alert_count": len(temp_alerts),
        "store_breakdown": store_breakdown,
    }
