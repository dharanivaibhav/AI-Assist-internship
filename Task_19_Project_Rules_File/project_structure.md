# Project Structure (Task 19)

```text
Task_19_Project_Rules_File/
├── AGENTS.md                 # Project-specific rules & constraints for AI coding agents
├── README.md                 # Beginner-friendly overview, usage, and testing guide
├── main.py                   # DailyTaskManager implementation obeying AGENTS.md
├── test_main.py              # unittest suite obeying AGENTS.md testing rules
├── prompt_without_rules.md   # Sample prompt without AGENTS.md & resulting problems
├── prompt_with_rules.md      # Sample prompt following AGENTS.md & compliant code
├── output_comparison.md      # Side-by-side table comparing both outputs
├── project_structure.md      # Folder layout and responsibility map (this file)
└── rules_analysis.md         # Analysis of how AGENTS.md improves AI output quality
```

## Module Responsibilities
- **`main.py`:** Holds `TaskValidationError`, `TaskNotFoundError`, `DailyTaskManager`, and `run_demo()`.
- **`test_main.py`:** Holds `TestDailyTaskManager` verifying CRUD, search, summary, and error rules.
- **`AGENTS.md`:** Single source of truth defining stack, layout, style, naming, errors, security, and forbidden actions.
