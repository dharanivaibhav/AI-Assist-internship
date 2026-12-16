# Problem Analysis: School Fee Collection Is Late and Parents Feel Uninformed (TASK-33)

## 1. Business Problem
A CBSE school with **1,800 students** relies on an old desktop billing program and manual paper/office workflows. Because fee reminders are delayed and receipt preparation takes days, **22% of term fees are paid late** (about 396 students per term) and parents lack clear fee-status visibility or convenient basic-mobile options.

## 2. People Affected
- **Parents & Guardians:** Miss deadlines due to unclear notices; basic-phone users struggle with complex portals.
- **School Office Staff:** Spend **3 full working days per term** manually preparing and reconciling fee receipts.
- **School Administration:** Faces delayed cash flow and repeated follow-up calls.

## 3. Known Figures & Financial Impact Estimation Formula
> **Honesty Note:** The client brief does **not** supply per-student term fee amounts, staff daily salaries, or payment-processing fees—so **no precise INR loss is invented here**.

### Known Figures
- Total Students: **1,800**
- Late Fee Rate: **22%** (`1,800 × 0.22 = 396` late-paying students per term)
- Manual Receipt Effort: **3 office working days per term**

### Formula When Client Supplies Actual Fee & Staffing Figures
Let `F` = average term fee per student (INR), `S` = daily office staff cost (INR/day), `N` = office staff assigned, and `r` = monthly working-capital / overdraft rate:
$$\text{Delayed Fee Volume per Term} = 1800 \times 0.22 \times F = 396 \times F$$
$$\text{Administrative Receipt Cost per Term} = 3 \times N \times S$$
$$\text{Estimated Carrying Cost} = (396 \times F) \times \left(\frac{\text{Avg Days Late}}{30}\right) \times r$$

## 4. User Stories (6 Stories)
1. As a parent (including on a basic mobile phone), I want to check my child's Paid/Pending fee status quickly without heavy scripts.
2. As a parent, I want a clear UPI payment demo link and instant printable receipt so I do not wait 3 days for the office.
3. As a school admin, I want to publish fee notices and send same-day pending reminders to parents.
4. As an office clerk, I want to import CSV exports from our old desktop billing software and export pending-fee reports.
5. As a school principal, I want an admin dashboard showing total collected vs. pending % toward our `< 8%` late-fee goal.
6. As a parent/guardian, I want explicit DPDP parental consent recorded and only essential fields stored for my child.
