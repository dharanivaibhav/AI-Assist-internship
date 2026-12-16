# Task 25: Measure AI Productivity Honestly

A controlled comparison project pairing a manual Python/Flask feature against an equivalent AI-assisted version to measure real development time, bugs, test results, and code quality without fabricating numbers.
Includes equivalent `pytest` suites, AST structural metrics, and blank timing/bug templates ready for your live timed experiment.

---

## Project Objective
Measure AI-assisted vs. manual development productivity honestly—accounting for prompting, code review, debugging, and testing time rather than guessing or exaggerating speedups.

## How to Run Both Versions
From inside `Task_25_Measure_AI_Productivity_Honestly`:
```powershell
python -B manual_version/task_feature.py
python -B ai_assisted_version/task_feature.py
```

## How to Run Tests
```powershell
python -B -m pytest -p no:cacheprovider -v
```
Observed result: **8 / 8 tests passed** (`4` manual + `4` AI-assisted) in `0.29s`.

## How to Record Measurements
1. Read [`experiment/experiment_plan.md`](./experiment/experiment_plan.md).
2. Time your own manual vs. AI-assisted implementation runs in [`experiment/time_tracking.md`](./experiment/time_tracking.md).
3. Log any bugs caught during coding, review, or testing in [`experiment/bug_tracking.md`](./experiment/bug_tracking.md).
4. Review AST metrics in [`experiment/code_quality_comparison.md`](./experiment/code_quality_comparison.md) and update [`PRODUCTIVITY_REPORT.md`](./PRODUCTIVITY_REPORT.md) with your real numbers.

## Screenshots (Placeholders)
See [`screenshots/README.txt`](./screenshots/README.txt) for screenshot slots (`pytest_results.png`, `stopwatch_timing_log.png`).

## What I Learned
- Measuring productivity honestly means counting **total time** (prompting + reviewing + fixing + testing), not just how fast AI prints code.
- Never invent timing numbers or bug counts when data hasn't been collected—transparent placeholders keep engineering reports trustworthy.

## One Thing I Would Do Differently Next Time
- Randomize which feature is built first (AI-first vs. manual-first) across multiple small tasks to reduce warm-up bias.
