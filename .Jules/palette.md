## 2025-03-17 - Carousel DOM Structure Affecting Transforms
**Learning:** Carousel navigation controls placed inside the sliding `.carousel` track element will translate along with the items, rendering them inaccessible after the first slide moves.
**Action:** Always verify that interactive navigation controls (`.carousel-prev`, `.carousel-next`) are structurally separated from the sliding track container within the DOM to ensure they remain static during CSS transforms.

## 2025-03-17 - Keyboard Accessibility for Custom Controls
**Learning:** Converting non-semantic elements (`div`, `span`) into interactive controls requires extensive manual patching, including `role="button"`, `tabindex="0"`, and specific `keydown` event listeners for `Enter` and `Space`.
**Action:** Whenever possible, use native `<button>` elements for interactive controls. If custom elements are necessary, strictly follow the ARIA guidelines for keyboard operability.

## 2025-03-17 - DOM Data Synchronization
**Learning:** Hardcoding array lengths (e.g., `siteData.length`) in JavaScript functions that manipulate DOM carousels can cause synchronization issues if the DOM structure dynamically changes or differs from the data object.
**Action:** When interacting with DOM structures like carousels in vanilla JavaScript, calculate element counts directly from the DOM (e.g., `document.querySelectorAll('.carousel-item').length`) rather than relying on global data variables to prevent scope-related issues.
