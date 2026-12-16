# Project Proposal: Pharmacy Inventory & Expiry Management Dashboard (TASK-32)

## 1. Proposed Solution
Build a lightweight, responsive **Python Flask + SQLite** web dashboard unifying inventory, expiry tracking, store-to-store transfers, CSV billing import/export, 2–8°C refrigerator monitoring, and WhatsApp-ready alert formatting across all 5 stores.

## 2. Deliverables
- **Screen 1 (`/`):** Overall 5-store dashboard, KPIs, priority alerts, weekly summary, and mock WhatsApp alert feed.
- **Screen 2 (`/inventory`):** Medicine batch management, search/filters, CSV import & CSV export.
- **Screen 3 (`/operations`):** Store-to-store transfer workflow and 2–8°C fridge monitoring logs.
- **Documentation & Tests:** `problem.md`, `proposal.md`, technical docs, sample CSV, and `pytest` suite.

## 3. Four-Week Development Timeline
- **Week 1:** Requirements, SQLite schema (`inventory`, `transfers`, `temperature_logs`, `mock_whatsapp_alerts`), sample CSV setup.
- **Week 2:** Backend logic (`db.py`), expiry classification, CSV import/export, and transfer approval logic.
- **Week 3:** Responsive 3-screen Flask UI (`dashboard`, `inventory`, `operations`) and 2–8°C alert triggers.
- **Week 4:** `pytest` validation, staff UAT, billing CSV verification, and rollout.

## 4. Estimated Project Cost (INR)
- **Estimated One-Time Build & Setup Cost:** **₹45,000 – ₹60,000** (covering local/cloud Flask setup, CSV mapping, and training; excluding optional paid WhatsApp Business API conversation fees if enabled later).
- *(Context: Reducing the ₹1,20,000 monthly expiry loss by 50% saves ~₹60,000/month, recovering estimated build cost in ~1 month.)*

## 5. Three Major Risks & Mitigations
1. **Inconsistent Billing CSV Formats:** Mitigate with strict header validation and clear row-level error messages.
2. **Staff Skipping Daily Manual Fridge Entries:** Mitigate with simple mobile entry and future IoT temperature sensor integration.
3. **Inter-Store Transfer Delays:** Mitigate with clear Pending -> Completed tracking and mock WhatsApp notifications.

## 6. Success Measurement
- **Target 1:** Reduce monthly medicine expiry losses by **50% within three months** (from ₹1,20,000/month to <= ₹60,000/month).
- **Target 2:** **Zero unnoticed cold-chain failures** outside 2–8°C.
