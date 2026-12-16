# API Endpoint Documentation: FastAPI Task Manager (Task 20)

Base URL (local): `http://127.0.0.1:8000`  
Interactive Swagger UI: `http://127.0.0.1:8000/docs`  
OpenAPI Schema: `http://127.0.0.1:8000/openapi.json`

---

## 1. Welcome Endpoint
- **Method & Path:** `GET /`
- **Response (`200 OK`):**
```json
{
  "message": "Welcome to the FastAPI Task Management REST API!",
  "docs_url": "/docs",
  "openapi_url": "/openapi.json"
}
```

## 2. Get All Tasks
- **Method & Path:** `GET /tasks`
- **Response (`200 OK`):** Array of `TaskResponse` objects (`id`, `title`, `description`, `priority`, `completed`).

## 3. Get Task by ID
- **Method & Path:** `GET /tasks/{task_id}`
- **Success (`200 OK`):** Returns matching `TaskResponse`.
- **Errors:**
  - `400 Bad Request`: `task_id <= 0` (`"Task ID must be a positive integer."`)
  - `404 Not Found`: ID does not exist
  - `422 Unprocessable Content`: Non-integer `task_id` (e.g., `/tasks/abc`)

## 4. Create a Task
- **Method & Path:** `POST /tasks`
- **Request Body (`TaskCreate`):**
  - `title` (`string`, required, 1–120 non-whitespace chars)
  - `description` (`string`, optional, default `""`, max 500 chars)
  - `priority` (`"low" | "medium" | "high"`, optional, default `"medium"`)
- **Success (`201 Created`):** Created `TaskResponse` (`completed: false`).
- **Error (`422`):** Blank title (`"   "`), missing `title`, or invalid `priority`.

## 5. Update an Existing Task
- **Method & Path:** `PUT /tasks/{task_id}`
- **Request Body (`TaskUpdate`):** Any non-empty subset of `title`, `description`, `priority`, `completed`.
- **Success (`200 OK`):** Updated `TaskResponse`.
- **Errors:** `400` (empty body `{}` or `task_id <= 0`), `404` (not found), `422` (invalid field values).

## 6. Delete a Task
- **Method & Path:** `DELETE /tasks/{task_id}`
- **Success (`200 OK`):** `{"message": "Task #<id> deleted successfully.", "deleted_task": {...}}`
- **Errors:** `400` (`task_id <= 0`), `404` (not found), `422` (non-integer ID).
