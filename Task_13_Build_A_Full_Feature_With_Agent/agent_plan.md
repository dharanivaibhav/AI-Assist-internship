# Agent Implementation Plan: Student Task Manager with Search & Filters (Task 13)

## 1. Problem Statement
Students managing multiple assignments need a quick way to store tasks, view their task list, search tasks by partial title keywords, and filter tasks by completion status (`all`, `pending`, `completed`) without fragile crashes on empty searches or invalid filter inputs.

---

## 2. Feature Requirements
1. **Add Tasks:** Allow adding tasks with a validated non-empty title, optional course, and completion state (`False` by default).
2. **View Tasks:** Return/display all tasks cleanly.
3. **Search by Title:** Support case-insensitive partial-keyword search on task titles.
4. **Status Filtering:** Filter by `"all"`, `"pending"`, or `"completed"`.
5. **Combined Search + Filter:** Allow searching within a chosen status filter.
6. **Edge-Case Handling:**
   - Empty or whitespace-only search input returns all tasks (respecting the active status filter).
   - Invalid filter values (e.g., `"archived"`, non-strings) raise a clear `ValueError`.
   - Non-string search inputs raise `ValueError`.
7. **Sample Data & CLI Demo:** Provide realistic fictional student tasks when run directly.
8. **Automated Unit Tests:** Cover every feature and edge case in `tests/test_main.py`.

---

## 3. Implementation Steps
1. **Step 1 — Design & Plan:** Define module structure, data shape (`id`, `title`, `course`, `completed`), validation helpers, and expected outputs (this document).
2. **Step 2 — Implement Core Module (`main.py`):**
   - Define `VALID_FILTERS = ("all", "pending", "completed")`.
   - Implement `TaskManager` (or clean stateful functions backed by a `list[dict]`) with `add_task`, `view_tasks`, `complete_task`, `search_tasks`, `filter_tasks`, `search_and_filter_tasks`, `load_sample_tasks`, and a CLI/demo runner.
3. **Step 3 — Write Unit Tests (`tests/test_main.py`):**
   - Test adding tasks, viewing tasks, sample data loading, partial keyword search, all three status filters, combined search+filter, empty search input, and invalid filter/title errors.
4. **Step 4 — Review & Refine:**
   - Run `python -B -m unittest discover -s tests -v`.
   - Inspect `main.py` and `tests/test_main.py` for defensive copying, boolean ID checks, or redundant code, apply fixes if needed, and re-run tests.
5. **Step 5 — Document:**
   - Record real observations in `implementation_notes.md`, `diff_review.md`, `agent_review_notes.md`, and `README.md`.

---

## 4. Files Involved
- `main.py` — Core Student Task Manager application with search and filtering.
- `requirements.txt` — Documents zero third-party dependencies (Python standard library only).
- `tests/test_main.py` — `unittest` suite for all features and edge cases.
- `agent_plan.md` — Upfront agent planning document.
- `implementation_notes.md` — Technical notes explaining how each feature works.
- `diff_review.md` — Review of key code changes and edge-case safeguards.
- `agent_review_notes.md` — Honest reflection on agent strengths, issues caught, and improvements.
- `README.md` — Setup, usage, testing, and workflow summary.

---

## 5. Expected Output
- Running `python -B main.py` prints the sample task list, partial search results (e.g., `"python"`), filtered views (`pending`, `completed`), and graceful handling of an invalid filter example.
- Running `python -B -m unittest discover -s tests -v` passes all unit tests with `OK`.

---

## 6. Testing Strategy
- Use Python's built-in `unittest` module so tests run on any Python 3 installation with zero external setup.
- Test both happy paths and invalid-input paths (`""`, `"   "`, `None`, invalid filter `"urgent"`, invalid ID).
