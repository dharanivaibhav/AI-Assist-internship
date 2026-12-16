# AI Prompts & Review Corrections Log (Task 25)

## Prompts Used / Recommended for Feature B (`ai_assisted_version/task_feature.py`)

### Prompt 1 — Feature Implementation
```text
Create a beginner-friendly Python module using Flask with:
- TaskValidationError(ValueError)
- create_validated_task(title, priority="medium", due_days=7, existing_titles=None)
  validating non-empty title (1-100 chars), priority in ("low", "medium", "high"),
  integer due_days (1-365, rejecting bool), and case-insensitive duplicate titles.
- create_app() exposing POST /tasks returning 201 on success or 400 JSON on error.
```

### Prompt 2 — Equivalent Test Suite
```text
Write pytest tests in tests/test_ai_feature.py covering valid normalization,
blank/long titles, duplicate title rejection, invalid priority, bool/out-of-range
due_days, and Flask POST /tasks 201 and 400 responses.
```

---

## Common AI Mistakes to Watch For & Verify
1. **Boolean Passing `isinstance(due_days, int)`:** AI often writes `if not isinstance(due_days, int):` without checking `isinstance(due_days, bool)` first (`True` is treated as `1` day!). Verified and guarded in `ai_assisted_version/task_feature.py`.
2. **Case-Sensitive Duplicate Check:** AI sometimes checks `if title in existing_titles`, missing `"write tests"` vs `"Write Tests"`. Verified and normalized to `.strip().lower()`.
3. **Additional AI Mistakes During Your Timed Run:** `[Record any mistakes AI makes when you run your live timed trial]`
