# Code Review Lessons Learned (Task 18)

1. **Treat AI Review as a First-Pass Assistant, Not the Final Gatekeeper:**
   AI quickly catches common patterns like bare `except:` blocks and nested loops, freeing human reviewers to focus on logic, subtle edge cases, and architecture.
2. **Filter Out Noisy or Incorrect AI Suggestions:**
   In PR #1, #2, and #3, AI proposed over-engineered libraries (Celery, NumPy) and an unsafe encoding change (`latin-1`). Accepting AI review comments blindly can introduce new bugs or bloat.
3. **Human Reviewers Catch Subtle Language & Context Bugs:**
   Python-specific traps—such as mutable default arguments (`existing_tags=[]`) and `bool` subclassing `int`—were missed by the AI reviewer but caught during manual review.
4. **Always Check for Missing Tests:**
   A PR is not complete unless edge cases (empty inputs, corrupted files, repeated calls) have automated tests proving the fix works.
5. **Honest Collaboration Records Matter:**
   Keeping classmate review clearly marked as **Pending** preserves honesty and avoids mixing real peer feedback with AI output.
