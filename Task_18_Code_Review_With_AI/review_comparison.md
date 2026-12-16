# Code Review Comparison: AI vs. My Review vs. Classmate (Task 18)

> **Transparency Note:** Classmate feedback is marked **Pending** until an actual classmate provides review comments in [`classmate_review_template.md`](./classmate_review_template.md).

---

## 1. Issue Detection Comparison Across Reviewers

| PR | Issue / Topic | AI Reviewer | My Review | Classmate Review | Outcome / Assessment |
| --- | --- | --- | --- | --- | --- |
| **PR #1** | Empty list `ZeroDivisionError` | Flagged | Flagged | `[Pending]` | **Correct finding** by both. |
| **PR #1** | Missing `0–100` & blank name validation | Flagged | Flagged | `[Pending]` | **Correct finding** by both. |
| **PR #1** | `bool` passes `(int, float)` check | **Missed** | Flagged | `[Pending]` | **Important issue missed by AI.** |
| **PR #1** | Global mutable `grade_book` state | **Missed** | Flagged | `[Pending]` | **Important maintainability issue missed by AI.** |
| **PR #1** | "Add async SQLAlchemy + Celery" | Suggested | Rejected | `[Pending]` | **Unnecessary / over-engineered AI suggestion.** |
| **PR #2** | Bare `except:` hides errors | Flagged | Flagged | `[Pending]` | **Correct finding** by both. |
| **PR #2** | Unclosed `open()` + poor variable names | Flagged | Flagged | `[Pending]` | **Correct finding** by both. |
| **PR #2** | Missing `encoding="utf-8"` on write | **Missed** | Flagged | `[Pending]` | **Important Windows encoding issue missed by AI.** |
| **PR #2** | "Use `latin-1` encoding to avoid errors" | Suggested | Rejected | `[Pending]` | **Incorrect AI suggestion** (would corrupt UTF-8). |
| **PR #3** | $O(N \times M)$ nested loop | Flagged | Flagged | `[Pending]` | **Correct finding** by both. |
| **PR #3** | Mutable default `existing_tags=[]` | **Missed** | Flagged | `[Pending]` | **Critical Python bug missed by AI.** |
| **PR #3** | "Use NumPy `intersect1d`" | Suggested | Rejected | `[Pending]` | **Unnecessary dependency suggested by AI.** |

---

## 2. Strengths and Limitations of AI Code Reviewers

### Strengths
- Fast first pass for obvious anti-patterns (`except:`, unclosed files, $O(N^2)$ nested loops, missing empty-list guards).
- Consistent style suggestions (clearer variable names, docstrings).

### Limitations
- **Over-engineering:** Often recommends heavy frameworks (SQLAlchemy, Celery, NumPy) that contradict project scope.
- **Wrong Technical Advice:** Can suggest harmful fixes (e.g., `latin-1` encoding instead of `utf-8`).
- **Blind Spots on Subtle Language Semantics:** Missed Python's `existing_tags=[]` mutable default bug and `isinstance(True, int)` edge case.
- **No Project Context Awareness:** Does not automatically know whether silent `[]` fallback on corrupt JSON violates business requirements unless told.
