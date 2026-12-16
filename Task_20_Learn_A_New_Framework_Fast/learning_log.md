# FastAPI Learning Log (Task 20)

## 1. What FastAPI Is
**FastAPI** is a modern, high-performance Python web framework for building APIs based on standard Python type hints. It combines **Starlette** (for async/HTTP routing and ASGI) and **Pydantic** (for automatic request parsing, data validation, and JSON serialization), and automatically generates interactive **Swagger UI** (`/docs`) and **OpenAPI** (`/openapi.json`) schemas from your Python code.

## 2. Why FastAPI Was Selected
- **Built-in Data Validation:** Request schemas defined with Pydantic `BaseModel` validate types, lengths, and literals automatically.
- **Automatic Interactive Docs:** Every route immediately appears in `/docs` (Swagger UI) without maintaining a separate YAML spec.
- **Beginner-Friendly & Concise:** Clean `@app.get`, `@app.post`, `@app.put`, `@app.delete` decorators and clear Python type hints.

## 3. What AI Explained Correctly
- Route decorators (`@app.get`, `@app.post`, `@app.put`, `@app.delete`), `HTTPException`, and `status.HTTP_201_CREATED`.
- Running the ASGI server locally with `uvicorn main:app --reload`.
- Automatic Swagger UI generation at `/docs` and OpenAPI JSON at `/openapi.json`.
- Using `TestClient(app)` for fast in-process API endpoint testing without starting an external server.

## 4. What Needed Checking in Official Documentation
1. **Pydantic v2 Validators & `model_dump`:**
   - Older AI examples used Pydantic v1's `@validator` and `.dict()`. Checking Pydantic v2 docs (`https://docs.pydantic.dev/latest/`) confirmed the modern pattern is `@field_validator(...)` paired with `@classmethod` and `payload.model_dump(exclude_unset=True)` for partial/optional updates.
2. **Whitespace-Only Strings vs. `min_length=1`:**
   - Pydantic's `Field(..., min_length=1)` counts spaces, meaning `"   "` has length `3` and passes `min_length=1`! Adding an explicit `@field_validator("title")` that strips and rejects blank strings solved this.
3. **Positive ID Validation:**
   - FastAPI automatically returns `422` for non-integer path params (like `/tasks/abc`), while negative or zero IDs (`/tasks/0`, `/tasks/-5`) needed an explicit check (`_validate_positive_id`) to return `400 Bad Request`.
4. **Testing Client Dependency (`httpx` / `httpx2`):**
   - `TestClient` in FastAPI `0.142.2` / Starlette `1.7.0` requires an HTTP client package (`httpx`) at runtime and even emitted a `StarletteDeprecationWarning` recommending `httpx2` in newer Starlette versions—something only running the real test suite revealed.

## 5. Challenges Faced & How Errors Were Fixed
- **Challenge 1:** Cold startup of `uvicorn` took slightly over 2 seconds on the first import, causing an initial connection check to fire too early. **Fix:** Added a readiness retry loop when probing the local server, confirming `GET /` and `GET /tasks` returned `200 OK`.
- **Challenge 2:** Empty `PUT /tasks/{task_id}` payload `{}` would pass `TaskUpdate` since all update fields are optional. **Fix:** Checked `if not updates:` after `payload.model_dump(exclude_unset=True)` and raised `HTTPException(status_code=400)`.

## 6. Official Documentation Links
- FastAPI Official Documentation: https://fastapi.tiangolo.com/
- FastAPI Tutorial (User Guide): https://fastapi.tiangolo.com/tutorial/
- FastAPI Testing Docs: https://fastapi.tiangolo.com/tutorial/testing/
- Pydantic v2 Documentation: https://docs.pydantic.dev/latest/

## 7. What I Learned
- AI accelerates learning a new framework dramatically, but official docs and live test runs are essential for catching version shifts (Pydantic v1 -> v2) and subtle validation edge cases (`"   "`).
