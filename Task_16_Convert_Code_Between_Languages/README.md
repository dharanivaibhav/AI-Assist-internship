# Task 16: Convert Code Between Languages (Python -> JavaScript)

## Project Overview
This project converts a working Python **Daily Task Manager** CLI application into an equivalent **Node.js JavaScript** implementation, tests both with identical inputs, and documents syntax and behavioral differences between the two languages.

## Objective
Demonstrate accurate cross-language code conversion with AI assistance while catching subtle runtime differences (such as `parseInt` parsing, `pop()` vs. `splice()`, and synchronous vs. asynchronous CLI input).

## Technologies Used
- **Python 3.14.4** (`unittest` in standard library)
- **Node.js v24.11.1** (`node:test`, `node:assert/strict`, `node:readline`, `node:fs`)

## Project Structure
- [`task_manager.py`](./task_manager.py) — Python Daily Task Manager (CLI + reusable functions).
- [`task_manager.js`](./task_manager.js) — Equivalent Node.js JavaScript Daily Task Manager.
- [`test_python.py`](./test_python.py) — Automated Python `unittest` suite (5 tests).
- [`test_javascript.js`](./test_javascript.js) — Automated Node.js `node:test` suite (5 tests).
- [`sample_inputs.txt`](./sample_inputs.txt) — Shared 18-line scripted input scenario covering valid and invalid inputs.
- [`comparison_report.md`](./comparison_report.md) — Input-by-input output comparison table.
- [`behavior_differences.md`](./behavior_differences.md) — Detailed Python vs. JavaScript differences (syntax, types, input, arrays, casting, errors, strings).
- [`test_results.txt`](./test_results.txt) — Recorded test runs and replay outputs.

## Installation Requirements
- Python 3 (standard library only; no `pip` installs needed)
- Node.js (v18+ recommended; tested on Node `v24.11.1`; no `npm` installs needed)

## How to Run Python
```powershell
cd Task_16_Convert_Code_Between_Languages
# Interactive mode
python -B task_manager.py
# Or replay identical sample inputs
Get-Content sample_inputs.txt | python -B task_manager.py
```

## How to Run JavaScript
```powershell
cd Task_16_Convert_Code_Between_Languages
# Interactive mode
node task_manager.js
# Or replay identical sample inputs
Get-Content sample_inputs.txt | node task_manager.js
```

## Testing Instructions
```powershell
# Python tests (5 / 5 pass)
python -B -m unittest test_python.py -v

# JavaScript tests (5 / 5 pass)
node --test test_javascript.js
```

## Behaviour Comparison
Both implementations behave identically across valid operations, empty task names, invalid menu choices, non-numeric IDs, and out-of-range task numbers. Full comparison details are in [`comparison_report.md`](./comparison_report.md) and [`behavior_differences.md`](./behavior_differences.md).

## What I Learned
- JavaScript's `Number.parseInt("12abc", 10)` silently parses leading digits (`12`), unlike Python's `int("12abc")` which raises `ValueError`—explicit regex validation (`/^-?\d+$/`) was essential for matching behavior.
- Python's `list.pop(index)` maps to `array.splice(index, 1)[0]` in JavaScript, not `array.pop()`.
- Writing a shared `sample_inputs.txt` replay test guarantees both converted programs stay functionally equivalent.
