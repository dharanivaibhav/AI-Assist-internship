# Task 12: Git Workflow With AI

## Project Overview
This project demonstrates a clean, beginner-friendly **Git feature-branch workflow** powered by AI assistance. Using a small **Student Task Manager** application with a new **Search Tasks** feature, it shows how to organize branches, draft meaningful commit messages, write pull request descriptions, and verify AI-generated summaries before merging.

## Features
- Sample Student Task Manager in [`main.py`](./main.py) with `add_task`, `complete_task`, and `search_tasks` (case-insensitive partial match on title/course, plus safe blank-query handling).
- Complete branch-to-PR workflow diagram and commands in [`git_workflow_guide.md`](./git_workflow_guide.md).
- Six before-and-after commit message examples in [`commit_messages.md`](./commit_messages.md).
- Reusable PR template and filled-in example in [`pull_request_template.md`](./pull_request_template.md).
- Developer accountability guidelines in [`responsibility_notes.md`](./responsibility_notes.md).

## Git Workflow Explanation
1. Create an isolated feature branch (`feature/search-tasks`) from `main`.
2. Implement and test the **Search Tasks** feature locally.
3. Review `git diff` and draft an accurate commit message (using AI as a starting point, then editing).
4. Push the feature branch and open a Pull Request using a structured template.
5. Review every changed line and test result before merging into `main`.

## How to Execute the Python Application
From inside `Task_12_Git_Workflow_With_AI`:
```powershell
python -B main.py
```

## Example Commit Messages
- Poor: `updated code` -> Improved: `feat(tasks): add case-insensitive search_tasks function`
- Poor: `fixed bug` -> Improved: `fix(tasks): handle blank search keywords by returning all tasks`

See [`commit_messages.md`](./commit_messages.md) for all six examples.

## Example Pull Request
See [`pull_request_template.md`](./pull_request_template.md) for both the blank reusable PR template and a complete sample PR for `feature/search-tasks`.

## What I Learned
- Isolating work on a feature branch keeps `main` clean and makes diffs easy to review.
- AI is great at summarizing diffs into commit messages and PR descriptions, but developers must verify every claim against what was actually changed and tested.
- Never merge AI-generated code or documentation that you have not personally read, run, and verified.
