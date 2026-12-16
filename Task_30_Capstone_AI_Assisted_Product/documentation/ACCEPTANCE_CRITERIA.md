# Acceptance Criteria (Task 30)

- **AC-1 (Auth & Password Safety):** Registration hashes passwords before saving to SQLite; invalid login returns `401` without exposing whether the username exists; unauthenticated requests to `/dashboard` redirect to `/login`.
- **AC-2 (Validation):** Blank titles, titles > 120 chars, invalid priorities, or invalid due dates (`YYYY-MM-DD`) return `400` with a clear error message.
- **AC-3 (User Isolation):** User B requesting `/tasks/<id>/edit`, `/tasks/<id>/toggle`, or `/tasks/<id>/delete` for User A's task receives `404`.
- **AC-4 (Search & Filter):** Filtering `status=completed` returns only completed tasks; keyword search matches partial strings case-insensitively; summary counts match actual task rows.
