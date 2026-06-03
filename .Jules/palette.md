
## 2024-05-18 - Replacing Divs with Accessible Controls for Keyboards
**Learning:** Replacing semantic HTML button tags with non-semantic `<div>` or `<span>` elements for UI controls (like modal close buttons and carousel navigators) directly hinders keyboard accessibility because they are omitted from the browser's default tab order and do not naturally interpret Space or Enter keystrokes.
**Action:** When converting non-semantic HTML elements to interactive controls, assign `role="button"`, add `tabindex="0"`, and explicitly attach `keydown` event listeners that verify for 'Enter' and ' ' (Space), calling `e.preventDefault()` to prevent unintended browser behavior like page scrolling.
