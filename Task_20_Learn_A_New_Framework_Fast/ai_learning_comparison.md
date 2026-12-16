# AI Learning Comparison: FastAPI & Official Documentation (Task 20)

| Topic | What AI Explained | Official Docs / Real Behavior Check | Final Decision |
| --- | --- | --- | --- |
| **Routing & Status Codes** | `@app.get`, `@app.post(..., status_code=201)`, `@app.put`, `@app.delete` | Matched FastAPI `0.142.2` docs accurately. | Used directly in `main.py`. |
| **Pydantic Validators** | AI initially suggested Pydantic v1 `@validator("title")` and `.dict()`. | Pydantic `2.13.5` official docs recommend `@field_validator` + `@classmethod` and `.model_dump()`. | Upgraded `models.py` and `main.py` to Pydantic v2 syntax. |
| **Blank String Validation** | Claimed `Field(..., min_length=1)` rejects empty inputs. | `"   "` has `len == 3`, so `min_length=1` alone lets blank spaces pass! | Added `@field_validator` trimming and rejecting blank titles. |
| **Empty `PUT` Payload** | Did not guard against `{}` when all `TaskUpdate` fields are `Optional`. | `{}` passes Pydantic validation and performs a no-op unless checked explicitly. | Added `if not updates: raise HTTPException(status_code=400)` in `main.py`. |
| **Swagger UI Setup** | Explained `/docs` works automatically out of the box. | Confirmed via `TestClient` (`GET /docs` returns `200` with Swagger UI HTML). | Documented `/docs` and `/openapi.json` in `README.md`. |
| **Testing Dependencies** | Mentioned `TestClient` without noting extra HTTP client dependency. | Running tests showed Starlette uses `httpx` (and printed a deprecation warning noting `httpx2`). | Pinned `httpx==0.28.1` and `pytest==9.2.0` in `requirements.txt`. |
