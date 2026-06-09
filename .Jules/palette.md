## 2024-05-24 - Interactive Controls Accessibility
**Learning:** Non-semantic HTML elements like <div> used for navigation (e.g., carousel controls) lack built-in keyboard accessibility and screen reader support. Using inline onclick handlers causes scope issues when logic is defined inside DOMContentLoaded.
**Action:** Always add role="button", tabindex="0", and aria-labels to non-semantic interactive elements. Attach click and keydown (Enter/Space) event listeners dynamically inside DOMContentLoaded rather than relying on inline HTML attributes.
