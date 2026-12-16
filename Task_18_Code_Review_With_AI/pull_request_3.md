# Pull Request 3: Tag Helper and Common Student Matcher

**Branch:** `feature/tag-and-student-matcher` -> `main`  
**Focus Areas:** Mutable default argument bug, $O(N \times M)$ inefficiency, missing tests

---

## Original Code (`helpers.py`)
```python
def normalize_tag(tag):
    return tag.strip().lower()
```

---

## Proposed Changes (`helpers.py`)
```python
def normalize_tag(tag):
    return tag.strip().lower()


def add_tag(tag, existing_tags=[]):
    clean = normalize_tag(tag)
    if clean not in existing_tags:
        existing_tags.append(clean)
    return existing_tags


def find_common_students(group_a, group_b):
    common = []
    for student in group_a:
        for other in group_b:
            if student == other:
                common.append(student)
    return common
```

---

## Potential Issues Present in This PR
1. **Mutable default argument (`existing_tags=[]`):** Python evaluates default arguments once at function definition time. Calling `add_tag("python")` and later `add_tag("sql")` without a second argument shares and mutates the same hidden list across calls!
2. **Inefficient $O(N \times M)$ nested loop + duplicate output:** `find_common_students` scans `group_b` linearly for every item in `group_a` and emits duplicate matches if `group_a` or `group_b` contains repeated IDs.
3. **Missing input validation & tests:** `normalize_tag(None)` raises an unhandled `AttributeError`, and empty/whitespace tags (`""`) are appended to `existing_tags`. No unit tests are included.

---

## Suggested Corrected Version
```python
def normalize_tag(tag):
    if not isinstance(tag, str) or not tag.strip():
        raise ValueError("Tag must be a non-empty string.")
    return tag.strip().lower()


def add_tag(tag, existing_tags=None):
    tags = [] if existing_tags is None else list(existing_tags)
    clean = normalize_tag(tag)
    if clean not in tags:
        tags.append(clean)
    return tags


def find_common_students(group_a, group_b):
    b_set = set(group_b)
    seen = set()
    common = []
    for student in group_a:
        if student in b_set and student not in seen:
            seen.add(student)
            common.append(student)
    return common
```
