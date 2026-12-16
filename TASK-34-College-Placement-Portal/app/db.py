"""SQLite database, verification, shortlisting, and attendance logic (TASK-34)."""

from contextlib import closing
from datetime import datetime
import sqlite3
from typing import Any, Dict, List, Optional


class PlacementValidationError(ValueError):
    """Raised when student, company, drive, or attendance data is invalid."""


def init_db(db_path: str, seed_sample_data: bool = True) -> None:
    """Create SQLite tables for students, companies, drives, and attendance."""
    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            conn.execute("PRAGMA foreign_keys = ON;")
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS students (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    roll_no TEXT NOT NULL UNIQUE,
                    name TEXT NOT NULL,
                    department TEXT NOT NULL,
                    cgpa REAL NOT NULL,
                    arrears INTEGER NOT NULL DEFAULT 0,
                    skills TEXT NOT NULL DEFAULT '',
                    certifications TEXT NOT NULL DEFAULT '',
                    projects TEXT NOT NULL DEFAULT '',
                    github_url TEXT NOT NULL DEFAULT '',
                    academic_verified INTEGER NOT NULL DEFAULT 0,
                    updated_at TEXT NOT NULL
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS companies (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    company_name TEXT NOT NULL UNIQUE,
                    industry TEXT NOT NULL,
                    location TEXT NOT NULL
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS placement_drives (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    company_id INTEGER NOT NULL,
                    role_title TEXT NOT NULL,
                    drive_date TEXT NOT NULL,
                    min_cgpa REAL NOT NULL DEFAULT 7.0,
                    max_arrears INTEGER NOT NULL DEFAULT 0,
                    required_skills TEXT NOT NULL DEFAULT 'Python, SQL',
                    FOREIGN KEY (company_id) REFERENCES companies (id) ON DELETE CASCADE
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS drive_attendance (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    drive_id INTEGER NOT NULL,
                    student_id INTEGER NOT NULL,
                    attended INTEGER NOT NULL DEFAULT 0,
                    marked_at TEXT NOT NULL,
                    UNIQUE(drive_id, student_id),
                    FOREIGN KEY (drive_id) REFERENCES placement_drives (id) ON DELETE CASCADE,
                    FOREIGN KEY (student_id) REFERENCES students (id) ON DELETE CASCADE
                )
                """
            )
            if seed_sample_data and conn.execute("SELECT COUNT(*) FROM students").fetchone()[0] == 0:
                _seed_data(conn)


def _seed_data(conn: sqlite3.Connection) -> None:
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    students = [
        ("23CS101", "Aarav Patel", "CSE", 8.4, 0, "Python, SQL, Flask, Git", "AWS Cloud Practitioner", "Fee Portal Demo", "https://github.com/demo/aarav", 1, now_str),
        ("23CS102", "Meera Nair", "CSE", 7.6, 0, "Python, Java, HTML, CSS", "Java Core", "Portfolio App", "https://github.com/demo/meera", 1, now_str),
        ("23IT103", "Rohan Verma", "IT", 6.5, 0, "Python, SQL, JavaScript", "SQL Basics", "Weather Tracker", "https://github.com/demo/rohan", 1, now_str),
        ("23EC104", "Ananya Iyer", "ECE", 8.1, 1, "Python, SQL, C", "Embedded C", "Sensor Logger", "https://github.com/demo/ananya", 1, now_str),
        ("23CS105", "Kabir Singh", "CSE", 7.8, 0, "Python, SQL, Pytest", "Python Bootcamp", "Unit Test Suite", "https://github.com/demo/kabir", 0, now_str),
        ("23IT106", "Diya Krishnan", "IT", 8.9, 0, "Python, SQL, Git, Docker", "Google Data Analytics", "Placement Finder", "https://github.com/demo/diya", 1, now_str),
    ]
    conn.executemany(
        """
        INSERT INTO students (
            roll_no, name, department, cgpa, arrears, skills,
            certifications, projects, github_url, academic_verified, updated_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        students,
    )
    conn.execute(
        "INSERT INTO companies (company_name, industry, location) VALUES (?, ?, ?)",
        ("NovaTech Solutions (Sample)", "Software & AI", "Bengaluru"),
    )
    conn.execute(
        "INSERT INTO companies (company_name, industry, location) VALUES (?, ?, ?)",
        ("DataBridge Systems (Sample)", "Data Engineering", "Chennai"),
    )
    conn.execute(
        """
        INSERT INTO placement_drives (company_id, role_title, drive_date, min_cgpa, max_arrears, required_skills)
        VALUES (1, 'Junior Python & SQL Developer', '2026-12-28', 7.0, 0, 'Python, SQL')
        """
    )
    conn.execute(
        """
        INSERT INTO drive_attendance (drive_id, student_id, attended, marked_at)
        VALUES (1, 1, 1, ?)
        """,
        (now_str,),
    )


def _validate_student_fields(
    roll_no: str,
    name: str,
    department: str,
    cgpa: Any,
    arrears: Any,
    github_url: str,
) -> Dict[str, Any]:
    if not isinstance(roll_no, str) or not roll_no.strip():
        raise PlacementValidationError("Roll number cannot be empty.")
    if not isinstance(name, str) or not name.strip():
        raise PlacementValidationError("Student name cannot be empty.")
    if not isinstance(department, str) or not department.strip():
        raise PlacementValidationError("Department cannot be empty.")
    try:
        cgpa_val = round(float(cgpa), 2)
    except (TypeError, ValueError) as error:
        raise PlacementValidationError("CGPA must be a number between 0.0 and 10.0.") from error
    if not 0.0 <= cgpa_val <= 10.0:
        raise PlacementValidationError("CGPA must be between 0.0 and 10.0.")

    try:
        arrears_val = int(arrears)
    except (TypeError, ValueError) as error:
        raise PlacementValidationError("Active arrears must be a whole number.") from error
    if arrears_val < 0:
        raise PlacementValidationError("Active arrears cannot be negative.")

    clean_github = (github_url or "").strip()
    if clean_github and not clean_github.startswith(("http://", "https://")):
        raise PlacementValidationError("GitHub URL must start with http:// or https://.")

    return {
        "roll_no": roll_no.strip().upper(),
        "name": name.strip(),
        "department": department.strip().upper(),
        "cgpa": cgpa_val,
        "arrears": arrears_val,
        "github_url": clean_github,
    }


def register_student(
    db_path: str,
    roll_no: str,
    name: str,
    department: str,
    cgpa: Any,
    arrears: Any,
    skills: str = "",
    certifications: str = "",
    projects: str = "",
    github_url: str = "",
) -> int:
    """Register a new student profile (initially pending staff academic verification)."""
    valid = _validate_student_fields(roll_no, name, department, cgpa, arrears, github_url)
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")

    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            dup = conn.execute(
                "SELECT id FROM students WHERE LOWER(roll_no) = LOWER(?)",
                (valid["roll_no"],),
            ).fetchone()
            if dup is not None:
                raise PlacementValidationError(f"Roll number '{valid['roll_no']}' already exists.")
            cursor = conn.execute(
                """
                INSERT INTO students (
                    roll_no, name, department, cgpa, arrears, skills,
                    certifications, projects, github_url, academic_verified, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 0, ?)
                """,
                (
                    valid["roll_no"],
                    valid["name"],
                    valid["department"],
                    valid["cgpa"],
                    valid["arrears"],
                    (skills or "").strip(),
                    (certifications or "").strip(),
                    (projects or "").strip(),
                    valid["github_url"],
                    now_str,
                ),
            )
            return int(cursor.lastrowid)


def update_student_profile(
    db_path: str,
    student_id: int,
    name: str,
    department: str,
    cgpa: Any,
    arrears: Any,
    skills: str = "",
    certifications: str = "",
    projects: str = "",
    github_url: str = "",
) -> None:
    """Allow a student to update their profile; academic edits require re-verification."""
    existing = get_student(db_path, student_id)
    if existing is None:
        raise PlacementValidationError("Student record not found.")

    valid = _validate_student_fields(existing["roll_no"], name, department, cgpa, arrears, github_url)
    academic_changed = (
        valid["cgpa"] != float(existing["cgpa"]) or valid["arrears"] != int(existing["arrears"])
    )
    verified_flag = 0 if academic_changed else (1 if existing["academic_verified"] else 0)
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")

    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            conn.execute(
                """
                UPDATE students
                SET name = ?, department = ?, cgpa = ?, arrears = ?, skills = ?,
                    certifications = ?, projects = ?, github_url = ?, academic_verified = ?, updated_at = ?
                WHERE id = ?
                """,
                (
                    valid["name"],
                    valid["department"],
                    valid["cgpa"],
                    valid["arrears"],
                    (skills or "").strip(),
                    (certifications or "").strip(),
                    (projects or "").strip(),
                    valid["github_url"],
                    verified_flag,
                    now_str,
                    student_id,
                ),
            )


def set_academic_verification(db_path: str, student_id: int, verified: bool) -> None:
    """Placement staff action to verify or unverify a student's academic marks."""
    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            cursor = conn.execute(
                "UPDATE students SET academic_verified = ? WHERE id = ?",
                (1 if verified else 0, student_id),
            )
            if cursor.rowcount == 0:
                raise PlacementValidationError("Student record not found.")


def list_students(db_path: str, search_query: str = "") -> List[Dict[str, Any]]:
    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("SELECT * FROM students ORDER BY id ASC").fetchall()

    q = (search_query or "").strip().lower()
    results = []
    for r in rows:
        item = dict(r)
        item["academic_verified"] = bool(item["academic_verified"])
        if q and q not in item["name"].lower() and q not in item["roll_no"].lower() and q not in item["skills"].lower():
            continue
        results.append(item)
    return results


def get_student(db_path: str, student_id: int) -> Optional[Dict[str, Any]]:
    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        row = conn.execute("SELECT * FROM students WHERE id = ?", (student_id,)).fetchone()
    if row is None:
        return None
    item = dict(row)
    item["academic_verified"] = bool(item["academic_verified"])
    return item


def register_company(db_path: str, company_name: str, industry: str, location: str) -> int:
    if not isinstance(company_name, str) or not company_name.strip():
        raise PlacementValidationError("Company name cannot be empty.")
    if not isinstance(industry, str) or not industry.strip():
        raise PlacementValidationError("Industry cannot be empty.")
    if not isinstance(location, str) or not location.strip():
        raise PlacementValidationError("Location cannot be empty.")

    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            dup = conn.execute(
                "SELECT id FROM companies WHERE LOWER(company_name) = LOWER(?)",
                (company_name.strip(),),
            ).fetchone()
            if dup is not None:
                raise PlacementValidationError(f"Company '{company_name.strip()}' already exists.")
            cursor = conn.execute(
                "INSERT INTO companies (company_name, industry, location) VALUES (?, ?, ?)",
                (company_name.strip(), industry.strip(), location.strip()),
            )
            return int(cursor.lastrowid)


def create_drive(
    db_path: str,
    company_id: int,
    role_title: str,
    drive_date: str,
    min_cgpa: Any = 7.0,
    max_arrears: Any = 0,
    required_skills: str = "Python, SQL",
) -> int:
    if not isinstance(role_title, str) or not role_title.strip():
        raise PlacementValidationError("Role title cannot be empty.")
    try:
        datetime.strptime(drive_date.strip(), "%Y-%m-%d")
    except (AttributeError, ValueError) as error:
        raise PlacementValidationError("Drive date must use YYYY-MM-DD format.") from error
    try:
        cgpa_cutoff = float(min_cgpa)
        arrears_limit = int(max_arrears)
    except (TypeError, ValueError) as error:
        raise PlacementValidationError("CGPA cutoff and max arrears must be numeric.") from error
    if not 0.0 <= cgpa_cutoff <= 10.0 or arrears_limit < 0:
        raise PlacementValidationError("Invalid CGPA cutoff or arrears limit.")

    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            comp = conn.execute("SELECT id FROM companies WHERE id = ?", (company_id,)).fetchone()
            if comp is None:
                raise PlacementValidationError("Selected company does not exist.")
            cursor = conn.execute(
                """
                INSERT INTO placement_drives (company_id, role_title, drive_date, min_cgpa, max_arrears, required_skills)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (company_id, role_title.strip(), drive_date.strip(), cgpa_cutoff, arrears_limit, (required_skills or "").strip()),
            )
            return int(cursor.lastrowid)


def list_companies(db_path: str) -> List[Dict[str, Any]]:
    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        return [dict(r) for r in conn.execute("SELECT * FROM companies ORDER BY id ASC").fetchall()]


def list_drives(db_path: str) -> List[Dict[str, Any]]:
    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            """
            SELECT d.*, c.company_name, c.location
            FROM placement_drives d
            INNER JOIN companies c ON d.company_id = c.id
            ORDER BY d.id DESC
            """
        ).fetchall()
    return [dict(r) for r in rows]


def shortlist_for_drive(
    db_path: str,
    drive_id: int,
    require_verified: bool = True,
) -> Dict[str, Any]:
    """Evaluate all students for a placement drive and explain eligible vs ineligible reasons."""
    drives = [d for d in list_drives(db_path) if d["id"] == drive_id]
    if not drives:
        raise PlacementValidationError("Placement drive not found.")
    drive = drives[0]

    required_skills = [
        s.strip().lower() for s in str(drive["required_skills"]).split(",") if s.strip()
    ]
    students = list_students(db_path)

    with closing(sqlite3.connect(db_path)) as conn:
        att_rows = conn.execute(
            "SELECT student_id, attended FROM drive_attendance WHERE drive_id = ?",
            (drive_id,),
        ).fetchall()
    attendance_map = {int(r[0]): bool(r[1]) for r in att_rows}

    eligible: List[Dict[str, Any]] = []
    ineligible: List[Dict[str, Any]] = []

    for student in students:
        reasons: List[str] = []
        if require_verified and not student["academic_verified"]:
            reasons.append("Academic record pending staff verification")
        if float(student["cgpa"]) < float(drive["min_cgpa"]):
            reasons.append(f"CGPA {student['cgpa']} < {drive['min_cgpa']}")
        if int(student["arrears"]) > int(drive["max_arrears"]):
            reasons.append(f"{student['arrears']} active arrear(s) > allowed {drive['max_arrears']}")

        student_skills = {
            s.strip().lower() for s in str(student["skills"]).split(",") if s.strip()
        }
        missing_skills = [req.upper() if req == "sql" else req.title() for req in required_skills if req not in student_skills]
        if missing_skills:
            reasons.append("Missing skill(s): " + ", ".join(missing_skills))

        enriched = dict(student)
        enriched["attended"] = attendance_map.get(int(student["id"]), False)
        if not reasons:
            enriched["reason"] = "Meets all criteria & verified"
            eligible.append(enriched)
        else:
            enriched["reasons"] = reasons
            ineligible.append(enriched)

    return {
        "drive": drive,
        "eligible": eligible,
        "ineligible": ineligible,
    }


def mark_drive_attendance(db_path: str, drive_id: int, student_id: int, attended: bool) -> None:
    """Record or toggle student attendance for a placement drive."""
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            conn.execute(
                """
                INSERT INTO drive_attendance (drive_id, student_id, attended, marked_at)
                VALUES (?, ?, ?, ?)
                ON CONFLICT(drive_id, student_id)
                DO UPDATE SET attended = excluded.attended, marked_at = excluded.marked_at
                """,
                (drive_id, student_id, 1 if attended else 0, now_str),
            )


def get_placement_stats(db_path: str) -> Dict[str, Any]:
    students = list_students(db_path)
    drives = list_drives(db_path)
    companies = list_companies(db_path)
    verified = [s for s in students if s["academic_verified"]]
    with closing(sqlite3.connect(db_path)) as conn:
        attended_count = conn.execute(
            "SELECT COUNT(*) FROM drive_attendance WHERE attended = 1"
        ).fetchone()[0]

    default_shortlist_count = 0
    if drives:
        default_shortlist_count = len(shortlist_for_drive(db_path, drives[0]["id"])["eligible"])

    return {
        "total_students": len(students),
        "verified_students": len(verified),
        "pending_verification": len(students) - len(verified),
        "total_companies": len(companies),
        "total_drives": len(drives),
        "default_eligible_count": default_shortlist_count,
        "attendance_present_count": int(attended_count),
    }
