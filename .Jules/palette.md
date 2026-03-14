## 2024-05-24 - Carousel Accessibility and DOM Structure
**Learning:** Carousel navigation controls shouldn't be nested inside the sliding track container, as they slide away with the CSS transform. Also, non-semantic HTML controls (like divs used as buttons) require explicit keyboard event bindings (`keydown` for Enter/Space), `role="button"`, and `tabindex="0"` to be accessible.
**Action:** Always structure carousel controls structurally separated from sliding tracks, and add explicit keyboard handling to custom UI controls.
