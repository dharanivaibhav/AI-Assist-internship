# Product Requirements Document: Student Productivity Planner (Task 30)

## 1. Problem Statement
Students juggle assignments, exam prep, lab deadlines, and daily study tasks across multiple courses. Sticky notes and plain text lists make it hard to track priorities, due dates, completion progress, and search older tasks—while generic cloud tools often feel cluttered for focused daily planning.

## 2. Target Users
- College/university students and coding bootcamp/internship learners managing personal coursework and project deadlines.

## 3. Functional Requirements
- **FR-1 (Landing & Accounts):** Landing page (`/`), user registration (`/register`), login (`/login`), and logout (`/logout`).
- **FR-2 (Task CRUD):** Authenticated users can create, view, edit, toggle completion, and delete tasks with `title`, `description`, `priority` (`low`, `medium`, `high`), and optional `due_date` (`YYYY-MM-DD`).
- **FR-3 (Search & Filtering):** Dashboard supports filtering by status (`all`, `pending`, `completed`), priority (`all`, `low`, `medium`, `high`), and keyword search (`q`) across `title` and `description`.
- **FR-4 (Productivity Summary):** Dashboard displays total tasks, completed count, pending count, completion rate (`%`), and high-priority pending count.
- **FR-5 (Data Isolation):** Users can access, edit, toggle, and delete **only** their own tasks.

## 4. Non-Functional Requirements
- **Security:** Salted password hashing (`werkzeug.security`), Flask cookie sessions, server-side input validation, parameterized SQL (`?`), and environment-based secrets (`.env.example` + `.gitignore`).
- **Usability & Responsiveness:** Clean mobile- and desktop-friendly HTML5/CSS3 layout with visible focus outlines and clear validation messages.
- **Testability:** Modular `models.py`, `config.py`, and `create_app()` factory covered by automated `pytest` suites.
