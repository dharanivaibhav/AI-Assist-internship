# Project Proposal: College Placement Management Portal (TASK-34)

## 1. Proposed Solution
Build a unified **Python Flask + SQLite** Placement Management Portal replacing 12 manual spreadsheets with 3 role-oriented screens: Student Profile Dashboard (`/`), Company Drives & One-Click Shortlisting (`/drives`), and Placement Admin Dashboard (`/admin`).

## 2. Deliverables
- **Screen 1 (`/`):** Student registration, self-service profile updates (skills, certifications, projects, GitHub links), search.
- **Screen 2 (`/drives`):** Company registration, drive setup, one-click eligible/ineligible shortlisting with clear reasons, and drive attendance tracking.
- **Screen 3 (`/admin`):** Placement KPIs and staff academic verification queue.
- **Documentation & Tests:** `problem.md`, `proposal.md`, `docs/`, `data/sample_students.json`, and `pytest` suite.

## 3. Four-Week Timeline
- **Week 1:** Requirements, SQLite schema (`students`, `companies`, `placement_drives`, `drive_attendance`), sample dataset.
- **Week 2:** Backend validation, re-verification guard on CGPA/arrears edits, shortlisting engine.
- **Week 3:** Responsive 3-screen Flask UI and attendance toggling.
- **Week 4:** `pytest` verification, staff dry run, and rollout.

## 4. Estimated Project Cost (INR)
- **Estimated One-Time Build & Setup Cost:** **₹55,000 – ₹75,000** (covering setup, CSV import adaptation for the 12 legacy sheets, staff training, and testing).

## 5. Three Major Risks & Mitigations
1. **Unverified Student CGPA Edits:** Editing CGPA or arrears automatically resets `academic_verified` to `Pending` until staff approves.
2. **Inconsistent Skill Naming:** Normalize skill strings case-insensitively (`Python`, `python`, `SQL`) during matching.
3. **Slow Adoption Across 900 Students:** Provide a simple single-page profile form and sample template onboarding.

## 6. Success Measurement
- **Target:** **Any company shortlist must be ready within 10 minutes** using staff-verified student data, with 100% drive attendance recorded digitally.
