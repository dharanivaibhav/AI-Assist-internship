# AI Accessibility Audit Findings (Original Version — Task 22)

Before applying accessibility fixes, an AI review was run on the **original baseline prototype** of the Campus Learning Hub page (which used non-semantic `<div>` containers, omitted image `alt` attributes, skipped heading levels, hid focus outlines, and used low-contrast text).

## All AI-Generated Audit Findings
1. **[Image Alt Text]** Two workshop card `<img>` tags had no `alt` attribute, leaving screen reader users unable to understand image content.
2. **[Heading Hierarchy]** The hero used `<h1>`, while workshop cards jumped directly to `<h4>` (skipping `<h2>` and `<h3>`).
3. **[Form Labels]** The Name and Email `<input>` controls relied only on `placeholder` text and had no `<label for="...">` elements.
4. **[Keyboard / Semantic Controls]** Workshop selection cards used `<div class="btn" onclick="...">` instead of native `<button>` elements, making them unreachable via `Tab` and `Enter`/`Space`.
5. **[Focus Indicators]** Global CSS reset included `*:focus { outline: none; }`, removing visible keyboard focus rings.
6. **[Color Contrast]** Body paragraph text used `#9ca3af` on `#f3f4f6` (below WCAG AA 4.5:1 threshold).
7. **[Semantic Landmarks]** Page header, navigation, main area, and footer were built with generic `<div class="header">`, `<div class="main">`, `<div class="footer">`.
8. **[Possible False Alarm #1]** AI flagged `<footer>` as needing an explicit `role="contentinfo"` attribute.
9. **[Possible False Alarm #2]** AI flagged the absence of `tabindex="0"` on static `<p>` paragraphs to make them keyboard-focusable.
10. **[Possible False Alarm #3]** AI suggested adding `aria-label` to every `<input>` even after visible `<label for="...">` elements were added.
