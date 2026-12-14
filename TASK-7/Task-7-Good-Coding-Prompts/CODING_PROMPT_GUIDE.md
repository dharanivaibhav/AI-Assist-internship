

# Task 7: Write Good Coding Prompts — Complete Guide

A beginner-friendly, practical guide to writing clear, structured, and reliable coding prompts for AI assistants. By supplying clear context, exact requirements, input/output examples, test expectations, error handling, and scope boundaries, developers can get accurate, maintainable code on the first try.

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [10 Effective Coding Prompt Patterns](#2-10-effective-coding-prompt-patterns)
   - [Pattern 1: Provide Clear Context](#pattern-1-provide-clear-context)
   - [Pattern 2: Define the Exact Requirement](#pattern-2-define-the-exact-requirement)
   - [Pattern 3: Provide Input and Output Examples](#pattern-3-provide-input-and-output-examples)
   - [Pattern 4: Ask AI to Generate Tests](#pattern-4-ask-ai-to-generate-tests)
   - [Pattern 5: Ask for Code Explanations](#pattern-5-ask-for-code-explanations)
   - [Pattern 6: Limit the Scope](#pattern-6-limit-the-scope)
   - [Pattern 7: Specify Error Handling](#pattern-7-specify-error-handling)
   - [Pattern 8: Request Step-by-Step Implementation](#pattern-8-request-step-by-step-implementation)
   - [Pattern 9: Ask AI to Review and Improve Code](#pattern-9-ask-ai-to-review-and-improve-code)
   - [Pattern 10: Specify Technical Constraints](#pattern-10-specify-technical-constraints)
3. [The 8-Part Prompt Writing Framework](#3-the-8-part-prompt-writing-framework)
4. [Before vs. After Comparison Table](#4-before-vs-after-comparison-table)
5. [Common Prompt-Writing Mistakes (and How to Avoid Them)](#5-common-prompt-writing-mistakes-and-how-to-avoid-them)
6. [Final Checklist for Writing Good Coding Prompts](#6-final-checklist-for-writing-good-coding-prompts)
7. [Conclusion](#7-conclusion)

---

## 1. Introduction

AI coding assistants work best when you treat them like a skilled junior teammate: they can write code very quickly, but they cannot read your mind. When a prompt is too short or vague (for example, *"Create a login system"*), the AI has to guess your programming language, project architecture, validation rules, and edge cases. Those guesses often lead to mismatched code, hidden bugs, or unwanted rewrites.

A well-crafted coding prompt removes guesswork. Instead of spending several rounds fixing misunderstood requirements, you give the AI the exact information it needs up front—context, requirements, examples, constraints, error handling, and tests—so the output is predictable, safe, and ready to review.

---

## 2. 10 Effective Coding Prompt Patterns

---

### Pattern 1: Provide Clear Context

#### 1. Definition
Providing clear context means telling the AI *what* project you are building, *which* programming language or environment you are using, and *how* the requested code fits into the bigger picture.

#### 2. Why It Is Important
Without context, an AI assistant has to guess whether you want a command-line script, a web backend, a database-backed module, or a quick pseudo-code snippet. Context aligns the AI's technical choices (data structures, libraries, and validation style) with your actual project.

#### 3. Before Prompt (Weak Prompt)
```text
Create a login system.
```

#### 4. After Prompt (Improved Prompt)
```text
I am developing a Python web application for a college management system. Create a simple login system using Python. Include username and password validation.
```

#### 5. Explanation of the Improvements
- **Project background added:** Mentioning *"a college management system"* tells the AI the domain and keeps the design appropriately simple and structured.
- **Language and platform specified:** Explicitly stating *"Python web application"* prevents the AI from generating JavaScript, PHP, or an unrelated CLI prompt.
- **Core validation included:** Requiring *"username and password validation"* ensures the function checks input rules instead of blindly accepting empty or invalid values.

#### 6. Benefits of Using This Pattern
- Eliminates wrong-language or wrong-architecture responses.
- Produces code that integrates smoothly into your existing project.
- Reduces follow-up prompts needed to clarify what you actually meant.

#### 7. Practical Coding Example
```python
import hashlib
import re

# Sample user store for a college management system (passwords stored as SHA-256 hashes)
USERS_DB = {
    "student_101": hashlib.sha256("Campus@2026".encode()).hexdigest(),
    "faculty_01": hashlib.sha256("Lecture#99".encode()).hexdigest(),
}


def validate_credentials(username: str, password: str) -> tuple[bool, str]:
    """Validate username format, password rules, and verify credentials."""
    if not username or not re.fullmatch(r"[A-Za-z0-9_]{4,20}", username):
        return False, "Username must be 4-20 characters (letters, numbers, or underscore)."

    if not password or len(password) < 8:
        return False, "Password must be at least 8 characters long."

    hashed_input = hashlib.sha256(password.encode()).hexdigest()
    if USERS_DB.get(username) != hashed_input:
        return False, "Invalid username or password."

    return True, f"Login successful. Welcome, {username}!"


if __name__ == "__main__":
    print(validate_credentials("student_101", "Campus@2026"))
    print(validate_credentials("ab", "123"))
```

---

### Pattern 2: Define the Exact Requirement

#### 1. Definition
Defining the exact requirement means listing every feature, operation, and failure condition the code must support instead of using a broad label like *"calculator"* or *"dashboard"*.

#### 2. Why It Is Important
Vague requests invite incomplete implementations. For example, asking for *"a calculator"* might omit division, skip error handling, or add complex scientific features you never wanted. Specifying exact requirements keeps the solution focused and complete.

#### 3. Before Prompt (Weak Prompt)
```text
Create a calculator.
```

#### 4. After Prompt (Improved Prompt)
```text
Create a Python calculator that supports addition, subtraction, multiplication, and division. Display a clear error message when the user attempts division by zero.
```

#### 5. Explanation of the Improvements
- **Programming language specified:** Clearly asks for Python.
- **Exact operations listed:** Names all four arithmetic operations (`+`, `-`, `*`, `/`) so none are left out.
- **Edge-case behaviour defined:** Explicitly states how division by zero should be handled (*"Display a clear error message"* instead of crashing with `ZeroDivisionError`).

#### 6. Benefits of Using This Pattern
- Guarantees every required feature is included in the first response.
- Prevents runtime crashes on predictable edge cases.
- Makes it easy to verify whether the generated code meets every requirement.

#### 7. Practical Coding Example
```python
def calculate(num1: float, operator: str, num2: float) -> float | str:
    """Perform basic arithmetic operations and handle division by zero."""
    if operator == "+":
        return num1 + num2
    if operator == "-":
        return num1 - num2
    if operator == "*":
        return num1 * num2
    if operator == "/":
        if num2 == 0:
            return "Error: Division by zero is not allowed."
        return num1 / num2
    return f"Error: Unsupported operator '{operator}'. Use +, -, *, or /."


if __name__ == "__main__":
    print("10 + 5 =", calculate(10, "+", 5))
    print("10 / 0 ->", calculate(10, "/", 0))
```

---

### Pattern 3: Provide Input and Output Examples

#### 1. Definition
Providing input and output examples means showing concrete sample inputs alongside their exact expected outputs—including special or boundary inputs such as empty values.

#### 2. Why It Is Important
Natural language can be ambiguous. One developer might expect a reversed string to print to the console, while another expects a returned value or whitespace trimming. Concrete examples remove ambiguity and act as an immediate specification for both normal behaviour and edge cases.

#### 3. Before Prompt (Weak Prompt)
```text
Write a program to reverse a string.
```

#### 4. After Prompt (Improved Prompt)
```text
Write a Python function to reverse a string.

Example:
Input: Hello
Expected Output: olleH

Handle empty strings as well.
```

#### 5. Explanation of the Improvements
- **Function-based design:** Requests a reusable Python function rather than a one-off `input()`/`print()` script.
- **Exact input/output pair:** Demonstrates that case (`H` and `o`) should be preserved as-is (`Hello` -> `olleH`).
- **Boundary condition covered:** Asking to *"Handle empty strings as well"* ensures `""` returns `""` cleanly without raising an error.

#### 6. Benefits of Using This Pattern
- Clarifies return types, formatting, and character handling immediately.
- Helps the AI catch edge cases (empty strings, single characters, spaces).
- Gives you ready-made test cases to check the generated code.

#### 7. Practical Coding Example
```python
def reverse_string(text: str) -> str:
    """Return the reversed version of the input string, handling empty strings."""
    if not text:
        return ""
    return text[::-1]


if __name__ == "__main__":
    print("Input: 'Hello' -> Output:", repr(reverse_string("Hello")))
    print("Input: ''      -> Output:", repr(reverse_string("")))
```

---

### Pattern 4: Ask AI to Generate Tests

#### 1. Definition
Asking AI to generate tests means explicitly requesting automated unit tests (such as `pytest` or `unittest` cases) alongside the implementation, covering normal inputs, boundary values, and invalid or negative cases.

#### 2. Why It Is Important
Code that "looks right" when you read it can still fail on negative numbers, zero, or unexpected inputs. Requesting tests forces both the AI and the developer to think carefully about edge cases and provides an instant way to verify correctness.

#### 3. Before Prompt (Weak Prompt)
```text
Create an even number checker.
```

#### 4. After Prompt (Improved Prompt)
```text
Create a Python function to check whether a number is even or odd. Generate pytest unit tests for positive numbers, negative numbers, zero, and odd numbers.
```

#### 5. Explanation of the Improvements
- **Clear functional goal:** Specifies checking whether a number is even or odd in Python.
- **Test framework named:** Requests `pytest` unit tests rather than ad-hoc `print` statements.
- **Specific test categories listed:** Requires coverage for positive numbers, negative numbers, zero, and odd numbers—ensuring full branch and boundary verification.

#### 6. Benefits of Using This Pattern
- Catches logic and boundary bugs automatically before you ship or submit code.
- Builds a reusable test suite that protects against future regressions.
- Encourages test-driven habits even for small utility functions.

#### 7. Practical Coding Example
```python
# even_checker.py
def is_even(number: int) -> bool:
    """Return True if number is even, False if number is odd."""
    return number % 2 == 0


# test_even_checker.py
import pytest


@pytest.mark.parametrize(
    "number, expected",
    [
        (4, True),     # positive even number
        (-6, True),    # negative even number
        (0, True),     # zero is even
        (7, False),    # positive odd number
        (-3, False),   # negative odd number
    ],
)
def test_is_even(number: int, expected: bool) -> None:
    assert is_even(number) is expected
```

---

### Pattern 5: Ask for Code Explanations

#### 1. Definition
Asking for code explanations means instructing the AI to walk through how the solution works—explaining variables, control flow, and design decisions—in clear, beginner-friendly language.

#### 2. Why It Is Important
Copying code you do not understand makes debugging, modifying, and explaining your work during code reviews or internship evaluations very difficult. Asking for explanations turns every AI interaction into a learning opportunity.

#### 3. Before Prompt (Weak Prompt)
```text
Write a sorting program.
```

#### 4. After Prompt (Improved Prompt)
```text
Write a Python program to sort a list of numbers using bubble sort. Explain each step, the purpose of each variable, and how the algorithm works using simple English.
```

#### 5. Explanation of the Improvements
- **Algorithm chosen:** Specifies *bubble sort* instead of letting the AI simply call `sorted()` without teaching the algorithm.
- **Language specified:** Clearly asks for a Python program.
- **Structured explanation requested:** Asks for step-by-step logic, variable roles, and simple English, ensuring the explanation is accessible to beginners.

#### 6. Benefits of Using This Pattern
- Helps beginners truly understand loops, comparisons, and state changes.
- Makes it easier to spot subtle bugs or customize the algorithm later.
- Prepares you to explain your code confidently in interviews or project reviews.

#### 7. Practical Coding Example
```python
def bubble_sort(numbers: list[int]) -> list[int]:
    """Sort a list of integers in ascending order using bubble sort."""
    arr = numbers.copy()  # Copy the input so the original list is not modified
    n = len(arr)          # Total number of items in the list

    # Outer loop (i): tracks how many elements are already in their final sorted place
    for i in range(n):
        swapped = False   # Tracks whether any swap happened in this pass

        # Inner loop (j): compares neighboring pairs up to the unsorted boundary
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        # If no elements were swapped, the list is already sorted
        if not swapped:
            break

    return arr


if __name__ == "__main__":
    sample = [64, 34, 25, 12, 22]
    print("Original:", sample)
    print("Sorted:  ", bubble_sort(sample))
```

---

### Pattern 6: Limit the Scope

#### 1. Definition
Limiting the scope means explicitly telling the AI *which* function, file, or module to touch—and *what* it must leave untouched.

#### 2. Why It Is Important
When you ask AI to *"improve my entire project"*, it often renames functions, changes folder layouts, alters public interfaces, or breaks working features elsewhere. Tight scope boundaries keep changes safe, minimal, and easy to review in Git diffs.

#### 3. Before Prompt (Weak Prompt)
```text
Improve my entire project.
```

#### 4. After Prompt (Improved Prompt)
```text
Review only the login validation function in my Python project. Fix the identified validation issue without modifying other functions, files, or the existing application structure.
```

#### 5. Explanation of the Improvements
- **Single target identified:** Focuses strictly on *only the login validation function*.
- **Negative constraints added:** Explicitly forbids modifying other functions, files, or the existing application structure.
- **Actionable goal:** Targets fixing the validation issue rather than rewriting working code for style preferences.

#### 6. Benefits of Using This Pattern
- Prevents accidental regressions in unrelated parts of the codebase.
- Produces clean, small diffs that are easy to test and review.
- Saves time and avoids merge conflicts in team repositories.

#### 7. Practical Coding Example
Suppose a project has `validate_login()`, `create_session()`, and `log_activity()`. Limiting the scope fixes only the bug in `validate_login()` (for instance, failing to strip whitespace or allowing empty passwords) while keeping `create_session()` and `log_activity()` untouched:

```python
# ONLY this function is modified; create_session() and log_activity() remain unchanged.
def validate_login(username: str, password: str) -> bool:
    """Validate that username and password are non-empty strings meeting minimum length."""
    if not isinstance(username, str) or not isinstance(password, str):
        return False

    cleaned_user = username.strip()
    if not cleaned_user or len(password) < 8:
        return False

    return True
```

---

### Pattern 7: Specify Error Handling

#### 1. Definition
Specifying error handling means telling the AI which exceptions, invalid inputs, or system failures could occur and how the program should respond when they happen.

#### 2. Why It Is Important
Happy-path code works only when files exist, permissions are valid, and users type perfect inputs. Without explicit error-handling requirements, AI often writes minimal code that crashes with raw stack traces in real-world use.

#### 3. Before Prompt (Weak Prompt)
```text
Create a file reader.
```

#### 4. After Prompt (Improved Prompt)
```text
Create a Python function that reads a text file. Handle FileNotFoundError and PermissionError. Display meaningful error messages instead of crashing.
```

#### 5. Explanation of the Improvements
- **Exact task defined:** Requests a Python function specifically for reading a text file.
- **Specific exceptions named:** Calls out `FileNotFoundError` and `PermissionError` rather than using a generic, unsafe `except Exception:` block.
- **User-friendly recovery:** Requires meaningful error messages instead of program crashes.

#### 6. Benefits of Using This Pattern
- Makes applications resilient against missing files, permission issues, and bad inputs.
- Avoids broad `except:` clauses that hide unexpected bugs.
- Improves user experience with clear, actionable error feedback.

#### 7. Practical Coding Example
```python
def read_text_file(file_path: str) -> str | None:
    """Read and return text file contents, handling missing or unreadable files gracefully."""
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found. Please check the file path.")
    except PermissionError:
        print(f"Error: Permission denied when trying to read '{file_path}'.")
    return None


if __name__ == "__main__":
    content = read_text_file("missing_notes.txt")
    if content is not None:
        print(content)
```

---

### Pattern 8: Request Step-by-Step Implementation

#### 1. Definition
Requesting step-by-step implementation means asking the AI to break a multi-file or multi-part build into ordered steps, including the folder layout and where each file belongs.

#### 2. Why It Is Important
For multi-file projects (such as websites or full-stack apps), getting a single wall of mixed HTML, CSS, and JavaScript code confuses beginners. Asking for folder structure and step-by-step instructions makes setup clear and reproducible.

#### 3. Before Prompt (Weak Prompt)
```text
Build a website.
```

#### 4. After Prompt (Improved Prompt)
```text
Help me create a simple portfolio website using HTML, CSS, and JavaScript. Explain the development process step by step, provide the folder structure, and explain where to save each file.
```

#### 5. Explanation of the Improvements
- **Goal and tech stack defined:** Clearly specifies a *simple portfolio website* using *HTML, CSS, and JavaScript*.
- **Structural guidance requested:** Asks for a clear folder structure and exact file locations.
- **Guided learning flow:** Requests a step-by-step process so a beginner can build and verify each piece in order.

#### 6. Benefits of Using This Pattern
- Prevents file-path errors (like broken CSS or JS `<script>` links).
- Breaks overwhelming projects into manageable, sequential milestones.
- Produces clean, organized project directories suitable for GitHub.

#### 7. Practical Coding Example
**Expected Step-by-Step Output Structure:**

```text
portfolio-website/
├── index.html          # Step 1: Main page structure and content
├── css/
│   └── styles.css      # Step 2: Page layout, colors, and responsive styling
└── js/
    └── main.js         # Step 3: Interactive greeting or project filter logic
```

**Sample `index.html` linking the files cleanly:**
```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Developer Portfolio</title>
  <link rel="stylesheet" href="css/styles.css" />
</head>
<body>
  <header>
    <h1>My Portfolio</h1>
    <button id="theme-btn">Say Hello</button>
  </header>
  <script src="js/main.js"></script>
</body>
</html>
```

---

### Pattern 9: Ask AI to Review and Improve Code

#### 1. Definition
Asking AI to review and improve code means giving it specific review criteria—such as bugs, readability, performance, and coding standards—and asking for explanations and minimal fixes that preserve the original behaviour.

#### 2. Why It Is Important
Asking *"Check my code"* often results in superficial praise or a complete rewrite that changes how your program works. Focused review prompts catch real bugs and style issues while teaching you *why* each change matters.

#### 3. Before Prompt (Weak Prompt)
```text
Check my code.
```

#### 4. After Prompt (Improved Prompt)
```text
Review the following Python code for bugs, readability, performance, and coding standards. Identify problems, explain why they are problems, and suggest minimal improvements without changing the program's intended behaviour.
```

#### 5. Explanation of the Improvements
- **Clear review rubric:** Targets four concrete areas: bugs, readability, performance, and coding standards.
- **Reasoning required:** Asks the AI to explain *why* each issue is a problem.
- **Behaviour preservation:** Instructs the AI to keep changes minimal and preserve the original intended behaviour.

#### 6. Benefits of Using This Pattern
- Surfaces hidden edge-case bugs and inefficient loops early.
- Improves code quality to match PEP 8 and professional team standards.
- Keeps diffs minimal so you stay in control of your program's logic.

#### 7. Practical Coding Example
**Original Code Submitted for Review:**
```python
def find_duplicates(items):
    dups = []
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i] == items[j] and items[i] not in dups:
                dups.append(items[i])
    return dups
```

**Minimal Improved Version (O(n) instead of O(n²), PEP 8 naming & type hints, same behaviour):**
```python
def find_duplicates(items: list) -> list:
    """Return unique duplicate items while preserving first-duplicate order."""
    seen = set()
    duplicates = []
    added = set()

    for item in items:
        if item in seen and item not in added:
            duplicates.append(item)
            added.add(item)
        seen.add(item)

    return duplicates
```

---

### Pattern 10: Specify Technical Constraints

#### 1. Definition
Specifying technical constraints means stating exact rules about allowed libraries, storage formats, frameworks, or dependencies—including what the AI must *not* use.

#### 2. Why It Is Important
Without technical constraints, an AI might pull in heavy external frameworks (like Django, Flask, or SQLAlchemy) for a small beginner project or college assignment that expects pure Python. Constraints keep the solution lightweight, portable, and aligned with your environment.

#### 3. Before Prompt (Weak Prompt)
```text
Create a task management application.
```

#### 4. After Prompt (Improved Prompt)
```text
Create a simple task management application using Python. Use only the Python standard library, store tasks in a JSON file, and support adding, viewing, completing, and deleting tasks. Do not use external frameworks or databases.
```

#### 5. Explanation of the Improvements
- **Dependency boundary set:** *"Use only the Python standard library"* avoids `pip install` dependencies.
- **Storage format chosen:** *"store tasks in a JSON file"* defines persistence clearly.
- **Feature list + negative constraints:** Lists all four CRUD actions (`add`, `view`, `complete`, `delete`) and explicitly forbids external frameworks or databases.

#### 6. Benefits of Using This Pattern
- Produces portable code that runs on any machine with Python installed.
- Prevents over-engineered architectures and unnecessary package bloat.
- Matches academic, internship, or production environment restrictions.

#### 7. Practical Coding Example
```python
import json
from pathlib import Path

TASKS_FILE = Path("tasks.json")


def load_tasks() -> list[dict]:
    """Load tasks from the JSON file using only the Python standard library."""
    if not TASKS_FILE.exists():
        return []
    return json.loads(TASKS_FILE.read_text(encoding="utf-8"))


def save_tasks(tasks: list[dict]) -> None:
    """Save the task list back to the JSON file."""
    TASKS_FILE.write_text(json.dumps(tasks, indent=2), encoding="utf-8")


def add_task(title: str) -> None:
    tasks = load_tasks()
    tasks.append({"id": len(tasks) + 1, "title": title, "completed": False})
    save_tasks(tasks)


def view_tasks() -> list[dict]:
    return load_tasks()


def complete_task(task_id: int) -> bool:
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            save_tasks(tasks)
            return True
    return False


def delete_task(task_id: int) -> bool:
    tasks = load_tasks()
    updated = [task for task in tasks if task["id"] != task_id]
    if len(updated) == len(tasks):
        return False
    save_tasks(updated)
    return True
```

---

## 3. The 8-Part Prompt Writing Framework

When writing an important coding prompt from scratch, you can combine all the patterns above into one repeatable formula:

```text
A GOOD CODING PROMPT =
1. Role         – Tell AI what role to perform.
2. Context      – Explain the project background.
3. Task         – Describe what needs to be done.
4. Requirements – List the features.
5. Examples     – Show expected inputs and outputs.
6. Constraints  – Specify what AI should not change.
7. Testing      – Ask for test cases.
8. Explanation  – Ask AI to explain the solution.
```

### Breakdown of Each Part

| Step | Element | Guiding Question |
| :---: | :--- | :--- |
| **1** | **Role** | Who should the AI act as (e.g., *senior Python developer*, *patient coding tutor*)? |
| **2** | **Context** | What project am I working on, and what language/version am I using? |
| **3** | **Task** | What specific function, feature, or fix do I need right now? |
| **4** | **Requirements** | What exact inputs, outputs, and error handling must it support? |
| **5** | **Examples** | What sample inputs and expected outputs illustrate the right behaviour? |
| **6** | **Constraints** | Which files/functions must remain untouched, and which libraries are forbidden? |
| **7** | **Testing** | Which unit tests or edge cases should the AI generate to verify the code? |
| **8** | **Explanation** | What kind of walkthrough or reasoning should the AI include? |

### Complete Example Using the 8-Part Framework

Suppose you are building a **Student Attendance Tracker** in Python and need a function that checks whether a student meets the 75% attendance requirement. Here is a complete prompt built using every part of the framework:

```text
1. Role:
Act as an experienced Python developer and beginner-friendly coding mentor.

2. Context:
I am building a command-line Student Attendance Tracker in Python 3 for a college academic portal.

3. Task:
Create a Python function named `check_attendance_eligibility` that calculates a student's attendance percentage and checks whether they meet the 75% exam eligibility rule.

4. Requirements:
- Accept two integers: `attended_classes` and `total_classes`.
- Calculate the attendance percentage rounded to 2 decimal places.
- Return a dictionary containing `percentage` (float) and `eligible` (bool).
- Raise a `ValueError` with a clear message if `total_classes <= 0`, `attended_classes < 0`, or `attended_classes > total_classes`.

5. Examples:
- Input: attended_classes=30, total_classes=40
  Expected Output: {"percentage": 75.0, "eligible": True}
- Input: attended_classes=20, total_classes=40
  Expected Output: {"percentage": 50.0, "eligible": False}

6. Constraints:
- Use only built-in Python (no external libraries).
- Provide only the `check_attendance_eligibility` function and its tests; do not create a full CLI menu or modify other modules.

7. Testing:
Generate pytest unit tests covering:
- Exactly 75% attendance (boundary case)
- Above 75% and below 75% attendance
- Zero attended classes
- Invalid inputs (`total_classes = 0`, negative counts, or `attended_classes > total_classes`)

8. Explanation:
After the code, explain how the validation checks work and why boundary testing at 75% is important, using simple English.
```

---

## 4. Before vs. After Comparison Table

| Pattern # | Prompting Technique | Before Prompt | After Prompt | Main Improvement |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **Provide Clear Context** | `"Create a login system."` | `"I am developing a Python web application for a college management system. Create a simple login system using Python. Include username and password validation."` | Adds project domain, language, and validation scope. |
| **2** | **Define the Exact Requirement** | `"Create a calculator."` | `"Create a Python calculator that supports addition, subtraction, multiplication, and division. Display a clear error message when the user attempts division by zero."` | Lists exact operations and specifies division-by-zero handling. |
| **3** | **Provide Input and Output Examples** | `"Write a program to reverse a string."` | `"Write a Python function to reverse a string. Example: Input: Hello / Expected Output: olleH. Handle empty strings as well."` | Demonstrates exact output format and empty-string edge case. |
| **4** | **Ask AI to Generate Tests** | `"Create an even number checker."` | `"Create a Python function to check whether a number is even or odd. Generate pytest unit tests for positive numbers, negative numbers, zero, and odd numbers."` | Requests `pytest` coverage across positive, negative, zero, and odd inputs. |
| **5** | **Ask for Code Explanations** | `"Write a sorting program."` | `"Write a Python program to sort a list of numbers using bubble sort. Explain each step, the purpose of each variable, and how the algorithm works using simple English."` | Names the algorithm and requires beginner-friendly step-by-step explanations. |
| **6** | **Limit the Scope** | `"Improve my entire project."` | `"Review only the login validation function in my Python project. Fix the identified validation issue without modifying other functions, files, or the existing application structure."` | Restricts edits to one function and protects existing files/structure. |
| **7** | **Specify Error Handling** | `"Create a file reader."` | `"Create a Python function that reads a text file. Handle FileNotFoundError and PermissionError. Display meaningful error messages instead of crashing."` | Names exact exceptions and requires friendly failure messages. |
| **8** | **Request Step-by-Step Implementation** | `"Build a website."` | `"Help me create a simple portfolio website using HTML, CSS, and JavaScript. Explain the development process step by step, provide the folder structure, and explain where to save each file."` | Specifies tech stack, folder structure, and ordered implementation steps. |
| **9** | **Ask AI to Review and Improve Code** | `"Check my code."` | `"Review the following Python code for bugs, readability, performance, and coding standards. Identify problems, explain why they are problems, and suggest minimal improvements without changing the program's intended behaviour."` | Sets explicit review criteria, asks for reasons, and preserves intended behaviour. |
| **10** | **Specify Technical Constraints** | `"Create a task management application."` | `"Create a simple task management application using Python. Use only the Python standard library, store tasks in a JSON file, and support adding, viewing, completing, and deleting tasks. Do not use external frameworks or databases."` | Restricts dependencies to the Python standard library and defines JSON storage. |

---

## 5. Common Prompt-Writing Mistakes (and How to Avoid Them)

| # | Common Mistake | Why It Causes Problems | How to Avoid It |
| :---: | :--- | :--- | :--- |
| **1** | **Giving incomplete context** | The AI guesses your project type, architecture, or target user, resulting in code that does not fit your application. | Always state the project background, target environment (CLI, web, API), and how the code will be used. |
| **2** | **Writing vague instructions** | Words like *"make it better"*, *"fix it"*, or *"build an app"* are subjective and lead to incomplete or off-target outputs. | Break your goal into concrete features, inputs, outputs, and acceptance criteria. |
| **3** | **Not specifying programming languages** | The AI may answer in JavaScript, Java, or pseudo-code when your repository is written in Python. | Explicitly state the programming language and version (e.g., *"Python 3"* or *"HTML, CSS, and JavaScript"*). |
| **4** | **Not providing input/output examples** | Formatting, data types, and edge-case expectations remain ambiguous, leading to wrong return values. | Include 1–3 sample inputs with exact expected outputs, plus at least one edge case. |
| **5** | **Not requesting test cases** | Bugs in boundary values (`0`, negative numbers, empty strings, `None`) go unnoticed until runtime. | Ask the AI to generate `pytest` or `unittest` cases covering normal, boundary, and invalid inputs. |
| **6** | **Not mentioning error handling** | The AI writes happy-path code that crashes with unhandled exceptions on missing files or bad user inputs. | Specify which exceptions or failure cases to catch and what message or fallback should occur. |
| **7** | **Asking AI to modify too many files** | Broad requests like *"refactor everything"* cause unexpected side effects, broken imports, and hard-to-review diffs. | Limit the prompt to a single function, file, or bug and explicitly state what must stay unchanged. |
| **8** | **Accepting AI-generated code without reviewing it** | AI can hallucinate APIs, miss subtle logic bugs, or introduce security/scope issues. | Always read every line, verify logic against your requirements, and run tests locally before committing. |

---

## 6. Final Checklist for Writing Good Coding Prompts

Before sending a coding prompt to an AI assistant, run through this quick checklist:

- [ ] **Did I explain the project context?**
- [ ] **Did I define the exact task?**
- [ ] **Did I specify the programming language?**
- [ ] **Did I include requirements?**
- [ ] **Did I provide examples?**
- [ ] **Did I mention edge cases?**
- [ ] **Did I request tests?**
- [ ] **Did I ask for explanations?**
- [ ] **Did I limit the scope?**
- [ ] **Did I review the AI-generated response?**

---

## 7. Conclusion

Writing good coding prompts is a core engineering skill in modern AI-assisted software development. Rather than treating AI as a magic box that guesses what you want, structured prompting turns it into a reliable collaborator.

When your prompts consistently include **context, exact requirements, examples, constraints, error handling, tests, and explanations**, you gain four major advantages:

1. **Higher Code Quality:** Clear requirements and error-handling rules produce cleaner, safer code from the start.
2. **Fewer Misunderstandings:** Concrete input/output examples and explicit language/library constraints prevent mismatched solutions.
3. **Faster Development:** Less time is wasted on repetitive back-and-forth corrections or debugging broken assumptions.
4. **Stronger Developer Understanding:** Requesting explanations and reviewing every output ensures you remain the true owner of your codebase.

By applying these 10 prompt patterns and the 8-part prompt framework, beginners and experienced developers alike can write better software faster—and with far greater confidence.
