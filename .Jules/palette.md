## 2026-04-16 - Interactive Elements inside CSS Animated Containers
**Learning:** Placing interactive elements (like navigation buttons) inside a container that undergoes CSS transforms (e.g., `transform: translateX(...)`) causes the buttons to physically move with the container, often breaking click targets or causing layout jank during transitions.
**Action:** Always structurally separate static navigation overlays from the animated tracks in the DOM hierarchy. Position them absolutely relative to a shared parent wrapper instead.
