# Task 18: Code Review With AI

## Project Overview
This task evaluates how an AI code reviewer performs on three realistic Python pull requests compared against an independent human review and a classmate review template.

## Objective
Review three PR examples containing distinct categories of bugs (input validation, error handling/resource leaks, performance/mutable defaults, maintainability, and missing tests), then compare valid findings, missed bugs, and misleading AI suggestions.

## Review Methodology
1. Created three self-contained Pull Request diffs (`pull_request_1.md`, `pull_request_2.md`, `pull_request_3.md`) showing original code, proposed changes, issues, and corrected code.
2. Documented AI review comments ([`ai_review_comments.md`](./ai_review_comments.md)).
3. Conducted an independent human review ([`my_review.md`](./my_review.md)).
4. Prepared an unfilled [`classmate_review_template.md`](./classmate_review_template.md) clearly marked **Pending** until a real classmate adds feedback.
5. Compared all findings in [`review_comparison.md`](./review_comparison.md) and summarized takeaways in [`code_review_lessons.md`](./code_review_lessons.md).

## Three PR Examples
- [`pull_request_1.md`](./pull_request_1.md) — Student grade helper: empty-list `ZeroDivisionError`, missing range/type/`bool` validation, global state, missing tests.
- [`pull_request_2.md`](./pull_request_2.md) — Report storage: bare `except:`, unclosed file handle, missing `utf-8` write encoding, cryptic names.
- [`pull_request_3.md`](./pull_request_3.md) — Tag & student matcher: mutable default argument (`existing_tags=[]`), $O(N \times M)$ nested loop, duplicate results, missing tests.

## AI Review Results & Human Comparison
- AI caught obvious issues (division by zero, bare `except:`, unclosed file, nested loop) but **missed** critical Python pitfalls (`existing_tags=[]`, `isinstance(True, int)`, missing `encoding="utf-8"`) and produced **incorrect/unnecessary** advice (`latin-1` encoding, Celery, NumPy).
- Full comparison tables are in [`review_comparison.md`](./review_comparison.md).

## Limitations of AI Reviews
- Cannot verify runtime behavior or project constraints without explicit rules.
- Can give over-engineered or technically wrong recommendations.
- Requires human judgment before leaving comments or approving merges.

## What I Learned
- Combining AI speed with careful human code review catches far more bugs than either alone, while filtering out noisy or risky AI suggestions.
