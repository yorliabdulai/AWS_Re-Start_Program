## 2024-05-24 - Accessibility for Non-Semantic Controls
**Learning:** When non-semantic HTML elements (like `div` or `span`) are used as interactive controls (e.g., carousel navigation or modal close buttons), they are inherently invisible to screen readers and keyboard navigation.
**Action:** To make them accessible, explicitly add `role="button"` and `tabindex="0"` to the elements. Crucially, also add a `keydown` event listener for 'Enter' and ' ' (Space) keys, ensuring to call `e.preventDefault()` to prevent default browser behavior like page scrolling when Space is pressed.
