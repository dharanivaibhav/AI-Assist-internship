# Task 10: Licence and Copyright Check

## Project Objective
Provide a clear, beginner-friendly reference guide on **software licensing, copyright, attribution, and legal/ethical review of AI-generated code**. Understanding these principles helps developers reuse open-source libraries responsibly and avoid copyright or licence compliance risks when using AI coding assistants.

---

## Topics Covered
1. What software licensing means and why licences matter in software development.
2. Core differences between **general copyright principles** and **licence-specific obligations**.
3. Detailed breakdown and comparison of common open-source licences:
   - MIT Licence
   - Apache 2.0 Licence
   - GNU GPL (v2 / v3)
   - BSD Licence (2-Clause and 3-Clause)
4. Copyright, code ownership, and attribution requirements.
5. How AI coding tools can generate code resembling publicly available code.
6. GitHub Copilot's **Suggestions matching public code** (`Allow` / `Block`) and **code referencing** settings—and why you cannot assume all AI tools work identically.
7. Situations where AI-generated code must **not** be used, plus practical examples of responsible AI-assisted coding.
8. A repeatable pre-commit review checklist for developers.

---

## Files Included
- [`README.md`](./README.md) — Overview of the assignment, topics covered, files included, and key takeaways.
- [`LICENSE_GUIDE.md`](./LICENSE_GUIDE.md) — Comprehensive beginner-friendly guide, licence comparison table, and practical examples.
- [`AI_CODE_REVIEW_CHECKLIST.md`](./AI_CODE_REVIEW_CHECKLIST.md) — Actionable checklist to verify AI-generated code before committing it.
- [`SOURCES.md`](./SOURCES.md) — Official documentation and authoritative licensing references.

---

## What I Learned
- **No licence means no permission:** Publicly visible code on the internet is still protected by copyright by default unless a licence explicitly grants usage rights.
- **Permissive vs. Copyleft:** MIT, BSD, and Apache 2.0 allow broad reuse (even in proprietary projects) if attribution/notice terms are met, whereas GNU GPL requires derivative distributed works to remain under a compatible GPL licence.
- **AI tools need human review:** Features like GitHub Copilot's public-code matching filter help reduce accidental copying, but not every AI tool offers the same safeguards—developers remain responsible for verifying every line they commit.
