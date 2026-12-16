# Examples of Acceptable AI Usage

1. **Generating Unit Test Skeletons & Reviewing Edge Cases:**
   Asking AI to generate initial `pytest` cases for a Python validation helper, then adding missing boundary checks (`isinstance(value, bool)`, empty strings) and running `pytest` locally before committing.
2. **Explaining Legacy Code & Suggesting Refactorings:**
   Pasting a non-confidential open-source or sample helper function to understand what it does, applying suggested cleanups step-by-step, and verifying behavior parity with tests.
3. **Drafting Documentation Verified Against Code:**
   Using AI to draft `README.md` setup steps, then testing every install, run, and test command on the actual repository and fixing any AI inaccuracies.
4. **Using Sample Placeholders in Prompts:**
   Prompting with `db_user = "demo_user"` and `API_KEY = os.environ.get("API_KEY")` instead of real credentials.
