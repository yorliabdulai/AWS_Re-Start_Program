## 2024-05-18 - Structural Separation of Carousel Controls
**Learning:** Carousel navigation buttons must be structurally separated from the sliding track container (`.carousel`) in the DOM. When placed inside the track, they move during CSS transforms, which disrupts the UX and makes clicking consecutive buttons or focusing on them difficult.
**Action:** Always place `.carousel-nav` outside the `.carousel` track container (but inside the relative `.carousel-container`) to ensure buttons remain static during CSS transforms.

## 2024-05-18 - Keyboard Accessibility on Non-Semantic Controls
**Learning:** Converting non-semantic HTML elements (like `div`) to interactive controls requires explicit keyboard accessibility implementation, including `role="button"`, `tabindex="0"`, and custom `keydown` event listeners for `Enter` and `Space`.
**Action:** Always add explicit keyboard accessibility (ARIA roles, tabindex, and keydown listeners) when converting non-semantic elements to interactive controls.