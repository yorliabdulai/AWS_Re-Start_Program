## 2024-11-20 - Carousel and Modal Keyboard Accessibility
**Learning:** Found non-semantic interactive controls (`<div>` and `<span>` elements used as buttons) across the main carousel and modal with inline `onclick` handlers but lacking keyboard navigation support or ARIA semantics.
**Action:** Always ensure that when `div` or `span` elements act as buttons, they are fortified with `role="button"`, `tabindex="0"`, and `keydown` event listeners for `Enter` and `Space` (with `e.preventDefault()`) to deliver a robust, keyboard-accessible experience.
