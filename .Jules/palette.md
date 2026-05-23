## 2024-05-24 - Interactive Elements Accessibility
**Learning:** Non-semantic HTML elements like divs and spans used as buttons require role="button", tabindex="0", and custom keyboard event listeners for Enter and Space to be fully accessible.
**Action:** Always use semantic <button> elements where possible; if not, explicitly add ARIA attributes, tabindex, and complete keyboard interaction handlers.
