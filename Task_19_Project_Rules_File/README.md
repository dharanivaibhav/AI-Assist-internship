# Task 19: Project Rules File (`AGENTS.md`)

## Project Overview
This project demonstrates how giving an AI coding agent a clear **`AGENTS.md`** instructions file turns inconsistent ad-hoc AI suggestions into clean, rule-compliant Python code for a **Daily Task Manager**.

## What `AGENTS.md` Means
`AGENTS.md` is a markdown configuration/instruction file placed inside a project to tell AI coding agents the project's exact rules: tech stack, folder structure, Python version, commands, naming conventions, error handling, documentation, security boundaries, and forbidden actions.

## Why Project Rules Are Important
Without project rules, AI tools guess defaults—often introducing unapproved libraries (like `pytest`), inconsistent naming (`camelCase` vs `snake_case`), global mutable variables, or bare `except:` blocks. Clear rules eliminate guesswork.

## How to Use the Instructions File
1. Read [`AGENTS.md`](./AGENTS.md) before prompting an AI assistant.
2. Instruct the agent to follow `AGENTS.md` strictly when adding features or tests.
3. Verify the generated code against the checklists and testing commands defined in `AGENTS.md`.

## Before-and-After Comparison
- **Without Rules ([`prompt_without_rules.md`](./prompt_without_rules.md)):** Imported `pytest`, used `camelCase`, mutated global `tasks = []`, swallowed errors with bare `except:`, and invented `"urgent"` priority.
- **With `AGENTS.md` ([`prompt_with_rules.md`](./prompt_with_rules.md)):** Clean `DailyTaskManager` methods in [`main.py`](./main.py), `TaskValidationError`/`TaskNotFoundError`, `snake_case`, docstrings, and standard-library `unittest` in [`test_main.py`](./test_main.py).
- Full comparison table: [`output_comparison.md`](./output_comparison.md) | Impact analysis: [`rules_analysis.md`](./rules_analysis.md) | Layout: [`project_structure.md`](./project_structure.md).

## Execution & Testing Instructions
From inside `Task_19_Project_Rules_File`:
```powershell
# Run the Daily Task Manager demo
python -B main.py

# Run all automated unit tests
python -B -m unittest test_main.py -v
```

## What I Learned
- A concise `AGENTS.md` file prevents common AI drift (wrong test framework, wrong naming style, silent `except:` blocks) before any code is written.
- Listing explicit *"never do"* rules is just as helpful as listing preferred patterns.
