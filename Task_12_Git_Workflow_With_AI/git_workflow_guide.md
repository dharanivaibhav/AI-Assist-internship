# Git Workflow Guide: Feature Branch to Pull Request (Task 12)

This guide explains how a developer safely builds a new feature (such as **Search Tasks** in `main.py`) using a dedicated Git feature branch, AI-assisted commit messages, and a structured pull request.

> **Note:** These commands illustrate a safe standalone workflow example. Do not run branch-switching commands in the shared internship repository automatically.

---

## Core Git Concepts

- **Git Branch:** An independent line of development isolated from `main`. Creating a branch like `feature/search-tasks` lets you experiment, test, and refine code without breaking the stable `main` branch.
- **Git Commit:** A saved snapshot of staged changes with a descriptive message explaining *what* changed and *why*.
- **Pull Request (PR):** A formal proposal on GitHub to merge a feature branch into `main`, giving teammates (and yourself) a diff view to review code quality, tests, and documentation before merging.

---

## Step-by-Step Feature Workflow

```text
Create feature branch
        |
        v
Develop feature
        |
        v
Test changes
        |
        v
Commit changes
        |
        v
Push feature branch
        |
        v
Create Pull Request
        |
        v
Review and Merge
```

### 1. Create a Feature Branch
Start from an up-to-date `main` branch and create a descriptive branch name:
```bash
git checkout main
git pull origin main
git checkout -b feature/search-tasks
```

### 2. Develop the Feature
Implement the **Search Tasks** function (`search_tasks(tasks, keyword)`) in `main.py` with clean validation and case-insensitive partial matching.

### 3. Test Changes
Run the application and verify both normal searches and edge cases (e.g., blank keyword, no matches, invalid non-string input):
```bash
python main.py
```

### 4. Stage & Commit Changes (with AI Assistance + Human Review)
Inspect `git diff` first so you understand every change, stage the files, and use AI to draft a concise commit message—then **edit it to ensure accuracy**:
```bash
git status
git diff
git add main.py
git commit -m "feat(tasks): add case-insensitive search_tasks helper with input validation"
```

### 5. Push the Feature Branch
Push only the feature branch to GitHub:
```bash
git push -u origin feature/search-tasks
```

### 6. Create a Pull Request
Open GitHub, compare `feature/search-tasks` against `main`, and fill in the structured PR description (see [`pull_request_template.md`](./pull_request_template.md)).

### 7. Review and Merge
Verify every changed line in the GitHub diff, confirm tests pass, address any reviewer feedback, and merge into `main` only after verification.
