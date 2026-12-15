# Student Task Management API Documentation

Base URL (local development): `http://127.0.0.1:5000`

All endpoints accept and return `application/json`. Data is stored in memory while the server is running.

---

## 1. HTTP Endpoints

### 1.1 Health Check
- **Endpoint:** `GET /health`
- **Parameters:** None
- **Success Response (`200 OK`):**
```json
{
  "status": "ok",
  "service": "student-task-api"
}
```

---

### 1.2 Create a Student Task
- **Endpoint:** `POST /tasks`
- **Request Body (JSON):**
  - `student_name` (`string`, **required**): Non-empty student name.
  - `title` (`string`, **required**): Non-empty task title.
  - `course` (`string`, optional): Course name. Defaults to `"General"`.
  - `priority` (`string`, optional): `"low"`, `"medium"`, or `"high"`. Defaults to `"medium"`.
  - `due_date` (`string`, optional): Non-empty due date string (e.g., `"2026-12-20"`), or `null`.

- **Valid Example Request (PowerShell):**
```powershell
Invoke-RestMethod -Method Post -Uri "http://127.0.0.1:5000/tasks" `
  -ContentType "application/json" `
  -Body '{"student_name":"Aarav Patel","title":"Submit Python Lab 3","course":"CS101","priority":"high","due_date":"2026-12-20"}'
```

- **Valid Example Request (`curl`):**
```bash
curl -X POST http://127.0.0.1:5000/tasks \
  -H "Content-Type: application/json" \
  -d '{"student_name":"Aarav Patel","title":"Submit Python Lab 3","course":"CS101","priority":"high","due_date":"2026-12-20"}'
```

- **Success Response (`201 Created`):**
```json
{
  "message": "Task created successfully.",
  "task": {
    "id": 1,
    "student_name": "Aarav Patel",
    "title": "Submit Python Lab 3",
    "course": "CS101",
    "priority": "high",
    "due_date": "2026-12-20",
    "completed": false
  }
}
```

- **Invalid-Input Example (`priority` not in allowed list):**
```bash
curl -X POST http://127.0.0.1:5000/tasks \
  -H "Content-Type: application/json" \
  -d '{"student_name":"Aarav Patel","title":"Study","priority":"urgent"}'
```
- **Error Response (`400 Bad Request`):**
```json
{
  "error": "Invalid priority 'urgent'. Allowed values: low, medium, high."
}
```

---

### 1.3 List All Tasks
- **Endpoint:** `GET /tasks`
- **Query Parameters (optional):**
  - `status`: `"pending"` or `"completed"`
  - `student_name`: Case-insensitive exact student name match

- **Valid Example Request:**
```bash
curl "http://127.0.0.1:5000/tasks?status=pending"
```

- **Success Response (`200 OK`):**
```json
{
  "count": 1,
  "tasks": [
    {
      "id": 1,
      "student_name": "Aarav Patel",
      "title": "Submit Python Lab 3",
      "course": "CS101",
      "priority": "high",
      "due_date": "2026-12-20",
      "completed": false
    }
  ]
}
```

- **Invalid-Input Example (`status=archived`):**
```bash
curl "http://127.0.0.1:5000/tasks?status=archived"
```
- **Error Response (`400 Bad Request`):**
```json
{
  "error": "Invalid status filter 'archived'. Allowed values: pending, completed."
}
```

---

### 1.4 Get Single Task by ID
- **Endpoint:** `GET /tasks/<task_id>`
- **Path Parameter:** `task_id` (`integer`)
- **Success Response (`200 OK`):**
```json
{
  "task": {
    "id": 1,
    "student_name": "Aarav Patel",
    "title": "Submit Python Lab 3",
    "course": "CS101",
    "priority": "high",
    "due_date": "2026-12-20",
    "completed": false
  }
}
```
- **Error Response (`404 Not Found`):**
```json
{
  "error": "Task with ID 999 was not found."
}
```

---

### 1.5 Mark Task as Completed
- **Endpoint:** `PATCH /tasks/<task_id>/complete`
- **Path Parameter:** `task_id` (`integer`)
- **Valid Example Request:**
```bash
curl -X PATCH http://127.0.0.1:5000/tasks/1/complete
```
- **Success Response (`200 OK`):**
```json
{
  "message": "Task marked as completed.",
  "task": {
    "id": 1,
    "student_name": "Aarav Patel",
    "title": "Submit Python Lab 3",
    "course": "CS101",
    "priority": "high",
    "due_date": "2026-12-20",
    "completed": true
  }
}
```
- **Error Response (`404 Not Found`):**
```json
{
  "error": "Task with ID 999 was not found."
}
```

---

### 1.6 Delete a Task
- **Endpoint:** `DELETE /tasks/<task_id>`
- **Path Parameter:** `task_id` (`integer`)
- **Valid Example Request:**
```bash
curl -X DELETE http://127.0.0.1:5000/tasks/1
```
- **Success Response (`200 OK`):**
```json
{
  "message": "Task deleted successfully.",
  "task": {
    "id": 1,
    "student_name": "Aarav Patel",
    "title": "Submit Python Lab 3",
    "course": "CS101",
    "priority": "high",
    "due_date": "2026-12-20",
    "completed": true
  }
}
```
- **Error Response (`404 Not Found`):**
```json
{
  "error": "Task with ID 999 was not found."
}
```

---

## 2. Python Service Functions (`main.py`)

| Function | Parameters | Return Value | Exceptions Raised |
| --- | --- | --- | --- |
| `create_task(student_name, title, course="General", priority="medium", due_date=None)` | `str`, `str`, `Optional[str]`, `Optional[str]`, `Optional[str]` | `dict` (created task) | `TaskValidationError` |
| `list_tasks(status=None, student_name=None)` | `Optional[str]`, `Optional[str]` | `list[dict]` | `TaskValidationError` |
| `get_task(task_id)` | `int` | `dict` | `TaskNotFoundError` |
| `mark_task_completed(task_id)` | `int` | `dict` (with `completed=True`) | `TaskNotFoundError` |
| `remove_task(task_id)` | `int` | `dict` (deleted task) | `TaskNotFoundError` |
| `reset_tasks()` | None | `None` | None |

### Python Function Example
```python
import main

main.reset_tasks()
task = main.create_task("Aarav Patel", "Read Chapter 2", course="Math", priority="high")
print(task["id"], task["completed"])  # 1 False

completed = main.mark_task_completed(task["id"])
print(completed["completed"])  # True
```
