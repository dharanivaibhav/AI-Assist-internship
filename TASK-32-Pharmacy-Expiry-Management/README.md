# TASK-32: Pharmacy Expiry & Cold-Chain Management System

A responsive 5-store Flask + SQLite dashboard to track medicine expiry dates, rebalance stock between branches, import/export billing CSVs, and monitor 2–8°C refrigerators with mock WhatsApp alerts.

---

## Features & Three Main Screens
1. **Screen 1 — Overall Dashboard (`/`):** 5-store breakdown, value-at-risk KPIs, priority near-expiry/low-stock alerts, and mock WhatsApp digest.
2. **Screen 2 — Inventory & Expiry Board (`/inventory`):** Add batches, search/filter by store/expiry/low-stock, import billing CSVs (`data/sample_inventory.csv`), export weekly CSV reports.
3. **Screen 3 — Transfers & Temperature Monitoring (`/operations`):** Request/approve store-to-store stock transfers and log refrigerator temperatures with automatic 2–8°C out-of-range warnings.

## Documentation & Architecture
- Problem & Loss Analysis: [`problem.md`](./problem.md)
- Client Proposal & Timeline: [`proposal.md`](./proposal.md)
- Architecture & Mock WhatsApp Guide: [`docs/ARCHITECTURE.md`](./docs/ARCHITECTURE.md), [`docs/WHATSAPP_INTEGRATION.md`](./docs/WHATSAPP_INTEGRATION.md)
- Sample Data Source: Fictional pharmacy sample records seeded in `app/db.py` and [`data/sample_inventory.csv`](./data/sample_inventory.csv).

## Technologies Used
Python `3.14.4`, Flask `3.1.3`, SQLite 3, HTML5, CSS3, JavaScript, Pytest `9.2.0`.

## Installation, Run & Test Instructions
```powershell
cd TASK-32-Pharmacy-Expiry-Management
pip install -r requirements.txt

# Run automated pytest suite
python -B -m pytest -p no:cacheprovider -v

# Start local dashboard at http://127.0.0.1:5032
python -B app/app.py
```

## Screenshots
Save real browser captures in [`screenshots/`](./screenshots/README.txt).

## What I Learned, AI Assistance & Manual Verification
- **What I Learned:** Separating recurring operational losses (₹1,20,000/month) from one-time historical incidents (₹80,000 fridge loss) and linking batch transfers directly to SQLite inventory keeps business logic accurate.
- **What AI Helped Me With:** Drafting initial HTML/CSS sidebar layout, Flask route boilerplate, and sample seed data.
- **What I Personally Checked and Verified:** Verified duplicate batch constraints, atomic stock deductions on transfer approval, 2–8°C boundary triggers, CSV round-trip import/export, and `pytest` execution.
