## 2024-05-15 - Inline Onclick vs Event Listeners for Non-Semantic Buttons
**Learning:** Using inline `onclick` handlers on `div` elements fails due to scoping and lacks support for keyboard navigation.
**Action:** Replace inline `onclick` with properly scoped `addEventListener` bindings in `DOMContentLoaded` and include `keydown` event listeners for 'Enter' and 'Space' to enable functionality and accessibility for non-semantic interactive controls.
