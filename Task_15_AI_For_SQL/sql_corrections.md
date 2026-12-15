# SQL Corrections Log (Task 15)

This document shows an example of an **incorrect AI-generated SQL query** encountered for **Query 9**, explains why it fails, and documents the corrected version.

---

## Incorrect AI-Generated Query (Query 9 Draft)

```sql
SELECT s.student_id, s.student_name, e.marks
FROM Students s
INNER JOIN Enrollments e ON s.student_id = e.student_id
WHERE e.marks > AVG(e.marks);
```

### What Is Wrong With This Query?
1. **Aggregate Function Inside `WHERE`:** In SQL, `WHERE` filters individual rows *before* grouping or aggregation happens. Calling `AVG(e.marks)` directly inside `WHERE` is invalid SQL.
2. **SQLite Runtime Error:** Executing this query raises:
   ```text
   sqlite3.OperationalError: misuse of aggregate: AVG()
   ```
3. **Missing Course Context:** Selecting only `s.student_id, s.student_name, e.marks` omits which course earned that mark when a student has multiple enrollments.

---

## Corrected SQL Query

```sql
SELECT s.student_id, s.student_name, c.course_name, e.marks
FROM Enrollments e
INNER JOIN Students s ON e.student_id = s.student_id
INNER JOIN Courses c ON e.course_id = c.course_id
WHERE e.marks > (SELECT AVG(marks) FROM Enrollments)
ORDER BY e.marks DESC, s.student_id ASC;
```

### Why the Correction Works
- `(SELECT AVG(marks) FROM Enrollments)` is a **scalar subquery** that computes the overall average (`83.0`) first.
- The outer `WHERE` clause then compares each individual `e.marks` value against `83.0`.
- Joining `Courses` and sorting by `e.marks DESC` makes the output unambiguous and easy to verify manually (`95, 92, 88, 84`).
