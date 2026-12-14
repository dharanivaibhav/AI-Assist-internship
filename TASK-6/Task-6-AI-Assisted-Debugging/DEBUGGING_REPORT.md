# Task 6: Debug with AI Properly — Debugging Report

## 1. Task Title

**Debug with AI Properly**

---

## 2. Task Objective

Take three bugs from a Python practice project (`ZeroDivisionError`, Logical Error, and `TypeError`). For each bug, provide the AI assistant with the observed error message or incorrect output, the original source code, and the expected behaviour. Record the AI's suggested solution, independently evaluate whether the suggestion is correct and why, apply the final verified fixes in a separate Python file, and verify all test cases by running the code.

---

## 3. Project Description

In software development, using AI effectively for debugging does not mean blindly copy-pasting code. A disciplined AI-assisted debugging workflow requires:

1. **Reproducing the issue** individually and capturing the exact error message or wrong output.
2. **Writing a structured debugging prompt** that includes the original code, observed error/output, and expected behaviour.
3. **Reviewing the AI's suggestion critically** to verify that it solves the root cause and handles edge cases properly.
4. **Keeping original and fixed code separate** (`debugging_practice.py` vs. `fixed_debugging.py`) for clear comparison and documentation.
5. **Running real verification tests** on the fixed code and confirming every test case passes.

> **Transparency Note:** The AI-generated suggestions recorded in this report were produced by the AI debugging assistant during this task session in response to the documented prompts. Every AI suggestion was then independently checked, applied in [`fixed_debugging.py`](./fixed_debugging.py), and verified by executing Python 3.14.4 against all 12 test cases.

---

## 4. Technologies Used

| Tool / Technology | Purpose |
| :--- | :--- |
| **Python 3.14.4** | Programming language used to write, reproduce, and test the buggy and fixed functions |
| **AI Coding Assistant (Antigravity)** | Analysed each bug from structured debugging prompts and proposed fixes |
| **Windows PowerShell / Terminal** | Executed the original and corrected Python scripts to capture actual outputs |
| **Markdown** | Formatted technical documentation (`DEBUGGING_REPORT.md` and `README.md`) |
| **Git & GitHub** | Version control and internship repository management (`ai-assisted-dev-internship`) |

---

## 5. Project Folder Structure

```text
Task-6-AI-Assisted-Debugging/
│
├── debugging_practice.py
├── fixed_debugging.py
├── DEBUGGING_REPORT.md
└── README.md
```

---

## 6. Bug 1 — `ZeroDivisionError` in `calculate_average`

### 6.1 Original Buggy Code

```python
def calculate_average(numbers):
    return sum(numbers) / len(numbers)

print(calculate_average([]))
```

### 6.2 Observed Error Message

Command executed:

```powershell
python debugging_practice.py 1
```

Actual output:

```text
Running Bug 1: calculate_average([])
Traceback (most recent call last):
  File "e:\Dharani\internship\ai-assisted-dev-internship\TASK-6\Task-6-AI-Assisted-Debugging\debugging_practice.py", line 76, in <module>
    run_bug_1()
    ~~~~~~~~~^^
  File "e:\Dharani\internship\ai-assisted-dev-internship\TASK-6\Task-6-AI-Assisted-Debugging\debugging_practice.py", line 57, in run_bug_1
    print(calculate_average([]))
          ~~~~~~~~~~~~~~~~~^^^^
  File "e:\Dharani\internship\ai-assisted-dev-internship\TASK-6\Task-6-AI-Assisted-Debugging\debugging_practice.py", line 27, in calculate_average
    return sum(numbers) / len(numbers)
           ~~~~~~~~~~~~~^~~~~~~~~~~~~~
ZeroDivisionError: division by zero
```

### 6.3 Why the Error Occurs

When `numbers` is an empty list `[]`, `sum([])` evaluates to `0` and `len([])` evaluates to `0`. Python then tries to evaluate `0 / 0`, which is mathematically undefined and immediately raises a `ZeroDivisionError: division by zero`. Because the function has no input validation, it fails with a generic arithmetic error instead of a clear validation error explaining that an empty list has no average.

### 6.4 Expected Behaviour

The function should calculate the arithmetic average of a non-empty list of numbers and raise a meaningful `ValueError` when given an empty list `[]`.

### 6.5 AI Debugging Prompt

> I have a Python function that crashes on an empty list.
>
> **Error message:**
> `ZeroDivisionError: division by zero` at `return sum(numbers) / len(numbers)`
>
> **Original code:**
> ```python
> def calculate_average(numbers):
>     return sum(numbers) / len(numbers)
>
> print(calculate_average([]))
> ```
>
> **Expected behaviour:**
> The function should calculate the average of numbers and raise a meaningful `ValueError` for an empty list. Please explain the cause and suggest a fix.

### 6.6 AI's Suggested Solution

The AI assistant identified that `len([])` equals `0`, causing `sum(numbers) / len(numbers)` to divide by zero, and suggested adding an early length check before dividing:

```python
def calculate_average(numbers):
    if len(numbers) == 0:
        raise ValueError("Cannot calculate the average of an empty list.")
    return sum(numbers) / len(numbers)
```

### 6.7 Suggestion Evaluation

- **Is the AI suggestion correct?** **Yes — Correct.**
- **Why is it correct?**
  1. Checking `if len(numbers) == 0:` before performing division prevents the `ZeroDivisionError` at the exact source of the problem.
  2. Raising `ValueError("Cannot calculate the average of an empty list.")` matches the expected behaviour and tells the caller clearly why the input was rejected.
  3. Non-empty lists (positive numbers, single-element lists, and negative numbers such as `[-5, 5]`) continue directly to `sum(numbers) / len(numbers)` without any change in arithmetic behaviour.

### 6.8 Final Verified Fix (Applied in `fixed_debugging.py`)

```python
def calculate_average(numbers):
    """
    Calculate the arithmetic average of a list of numbers.

    Raises:
        ValueError: If the input list is empty.
    """
    if len(numbers) == 0:
        raise ValueError("Cannot calculate the average of an empty list.")

    return sum(numbers) / len(numbers)
```

### 6.9 Execution Verification (Bug 1)

| Test Case | Input | Expected Output | Actual Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| Normal numbers | `[10, 20, 30]` | `20.0` | `20.0` | PASS |
| Single number | `[5]` | `5.0` | `5.0` | PASS |
| Negative numbers | `[-5, 5]` | `0.0` | `0.0` | PASS |
| Empty list | `[]` | `ValueError` | `ValueError('Cannot calculate the average of an empty list.')` | PASS |

---

## 7. Bug 2 — Logical Error in `is_even`

### 7.1 Original Buggy Code

```python
def is_even(number):
    return number % 2 == 1

print(is_even(4))
```

### 7.2 Observed Incorrect Output

Command executed:

```powershell
python debugging_practice.py 2
```

Actual output:

```text
Running Bug 2: is_even(4)
False
```

### 7.3 Why the Error Occurs

This is a **logical error** rather than a crash. The program runs without raising any exception, so Python does not print a traceback. However, the condition `number % 2 == 1` checks whether the remainder after dividing by `2` is `1`—which is the condition for an **odd** number, not an **even** number. As a result, `is_even(4)` returns `False` instead of `True`.

### 7.4 Expected Behaviour

The function should correctly identify even numbers (`True`) and odd numbers (`False`), including positive even numbers, odd numbers, negative even numbers, and zero.

### 7.5 AI Debugging Prompt

> My Python function runs without any error, but it returns the wrong result.
>
> **Incorrect output:**
> `is_even(4)` prints `False` instead of `True`.
>
> **Original code:**
> ```python
> def is_even(number):
>     return number % 2 == 1
>
> print(is_even(4))
> ```
>
> **Expected behaviour:**
> The function should correctly identify even and odd numbers. Please explain why it is wrong and suggest a fix.

### 7.6 AI's Suggested Solution

The AI assistant identified that `number % 2 == 1` tests for odd numbers and suggested changing the comparison target from `1` to `0`:

```python
def is_even(number):
    return number % 2 == 0
```

### 7.7 Suggestion Evaluation

- **Is the AI suggestion correct?** **Yes — Correct.**
- **Why is it correct?**
  1. An integer is even if and only if it is divisible by `2` with remainder `0`.
  2. For `4`, `4 % 2` is `0`, so `4 % 2 == 0` returns `True`.
  3. For `5`, `5 % 2` is `1`, so `5 % 2 == 0` returns `False`.
  4. For negative even numbers like `-4`, `-4 % 2` is `0` in Python, so `-4 % 2 == 0` returns `True`.
  5. For `0`, `0 % 2` is `0`, so `0 % 2 == 0` returns `True`.

### 7.8 Final Verified Fix (Applied in `fixed_debugging.py`)

```python
def is_even(number):
    """
    Return True if `number` is even, or False if `number` is odd.
    """
    return number % 2 == 0
```

### 7.9 Execution Verification (Bug 2)

| Test Case | Input | Expected Output | Actual Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| Positive even number | `4` | `True` | `True` | PASS |
| Odd number | `5` | `False` | `False` | PASS |
| Negative even number | `-4` | `True` | `True` | PASS |
| Zero | `0` | `True` | `True` | PASS |

---

## 8. Bug 3 — `TypeError` in `count_vowels`

### 8.1 Original Buggy Code

```python
def count_vowels(text):
    count = 0

    for char in text.lower:
        if char in "aeiou":
            count += 1

    return count

print(count_vowels("Dharani"))
```

### 8.2 Observed Error Message

Command executed:

```powershell
python debugging_practice.py 3
```

Actual output:

```text
Running Bug 3: count_vowels("Dharani")
Traceback (most recent call last):
  File "e:\Dharani\internship\ai-assisted-dev-internship\TASK-6\Task-6-AI-Assisted-Debugging\debugging_practice.py", line 80, in <module>
    run_bug_3()
    ~~~~~~~~~^^
  File "e:\Dharani\internship\ai-assisted-dev-internship\TASK-6\Task-6-AI-Assisted-Debugging\debugging_practice.py", line 69, in run_bug_3
    print(count_vowels("Dharani"))
          ~~~~~~~~~~~~^^^^^^^^^^^
  File "e:\Dharani\internship\ai-assisted-dev-internship\TASK-6\Task-6-AI-Assisted-Debugging\debugging_practice.py", line 47, in count_vowels
    for char in text.lower:
                ^^^^^^^^^^
TypeError: 'builtin_function_or_method' object is not iterable
```

### 8.3 Why the Error Occurs

In Python, `lower` is a string method. Writing `text.lower` without parentheses `()` accesses the method object itself (`<built-in method lower of str object>`) instead of calling it. When the `for char in text.lower:` loop tries to iterate over that method object, Python raises `TypeError: 'builtin_function_or_method' object is not iterable`.

### 8.4 Expected Behaviour

The function should convert the input string to lowercase and count every vowel (`a`, `e`, `i`, `o`, `u`) accurately, returning an integer count.

### 8.5 AI Debugging Prompt

> My Python vowel-counting function raises a `TypeError`.
>
> **Error message:**
> `TypeError: 'builtin_function_or_method' object is not iterable` at `for char in text.lower:`
>
> **Original code:**
> ```python
> def count_vowels(text):
>     count = 0
>
>     for char in text.lower:
>         if char in "aeiou":
>             count += 1
>
>     return count
>
> print(count_vowels("Dharani"))
> ```
>
> **Expected behaviour:**
> The function should count vowels correctly in a given string. Please explain why the error happens and suggest a fix.

### 8.6 AI's Suggested Solution

The AI assistant pointed out the missing parentheses after `text.lower` and suggested calling the method with `text.lower()`:

```python
def count_vowels(text):
    count = 0

    for char in text.lower():
        if char in "aeiou":
            count += 1

    return count
```

### 8.7 Suggestion Evaluation

- **Is the AI suggestion correct?** **Yes — Correct.**
- **Why is it correct?**
  1. Adding parentheses (`text.lower()`) calls the string method and returns a lowercase `str`, which is iterable character by character.
  2. Converting to lowercase before checking `char in "aeiou"` ensures both uppercase (`"HELLO"`) and mixed-case (`"Dharani"`) vowels are counted accurately.
  3. Passing an empty string `""` produces `""` from `text.lower()`, so the loop runs zero times and safely returns `0`.

### 8.8 Final Verified Fix (Applied in `fixed_debugging.py`)

```python
def count_vowels(text):
    """
    Count the number of vowels (a, e, i, o, u) in the given string.
    """
    count = 0

    for char in text.lower():
        if char in "aeiou":
            count += 1

    return count
```

### 8.9 Execution Verification (Bug 3)

| Test Case | Input | Expected Output | Actual Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| Mixed-case name | `"Dharani"` | `3` | `3` | PASS |
| Uppercase word | `"HELLO"` | `2` | `2` | PASS |
| Word with one vowel | `"Python"` | `1` | `1` | PASS |
| Empty string | `""` | `0` | `0` | PASS |

---

## 9. Testing and Verification Results

Command executed:

```powershell
python fixed_debugging.py
```

Actual terminal output:

```text
=================================================================
VERIFYING BUG 1 FIX: calculate_average(numbers)
=================================================================
[PASS] Normal numbers: input=[10, 20, 30] | expected=20.0 | actual=20.0
[PASS] Single number: input=[5] | expected=5.0 | actual=5.0
[PASS] Negative numbers: input=[-5, 5] | expected=0.0 | actual=0.0
[PASS] Empty list: input=[] | expected=ValueError | actual=ValueError('Cannot calculate the average of an empty list.')

=================================================================
VERIFYING BUG 2 FIX: is_even(number)
=================================================================
[PASS] Positive even number: input=4 | expected=True | actual=True
[PASS] Odd number: input=5 | expected=False | actual=False
[PASS] Negative even number: input=-4 | expected=True | actual=True
[PASS] Zero: input=0 | expected=True | actual=True

=================================================================
VERIFYING BUG 3 FIX: count_vowels(text)
=================================================================
[PASS] Mixed-case name: input='Dharani' | expected=3 | actual=3
[PASS] Uppercase word: input='HELLO' | expected=2 | actual=2
[PASS] Word with one vowel: input='Python' | expected=1 | actual=1
[PASS] Empty string: input='' | expected=0 | actual=0

=================================================================
ALL 12 VERIFICATION TESTS PASSED!
=================================================================
```

**Overall Result:** `12 / 12` test cases passed with zero failures.

---

## 10. What I Learned

1. **Runtime exceptions vs. logical errors:** `ZeroDivisionError` and `TypeError` crash immediately with tracebacks that point directly to the failing line, whereas logical errors (`number % 2 == 1`) run silently and can only be caught by checking expected outputs against test cases.
2. **How to prompt AI for debugging effectively:** Giving the AI three clear pieces of context—the exact error/output, the original source code, and the expected behaviour—produces accurate, targeted explanations instead of guesswork.
3. **Never trust a fix without verifying it:** Even when an AI suggestion looks right, you must apply it, test normal cases and edge cases (such as empty lists, negative numbers, zero, uppercase text, and empty strings), and verify the real execution output.
4. **Separating buggy and fixed code:** Keeping `debugging_practice.py` intact alongside `fixed_debugging.py` preserves reproducible failure cases for documentation and comparison.
5. **Defensive input validation:** Validating empty inputs early (`if len(numbers) == 0: raise ValueError(...)`) turns cryptic runtime errors into clear, meaningful error messages.

---

## 11. Conclusion

All three intentional bugs (`ZeroDivisionError`, Logical Error, and `TypeError`) were successfully reproduced individually, diagnosed with structured AI debugging prompts, evaluated for correctness, fixed in [`fixed_debugging.py`](./fixed_debugging.py), and verified across all 12 test cases in Python 3.14.4. This workflow demonstrates how AI accelerates debugging while human verification ensures correctness.
