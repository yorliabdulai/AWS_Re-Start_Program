## 2024-05-16 - Make icon-only carousel and modal controls accessible
**Learning:** Non-semantic HTML elements acting as interactive controls (like divs or spans used for buttons) need `role="button"`, `tabindex="0"`, and explicit `keydown` listeners for 'Enter' and 'Space' with `e.preventDefault()` to ensure proper accessibility and prevent unintended browser scrolling behavior.
**Action:** Always verify that interactive elements without a native button tag receive proper semantic roles, focusability, and keyboard interaction support when upgrading UI for accessibility.
