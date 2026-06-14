## 2024-06-14 - Accessible Carousel Controls
**Learning:** Attaching event bindings via `addEventListener` within the `DOMContentLoaded` block avoids scope issues like `ReferenceError`s on inline `onclick` attributes. Also, calculating element counts directly from the DOM rather than global data prevents scope-related reference issues in vanilla JS.
**Action:** When converting non-semantic HTML to interactive controls, always use `role="button"`, `tabindex="0"`, explicit `keydown` handlers for Enter/Space with `e.preventDefault()`, and attach them purely via JS.
