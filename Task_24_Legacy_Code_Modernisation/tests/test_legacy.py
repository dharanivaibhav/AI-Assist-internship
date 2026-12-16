"""Baseline tests capturing original behaviour of legacy_module.py (Task 24)."""

import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from legacy_version.legacy_module import format_report, process_student_records  # noqa: E402


SAMPLE_RECORDS = [
    {"name": "  Aarav ", "department": "CS", "score": 85},
    {"name": "Meera", "department": "CS", "score": 42},
    {"name": "Rohan", "department": "IT", "score": 76},
    {"name": "", "department": "CS", "score": 90},
    {"name": "Broken", "department": "CS", "score": "bad"},
]


def test_legacy_process_all_records():
    summary = process_student_records(SAMPLE_RECORDS)
    assert summary["count"] == 3
    assert summary["passed"] == 2
    assert summary["failed"] == 1
    assert summary["average"] == 67.67
    assert summary["students"][0]["status"] == "PASS"
    assert summary["students"][1]["status"] == "FAIL"


def test_legacy_department_filter_case_insensitive():
    summary = process_student_records(SAMPLE_RECORDS, dept_filter="cs")
    assert summary["count"] == 2
    assert summary["average"] == 63.5


def test_legacy_empty_and_none_inputs():
    assert process_student_records([])["count"] == 0
    assert process_student_records(None)["count"] == 0
    assert format_report({"count": 0}) == "No valid student records found."


def test_legacy_format_report_output():
    summary = process_student_records(SAMPLE_RECORDS, dept_filter="IT")
    report = format_report(summary)
    assert "Summary: 1 students | Avg: 76.00 | Passed: 1 | Failed: 0" in report
    assert "- Rohan (IT): 76.0 [PASS]" in report
