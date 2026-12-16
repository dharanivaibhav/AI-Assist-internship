# Problem Analysis: Pharmacy Chain Throws Away Expired Medicines (TASK-32)

## 1. Business Problem
A five-store pharmacy chain loses significant inventory value every month because staff cannot easily see which batches are close to expiry across branches, stock is not rebalanced between faster-selling and slower-selling stores in time, and refrigerator temperature excursions go unnoticed until stock spoils.

## 2. People Affected
- **Pharmacy Owner:** Bears direct monthly financial losses and emergency stock write-offs.
- **Store Managers & Pharmacists:** Waste hours manually checking shelf dates and calling other stores to locate stock.
- **Patients:** Risk stock-outs of critical cold-chain medicines (insulin, vaccines) or unsafe storage if fridge temperatures drift.

## 3. Loss Calculations (Client-Provided Figures)
- **Recurring Monthly Expiry Loss:** **₹1,20,000 / month** (₹14,40,000 annualized if unaddressed).
- **Previous Refrigerator Failure Loss (Separate One-Time Historical Loss):** **₹80,000** (caused by an unnoticed cold-chain failure affecting 2–8°C vaccines and insulin).

## 4. Business Constraints
- Must support **five pharmacy stores** cleanly.
- Cold-chain medicines (vaccines and insulin) must stay strictly within **2–8°C**.
- Must integrate with existing billing software via **CSV upload/download**.
- Owner prefers **WhatsApp alerts** for urgent expiry and temperature warnings.

## 5. User Stories (Top 3 Highlighted)
1. **[Top Priority #1]** As a pharmacy owner, I want a 5-store dashboard showing expired, near-expiry, and low-stock items so I can act before ₹1,20,000/month goes to waste.
2. **[Top Priority #2]** As a store manager, I want instant alerts whenever a cold-chain refrigerator goes outside 2–8°C so we never repeat an ₹80,000 fridge loss.
3. **[Top Priority #3]** As a branch pharmacist, I want to request and approve store-to-store transfers of near-expiry batches so high-demand branches sell them in time.
4. As an inventory clerk, I want to upload CSV exports from our billing software so we don't re-enter batches manually.
5. As a store manager, I want to download weekly expiry and inventory CSV reports for audits.
6. As a buyer, I want low-stock alerts when quantity falls at or below the reorder level.
