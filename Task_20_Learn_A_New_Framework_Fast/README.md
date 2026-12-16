# Task 20: Learn a New Framework Fast (FastAPI Task Management API)

## Project Overview
This project demonstrates learning **FastAPI** rapidly with AI assistance and verifying every concept against official FastAPI and Pydantic v2 documentation. It implements a clean **Task Management REST API** with Pydantic validation, automatic Swagger UI documentation, and automated endpoint tests.

## Framework Introduction
**FastAPI** is a modern Python web framework built on Starlette and Pydantic. Using standard Python type annotations, it automatically validates JSON payloads, serializes responses, and generates interactive OpenAPI/Swagger documentation at `/docs`.

## Features
- `GET /` — Welcome message with links to Swagger UI (`/docs`) and OpenAPI schema (`/openapi.json`).
- `GET /tasks` — List all tasks from the in-memory sample database.
- `GET /tasks/{task_id}` — Fetch a single task by ID (`400` if `<= 0`, `404` if missing, `422` if non-integer).
- `POST /tasks` — Create a new task validated with Pydantic v2 (`201 Created`, `422` on blank/invalid input).
- `PUT /tasks/{task_id}` — Update an existing task (`200 OK`, `400` on empty update body or non-positive ID, `404` if missing).
- `DELETE /tasks/{task_id}` — Delete a task by ID (`200 OK`, `400`/`404` error handling).

## Technology Stack
- **Python 3.14.4**
- **FastAPI 0.142.2**
- **Pydantic 2.13.5**
- **Uvicorn 0.54.0**
- **httpx 0.28.1** & **unittest** / **pytest 9.2.0**

## Files Included
- [`main.py`](./main.py) — FastAPI application, routes, in-memory seed store, and error handlers.
- [`models.py`](./models.py) — Pydantic v2 `TaskCreate`, `TaskUpdate`, and `TaskResponse` schemas with `@field_validator`.
- [`requirements.txt`](./requirements.txt) — Pinned dependencies (`fastapi`, `pydantic`, `uvicorn`, `httpx`, `pytest`).
- [`test_main.py`](./test_main.py) — Automated endpoint, Swagger, and validation tests (`4 / 4` pass).
- [`api_documentation.md`](./api_documentation.md) — Endpoint specifications and error codes.
- [`learning_log.md`](./learning_log.md) — Learning reflections, challenges, and official documentation links.
- [`ai_learning_comparison.md`](./ai_learning_comparison.md) — Comparison of AI explanations vs. official docs & runtime behavior.
- [`test_results.txt`](./test_results.txt) — Recorded test and live `uvicorn` probe outputs.

## Installation Instructions
```powershell
cd Task_20_Learn_A_New_Framework_Fast
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## How to Run the Application
```powershell
python -B -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

## API Endpoint Documentation & Swagger UI
- Full endpoint reference: [`api_documentation.md`](./api_documentation.md)
- While `uvicorn` is running, open **`http://127.0.0.1:8000/docs`** in your browser to inspect and test every endpoint interactively via FastAPI's built-in **Swagger UI**, or visit **`http://127.0.0.1:8000/openapi.json`** for the raw OpenAPI schema.

## Testing Instructions
```powershell
python -B -m unittest test_main.py -v
```
All **4 / 4** tests in [`test_main.py`](./test_main.py) passed (`0.582s`), and live `uvicorn` startup + `GET /` and `GET /tasks` probes succeeded.

## What I Learned
- FastAPI + Pydantic v2 makes building validated REST APIs and Swagger docs remarkably fast once you verify v2 syntax (`@field_validator`, `model_dump(exclude_unset=True)`).
- Official docs and real test execution catch details AI explanations often skip, such as whitespace-only strings bypassing `min_length=1` and `TestClient`'s `httpx` dependency.
- Official links: [FastAPI Docs](https://fastapi.tiangolo.com/) | [Pydantic v2 Docs](https://docs.pydantic.dev/latest/)
