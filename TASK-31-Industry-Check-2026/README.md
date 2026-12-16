# TASK-31: 2026 Industry Check — What Companies Want in AI-Assisted Software Development

Market research on five real Indian AI developer postings (December 2026), a 10-skill gap analysis against my internship skills, and a working **TypeScript** demonstration.

---

## Files Included
- [`industry-check-2026.md`](./industry-check-2026.md) — Comparison table of 5 genuine Indian AI/GenAI developer listings posted in Dec 2026.
- [`skills-analysis.md`](./skills-analysis.md) — Top 10 recurring skills, skills already practiced vs. new gaps, and a 3-line learning roadmap.
- [`demo/skill_matcher.ts`](./demo/skill_matcher.ts) — New technology demo: TypeScript Skill-Gap Analyzer (`JobRoleRequirement`, `GapAnalysisReport`).
- [`demo/test_skill_matcher.ts`](./demo/test_skill_matcher.ts) — Automated `node:test` unit tests for the TypeScript demo.
- [`screenshots/README.txt`](./screenshots/README.txt) — Screenshot placeholders for terminal runs.
- [`LinkedIn-post.md`](./LinkedIn-post.md) — Short professional LinkedIn post mentioning Training Trains.

## How to Run & Test the TypeScript Demonstration
Requires **Node.js v24+** (uses native TypeScript type-stripping; tested on Node `v24.11.1`):
```powershell
cd TASK-31-Industry-Check-2026
node demo/skill_matcher.ts
node --test demo/test_skill_matcher.ts
```

## What I Learned
- Indian AI software roles heavily value **strong Python, SQL, REST APIs, Git, and automated testing** alongside newer GenAI skills (**RAG**, **Agentic AI**, **Docker/Cloud**, and **TypeScript**).
- Trying a new technology (TypeScript) via a small tested script turns job-market research into concrete hands-on proof.

## What AI Helped Me With
- Summarized recurring technical requirements across Indian AI job portals and helped draft the TypeScript `SkillGapAnalyzer` structure and unit tests.

## What I Personally Checked and Verified
- Verified all 5 job entries and posting ages (`2–6 days ago` as of Dec 16, 2026) directly from web search results without inventing companies, dates, or links.
- Executed `node demo/skill_matcher.ts` and `node --test demo/test_skill_matcher.ts` locally (`2 / 2` tests passed).
