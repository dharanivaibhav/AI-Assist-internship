# Demo Video Recording Plan & Script (Task 30)

> **Honest Status:** **Not yet recorded** (`Demo Video Link: [Pending recording]`). Do not link a placeholder URL until the real walkthrough video is recorded.

## Recording Instructions
1. Start the app locally: `python -B app.py` and open `http://127.0.0.1:5030`.
2. Record a 2–3 minute screen capture (e.g., OBS Studio / Loom / Clipchamp) at 1080p.
3. Follow the 8-scene walkthrough script below:

| Scene | Screen / Action | What to Explain |
| --- | --- | --- |
| 1 | **Landing Page (`/`)** | Introduce the Student Productivity Planner and key features. |
| 2 | **Registration & Login (`/register`, `/login`)** | Register a sample student account (`student_demo`), explain password hashing & sessions. |
| 3 | **Dashboard Overview (`/dashboard`)** | Show the 5 productivity summary cards (`Total`, `Completed`, `Pending`, `Completion Rate`, `High Priority Pending`). |
| 4 | **Create Task** | Add a high-priority task with a due date and notes. |
| 5 | **Edit Task (`/tasks/<id>/edit`)** | Update priority, due date, and notes. |
| 6 | **Complete Task** | Click `Mark Complete` and point out the updated completion percentage. |
| 7 | **Filter & Search** | Filter by `Pending` / `Completed` / `Priority` and search by keyword. |
| 8 | **Log Out** | Click `Log Out` and show that `/dashboard` now redirects back to `/login`. |
