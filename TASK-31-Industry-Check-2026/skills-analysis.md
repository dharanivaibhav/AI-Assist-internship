# 2026 Skills Analysis & Gap Plan (Task 31)

## 1. Ten Most Frequently Appearing Skills & Tools Across Researched Roles

| Rank | Skill / Tool | Observed Across Postings | Already Used in My Internship? | Where / Next Step |
| --- | --- | --- | --- | --- |
| 1 | **Python** | HCLTech, Qualitest, Infosys, Careernet, Rohde & Schwarz | **Yes** | Core language across Tasks 1–30 |
| 2 | **Generative AI / LLM APIs** | HCLTech, Qualitest, Infosys, Rohde & Schwarz | **Yes (Foundational)** | Used in AI-assisted workflows & Task 28 AI service |
| 3 | **REST APIs (FastAPI / Flask)** | Careernet, Indeed/Foundit full-stack AI listings | **Yes** | Built Flask & FastAPI apps in Tasks 9, 20, 21, 23, 29, 30 |
| 4 | **Git & GitHub** | Standard requirement across software engineering listings | **Yes** | Daily workflow + Task 12 & Task 27 |
| 5 | **Unit Testing & Debugging (`pytest`)** | Software engineering & MLOps roles | **Yes** | Covered in Tasks 5, 6, 8, 16–30 |
| 6 | **SQL & Relational Databases** | Rohde & Schwarz, backend/full-stack roles | **Yes** | SQLite & SQL covered in Tasks 15, 23, 29, 30 |
| 7 | **RAG (Retrieval-Augmented Generation)** | HCLTech, Infosys, Foundit/Naukri listings | **No (New to Learn)** | Build document-chunking + retrieval demo next |
| 8 | **Agentic AI Frameworks (LangGraph / ADK)** | HCLTech, Qualitest, Rohde & Schwarz | **Partial (Concepts)** | Practiced agent rules (`AGENTS.md`), new frameworks to learn |
| 9 | **Docker & Cloud (AWS / Azure / GCP)** | Infosys, Careernet, Rohde & Schwarz | **No (New to Learn)** | Containerize Python Flask apps next |
| 10 | **TypeScript (Full-Stack AI UIs)** | Indeed India full-stack AI & LinkedIn listings | **No (New — Demonstrated in Task 31!)** | Built [`demo/skill_matcher.ts`](./demo/skill_matcher.ts) |

---

## 2. New Technology Selected & Demonstrated: TypeScript
- **Why Chosen:** Modern full-stack AI roles combine Python backends with **TypeScript** frontends so API payloads and interfaces are type-checked before runtime.
- **Demonstration Built:** [`demo/skill_matcher.ts`](./demo/skill_matcher.ts) + [`demo/test_skill_matcher.ts`](./demo/test_skill_matcher.ts) using TypeScript interfaces (`JobRoleRequirement`, `GapAnalysisReport`), strict readonly arrays, and native Node.js v24 execution.

---

## 3. What I Will Learn Next and Why (3 Lines)
1. **Retrieval-Augmented Generation (RAG) with Python and vector databases**, because almost every Indian GenAI posting asks for grounded LLM answers over private documents.
2. **Docker containerization and cloud deployment (AWS/GCP)**, so the Flask and FastAPI apps I built during this internship can run reliably in production environments.
3. **TypeScript with React/Next.js**, to pair my Python backend APIs with type-safe, modern user interfaces expected in full-stack AI roles.
