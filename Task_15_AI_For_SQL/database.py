"""Execute and verify all 10 SQL queries for Task 15 using SQLite.

Loads `schema.sql` and `sample_data.sql`, demonstrates parameterized queries
for user-supplied inputs, and executes all 10 queries with formatted output.
"""

import argparse
from contextlib import closing
from pathlib import Path
import sqlite3
from typing import Any, List, Sequence, Tuple

BASE_DIR = Path(__file__).resolve().parent


def initialize_database(conn: sqlite3.Connection) -> None:
    """Apply schema.sql and sample_data.sql to the SQLite connection."""
    conn.execute("PRAGMA foreign_keys = ON;")
    schema_sql = (BASE_DIR / "schema.sql").read_text(encoding="utf-8")
    sample_sql = (BASE_DIR / "sample_data.sql").read_text(encoding="utf-8")
    conn.executescript(schema_sql)
    conn.executescript(sample_sql)


def get_students_by_department(conn: sqlite3.Connection, department: str) -> List[Tuple[Any, ...]]:
    """Query 2 (parameterized): Find students from a given department."""
    if not isinstance(department, str) or not department.strip():
        raise ValueError("Department must be a non-empty string.")
    sql = """
        SELECT student_id, student_name, department, year
        FROM Students
        WHERE department = ?
        ORDER BY student_id
    """
    return conn.execute(sql, (department.strip(),)).fetchall()


def get_students_by_min_year(conn: sqlite3.Connection, min_year: int) -> List[Tuple[Any, ...]]:
    """Query 3 (parameterized): Filter students with year >= min_year."""
    if isinstance(min_year, bool) or not isinstance(min_year, int) or not 1 <= min_year <= 4:
        raise ValueError("min_year must be an integer between 1 and 4.")
    sql = """
        SELECT student_id, student_name, department, year
        FROM Students
        WHERE year >= ?
        ORDER BY student_id
    """
    return conn.execute(sql, (min_year,)).fetchall()


def run_query(conn: sqlite3.Connection, sql: str, params: Sequence[Any] = ()) -> Tuple[List[str], List[Tuple[Any, ...]]]:
    """Execute a SELECT query and return (column_names, rows)."""
    cursor = conn.execute(sql, params)
    columns = [desc[0] for desc in cursor.description]
    rows = cursor.fetchall()
    return columns, rows


def print_result(title: str, columns: List[str], rows: List[Tuple[Any, ...]]) -> None:
    """Print query output in a readable tabular format."""
    print(f"\n=== {title} ===")
    print(" | ".join(columns))
    print("-" * 60)
    for row in rows:
        print(" | ".join(str(value) for value in row))


def execute_all_queries(db_path: str = ":memory:") -> None:
    """Create the database, run all 10 SQL queries, and display every result."""
    with closing(sqlite3.connect(db_path)) as conn:
        initialize_database(conn)

        queries: List[Tuple[str, str, Tuple[Any, ...]]] = [
            (
                "Query 1: SELECT all students",
                "SELECT student_id, student_name, department, year FROM Students ORDER BY student_id;",
                (),
            ),
            (
                "Query 2: Students in Computer Science (Parameterized)",
                "SELECT student_id, student_name, department, year FROM Students WHERE department = ? ORDER BY student_id;",
                ("Computer Science",),
            ),
            (
                "Query 3: Filter students using WHERE (year >= 3, Parameterized)",
                "SELECT student_id, student_name, department, year FROM Students WHERE year >= ? ORDER BY student_id;",
                (3,),
            ),
            (
                "Query 4: Sort students using ORDER BY (year DESC, student_name ASC)",
                "SELECT student_id, student_name, department, year FROM Students ORDER BY year DESC, student_name ASC;",
                (),
            ),
            (
                "Query 5: Count total number of students",
                "SELECT COUNT(*) AS total_students FROM Students;",
                (),
            ),
            (
                "Query 6: Join Students and Enrollments",
                """
                SELECT s.student_id, s.student_name, e.course_id, e.marks
                FROM Students s
                INNER JOIN Enrollments e ON s.student_id = e.student_id
                ORDER BY e.enrollment_id;
                """,
                (),
            ),
            (
                "Query 7: Join Students, Courses, and Enrollments",
                """
                SELECT s.student_name, s.department, c.course_name, c.credits, e.marks
                FROM Enrollments e
                INNER JOIN Students s ON e.student_id = s.student_id
                INNER JOIN Courses c ON e.course_id = c.course_id
                ORDER BY e.enrollment_id;
                """,
                (),
            ),
            (
                "Query 8: Average marks for each course",
                """
                SELECT c.course_id, c.course_name, ROUND(AVG(e.marks), 2) AS avg_marks
                FROM Courses c
                INNER JOIN Enrollments e ON c.course_id = e.course_id
                GROUP BY c.course_id, c.course_name
                ORDER BY c.course_id;
                """,
                (),
            ),
            (
                "Query 9: Students with marks above overall average",
                """
                SELECT s.student_id, s.student_name, c.course_name, e.marks
                FROM Enrollments e
                INNER JOIN Students s ON e.student_id = s.student_id
                INNER JOIN Courses c ON e.course_id = c.course_id
                WHERE e.marks > (SELECT AVG(marks) FROM Enrollments)
                ORDER BY e.marks DESC, s.student_id ASC;
                """,
                (),
            ),
            (
                "Query 10: Course with the highest average marks",
                """
                SELECT c.course_id, c.course_name, ROUND(AVG(e.marks), 2) AS avg_marks
                FROM Courses c
                INNER JOIN Enrollments e ON c.course_id = e.course_id
                GROUP BY c.course_id, c.course_name
                ORDER BY avg_marks DESC
                LIMIT 1;
                """,
                (),
            ),
        ]

        for label, sql, params in queries:
            cols, rows = run_query(conn, sql, params)
            print_result(label, cols, rows)

        # Verify parameterized helper functions
        assert len(get_students_by_department(conn, "Computer Science")) == 2
        assert len(get_students_by_min_year(conn, 3)) == 3


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run Task 15 SQLite queries.")
    parser.add_argument(
        "--db",
        default=":memory:",
        help="Optional SQLite database file path (defaults to ':memory:').",
    )
    args = parser.parse_args()
    execute_all_queries(db_path=args.db)
