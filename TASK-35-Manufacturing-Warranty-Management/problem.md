# Problem Analysis: Pump Maker's Castings Crack in the Field (TASK-35)

## 1. Business & Quality Problem
A pump manufacturer in **Coimbatore** is experiencing impeller housing cracks after **8–10 months** of farm use. Because the older housing design was copied from an earlier model without structured failure tracking, dealers report failures late, no failure trends exist by model/location/month, and warranty replacements drain profitability.

## 2. Warranty Cost Calculation
- **Annual Warranty Cost:** **₹6,00,000 / year**
- **Monthly Average Warranty Cost:** `₹6,00,000 / 12` = **₹50,000 / month**

## 3. Impact on Stakeholders
- **Manufacturer:** Absorbs ₹6,00,000/year in replacement parts, rework, and shipping while lacking data to guide foundry/machining improvements.
- **Dealers:** Lose trust when field failures repeat and claim statuses take too long to confirm.
- **Farm Customers:** Suffer irrigation downtime during critical agricultural cycles when pump housings crack.

## 4. Engineering & Tooling Constraint
- Any future casting or housing redesign **must fit existing foundry patterns and machining fixtures**.
- This software records and aggregates warranty claims; **actual redesign must be validated by qualified mechanical/foundry engineers** (no FEA/CFD simulation is performed by this app).

## 5. User Stories (6 Stories)
1. As a dealer, I want to register and submit warranty claims with serial number, purchase/failure dates, failure notes, and a damage photo so the factory receives evidence quickly.
2. As a dealer, I want to track whether my submitted claim is `Submitted`, `Under Review`, `Approved`, `Replaced`, or `Rejected`.
3. As a factory quality manager, I want to view failure counts grouped by pump model, location, and failure month.
4. As a factory manager, I want a weekly failure report and CSV export for engineering review meetings.
5. As a quality engineer, I want average months-in-field computed automatically (`failure_date - purchase_date`) to confirm the 8–10 month pattern.
6. As an operations admin, I want duplicate serial numbers and impossible failure dates (`failure < purchase`) rejected cleanly.
