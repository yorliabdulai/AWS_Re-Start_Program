## 2024-03-27 - DOM-based Length Calculation and Global State Avoidance in Vanilla JS Carousels
**Learning:** When navigating carousels using pure vanilla JS, calculating `numItems` directly from the DOM (`document.querySelectorAll('.carousel-item').length`) avoids scope-related ReferenceErrors compared to relying on globally scoped data arrays like `siteData.length`. Furthermore, binding event listeners directly in the `DOMContentLoaded` block via `addEventListener` is a safer and more maintainable practice than using inline `onclick` handlers on HTML elements, which pollute the global namespace and complicate adding keyboard interactions.

**Action:** For vanilla JS projects, always dynamically query structural length from the DOM when computing wrap-around boundaries (e.g., `(current - 1 + total) % total`), and prefer `addEventListener` logic initialized within `DOMContentLoaded` over inline `onclick` attributes.

## 2024-03-27 - Structural Separation of Carousel Navigation Controls
**Learning:** Carousel navigation controls (`<div class="carousel-nav">`) must be placed as siblings to the sliding track container (`<div class="carousel">`), rather than nested inside it. When nested, CSS transform animations (`translateX`) applied to the track inadvertently slide the navigation controls along with the images, resulting in a broken UX where buttons move away from the user's cursor.

**Action:** Always verify that static, overlaying navigation buttons are structurally isolated from the animated sliding wrapper in the DOM structure.
