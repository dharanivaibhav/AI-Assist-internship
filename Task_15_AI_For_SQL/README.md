# Task 15: AI for SQL (Student Course Management Database)

## Project Overview
This project uses Python and SQLite to build a **Student Course Management Database**, execute 10 progressively more advanced SQL queries (from basic `SELECT` to multi-table `JOIN`s, `GROUP BY` aggregations, and subqueries), and manually verify every query result against expected calculations.

## Database Structure & Relationships
Defined in [`schema.sql`](./schema.sql) and populated with fictional student records in [`sample_data.sql`](./sample_data.sql):

1. **`Students`** (`student_id` PK, `student_name`, `department`, `year`) — 5 fictional students.
2. **`Courses`** (`course_id` PK, `course_name`, `credits`) — 3 courses.
3. **`Enrollments`** (`enrollment_id` PK, `student_id` FK -> `Students.student_id`, `course_id` FK -> `Courses.course_id`, `marks`) — 8 enrollments.

Relationships:
- One student can have many enrollments (`1:N` between `Students` and `Enrollments`).
- One course can have many enrollments (`1:N` between `Courses` and `Enrollments`).
- Together, `Enrollments` models a many-to-many (`M:N`) relationship between students and courses with a `marks` score.

## Technologies Used
- **Python 3**
- **SQLite 3** (Python standard library `sqlite3` module)
- **SQL**

## Files Included
- [`schema.sql`](./schema.sql) — Table definitions and foreign key constraints.
- [`sample_data.sql`](./sample_data.sql) — Fictional sample students, courses, and marks.
- [`queries.sql`](./queries.sql) — All 10 SQL queries from basic `SELECT` to `GROUP BY` + subquery.
- [`database.py`](./database.py) — Python script that creates the database, runs parameterized helpers and all 10 queries, and prints tabular results.
- [`query_explanations.md`](./query_explanations.md) — Detailed explanation of all 10 queries.
- [`query_results.md`](./query_results.md) — Expected vs. actual verification table and captured terminal output.
- [`sql_corrections.md`](./sql_corrections.md) — Example of an incorrect AI-generated SQL query (`WHERE e.marks > AVG(e.marks)`) and its corrected subquery version.
- [`requirements.txt`](./requirements.txt) — Documents zero external dependencies (Python standard library only).

## How to Create the Database and Execute Queries
From inside `Task_15_AI_For_SQL`:

```powershell
# Run against an in-memory SQLite database (no extra files left behind)
python -B database.py

# Or create and inspect a physical SQLite database file
python -B database.py --db student_courses.db
```

## What I Learned
- Aggregate functions such as `AVG()` cannot be placed directly in a `WHERE` clause; they require a scalar subquery or `HAVING` after `GROUP BY`.
- Calculating expected query outputs manually on a small sample dataset catches subtle join, rounding, and ordering errors right away.
- Queries accepting user input (such as department name or minimum year) must always use parameterized `?` placeholders rather than string formatting.
