
## 2024-06-25 - Prevent Spacebar Scrolling on Custom Buttons
**Learning:** When converting non-semantic HTML elements (like `<div>` or `<span>`) to interactive controls with `role="button"` and `tabindex="0"`, pressing the `Space` key triggers the click action but also unintentionally scrolls the page downwards by default.
**Action:** Always include `e.preventDefault()` within the `keydown` event listener when explicitly handling the `Space` key (`e.key === ' '`) to prevent unwanted page scrolling during keyboard navigation.
