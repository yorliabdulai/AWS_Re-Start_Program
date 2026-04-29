## 2024-04-29 - Missing prevSlide Logic in Vanilla JS Carousels
**Learning:** Found that vanilla JS carousels implemented with inline onclicks can mask ReferenceErrors (like a missing `prevSlide` function).
**Action:** When improving a11y for custom carousel controls, convert inline handlers to `addEventListener` to ensure both click and keyboard (Enter/Space) interactions are bound and scope is cleanly maintained.
