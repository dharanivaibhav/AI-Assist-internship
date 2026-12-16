# Technical Architecture (TASK-34)

- **Backend (`app/app.py`, `app/db.py`):** Flask routes cleanly separated from SQLite parameterized queries (`?`) and shortlisting logic.
- **Database (`SQLite`):** Four relational tables (`students`, `companies`, `placement_drives`, `drive_attendance`) with foreign keys and unique `roll_no` / `(drive_id, student_id)` constraints.
- **Role-Safe Integrity Rule:** `update_student_profile()` compares old vs. new `cgpa` and `arrears`; any change automatically resets `academic_verified = 0` until placement staff explicitly approves on `/admin`.
