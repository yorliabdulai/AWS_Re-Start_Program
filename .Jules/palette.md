## 2026-04-20 - Accessible Carousel Navigation
**Learning:** Icon-only carousel navigation controls defined as non-semantic `div` elements lack accessibility and inline `onclick` handlers referencing block-scoped functions cause ReferenceErrors.
**Action:** Always convert icon-only navigation controls to accessible interactive elements using `role="button"`, `tabindex="0"`, `aria-label`, and attach event listeners via `addEventListener` within the `DOMContentLoaded` block. Add explicit `keydown` listeners for `Enter` and `Space`.
