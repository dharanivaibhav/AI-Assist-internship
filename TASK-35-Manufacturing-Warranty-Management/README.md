# TASK-35: Manufacturing Warranty Claim Management System

A responsive Flask + SQLite warranty claim portal for a Coimbatore pump manufacturer to capture dealer claims with photos, track status, analyze failure trends, and export weekly CSV reports.

---

## Features & Three Main Screens
1. **Screen 1 — Dealer Warranty Claim Form (`/`):** Register dealers and submit claims with serial number, model, purchase/failure dates, failure notes, and photo upload.
2. **Screen 2 — Claim Tracking Dashboard (`/claims`):** Search/filter claims, inspect damage photos, and update status (`Submitted`, `Under Review`, `Approved`, `Replaced`, `Rejected`).
3. **Screen 3 — Factory Failure Analysis & Weekly Report (`/factory`):** View failure trends by model, location, and month, inspect average field life, export CSV reports, and review tooling constraints.

> **Engineering Notice:** This portal tracks and analyzes claims only; it does **not** perform FEA/CFD simulations. Any physical housing redesign must be validated by qualified engineers and fit existing patterns and machining fixtures.

## Documentation
- Problem & Cost Breakdown (`₹6,00,000/yr` = `₹50,000/mo`): [`problem.md`](./problem.md)
- Proposal & 4-Week Plan: [`proposal.md`](./proposal.md)
- Architecture & Engineering Disclaimer: [`docs/ARCHITECTURE.md`](./docs/ARCHITECTURE.md), [`docs/ENGINEERING_DISCLAIMER.md`](./docs/ENGINEERING_DISCLAIMER.md)
- Sample Data Source: Fictional Coimbatore/Erode/Pollachi pump claims seeded in `app/db.py` and [`data/sample_claims.csv`](./data/sample_claims.csv).

## Technologies Used
Python `3.14.4`, Flask `3.1.3`, Werkzeug `3.1.9`, SQLite 3, HTML5, CSS3, JavaScript, Pytest `9.2.0`.

## Installation, Run & Test Instructions
```powershell
cd TASK-35-Manufacturing-Warranty-Management
pip install -r requirements.txt

# Run automated pytest suite
python -B -m pytest -p no:cacheprovider -v

# Start local portal at http://127.0.0.1:5035
python -B app/app.py
```

## Screenshots
Save real browser captures in [`screenshots/`](./screenshots/README.txt).

## What I Learned, AI Assistance & Manual Verification
- **What I Learned:** Software dashboards can surface clear failure patterns (model/location/months-in-field), while respecting physical engineering boundaries and tooling constraints.
- **What AI Helped Me With:** Structuring the 3-screen Flask UI, `secure_filename` photo handling, and failure aggregation queries.
- **What I Personally Checked and Verified:** Verified `failure_date < purchase_date` validation, duplicate serial rejection, photo upload saving, CSV export, engineering disclaimer visibility, and `pytest` execution.
