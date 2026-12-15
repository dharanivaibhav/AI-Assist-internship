# Commit Message Examples: Before and After AI Review (Task 12)

Good commit messages follow a clear convention (such as Conventional Commits: `<type>(<scope>): <imperative summary>`) and explain **what** changed and **why**, rather than vague notes.

---

## How AI Helps Draft Commit Messages (and Why You Must Edit Them)
You can paste `git diff --staged` into an AI assistant and ask for a concise commit message. However, AI can sometimes overstate what was tested or guess reasons that aren't in the code—so always edit the draft before committing.

---

## 6 Before-and-After Commit Message Examples

| # | Poor Commit Message (Before) | Improved Commit Message (After) | Why the Improved Version Is Better |
| --- | --- | --- | --- |
| 1 | `updated code` | `feat(tasks): add case-insensitive search_tasks function` | Names the exact feature, scope, and behavior added. |
| 2 | `fixed bug` | `fix(tasks): handle blank search keywords by returning all tasks` | Explains both the bug/edge case and how it was resolved. |
| 3 | `changes` | `refactor(tasks): validate non-string search inputs with ValueError` | Clarifies the refactoring and error-handling behavior. |
| 4 | `wip` | `test(tasks): add sample dataset and CLI verification for task search` | Replaces a meaningless placeholder with the real test addition. |
| 5 | `readme edit` | `docs(task-12): document feature branch workflow and PR checklist` | Summarizes which documentation was added and its topic. |
| 6 | `final final fix` | `fix(tasks): copy task dicts in search results to prevent caller mutation` | Accurately describes the defensive copy fix for reviewers. |

---

## Example of Reviewing & Correcting an AI Draft
- **AI Draft:** `feat: add full-text SQL search and unit test suite`
- **Human Correction:** `feat(tasks): add in-memory search_tasks helper and CLI demo`
- **Reason for Edit:** The AI assumed SQL and a separate unit-test suite existed, whereas `main.py` searches an in-memory list and runs a CLI demo.
