## 2024-05-01 - Removed inline `onclick` handlers for vanilla JS app
**Learning:** For this static app, keeping JS logic out of HTML and within the `DOMContentLoaded` block prevents scope-related reference errors, and dynamic array length checking instead of a hardcoded array avoids state mismatches.
**Action:** When updating vanilla JS UI components, avoid relying on global state for things that can be read from the DOM directly (e.g., `document.querySelectorAll('.carousel-item').length`), and use semantic `addEventListener` over inline `onclick` events.
