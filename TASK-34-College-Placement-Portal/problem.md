# Problem Analysis: College Placement Cell Cannot Shortlist Fast (TASK-34)

## 1. Business & Operational Problem
An engineering college placement cell manages **900 final-year students** across **12 separate spreadsheets**. Because student profiles, skills, certifications, and arrears are scattered and outdated, staff take hours or days to shortlist eligible candidates (for example, `CGPA >= 7.0`, `0 arrears`, `Python`, `SQL`) and have no centralized way to track placement drive attendance.

## 2. People Affected
- **Placement Officers & Staff:** Spend excessive manual effort merging and filtering 12 spreadsheets per company drive.
- **Final-Year Students (900):** Miss opportunities when outdated skills or CGPA records exclude them unfairly.
- **Visiting Companies:** Receive incomplete or unverified candidate lists and lack drive attendance records.

## 3. Operational Impact (No Invented Monetary Figures)
> **Honesty Note:** The client brief does **not** supply staff salaries, placement fees, or recruiter revenue figures—so **no precise monetary loss is invented here**.

- **Manual Spreadsheet Overhead:** Filtering 12 separate sheets for 900 students is error-prone and delays drive scheduling.
- **Data Integrity Risk:** Without a clear boundary between student self-updates and staff academic verification, unverified self-reported CGPA edits could slip into shortlists.

## 4. User Stories (7 Stories)
1. As a final-year student, I want to register and update my skills, certifications, projects, and GitHub link myself so my profile stays current.
2. As placement staff, I want to verify student CGPA and arrear records so recruiters trust every shortlist.
3. As a placement coordinator, I want one-click shortlisting (`CGPA >= 7.0`, `0 arrears`, `Python`, `SQL`) showing clear eligibility and ineligibility reasons.
4. As a coordinator, I want to register visiting companies and create drives with custom criteria.
5. As drive staff, I want to mark student attendance (`Present`/`Absent`) during each placement drive.
6. As a placement dean, I want an admin dashboard showing total students, verified profiles, drives, and attendance metrics.
7. As a student, I want edits to my CGPA or arrears to automatically trigger re-verification rather than silently staying marked verified.
