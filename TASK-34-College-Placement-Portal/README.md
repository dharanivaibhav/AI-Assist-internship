# TASK-34: College Placement Management Portal

A responsive Flask + SQLite placement portal replacing 12 manual spreadsheets with student self-service profiles, staff academic verification, one-click drive shortlisting, and attendance tracking.

---

## Features & Three Main Screens
1. **Screen 1 — Student Profile Dashboard (`/`):** Register student profiles, self-update skills/certifications/projects/GitHub links, search students.
2. **Screen 2 — Company Drives & Shortlisting (`/drives`):** Register companies, configure drive criteria (`CGPA >= 7.0`, `0 arrears`, `Python, SQL`), generate instant eligible/ineligible lists with reasons, and mark drive attendance.
3. **Screen 3 — Placement Admin Dashboard (`/admin`):** Placement statistics KPIs and staff academic record verification queue.

## Documentation
- Problem & Operational Impact: [`problem.md`](./problem.md)
- Proposal & 4-Week Plan: [`proposal.md`](./proposal.md)
- Architecture & Shortlisting Rules: [`docs/ARCHITECTURE.md`](./docs/ARCHITECTURE.md), [`docs/SHORTLISTING_RULES.md`](./docs/SHORTLISTING_RULES.md)
- Sample Data Source: Fictional student/company records seeded in `app/db.py` and [`data/sample_students.json`](./data/sample_students.json).

## Technologies Used
Python `3.14.4`, Flask `3.1.3`, SQLite 3, HTML5, CSS3, JavaScript, Pytest `9.2.0`.

## Installation, Run & Test Instructions
```powershell
cd TASK-34-College-Placement-Portal
pip install -r requirements.txt

# Run automated pytest suite
python -B -m pytest -p no:cacheprovider -v

# Start local portal at http://127.0.0.1:5034
python -B app/app.py
```

## Screenshots
Save real browser captures in [`screenshots/`](./screenshots/README.txt).

## What I Learned, AI Assistance & Manual Verification
- **What I Learned:** Automatically resetting `academic_verified` whenever a student edits CGPA or arrears prevents unverified academic changes from slipping into company shortlists.
- **What AI Helped Me With:** Structuring the 3 responsive templates, SQLite table joins, and initial shortlisting helper.
- **What I Personally Checked and Verified:** Verified exact shortlisting output (`23CS101`, `23IT106` eligible; `23CS102`, `23IT103`, `23EC104`, `23CS105` ineligible with exact reasons), verification reset flow, attendance toggling, and `pytest` execution.
