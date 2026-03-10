## 2024-03-10 - Structural separation of transformed containers
**Learning:** Carousels utilizing CSS transform tracks (like `transform: translateX(...)`) for animations can break nested static elements. When navigation controls `.carousel-nav` are placed inside the moving track container `.carousel`, they slide away along with the content instead of remaining functionally accessible in the viewport.
**Action:** Always structurally separate static controls (like previous/next buttons) from dynamic tracks. Ensure controls are absolute-positioned relative to a higher-level static wrapper (like `.carousel-container`) rather than the moving track.

## 2024-03-10 - Keyboard accessibility on non-semantic HTML controls
**Learning:** Adding `onclick` handlers directly on `div` or `span` elements completely excludes screen readers and keyboard users from interacting with them, resulting in serious accessibility failures and UX issues.
**Action:** When converting non-semantic elements into interactive controls, you must add `role="button"`, `tabindex="0"`, explicit `aria-label`s, `:focus-visible` styles, and JavaScript event listeners to explicitly capture `Enter` and `Space` `keydown` events. Additionally, prefer `addEventListener` during initialization rather than inline HTML event bindings to avoid scope issues.
