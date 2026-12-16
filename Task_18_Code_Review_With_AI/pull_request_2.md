# Pull Request 2: Load and Export Student Task Reports

**Branch:** `feature/task-report-export` -> `main`  
**Focus Areas:** Error handling, resource management, maintainability

---

## Original Code (`storage.py`)
```python
import json


def load_tasks(path):
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)
```

---

## Proposed Changes (`storage.py`)
```python
import json


def load_tasks(path):
    try:
        with open(path, "r", encoding="utf-8") as handle:
            return json.load(handle)
    except:
        return []


def save_report(fp, d):
    f = open(fp, "w")
    res = []
    for x in d:
        res.append(f"{x['id']} - {x['title']} ({'done' if x['done'] else 'todo'})")
    for x in res:
        f.write(x + "\n")
    f.close()
```

---

## Potential Issues Present in This PR
1. **Bare `except:` swallows all errors:** Catches `KeyboardInterrupt`, `SystemExit`, `PermissionError`, and corrupted JSON (`json.JSONDecodeError`) silently, returning `[]` and risking silent data loss if callers overwrite the file afterward.
2. **Unclosed file risk in `save_report`:** Opening without `with open(...)` leaks the file descriptor if formatting raises a `KeyError` before `f.close()`.
3. **Missing UTF-8 encoding on write:** `open(fp, "w")` relies on OS-default encoding (on Windows `cp1252`, Unicode task titles can fail with `UnicodeEncodeError`).
4. **Poor maintainability & naming:** Cryptic names (`fp`, `d`, `f`, `res`, `x`), two unnecessary loops, and missing docstrings/tests.

---

## Suggested Corrected Version
```python
import json
from pathlib import Path


def load_tasks(path):
    file_path = Path(path)
    if not file_path.exists():
        return []
    with file_path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def save_report(file_path, tasks):
    lines = [
        f"{task['id']} - {task['title']} ({'done' if task['done'] else 'todo'})"
        for task in tasks
    ]
    with open(file_path, "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines) + ("\n" if lines else ""))
```
