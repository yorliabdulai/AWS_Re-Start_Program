## 2024-10-24 - Accessible Non-Semantic Controls
**Learning:** Converting `div` and `span` tags into interactive buttons requires more than just `tabindex="0"` and `role="button"`; explicitly handling `keydown` events (Enter/Space) with `e.preventDefault()` is critical to prevent unintended browser scrolling when users interact via keyboard.
**Action:** Always pair `role="button"` on non-semantic elements with a unified handler that supports both clicks and keyboard events, strictly preventing default behavior on Space.
