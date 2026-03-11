## 2024-05-18 - Structurally separating carousel navigation from the sliding track
**Learning:** Carousel navigation buttons must be structurally separated from the sliding track container in the DOM to ensure they remain static during CSS transforms.
**Action:** When implementing or fixing carousels, always ensure the navigation controls (`.carousel-prev`, `.carousel-next`) are siblings to the sliding track (`.carousel`), not children of it.
