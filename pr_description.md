💡 What:
Converted the `div`-based carousel navigation buttons into properly accessible interactive controls. Extracted the navigation buttons from the sliding track container to ensure they remain static and usable during transitions.

🎯 Why:
The original carousel navigation buttons lacked any semantic meaning or keyboard accessibility. Screen reader users could not understand what they were, and keyboard users could not tab to them or activate them. Additionally, there was a layout issue where the navigation arrows were structurally inside the sliding track, causing them to move with the images during transitions. Finally, a logic bug caused clicking the left arrow to trigger a ReferenceError instead of going to the previous slide because the function `prevSlide` was entirely missing.

📸 Before/After:
Before: `onclick` bound `div`s with no `role`, no `aria-label`, no focus states, and the buttons moved off-screen when the slide changed. Missing `prevSlide` broke left navigation.
After: Properly isolated static navigation buttons with `role="button"`, `aria-label`, `tabindex="0"`, `:focus-visible` outlines, and full keyboard interaction for `Enter` and `Space`.

♿ Accessibility:
- Added `role="button"` and `tabindex="0"` to make the elements focusable.
- Added explicit `aria-label="Previous slide"` and `aria-label="Next slide"` for screen reader users.
- Implemented `:focus-visible` styles with a 2px white outline to provide visible indicators for keyboard navigation.
- Added `keydown` event listeners to support the `Enter` and `Space` keys, ensuring keyboard users can actuate the buttons.
