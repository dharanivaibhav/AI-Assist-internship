# SQL Query Execution Results & Manual Verification (Task 15)

All 10 queries were executed using `python -B database.py` against [`schema.sql`](./schema.sql) and [`sample_data.sql`](./sample_data.sql).

---

## Expected vs. Actual Verification Summary

| Query # | Expected Output (Manual Calculation) | Actual Output Observed | Match? |
| --- | --- | --- | --- |
| 1 | 5 students ordered by `student_id` 1..5 | 5 rows (`1..5`) | Yes |
| 2 | 2 Computer Science students (`Aarav Patel`, `Meera Nair`) | 2 rows (`#1`, `#2`) | Yes |
| 3 | 3 students with `year >= 3` (`Aarav` yr 3, `Rohan` yr 3, `Ananya` yr 4) | 3 rows (`#1`, `#3`, `#4`) | Yes |
| 4 | Sorted `Ananya (4)`, `Aarav (3)`, `Rohan (3)`, `Meera (2)`, `Kabir (1)` | Exact order matched | Yes |
| 5 | `total_students = 5` | `5` | Yes |
| 6 | 8 enrollment rows joined with student names | 8 rows matched | Yes |
| 7 | 8 rows showing student, department, course, credits, and marks | 8 rows matched | Yes |
| 8 | `101`: `(88+76+81)/3 = 81.67`, `102`: `(92+95+78)/3 = 88.33`, `103`: `(84+70)/2 = 77.0` | `81.67`, `88.33`, `77.0` | Yes |
| 9 | Overall avg = `664/8 = 83.0`; rows > 83.0 are `95, 92, 88, 84` (4 rows) | 4 rows (`95, 92, 88, 84`) | Yes |
| 10 | Highest avg course = `102 Python Programming (88.33)` | `102 \| Python Programming \| 88.33` | Yes |

---

## Captured Terminal Execution Output (`python -B database.py`)

```text
=== Query 1: SELECT all students ===
student_id | student_name | department | year
------------------------------------------------------------
1 | Aarav Patel | Computer Science | 3
2 | Meera Nair | Computer Science | 2
3 | Rohan Verma | Data Science | 3
4 | Ananya Iyer | Electronics | 4
5 | Kabir Singh | Data Science | 1

=== Query 2: Students in Computer Science (Parameterized) ===
student_id | student_name | department | year
------------------------------------------------------------
1 | Aarav Patel | Computer Science | 3
2 | Meera Nair | Computer Science | 2

=== Query 3: Filter students using WHERE (year >= 3, Parameterized) ===
student_id | student_name | department | year
------------------------------------------------------------
1 | Aarav Patel | Computer Science | 3
3 | Rohan Verma | Data Science | 3
4 | Ananya Iyer | Electronics | 4

=== Query 4: Sort students using ORDER BY (year DESC, student_name ASC) ===
student_id | student_name | department | year
------------------------------------------------------------
4 | Ananya Iyer | Electronics | 4
1 | Aarav Patel | Computer Science | 3
3 | Rohan Verma | Data Science | 3
2 | Meera Nair | Computer Science | 2
5 | Kabir Singh | Data Science | 1

=== Query 5: Count total number of students ===
total_students
------------------------------------------------------------
5

=== Query 6: Join Students and Enrollments ===
student_id | student_name | course_id | marks
------------------------------------------------------------
1 | Aarav Patel | 101 | 88
1 | Aarav Patel | 102 | 92
2 | Meera Nair | 101 | 76
2 | Meera Nair | 103 | 84
3 | Rohan Verma | 102 | 95
3 | Rohan Verma | 101 | 81
4 | Ananya Iyer | 103 | 70
5 | Kabir Singh | 102 | 78

=== Query 7: Join Students, Courses, and Enrollments ===
student_name | department | course_name | credits | marks
------------------------------------------------------------
Aarav Patel | Computer Science | Database Systems | 4 | 88
Aarav Patel | Computer Science | Python Programming | 3 | 92
Meera Nair | Computer Science | Database Systems | 4 | 76
Meera Nair | Computer Science | Computer Networks | 4 | 84
Rohan Verma | Data Science | Python Programming | 3 | 95
Rohan Verma | Data Science | Database Systems | 4 | 81
Ananya Iyer | Electronics | Computer Networks | 4 | 70
Kabir Singh | Data Science | Python Programming | 3 | 78

=== Query 8: Average marks for each course ===
course_id | course_name | avg_marks
------------------------------------------------------------
101 | Database Systems | 81.67
102 | Python Programming | 88.33
103 | Computer Networks | 77.0

=== Query 9: Students with marks above overall average ===
student_id | student_name | course_name | marks
------------------------------------------------------------
3 | Rohan Verma | Python Programming | 95
1 | Aarav Patel | Python Programming | 92
1 | Aarav Patel | Database Systems | 88
2 | Meera Nair | Computer Networks | 84

=== Query 10: Course with the highest average marks ===
course_id | course_name | avg_marks
------------------------------------------------------------
102 | Python Programming | 88.33
```
