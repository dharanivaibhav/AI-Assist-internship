# Pull Request Template & Sample PR Description (Task 12)

## Reusable Pull Request Template

```markdown
## Title
<type>(<scope>): <short imperative summary>

## Summary
- Briefly describe what this PR changes and why it is needed.

## Changes Made
- Bullet list of modified/added files and key functions.

## Testing Performed
- Exact commands executed and observed results.

## Screenshots
- Attach terminal output or UI screenshots if applicable (or mark `N/A` for docs/CLI).

## Reviewer Notes
- Call out assumptions, edge cases, or areas you want reviewers to double-check.
```

---

## Filled-In Sample Pull Request (for `feature/search-tasks`)

### Title
`feat(tasks): add Search Tasks feature to Student Task Manager`

### Summary
Adds a `search_tasks(tasks, keyword)` feature to the Student Task Manager so students can quickly find tasks by partial title or course name without scrolling through the entire list.

### Changes Made
- Added `search_tasks(tasks, keyword)` in `main.py` with case-insensitive partial matching across `title` and `course`.
- Added validation to raise `ValueError` for non-string keywords and return all tasks when `keyword` is blank.
- Added `display_tasks()` and updated the `__main__` demo block in `main.py` to demonstrate normal and blank-query searches.

### Testing Performed
- Ran `python main.py` locally and verified:
  - Searching `"python"` returned the two matching Python tasks (`#1` and `#4`).
  - Searching `"   "` (blank query) returned all 5 sample tasks safely.

### Screenshots
```text
=== Search Results for 'python' ===
[DONE] #1 (CS101) - Complete Python Lab 4
[TODO] #4 (CS101) - Prepare Python unit tests
```

### Reviewer Notes
- Please double-check that `search_tasks` returns shallow copies of task dictionaries (`dict(task)`) so callers cannot accidentally mutate the stored list.
- No external dependencies or database migrations are required.
