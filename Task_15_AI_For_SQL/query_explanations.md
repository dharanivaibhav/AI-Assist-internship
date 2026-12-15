# Explanations of All Ten SQL Queries (Task 15)

All ten queries run against the fictional **Student Course Management Database** (`Students`, `Courses`, and `Enrollments` in [`schema.sql`](./schema.sql) and [`sample_data.sql`](./sample_data.sql)).

---

## Query 1: SELECT All Students
```sql
SELECT student_id, student_name, department, year
FROM Students
ORDER BY student_id;
```
- **Purpose:** Retrieves every student record in ascending ID order.
- **How it works:** Lists explicit columns instead of `SELECT *` for clarity and deterministic column order.

## Query 2: Find Students from a Particular Department
```sql
SELECT student_id, student_name, department, year
FROM Students
WHERE department = ?
ORDER BY student_id;
```
- **Purpose:** Returns only students enrolled in a given department (e.g., `'Computer Science'`).
- **How it works:** Uses a `WHERE` equality filter and a parameterized `?` placeholder in [`database.py`](./database.py) so user input is safely bound.

## Query 3: Filter Students Using WHERE (`year >= 3`)
```sql
SELECT student_id, student_name, department, year
FROM Students
WHERE year >= ?
ORDER BY student_id;
```
- **Purpose:** Filters for upper-year students (`year` 3 or 4).
- **How it works:** Applies a numeric comparison in `WHERE` with a bound parameter (`3`).

## Query 4: Sort Students Using ORDER BY
```sql
SELECT student_id, student_name, department, year
FROM Students
ORDER BY year DESC, student_name ASC;
```
- **Purpose:** Ranks students from highest academic year to lowest, breaking ties alphabetically by name.
- **How it works:** Multi-column sorting: `year DESC` primary sort, `student_name ASC` tiebreaker.

## Query 5: Count Total Number of Students
```sql
SELECT COUNT(*) AS total_students
FROM Students;
```
- **Purpose:** Computes the total number of rows in `Students`.
- **How it works:** Uses the `COUNT(*)` aggregate function with an alias (`total_students`).

## Query 6: Join Students and Enrollments
```sql
SELECT s.student_id, s.student_name, e.course_id, e.marks
FROM Students s
INNER JOIN Enrollments e ON s.student_id = e.student_id
ORDER BY e.enrollment_id;
```
- **Purpose:** Combines student names with their course IDs and marks.
- **How it works:** Matches rows across `Students` (`s`) and `Enrollments` (`e`) using the foreign key `student_id`.

## Query 7: Join Students, Courses, and Enrollments
```sql
SELECT s.student_name, s.department, c.course_name, c.credits, e.marks
FROM Enrollments e
INNER JOIN Students s ON e.student_id = s.student_id
INNER JOIN Courses c ON e.course_id = c.course_id
ORDER BY e.enrollment_id;
```
- **Purpose:** Produces a human-readable grade report replacing numeric IDs with student and course names.
- **How it works:** Chains two `INNER JOIN` clauses through `Enrollments`.

## Query 8: Calculate Average Marks for Each Course
```sql
SELECT c.course_id, c.course_name, ROUND(AVG(e.marks), 2) AS avg_marks
FROM Courses c
INNER JOIN Enrollments e ON c.course_id = e.course_id
GROUP BY c.course_id, c.course_name
ORDER BY c.course_id;
```
- **Purpose:** Calculates the mean score per course rounded to 2 decimal places.
- **How it works:** Groups enrollment rows by course (`GROUP BY`) before computing `AVG(e.marks)`.

## Query 9: Find Students Whose Marks Are Above the Average
```sql
SELECT s.student_id, s.student_name, c.course_name, e.marks
FROM Enrollments e
INNER JOIN Students s ON e.student_id = s.student_id
INNER JOIN Courses c ON e.course_id = c.course_id
WHERE e.marks > (SELECT AVG(marks) FROM Enrollments)
ORDER BY e.marks DESC, s.student_id ASC;
```
- **Purpose:** Identifies every student-course score strictly above the overall average across all enrollments (`664 / 8 = 83.0`).
- **How it works:** Uses a scalar subquery `(SELECT AVG(marks) FROM Enrollments)` inside `WHERE`.

## Query 10: Find the Course with the Highest Average Marks
```sql
SELECT c.course_id, c.course_name, ROUND(AVG(e.marks), 2) AS avg_marks
FROM Courses c
INNER JOIN Enrollments e ON c.course_id = e.course_id
GROUP BY c.course_id, c.course_name
ORDER BY avg_marks DESC
LIMIT 1;
```
- **Purpose:** Finds the single top-scoring course by average marks.
- **How it works:** Aggregates with `GROUP BY`, sorts descending by `avg_marks`, and returns the top row with `LIMIT 1`.
