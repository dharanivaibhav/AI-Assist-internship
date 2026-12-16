# Project Proposal: School Fee Collection Portal (TASK-33)

## 1. Solution Overview
Build a lightweight, basic-phone-friendly **Python Flask + SQLite** School Fee Management Portal offering 3 focused screens: Student & Parent Dashboard (`/`), UPI Demo Payment & Printable Receipt (`/pay`), and Office Admin Collection Report (`/admin`) with CSV sync and DPDP consent tracking.

## 2. Deliverables
- **Screen 1 (`/`):** Student/parent fee status lookup, notices, and mobile-friendly view.
- **Screen 2 (`/pay`):** Safe simulated UPI link (`upi://pay?...`) and instant printable receipt.
- **Screen 3 (`/admin`):** Admin KPIs, pending-fee list, DPDP-consent student entry, notice board, same-day reminders, and CSV import/export.
- **Documentation & Tests:** `problem.md`, `proposal.md`, `docs/`, `data/sample_students.csv`, and `pytest` suite.

## 3. Four-Week Timeline
- **Week 1:** DPDP data minimisation review, SQLite schema, desktop-billing CSV column mapping.
- **Week 2:** Backend CRUD, simulated UPI URI builder, receipt generator, and CSV import/export.
- **Week 3:** Lightweight basic-phone-friendly HTML/CSS templates and `@media print` receipts.
- **Week 4:** `pytest` validation, office staff walkthrough, and pilot launch.

## 4. Estimated Cost (INR)
- **Estimated One-Time Build & Setup Cost:** **₹50,000 – ₹70,000** (development, CSV import testing, basic-phone UI verification, and staff training; SMS gateway charges billed separately if connected later).

## 5. Three Major Risks & Mitigations
1. **Parents on Basic Mobile Phones:** Keep pages lightweight, server-rendered HTML with minimal JS and SMS-style reminder logs.
2. **DPDP Act Compliance for Children's Data:** Enforce explicit verifiable parental consent before saving records and store minimal fields only.
3. **Desktop Billing Sync Errors:** Validate CSV columns and reject duplicates cleanly without overwriting existing records.

## 6. Success Measurement
- **Target 1:** Reduce late term fee payments from **22% to below 8%**.
- **Target 2:** Ensure **100% of fee notices and reminders reach parents on the same day**, cutting 3-day manual receipt prep to instant automated receipts.
