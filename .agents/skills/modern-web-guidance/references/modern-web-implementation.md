# Modern Web Implementation Reference

Use this reference as a concise decision aid alongside `SKILL.md`. Confirm current browser support and API details in authoritative documentation before relying on version-sensitive behaviour.

## Prefer native capabilities when appropriate

| Need | Consider first | Check |
|---|---|---|
| Page structure | Semantic HTML landmarks and headings | Logical hierarchy and accessible names |
| Two-dimensional layout | CSS Grid | Intrinsic sizing and narrow layouts |
| One-dimensional alignment | Flexbox | Wrapping and content overflow |
| Component-specific responsiveness | Container queries | Fallback needs for target browsers |
| Fluid type and spacing | `clamp()`, `min()`, `max()` | Zoom and readable minimum sizes |
| Disclosure | `details` and `summary` | Keyboard and assistive technology behaviour |
| Modal interaction | Native `dialog` when suitable | Focus entry, containment, return and dismissal |
| Images | `picture`, `srcset`, `sizes` | Correct candidate selection and dimensions |
| Motion preference | `prefers-reduced-motion` | Essential information remains available |
| Theme preference | `prefers-color-scheme` where appropriate | Contrast in both themes |

## Practical implementation checks

### HTML
- One clear primary page heading in a sensible document outline.
- Landmarks and controls use correct native elements.
- Labels, descriptions and validation messages are associated with controls.
- Links communicate destination; buttons communicate action.

### CSS
- Layout is based on content and intrinsic sizing.
- No accidental overflow at narrow widths or high zoom.
- Focus indicators remain visible and unclipped.
- Motion and transitions have reduced-motion alternatives.
- Tokens are reused rather than duplicated across selectors.

### JavaScript
- Essential content does not disappear when scripts fail.
- Event handling and asynchronous states are explicit.
- Dynamic updates are announced where needed.
- Untrusted strings are not inserted as executable HTML.
- Errors are handled without silently losing user input.

### Performance
- Images are sized for their rendered dimensions.
- Layout space is reserved for media.
- Critical content is not delayed by unnecessary scripts.
- Third-party code is justified and monitored.
- Metrics are measured under stated conditions.

### Verification record
For each check, record one status:
- **Verified:** exercised or measured directly.
- **Inspected:** reviewed statically but not exercised.
- **Not checked:** unavailable or not performed.

## Primary references

- HTML Living Standard: https://html.spec.whatwg.org/
- MDN Web Docs: https://developer.mozilla.org/
- CSS specifications: https://www.w3.org/Style/CSS/
- WCAG 2.2: https://www.w3.org/TR/WCAG22/
- Web Vitals: https://web.dev/articles/vitals
- web.dev Learn: https://web.dev/learn/
- OWASP Cheat Sheet Series: https://cheatsheetseries.owasp.org/

Use the current official documentation for the feature being implemented. This reference is not a substitute for checking current specifications.
