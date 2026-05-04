
## 2024-05-18 - Avoid Inline Event Handlers in Vanilla JS
**Learning:** Attaching inline `onclick` handlers in HTML leads to ReferenceErrors when functions are encapsulated inside a `DOMContentLoaded` block.
**Action:** Always attach event listeners programmatically using `addEventListener` within the `DOMContentLoaded` callback instead of using inline HTML attributes.
