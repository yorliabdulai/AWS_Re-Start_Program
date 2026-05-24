## 2024-05-24 - Accessibility for interactive elements
**Learning:** Found non-semantic elements (`div`, `span`) used as interactive buttons (`.carousel-prev`, `.carousel-next`, `.close`) without proper ARIA roles, tabindex, or keyboard event listeners. In this app, inline `onclick` handlers also cause scoping issues.
**Action:** Always replace inline `onclick` handlers on non-semantic interactive elements with `addEventListener`, ensure `role="button"` and `tabindex="0"` are set, and implement `keydown` handlers for Space and Enter keys.
