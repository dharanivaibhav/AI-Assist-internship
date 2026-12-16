"""Modernised Python module preserving legacy_module behaviour (Task 24).

Improvements over legacy_version/legacy_module.py:
- Removes global mutable state (LAST_SUMMARY)
- Replaces bare except: with targeted exception handling (KeyError, TypeError, ValueError)
- Adds dataclasses, type hints, docstrings, f-strings, and small single-purpose helpers
- Preserves exact output dictionary structure and report formatting for compatibility
"""

from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Sequence

PASSING_SCORE = 50.0


@dataclass(frozen=True)
class StudentRecord:
    """Validated and normalized student score record."""

    name: str
    department: str
    score: float
    status: str

    def to_dict(self) -> Dict[str, Any]:
        """Convert to the legacy-compatible dictionary format."""
        return {
            "name": self.name,
            "department": self.department,
            "score": self.score,
            "status": self.status,
        }


def _parse_student_record(raw_record: Any) -> Optional[StudentRecord]:
    """Safely parse and validate one raw record, returning None if malformed."""
    if not isinstance(raw_record, dict):
        return None

    try:
        raw_name = raw_record["name"]
        raw_department = raw_record["department"]
        raw_score = raw_record["score"]
    except KeyError:
        return None

    if not isinstance(raw_name, str) or not isinstance(raw_department, str):
        return None
    if isinstance(raw_score, bool):
        return None

    clean_name = raw_name.strip()
    clean_department = raw_department.strip()
    if not clean_name or not clean_department:
        return None

    try:
        numeric_score = float(raw_score)
    except (TypeError, ValueError):
        return None

    status = "PASS" if numeric_score >= PASSING_SCORE else "FAIL"
    return StudentRecord(
        name=clean_name,
        department=clean_department,
        score=numeric_score,
        status=status,
    )


def _matches_department(record: StudentRecord, dept_filter: Optional[str]) -> bool:
    """Return True if no filter is set or the record matches the department."""
    if dept_filter is None:
        return True
    if not isinstance(dept_filter, str):
        raise TypeError("dept_filter must be a string or None.")
    return record.department.lower() == dept_filter.strip().lower()


def process_student_records(
    records: Optional[Sequence[Dict[str, Any]]],
    dept_filter: Optional[str] = None,
) -> Dict[str, Any]:
    """Process student records into summary counts, average score, and normalized rows."""
    if records is None:
        return {"count": 0, "average": 0.0, "passed": 0, "failed": 0, "students": []}

    parsed_students: List[StudentRecord] = []
    for raw_item in records:
        parsed = _parse_student_record(raw_item)
        if parsed is not None and _matches_department(parsed, dept_filter):
            parsed_students.append(parsed)

    total_count = len(parsed_students)
    passed_count = sum(1 for student in parsed_students if student.status == "PASS")
    failed_count = total_count - passed_count
    average_score = (
        round(sum(student.score for student in parsed_students) / total_count, 2)
        if total_count > 0
        else 0.0
    )

    return {
        "count": total_count,
        "average": average_score,
        "passed": passed_count,
        "failed": failed_count,
        "students": [student.to_dict() for student in parsed_students],
    }


def format_report(summary: Optional[Dict[str, Any]]) -> str:
    """Format a processed summary dictionary into a human-readable report."""
    if summary is None or summary.get("count", 0) == 0:
        return "No valid student records found."

    lines = [
        (
            f"Summary: {summary['count']} students | "
            f"Avg: {summary['average']:.2f} | "
            f"Passed: {summary['passed']} | "
            f"Failed: {summary['failed']}"
        )
    ]
    for student in summary["students"]:
        lines.append(
            f"- {student['name']} ({student['department']}): "
            f"{student['score']:.1f} [{student['status']}]"
        )
    return "\n".join(lines)


if __name__ == "__main__":
    sample = [
        {"name": "Aarav", "department": "CS", "score": 85},
        {"name": "Meera", "department": "CS", "score": 42},
        {"name": "Rohan", "department": "IT", "score": 76},
    ]
    summary_output = process_student_records(sample)
    print(format_report(summary_output))
