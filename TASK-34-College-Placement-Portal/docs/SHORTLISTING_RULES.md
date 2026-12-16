# One-Click Shortlisting Rules (TASK-34)

`shortlist_for_drive()` evaluates every student against four explicit rules and records every failing reason:
1. **Staff Verification (`academic_verified == True`):** Unverified students are flagged `"Academic record pending staff verification"`.
2. **CGPA Cutoff (`cgpa >= min_cgpa`, default `7.0`):** Otherwise `"CGPA X < 7.0"`.
3. **Active Arrears (`arrears <= max_arrears`, default `0`):** Otherwise `"N active arrear(s) > allowed 0"`.
4. **Required Skills (default `Python, SQL`):** Case-insensitive token match against comma-separated student skills; missing skills are listed explicitly.
