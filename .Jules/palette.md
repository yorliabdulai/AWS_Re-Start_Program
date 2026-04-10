## 2024-04-10 - Carousel Navigation Inline Onclick Bug
**Learning:** In vanilla JS setups where logic is wrapped inside `DOMContentLoaded`, inline HTML event handlers (e.g., `onclick="nextSlide()"`) fail because the functions are not available in the global scope.
**Action:** Always refactor inline `onclick` attributes to use `addEventListener` inside the same scope block to ensure reliability and proper event binding for keyboard accessibility.
