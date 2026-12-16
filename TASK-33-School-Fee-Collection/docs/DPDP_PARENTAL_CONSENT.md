# DPDP Parental Consent & Data Minimisation Notes (TASK-33)

Under India's **Digital Personal Data Protection (DPDP) Act** principles for children's personal data:
1. **Verifiable Parental Consent:** `add_student_fee()` in `app/db.py` requires `parental_consent=True` (enforced both by form checkbox and server-side validation) before storing any student fee record.
2. **Data Minimisation:** Only fields strictly necessary for fee administration (`admission_no`, `student_name`, `class_grade`, `parent_name`, `parent_contact`, `term_name`, `fee_amount_inr`, `due_date`) are collected—no Aadhaar numbers, home addresses, dates of birth, or real bank/card details.
3. **Demo Data Only:** Sample records in `app/db.py` and `data/sample_students.csv` use synthetic placeholder names and `+91-90000-...` numbers.
