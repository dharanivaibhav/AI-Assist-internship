# Task 9: Documentation With AI (Student Task Management API)

## Project Overview
This project is a beginner-friendly **Student Task Management REST API** built with Python and Flask. It allows students and client applications to create, list, filter, complete, and delete study tasks over HTTP JSON endpoints, while demonstrating how to draft, verify, and correct AI-generated technical documentation.

---

## Features
- Create student tasks with `student_name`, `title`, `course`, `priority` (`low`, `medium`, `high`), and optional `due_date`.
- List all tasks or filter by `status` (`pending` or `completed`) and `student_name`.
- Fetch a single task by numeric `id`.
- Mark tasks as completed (`PATCH /tasks/<task_id>/complete`).
- Delete tasks (`DELETE /tasks/<task_id>`).
- Strict input validation returning clear `400 Bad Request` and `404 Not Found` JSON error responses.
- Full docstrings across all helper functions and route handlers.

---

## Technologies Used
- **Python 3** (tested on Python 3.14.4)
- **Flask 3.1.3** (`requirements.txt`)
- **unittest** (Python standard library) for automated API and unit testing

---

## Installation Instructions (Fresh Machine Setup)

1. Navigate into this task directory after cloning the repository:
   ```powershell
   cd Task_9_Documentation_With_AI
   ```
2. Create and activate a Python virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
   *(On macOS/Linux: `source .venv/bin/activate`)*
3. Install the project dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

---

## Execution Commands

Start the API server locally on `http://127.0.0.1:5000`:

```powershell
python main.py
```

---

## Usage Examples

### 1. Check Server Health (Valid)
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/health"
```
Expected response:
```json
{
  "status": "ok",
  "service": "student-task-api"
}
```

### 2. Create a Student Task (Valid)
```powershell
Invoke-RestMethod -Method Post -Uri "http://127.0.0.1:5000/tasks" `
  -ContentType "application/json" `
  -Body '{"student_name":"Aarav Patel","title":"Submit Python Lab 3","course":"CS101","priority":"high","due_date":"2026-12-20"}'
```

### 3. Send Invalid Input (Error Handling Example)
```bash
curl -X POST http://127.0.0.1:5000/tasks \
  -H "Content-Type: application/json" \
  -d '{"student_name":"Aarav Patel","title":"Study","priority":"urgent"}'
```
Returns HTTP `400 Bad Request`:
```json
{
  "error": "Invalid priority 'urgent'. Allowed values: low, medium, high."
}
```

---

## API & Function Documentation
Complete endpoint specs, query parameters, status codes, error payloads, and Python function signatures are documented in [`api_docs.md`](./api_docs.md).

Summary of HTTP endpoints:
- `GET /health` — Service health check (`200`)
- `GET /tasks` — List tasks with optional `status` and `student_name` filters (`200` / `400`)
- `POST /tasks` — Create a new student task (`201` / `400`)
- `GET /tasks/<task_id>` — Retrieve a single task by ID (`200` / `404`)
- `PATCH /tasks/<task_id>/complete` — Mark a task as completed (`200` / `404`)
- `DELETE /tasks/<task_id>` — Delete a task by ID (`200` / `404`)

---

## Testing Instructions

Run the automated test suite from inside `Task_9_Documentation_With_AI`:

```powershell
python -m unittest discover -s tests -v
```

All 6 test cases in [`tests/test_main.py`](./tests/test_main.py) pass, covering health check, task creation/retrieval, filtering, completion/deletion, invalid-input `400` responses, and missing-task `404` responses.

---

## Files Included
- [`main.py`](./main.py) — Student Task Management Flask API and core functions with docstrings.
- [`api_docs.md`](./api_docs.md) — Detailed REST endpoint and Python function reference.
- [`requirements.txt`](./requirements.txt) — Pinned runtime dependency (`Flask==3.1.3`).
- [`documentation_review.md`](./documentation_review.md) — Review log comparing the AI-generated draft against the real code.
- [`tests/test_main.py`](./tests/test_main.py) — Automated `unittest` suite.

---

## What I Learned
- AI tools frequently hallucinate generic conventions (such as `uvicorn` startup commands, `/api/v1` prefixes, or `204` status codes) unless checked against the actual implementation.
- Running every installation, startup, curl/PowerShell, and test command from scratch ensures that new contributors on a fresh machine will not hit broken instructions.
- Writing clear docstrings alongside code makes generating accurate API documentation much faster and easier to verify.
