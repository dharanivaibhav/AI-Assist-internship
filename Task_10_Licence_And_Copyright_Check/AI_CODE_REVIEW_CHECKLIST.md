# AI-Generated Code Review Checklist

Use this practical checklist before accepting, committing, or pushing AI-generated code into any repository.

---

## 1. Origin, Licence & Attribution Check
- [ ] **No unverified verbatim copying:** Have you checked whether large or distinctive generated blocks match known public repositories (for example, using GitHub Copilot code references if enabled)?
- [ ] **Compatible licence:** If the code uses or matches a third-party library or snippet, is its licence compatible with your project's licence (e.g., MIT/BSD/Apache 2.0 vs. GNU GPL)?
- [ ] **Attribution preserved:** Have required copyright headers, `LICENSE` texts, and `NOTICE` attributions been included wherever third-party licensed code is used?
- [ ] **Dependencies checked:** Are any new packages suggested by the AI actually needed, maintained, real (not hallucinated package names), and under an acceptable licence?

## 2. Confidentiality & Security Check
- [ ] **No secrets or personal data:** Does the code avoid hardcoded passwords, API keys, tokens, private keys, or real personal/customer information?
- [ ] **No proprietary leaks:** Does the code avoid containing confidential or proprietary source code from another organization?
- [ ] **Safe coding practices:** Have inputs been validated and common security risks (such as `eval()`, unsafe deserialization, or injection flaws) been ruled out?

## 3. Technical Quality & Verification Check
- [ ] **You understand every line:** Can you explain what the generated code does and why it is written that way?
- [ ] **Matches project conventions:** Are function names, error handling, docstrings, and style consistent with the rest of your codebase?
- [ ] **Executed and tested:** Have you run the code and verified all relevant unit tests (including invalid-input / edge-case tests) after your final edit?
- [ ] **Documentation verified:** Do READMEs, comments, and `requirements.txt` match what the code actually does?
