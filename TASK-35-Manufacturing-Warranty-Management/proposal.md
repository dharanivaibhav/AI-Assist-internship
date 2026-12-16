# Project Proposal: Manufacturing Warranty Claim Management System (TASK-35)

## 1. Proposed Solution
Build a **Python Flask + SQLite** Warranty Claim & Failure Analysis Portal with three focused screens: Dealer Warranty Claim Form (`/`), Claim Tracking Dashboard (`/claims`), and Factory Failure Analysis & Weekly Report (`/factory`).

## 2. Deliverables
- **Screen 1 (`/`):** Dealer registration and warranty claim submission with damage photo upload.
- **Screen 2 (`/claims`):** Claim status tracking, search/filter, photo viewing, and status updates.
- **Screen 3 (`/factory`):** Failure trends by model, location, and month, weekly report table, CSV export, and explicit engineering/tooling disclaimer.
- **Documentation & Tests:** `problem.md`, `proposal.md`, `docs/`, `data/sample_claims.csv`, and `pytest` suite.

## 3. Four-Week Timeline
- **Week 1:** Requirements, SQLite schema (`dealers`, `warranty_claims`), sample Coimbatore/Erode/Pollachi data.
- **Week 2:** Backend date/serial validation, `secure_filename` photo upload, failure aggregation queries.
- **Week 3:** Responsive 3-screen Flask UI and CSV export.
- **Week 4:** `pytest` verification, dealer onboarding, and factory handover.

## 4. Estimated Project Cost (INR)
- **Estimated Software Build & Setup Cost:** **₹50,000 – ₹70,000** (software development, CSV formatting, and training; physical pattern/foundry engineering modifications quoted separately by mechanical engineers).

## 5. Three Major Risks & Mitigations
1. **Mistaking Claim Software for Engineering Validation:** Display a prominent disclaimer noting qualified engineers and physical trials must validate casting changes.
2. **Dealers Reporting Late:** Provide fast single-page claim + photo submission from mobile devices.
3. **Tooling/Fixture Incompatibility During Redesign:** Highlight existing pattern & machining fixture constraints directly inside factory failure reports.

## 6. Success Measurement
- **Target:** **Zero impeller housing cracks in a 12-month field trial** (post-engineer-validated redesign) and **70% reduction in annual warranty cost** (from ₹6,00,000/year toward <= ₹1,80,000/year).
