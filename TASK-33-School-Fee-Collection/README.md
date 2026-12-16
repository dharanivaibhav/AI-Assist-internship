# TASK-33: CBSE School Fee Collection Portal

A lightweight, mobile-friendly Flask + SQLite fee portal with simulated UPI payment links, instant printable receipts, DPDP parental consent checks, and same-day parent notices.

---

## Features & Three Main Screens
1. **Screen 1 — Student & Parent Dashboard (`/`):** Search student fee status (`Paid`/`Pending`) and read school notices on any device, including basic phones.
2. **Screen 2 — Fee Payment & Receipt (`/pay/<id>`):** Safe simulated UPI payment-link demo (no real money) and instant printable receipt (`window.print()`).
3. **Screen 3 — Office Admin Report (`/admin`):** Collection KPIs, pending-fee table, DPDP parental consent validation, notice publishing, simulated same-day reminders, and CSV import/export.

## Documentation
- Problem & Financial Impact Formula: [`problem.md`](./problem.md)
- Proposal & 4-Week Plan: [`proposal.md`](./proposal.md)
- Architecture & DPDP Compliance: [`docs/ARCHITECTURE.md`](./docs/ARCHITECTURE.md), [`docs/DPDP_PARENTAL_CONSENT.md`](./docs/DPDP_PARENTAL_CONSENT.md)
- Sample Data Source: Synthetic CBSE demo records in `app/db.py` and [`data/sample_students.csv`](./data/sample_students.csv).

## Technologies Used
Python `3.14.4`, Flask `3.1.3`, SQLite 3, HTML5, CSS3, JavaScript, Pytest `9.2.0`.

## Installation, Run & Test Instructions
```powershell
cd TASK-33-School-Fee-Collection
pip install -r requirements.txt

# Run automated pytest suite
python -B -m pytest -p no:cacheprovider -v

# Start local portal at http://127.0.0.1:5033
python -B app/app.py
```

## Screenshots
Save real browser captures in [`screenshots/`](./screenshots/README.txt).

## What I Learned, AI Assistance & Manual Verification
- **What I Learned:** Designing for basic mobile phones means keeping HTML simple and server-rendered, and handling children's school data requires verifiable parental consent + strict data minimisation.
- **What AI Helped Me With:** Structuring the 3 Flask screens, `@media print` receipt layout, and CSV parser scaffolding.
- **What I Personally Checked and Verified:** Verified consent rejection when unchecked, simulated UPI receipt generation, CSV round-trip export, no real payment/financial credentials, and `pytest` execution.
