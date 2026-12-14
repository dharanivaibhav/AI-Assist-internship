# Task 6: Debug with AI Properly

## Project Overview

This project is part of **Task 6** of the **AI-Assisted Development Internship**. It demonstrates a structured, reliable approach to debugging Python programs with AI assistance—by reproducing each bug, supplying the AI with complete context (error/output, original code, and expected behaviour), critically evaluating every AI suggestion, applying the final verified fixes separately, and proving correctness through automated test execution.

---

## Task Objective

- Inspect and reproduce three intentional Python bugs (`ZeroDivisionError`, Logical Error, and `TypeError`).
- Provide the AI assistant with the observed error message or wrong output, original source code, and expected behaviour for each bug.
- Record and evaluate each AI suggestion to distinguish AI-generated ideas from independently verified fixes.
- Keep original buggy examples in [`debugging_practice.py`](./debugging_practice.py) and final corrected functions in [`fixed_debugging.py`](./fixed_debugging.py).
- Verify all fixes against normal and edge-case test inputs and document the full process in [`DEBUGGING_REPORT.md`](./DEBUGGING_REPORT.md).

---

## Problem Statement

When developers paste broken code into an AI chat without context or blindly accept AI answers without testing, bugs either remain unfixed or new edge-case bugs are introduced. This project establishes a repeatable debugging workflow where:

1. Original failing examples are preserved and executed independently so one crash does not block the others.
2. Each bug is diagnosed with an explicit error/output + code + expected-behaviour prompt.
3. Every AI suggestion is verified against real Python execution across normal and boundary cases.

---

## Tools and Technologies

- **Python 3.14.4** — Execution and verification of buggy and fixed scripts
- **AI Coding Assistant (Antigravity)** — AI-assisted root-cause analysis and fix generation
- **Windows PowerShell** — Running scripts individually and capturing terminal outputs
- **Markdown** — Technical reporting and documentation
- **Git & GitHub** — Version control inside `ai-assisted-dev-internship`

---

## Three Bugs Identified

| # | Function | Bug Type | Observed Failure / Output | Root Cause |
| :---: | :--- | :--- | :--- | :--- |
| **1** | `calculate_average(numbers)` | `ZeroDivisionError` | `ZeroDivisionError: division by zero` on `[]` | No check for an empty list before dividing by `len(numbers)` |
| **2** | `is_even(number)` | Logical Error | `is_even(4)` returns `False` | Checked `number % 2 == 1` (odd) instead of `number % 2 == 0` (even) |
| **3** | `count_vowels(text)` | `TypeError` | `TypeError: 'builtin_function_or_method' object is not iterable` | Referenced `text.lower` without parentheses `()` |

---

## AI-Assisted Debugging Workflow

```text
Reproduce Bug Separately
        │
        ▼
Capture Exact Error / Wrong Output
        │
        ▼
Prompt AI (Error + Code + Expected Behaviour)
        │
        ▼
Evaluate AI Suggestion (Logic & Edge Cases)
        │
        ▼
Apply Verified Fix in fixed_debugging.py
        │
        ▼
Run All 12 Test Cases & Confirm 100% Pass
```

> **Note:** Full step-by-step prompts, AI suggestions, and evaluations for all three bugs are documented in [`DEBUGGING_REPORT.md`](./DEBUGGING_REPORT.md).

---

## Final Fixes

### 1. `calculate_average(numbers)` — Guard Empty Lists with `ValueError`

```python
def calculate_average(numbers):
    if len(numbers) == 0:
        raise ValueError("Cannot calculate the average of an empty list.")
    return sum(numbers) / len(numbers)
```

### 2. `is_even(number)` — Compare Remainder Against `0`

```python
def is_even(number):
    return number % 2 == 0
```

### 3. `count_vowels(text)` — Call `.lower()` Before Iterating

```python
def count_vowels(text):
    count = 0
    for char in text.lower():
        if char in "aeiou":
            count += 1
    return count
```

---

## Verification Results

All **12 test cases** in [`fixed_debugging.py`](./fixed_debugging.py) were executed using `python fixed_debugging.py` on **Python 3.14.4** and passed:

| Bug | Test Case | Input | Expected Output | Actual Output | Status |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **1** | Normal numbers | `[10, 20, 30]` | `20.0` | `20.0` | PASS |
| **1** | Single number | `[5]` | `5.0` | `5.0` | PASS |
| **1** | Negative numbers | `[-5, 5]` | `0.0` | `0.0` | PASS |
| **1** | Empty list | `[]` | `ValueError` | `ValueError('Cannot calculate the average of an empty list.')` | PASS |
| **2** | Positive even number | `4` | `True` | `True` | PASS |
| **2** | Odd number | `5` | `False` | `False` | PASS |
| **2** | Negative even number | `-4` | `True` | `True` | PASS |
| **2** | Zero | `0` | `True` | `True` | PASS |
| **3** | Mixed-case name | `"Dharani"` | `3` | `3` | PASS |
| **3** | Uppercase word | `"HELLO"` | `2` | `2` | PASS |
| **3** | Word with one vowel | `"Python"` | `1` | `1` | PASS |
| **3** | Empty string | `""` | `0` | `0` | PASS |

### Running the Scripts

```powershell
# Navigate into Task 6 folder
cd E:\Dharani\internship\ai-assisted-dev-internship\TASK-6\Task-6-AI-Assisted-Debugging

# Demonstrate individual buggy examples safely
python debugging_practice.py

# Or run one specific bug directly (1, 2, or 3)
python debugging_practice.py 1
python debugging_practice.py 2
python debugging_practice.py 3

# Run all verified fixes and test cases
python fixed_debugging.py
```

---

## Project Structure

```text
Task-6-AI-Assisted-Debugging/
│
├── debugging_practice.py
├── fixed_debugging.py
├── DEBUGGING_REPORT.md
└── README.md
```

---

## Learning Outcomes

- Learned how to separate **syntax/runtime exceptions** (`ZeroDivisionError`, `TypeError`) from **silent logical errors** (`is_even`).
- Practiced writing structured AI debugging prompts containing the exact error, code, and expected behaviour.
- Reinforced the habit of **evaluating AI suggestions critically** rather than accepting them blindly.
- Verified fixes systematically across normal, negative, zero, uppercase, and empty inputs.
- Kept buggy reference code and verified fixes cleanly separated for clear documentation.

---

## Conclusion

By following a structured debugging workflow—reproducing failures individually, writing clear AI prompts, evaluating every proposed fix, and verifying all 12 test cases via real execution—all three bugs in this Python practice project were resolved cleanly and documented for reproducible learning.
