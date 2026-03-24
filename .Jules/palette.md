## 2026-03-24 - Refactoring Vanilla JS Carousel Navigation
**Learning:** When vanilla JS event handlers are declared inline (e.g., `onclick="nextSlide()"`) but the function definitions are enclosed within a `DOMContentLoaded` listener, they throw `ReferenceError`s because they are out of the global scope.
**Action:** Always attach event listeners via `addEventListener` inside the `DOMContentLoaded` block instead of using inline HTML `onclick` attributes.
