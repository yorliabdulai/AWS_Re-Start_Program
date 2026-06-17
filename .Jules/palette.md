## 2024-05-24 - Accessible Non-Semantic Controls
**Learning:** When converting non-semantic HTML elements like `div` to interactive controls in vanilla JS, developers often miss that spacebar can scroll the page.
**Action:** Always include `role="button"`, `tabindex="0"`, and explicit `keydown` listeners for `Enter` and `Space` that call `e.preventDefault()` to prevent unintended scrolling.
