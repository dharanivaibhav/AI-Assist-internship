"""Verification tests confirming modern_module preserves legacy behaviour (Task 24)."""

import sys
from pathlib import Path
import pytest

PROJECT_DIR = Path(__file__).resolve().parent.parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from legacy_version import legacy_module  # noqa: E402
from modern_version import modern_module  # noqa: E402


SAMPLE_RECORDS = [
    {"name": "  Aarav ", "department": "CS", "score": 85},
    {"name": "Meera", "department": "CS", "score": 42},
    {"name": "Rohan", "department": "IT", "score": 76},
    {"name": "", "department": "CS", "score": 90},
    {"name": "Broken", "department": "CS", "score": "bad"},
]


def test_modern_matches_legacy_for_all_records():
    assert modern_module.process_student_records(SAMPLE_RECORDS) == (
        legacy_module.process_student_records(SAMPLE_RECORDS)
    )


def test_modern_matches_legacy_for_department_filter():
    assert modern_module.process_student_records(SAMPLE_RECORDS, dept_filter="cs") == (
        legacy_module.process_student_records(SAMPLE_RECORDS, dept_filter="cs")
    )


def test_modern_matches_legacy_report_formatting():
    legacy_summary = legacy_module.process_student_records(SAMPLE_RECORDS, dept_filter="IT")
    modern_summary = modern_module.process_student_records(SAMPLE_RECORDS, dept_filter="IT")
    assert modern_module.format_report(modern_summary) == legacy_module.format_report(legacy_summary)


def test_modern_safely_handles_empty_none_and_boolean_scores():
    assert modern_module.process_student_records([]) == legacy_module.process_student_records([])
    assert modern_module.process_student_records(None) == legacy_module.process_student_records(None)
    assert modern_module.format_report({"count": 0}) == "No valid student records found."

    bool_record = [{"name": "Test", "department": "CS", "score": True}]
    assert modern_module.process_student_records(bool_record)["count"] == 0

    with pytest.raises(TypeError):
        modern_module.process_student_records(SAMPLE_RECORDS, dept_filter=123)  # type: ignore[arg-type]
