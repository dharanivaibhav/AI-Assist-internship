# Pull Request 1: Add Student Grade Submission & Average Helper

**Branch:** `feature/student-grade-helper` -> `main`  
**Focus Areas:** Input validation, boundary checks, missing unit tests

---

## Original Code (`grades.py`)
```python
def format_student_label(student_name):
    return student_name.strip().title()
```

---

## Proposed Changes (`grades.py`)
```python
grade_book = {}


def format_student_label(student_name):
    return student_name.strip().title()


def submit_grade(student_name, score):
    label = format_student_label(student_name)
    if label not in grade_book:
        grade_book[label] = []
    grade_book[label].append(score)
    return grade_book[label]


def calculate_average_grade(scores):
    return sum(scores) / len(scores)
```

---

## Potential Issues Present in This PR
1. **Empty `student_name` accepted:** Calling `submit_grade("   ", 85)` stores an empty key `""` in `grade_book` and crashes if `student_name` is `None`.
2. **No range or type validation on `score`:** Accepts strings (`"90"`), booleans (`True` -> treated as `1`), negative values (`-20`), or values `> 100`.
3. **Division by zero:** `calculate_average_grade([])` raises `ZeroDivisionError` instead of a clear `ValueError` or defined default.
4. **Missing unit tests:** No tests verify valid averages, empty lists, out-of-range scores, or invalid types.

---

## Suggested Corrected Version
```python
def submit_grade(grade_book, student_name, score):
    if not isinstance(student_name, str) or not student_name.strip():
        raise ValueError("Student name must be a non-empty string.")
    if isinstance(score, bool) or not isinstance(score, (int, float)) or not (0 <= score <= 100):
        raise ValueError("Score must be a number between 0 and 100.")

    label = format_student_label(student_name)
    grade_book.setdefault(label, []).append(float(score))
    return list(grade_book[label])


def calculate_average_grade(scores):
    if not scores:
        raise ValueError("Cannot calculate average of an empty score list.")
    return sum(scores) / len(scores)
```
