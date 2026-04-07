## 2026-04-07 - Convert generic elements to interactive controls
**Learning:** When using `div` or `span` tags for interactive elements like carousel controls or modal close buttons, they lack native keyboard focus, semantic roles, and keydown bindings, rendering them inaccessible to keyboard users.
**Action:** Convert them to interactive controls by adding `role="button"`, `tabindex="0"`, and explicit `keydown` event listeners for `Enter` and `Space` to ensure accessibility.
