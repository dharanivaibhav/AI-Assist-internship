# Implementation Review (Task 14)

## 1. How the Specification Guided Development
Writing [`specification.md`](./specification.md), [`user_stories.md`](./user_stories.md), [`data_model.md`](./data_model.md), and [`api_specification.md`](./api_specification.md) before writing `main.py` locked down:
- Exact field names (`task_id`, `title`, `description`, `status`, `created_date`)
- Exact length bounds (`title` 1–120 chars, `description` 0–500 chars)
- Exact allowed status values (`pending`, `in_progress`, `completed`)
- Exact exception classes (`ValidationError`, `TaskNotFoundError`)

This eliminated guesswork during code generation and gave [`tests/test_main.py`](./tests/test_main.py) clear acceptance criteria to assert against.

---

## 2. How the Implementation Was Generated
Using the four specification files as the contract, `StudentTaskSystem` in [`main.py`](./main.py) was implemented with SQLite persistence (`:memory:` or file path), context-manager cleanup (`__enter__`, `__exit__`, `close()`), parameterized SQL queries, and dedicated validation helpers.

---

## 3. What Did Not Match the Specification
During the spec-vs-code comparison recorded in [`gap_analysis.md`](./gap_analysis.md), one subtle mismatch was found:
- **SQL `LIKE` Wildcard Leakage in `search_tasks()`:** FR-6 requires *partial keyword matching* (literal substring semantics). The first implementation passed `f"%{cleaned}%"` directly into SQLite `LIKE ?`, meaning characters like `%` or `_` in a search keyword behaved as SQL wildcards rather than literal characters (so `"100%"` matched `"1000"`).

---

## 4. Corrections Made
1. Updated `search_tasks()` in [`main.py`](./main.py) to escape `\`, `%`, and `_` and use `LIKE ? ESCAPE '\'`.
2. Added a test case in [`tests/test_main.py`](./tests/test_main.py) verifying that searching `"100%"` matches `"Cover SQLite testing 100%"` and does **not** match `"Feature branch workflow 1000"`.

---

## 5. Final Testing Results
- Executed `python -B -m unittest discover -s tests -v`: **6 / 6 tests passed (`OK`)** in `0.031s`.
- Executed `python -B main.py`: demo ran cleanly, displaying initial tasks, search output, deletion, and remaining count.
