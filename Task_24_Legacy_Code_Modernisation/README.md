# Task 24: Legacy Code Modernisation Using AI

Modernising a synthetic legacy-style Python student record processor using a tests-first, refactor, upgrade, and risk-mitigation workflow.

---

## Original Code Overview
[`legacy_version/legacy_module.py`](./legacy_version/legacy_module.py) is a **sample legacy-style Python module** (created specifically for this exercise, not taken from an external open-source project). It demonstrates older patterns: global `LAST_SUMMARY`, `range(len(...))` indexing, bare `except:`, cryptic variable names, `%` string formatting, and missing docstrings/type hints.

## Modernisation Objective
Upgrade the module to clean, modern Python (`dataclasses`, `typing`, f-strings, targeted exception handling, single-purpose functions) while preserving 100% of existing external behaviour.

## Technologies
- **Python 3.14.4** (`dataclasses`, `typing`)
- **Pytest 9.2.0**
- **Git**

## Tests-First, Refactor & Upgrade Process
1. **Tests First ([`tests/test_legacy.py`](./tests/test_legacy.py)):** Locked down baseline legacy behaviour before editing code.
2. **Refactor ([`documentation/refactoring_steps.md`](./documentation/refactoring_steps.md)):** Removed global state and bare `except:`, extracted `_parse_student_record()` and `_matches_department()`.
3. **Upgrade ([`modern_version/modern_module.py`](./modern_version/modern_module.py)):** Added frozen `StudentRecord` dataclass, type annotations, docstrings, and f-strings.
4. **Verify Equivalence ([`tests/test_modern.py`](./tests/test_modern.py)):** Confirmed `modern_module` matches `legacy_module` identically across valid and edge-case inputs.

## How Behaviour Was Preserved, Risks & Solutions
- Preserved exact return dictionary schemas, rounding (`round(..., 2)`), `50.0` passing threshold, and report text formatting.
- Detailed analysis: [`documentation/original_code_analysis.md`](./documentation/original_code_analysis.md), [`documentation/risk_analysis.md`](./documentation/risk_analysis.md), [`documentation/behaviour_comparison.md`](./documentation/behaviour_comparison.md), [`documentation/ai_assistance_log.md`](./documentation/ai_assistance_log.md), and [`DESIGN_DECISIONS.md`](./DESIGN_DECISIONS.md).

## Run and Test Commands
From inside `Task_24_Legacy_Code_Modernisation`:
```powershell
# Run legacy baseline and modernised modules
python -B legacy_version/legacy_module.py
python -B modern_version/modern_module.py

# Run all baseline and modernisation verification tests
python -B -m pytest -p no:cacheprovider -v
```

## What I Learned
- Writing baseline tests *before* touching legacy code gives immediate confidence that refactoring did not alter expected outputs.
- Rejecting over-eager AI suggestions (like changing return types or introducing unnecessary libraries) is key to safe legacy modernisation.

## One Thing I Would Do Differently Next Time
- Add property-based tests (e.g., with `hypothesis`) to fuzz hundreds of random legacy inputs against both modules automatically.
