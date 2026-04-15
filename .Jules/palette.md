## 2024-05-24 - DOM Order for Fixed Absolute Positioned Interactive Elements
**Learning:** Interactive elements positioned with `position: absolute` inside a transforming container (like a carousel track sliding with `translateX`) will move along with it, creating a jarring UX and making them hard to interact with during transitions.
**Action:** Always place fixed interactive controls (like next/prev buttons) as siblings of the transforming track container rather than children, ensuring they remain static and accessible during CSS transforms.
