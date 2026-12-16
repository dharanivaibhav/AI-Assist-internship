# Task 22: Accessibility Fixes — Campus Learning Hub

A responsive student workshop web page audited with AI, verified with automated HTML/WCAG checks, and improved with semantic HTML5, keyboard navigation, and accessible contrast.

---

## Project Objective
Identify common web accessibility defects using an AI audit, separate genuine WCAG issues from false alarms, fix all real issues cleanly, and document checker verification honestly.

## Technologies Used
- **HTML5** (semantic landmarks, accessible forms, SVG banner illustrations with `alt` text)
- **CSS3** (responsive grid, mobile menu media query, WCAG AA palette, `:focus-visible` outlines)
- **JavaScript** (accessible mobile menu toggle with `aria-expanded` & `Escape`, form validation feedback)
- **Lighthouse / axe DevTools** (browser verification instructions; static HTML/contrast script run locally)

## Original Accessibility Problems
The initial prototype suffered from missing image `alt` attributes, skipped heading levels (`<h1>` -> `<h4>`), unlabelled inputs using `placeholder` only, clickable `<div>` buttons, `outline: none` hiding keyboard focus, low-contrast `#9ca3af` text, and non-semantic `<div>` layout containers.

## AI Audit Findings, Verified Issues & False Alarms
- **All AI Findings:** [`accessibility_audit/ai_audit.md`](./accessibility_audit/ai_audit.md)
- **7 Verified Issues & Fixes:** [`accessibility_audit/verified_issues.md`](./accessibility_audit/verified_issues.md)
- **3 False Alarms Rejected:** [`accessibility_audit/false_alarms.md`](./accessibility_audit/false_alarms.md) (redundant `role="contentinfo"` on `<footer>`, `tabindex="0"` on static `<p>`, duplicate `aria-label` overriding `<label>`)
- **Checker Results:** [`accessibility_audit/checker_results.md`](./accessibility_audit/checker_results.md)

## How to Run the Website
From inside `Task_22_Accessibility_Fixes`:
```powershell
cd Task_22_Accessibility_Fixes
python -m http.server 8022
```
Open **`http://127.0.0.1:8022`** in your browser (or open `index.html` directly).

## How to Check Accessibility
1. **Keyboard Test:** Press `Tab`, `Shift+Tab`, `Enter`, `Space`, and `Escape` (on mobile menu) to verify every interactive control is reachable with a visible `#f59e0b` focus ring.
2. **Lighthouse / axe DevTools:** In Chrome DevTools (`F12`), run **Lighthouse -> Accessibility** or **axe DevTools** against `http://127.0.0.1:8022` and record the score in [`accessibility_audit/checker_results.md`](./accessibility_audit/checker_results.md).

## Before-and-After Screenshots (Placeholders)
See [`screenshots/README.txt`](./screenshots/README.txt) for screenshot slots (`after_desktop_responsive.png`, `after_mobile_keyboard_focus.png`, `lighthouse_or_axe_report.png`).

## What I Learned
- AI accessibility audits catch real issues quickly (missing `alt`, skipped headings, `outline: none`), but also emit false alarms (`role="contentinfo"` on `<footer>`, `tabindex="0"` on paragraphs) that would clutter or harm accessibility if applied blindly.
- Keyboard-only navigation testing (`Tab` + `Escape` + `:focus-visible`) immediately reveals problems visual inspection misses.

## One Thing I Would Do Differently Next Time
- Run automated `axe-core` checks inside a headless browser CI pipeline so every HTML edit is tested against WCAG rules automatically.
