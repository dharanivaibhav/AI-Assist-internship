# Experiment Plan: Manual vs. AI-Assisted Feature Development (Task 25)

## 1. Purpose
Measure whether AI coding assistance actually saves end-to-end engineering time (including prompting, reviewing, debugging, and testing) compared to writing an equivalent feature manually without AI.

## 2. Comparable Scope (Feature A vs. Feature B)
Both `manual_version/task_feature.py` (Feature A) and `ai_assisted_version/task_feature.py` (Feature B) implement identical requirements:
- Validate `title` (non-empty string, `1–100` chars, case-insensitive duplicate check).
- Validate `priority` (`"low"`, `"medium"`, `"high"`).
- Validate `due_days` (integer `1–365`, explicitly rejecting `bool`).
- Expose `create_validated_task(...)` and Flask `POST /tasks` returning `201` or `400`.
- Pass equivalent `pytest` test suites (`tests/test_manual_feature.py` and `tests/test_ai_feature.py`).

## 3. How to Conduct the Timed Experiment Yourself
1. **Run Feature A (No AI):** Start a stopwatch, record start time in `time_tracking.md`, implement Feature A in `manual_version/task_feature.py` + `tests/test_manual_feature.py`, track time per phase (Understanding, Coding, Debugging, Testing), and record any bugs found in `bug_tracking.md`.
2. **Take a Short Break** so the second implementation starts fresh.
3. **Run Feature B (With AI):** Start the stopwatch, prompt AI using `ai_prompts.md`, review and fix the generated code, run `tests/test_ai_feature.py`, and record actual phase timings and bugs found.
4. **Update `PRODUCTIVITY_REPORT.md`** by replacing the `[Pending]` placeholders with your measured numbers.
