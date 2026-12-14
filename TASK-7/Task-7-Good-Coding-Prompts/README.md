# Task 7: Write Good Coding Prompts

## Project Overview

This project is part of **Task 7** of the **AI-Assisted Development Internship**. It provides a beginner-friendly, structured guide to writing effective coding prompts for AI assistants. Instead of relying on short, vague requests that produce unpredictable results, this project demonstrates how clear context, exact requirements, concrete examples, error handling, tests, explanations, and scope boundaries lead to reliable, high-quality code.

All 10 prompt patterns, practical Python examples, the 8-part prompt writing framework, common mistakes, and the reusable prompt checklist are documented in [`CODING_PROMPT_GUIDE.md`](./CODING_PROMPT_GUIDE.md).

---

## Task Objective

- Explain **10 effective prompt patterns** for coding with AI assistants.
- Show **Before (weak)** and **After (improved)** prompts for every pattern, along with explanations, benefits, and practical code examples.
- Present an **8-part Prompt Writing Framework** (`Role`, `Context`, `Task`, `Requirements`, `Examples`, `Constraints`, `Testing`, `Explanation`) with a complete end-to-end example.
- Highlight **8 common prompt-writing mistakes** and how to avoid them.
- Provide a practical **10-point checklist** to review prompts before sending them to an AI tool.

---

## Project Structure

```text
Task-7-Good-Coding-Prompts/
│
├── CODING_PROMPT_GUIDE.md    # Complete guide with 10 patterns, framework, table, mistakes & checklist
│
└── README.md                 # Project summary, overview, objectives, and learning outcomes
```

---

## Importance of Good Coding Prompts

AI coding assistants generate code based directly on the instructions they receive. When a prompt lacks details—such as the programming language, project domain, edge cases, or constraints—the AI is forced to guess. Good coding prompts matter because they:

- **Reduce ambiguity:** Clear instructions prevent wrong-language or off-target implementations.
- **Improve code quality:** Requesting validation, error handling, and unit tests produces safer, cleaner code.
- **Protect existing codebases:** Limiting scope stops AI from rewriting unrelated files or breaking working functions.
- **Accelerate development:** Better first responses mean fewer follow-up corrections and faster debugging.
- **Support learning:** Asking for step-by-step explanations helps beginners understand every line before using it.

---

## The 10 Prompt Patterns

The main guide ([`CODING_PROMPT_GUIDE.md`](./CODING_PROMPT_GUIDE.md)) covers these 10 core patterns in detail:

1. **Provide Clear Context** — Share the project background, domain, and programming language so the AI tailors its design properly.
2. **Define the Exact Requirement** — List every expected feature and edge-case behaviour instead of giving a generic label.
3. **Provide Input and Output Examples** — Supply concrete sample inputs, expected outputs, and boundary values (such as empty strings).
4. **Ask AI to Generate Tests** — Request automated unit tests (e.g., `pytest`) covering normal, boundary, and negative cases.
5. **Ask for Code Explanations** — Ask for beginner-friendly walkthroughs of logic, steps, and variable roles.
6. **Limit the Scope** — Specify the exact function or file to modify and prohibit changes to unrelated code.
7. **Specify Error Handling** — Name expected exceptions (e.g., `FileNotFoundError`, `PermissionError`) and define safe error messages.
8. **Request Step-by-Step Implementation** — Ask for folder layouts, file locations, and ordered instructions for multi-file projects.
9. **Ask AI to Review and Improve Code** — Request focused reviews for bugs, readability, performance, and standards without changing intended behaviour.
10. **Specify Technical Constraints** — State allowed tools, standard-library-only rules, storage formats (like JSON), and forbidden dependencies.

---

## Before-and-After Prompting

Weak prompts leave critical decisions to chance, while strong prompts make expectations explicit:

| Pattern | Weak ("Before") | Improved ("After") |
| :--- | :--- | :--- |
| **1. Context** | `"Create a login system."` | Specifies a Python college management web app with username and password validation. |
| **2. Requirements** | `"Create a calculator."` | Lists `+`, `-`, `*`, `/` in Python plus a clear error message for division by zero. |
| **3. Examples** | `"Write a program to reverse a string."` | Requests a Python function with `Hello -> olleH` and empty-string handling. |
| **4. Testing** | `"Create an even number checker."` | Requests a Python function plus `pytest` tests for positive, negative, zero, and odd numbers. |
| **5. Explanations** | `"Write a sorting program."` | Specifies bubble sort in Python with simple English explanations of steps and variables. |
| **6. Scope** | `"Improve my entire project."` | Restricts review and fixes strictly to the login validation function. |
| **7. Error Handling** | `"Create a file reader."` | Requires handling `FileNotFoundError` and `PermissionError` gracefully. |
| **8. Step-by-Step** | `"Build a website."` | Requests HTML/CSS/JS portfolio steps, folder layout, and where to save each file. |
| **9. Code Review** | `"Check my code."` | Targets bugs, readability, performance, and standards with minimal behaviour-preserving fixes. |
| **10. Constraints** | `"Create a task management application."` | Requires Python standard library only, JSON file storage, CRUD actions, and no external frameworks. |

See the full side-by-side table in [`CODING_PROMPT_GUIDE.md`](./CODING_PROMPT_GUIDE.md#4-before-vs-after-comparison-table).

---

## Prompt Writing Framework

A complete, repeatable structure for writing high-impact coding prompts:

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

A full end-to-end example using all eight parts is included in [`CODING_PROMPT_GUIDE.md`](./CODING_PROMPT_GUIDE.md#3-the-8-part-prompt-writing-framework).

---

## Common Mistakes

Developers new to AI-assisted coding often run into these eight pitfalls:

1. **Giving incomplete context**
2. **Writing vague instructions**
3. **Not specifying programming languages**
4. **Not providing input/output examples**
5. **Not requesting test cases**
6. **Not mentioning error handling**
7. **Asking AI to modify too many files**
8. **Accepting AI-generated code without reviewing it**

Detailed explanations and strategies to avoid each mistake are covered in [`CODING_PROMPT_GUIDE.md`](./CODING_PROMPT_GUIDE.md#5-common-prompt-writing-mistakes-and-how-to-avoid-them).

---

## Key Learning Outcomes

- Learned how to transform vague one-line prompts into precise, structured engineering instructions.
- Understood why examples, edge cases, and error-handling specifications prevent common runtime bugs.
- Practiced combining test generation (`pytest`) and beginner-friendly explanations into AI coding workflows.
- Learned how scope boundaries and technical constraints keep AI edits safe, minimal, and repository-friendly.
- Developed a reusable 8-part prompt framework and 10-item pre-flight checklist for everyday software development.

---

## Conclusion

Good prompting is not about writing long paragraphs—it is about communicating the *right* engineering details clearly. By applying these 10 prompt patterns, avoiding common mistakes, and always reviewing and testing AI-generated code, developers can collaborate with AI tools more safely, learn faster, and deliver higher-quality software.
