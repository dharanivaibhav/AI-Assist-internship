# Analysis: How `AGENTS.md` Improves AI-Generated Code (Task 19)

1. **Code Consistency:**
   Explicit PEP 8 rules, `typing` conventions, and defensive `dict(task)` copy guidelines stop the AI from mixing coding styles across edits.
2. **Project Structure:**
   Specifying the exact file tree (`main.py` for logic, `test_main.py` for tests) prevents the AI from creating stray helper modules or mixing tests into production files.
3. **Naming Conventions:**
   Documenting `PascalCase` classes, `snake_case` functions, and `UPPER_SNAKE_CASE` constants prevents `camelCase` (`searchTasks`) drift.
4. **Testing Discipline:**
   Mandating `python -B -m unittest test_main.py -v` and forbidding external test runners (`pytest`) guarantees tests actually run on any fresh Python installation.
5. **Security & Boundaries:**
   Requiring fictional data, forbidding `eval()`/`exec()`, and forbidding edits outside `Task_19_Project_Rules_File/` keeps AI changes tightly scoped and safe.
6. **Higher First-Try Accuracy:**
   Instead of wasting review cycles fixing invented priorities (`"urgent"`), bare `except:` blocks, or wrong imports, the AI hits project standards on the first attempt.
