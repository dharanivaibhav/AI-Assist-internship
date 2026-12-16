# False Alarms from the AI Accessibility Review (Task 22)

Not every warning produced by an AI audit reflects a real WCAG defect. These three AI findings were reviewed and classified as **false alarms**:

| # | AI Audit Claim | Why It Is a False Alarm | Action Taken |
| --- | --- | --- | --- |
| 1 | *"`<footer>` needs `role='contentinfo'` explicitly added."* | In HTML5, a native `<footer>` element scoped to `<body>` already exposes the `contentinfo` landmark role automatically. Adding redundant `role="contentinfo"` is unnecessary per WAI-ARIA best practices ("No ARIA is better than bad ARIA"). | Kept clean native `<footer>` without redundant role. |
| 2 | *"Add `tabindex='0'` to static `<p>` paragraphs so keyboard users can Tab to them."* | Only interactive elements (links, buttons, inputs) and explicit skip-targets (`<main tabindex="-1">`) should receive focus. Putting `tabindex="0"` on non-interactive paragraphs creates noisy extra Tab stops for keyboard users. | Did **not** add `tabindex="0"` to `<p>` elements. |
| 3 | *"Add `aria-label` to `<input>` fields in addition to `<label for='...'>`."* | Visible `<label for="...">` already provides the accessible name. Duplicating a different `aria-label` overrides the visible label for speech/screen-reader users (breaking WCAG 2.5.3 Label in Name if they diverge). | Kept `<label for="...">` as the single authoritative label. |
