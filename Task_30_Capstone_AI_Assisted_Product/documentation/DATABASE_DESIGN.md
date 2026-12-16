# Database Design (Task 30)

SQLite database with foreign-key enforcement (`PRAGMA foreign_keys = ON;`).

## `users` Table
| Column | Type | Constraints | Description |
| --- | --- | --- | --- |
| `id` | `INTEGER` | `PRIMARY KEY AUTOINCREMENT` | Unique user ID |
| `username` | `TEXT` | `NOT NULL UNIQUE` | Login handle (3–30 chars) |
| `password_hash` | `TEXT` | `NOT NULL` | Salted hash from Werkzeug |
| `created_at` | `TEXT` | `NOT NULL` | UTC ISO-8601 timestamp |

## `tasks` Table
| Column | Type | Constraints | Description |
| --- | --- | --- | --- |
| `id` | `INTEGER` | `PRIMARY KEY AUTOINCREMENT` | Unique task ID |
| `user_id` | `INTEGER` | `NOT NULL`, `FOREIGN KEY -> users(id)` | Owner user ID |
| `title` | `TEXT` | `NOT NULL` | Task title (1–120 chars) |
| `description` | `TEXT` | `NOT NULL DEFAULT ''` | Optional notes (0–500 chars) |
| `priority` | `TEXT` | `NOT NULL DEFAULT 'medium'` | `'low'`, `'medium'`, or `'high'` |
| `due_date` | `TEXT` | `NOT NULL DEFAULT ''` | Optional `YYYY-MM-DD` date |
| `completed` | `INTEGER` | `NOT NULL DEFAULT 0` | `0` (pending) or `1` (completed) |
| `created_at` | `TEXT` | `NOT NULL` | UTC `YYYY-MM-DD` date |
