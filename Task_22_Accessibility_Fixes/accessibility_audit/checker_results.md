# Accessibility Checker Results (Task 22)

## 1. Automated Static HTML & WCAG Contrast Verification (Executed)
A Python `html.parser` + WCAG relative-luminance check was executed directly against `index.html` and `style.css`:

- **Semantic Landmarks Present:** `['header', 'nav', 'main', 'footer']`
- **Heading Sequence:** `['h1', 'h2', 'h3', 'h3', 'h2', 'h2']` (no skipped heading levels)
- **Image `alt` Attributes:** `2 / 2` `<img>` elements have non-empty descriptive `alt` text (`True`)
- **Form Labels:** `3 / 3` form controls (`student-name`, `student-email`, `workshop-topic`) have matching `<label for="...">` elements (`True`)
- **Color Contrast Ratios (WCAG AA requires >= 4.5:1 for normal text):**
  - Primary text `#0f172a` on `#ffffff`: **17.85 : 1** (Pass)
  - Secondary text `#334155` on `#ffffff`: **10.35 : 1** (Pass)
  - Button text `#ffffff` on `#0369a1`: **5.93 : 1** (Pass)
- **Keyboard & Focus Rules Verified in `style.css` / `script.js`:**
  - `.skip-link` present (`#main-content`)
  - `:focus-visible` outline (`3px solid #f59e0b`) configured for links, buttons, inputs, and selects
  - Mobile menu toggle updates `aria-expanded` and closes on `Escape`

---

## 2. Browser Lighthouse & axe DevTools Audit (Pending Manual Browser Run)
> **Honest Status:** Neither `lighthouse` CLI nor `axe` CLI is installed in this terminal environment, and headless browser audits were not executed here. No Lighthouse or axe numerical scores are claimed below until you run them in Chrome.

### How to Run Lighthouse & axe DevTools Yourself
1. Serve the folder locally (for example, `python -m http.server 8022` inside `Task_22_Accessibility_Fixes`).
2. Open `http://127.0.0.1:8022` in Google Chrome.
3. Open **DevTools (`F12`) -> Lighthouse -> Accessibility -> Analyze page load**, or run the **axe DevTools** extension.
4. Record your observed scores and attach screenshots in `screenshots/`.

- **Lighthouse Accessibility Score:** `[Pending manual run in Chrome DevTools]`
- **axe DevTools Critical/Serious Issues:** `[Pending manual run in Chrome DevTools]`
