# Verified Accessibility Issues & Fixes Applied (Task 22)

Every genuine issue below was confirmed by inspecting `index.html`, `style.css`, and `script.js` and fixed in the final code:

| # | Accessibility Issue | Original Problem | Fix Applied in Final Version |
| --- | --- | --- | --- |
| 1 | **Missing image alternative text** | Workshop banner `<img>` tags omitted `alt` | Added descriptive `alt` text on both workshop `<img>` elements in `index.html`. |
| 2 | **Incorrect heading structure** | Jumped from `<h1>` to `<h4>` | Normalized to sequential `<h1>` -> `<h2>` -> `<h3>` hierarchy. |
| 3 | **Missing form labels** | Inputs used only `placeholder` | Added `<label for="student-name">`, `<label for="student-email">`, `<label for="workshop-topic">`, plus `aria-describedby` help text. |
| 4 | **Poor keyboard navigation** | Clickable `<div onclick="...">` controls; mobile menu lacked `Escape` / `aria-expanded` | Replaced clickable `<div>`s with native `<button type="button">` elements; added `aria-expanded`, `aria-controls`, `Escape` closing, and a "Skip to main content" link. |
| 5 | **Missing visible focus indicators** | `outline: none` stripped focus visibility | Added high-contrast `:focus-visible` `3px solid #f59e0b` focus rings on links, buttons, inputs, selects, and skip link. |
| 6 | **Insufficient color contrast** | Light gray `#9ca3af` text on `#f3f4f6` (~`2.4:1`) | Updated palette to `#0f172a` / `#334155` on `#ffffff`/`#f8fafc` (`> 10:1`) and `#ffffff` on `#0369a1` (`5.9:1`). |
| 7 | **Incorrect semantic HTML** | Generic `<div>` wrappers for header, nav, main, footer | Converted to `<header>`, `<nav aria-label="Primary navigation">`, `<main id="main-content">`, `<section>`, `<article>`, and `<footer>`. |
