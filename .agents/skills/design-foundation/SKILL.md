---
name: design-foundation
description: Establish or improve the visual foundation of a website or product interface. Use when starting a design, defining visual direction, creating design tokens, or resolving inconsistent typography, colour, spacing and component styles.
---

# Design Foundation

Create a coherent visual system before polishing individual screens. The goal is not to impose one aesthetic. It is to make the visual language intentional, consistent and appropriate to the product.

## 1. Understand the assignment

Inspect the brief, existing pages, assets and code. Identify the product, audience, primary task, content volume, important actions, trust requirements, brand assets and technical constraints.

Separate confirmed facts from assumptions. Ask a focused question only when a missing decision blocks meaningful work. Otherwise make a reasonable, reversible assumption and state it.

## 2. Establish visual direction

Describe the direction in concrete terms:

- Character: editorial, understated, expressive, technical, playful, premium or utilitarian.
- Composition: grid-led, asymmetric, modular, text-led, image-led or hybrid.
- Typography: display role, reading role, supporting role and hierarchy.
- Colour: page, surface, text, muted text, primary action, accent, borders and status roles.
- Shape: corner radius, border treatment, dividers and containers.
- Depth: flat, layered, subtle shadow or deliberate elevation.
- Motion: what moves, why it moves and when it should remain still.

Avoid vague instructions such as "make it modern". Explain how the direction serves the content and audience.

## 3. Build design tokens

Create a small reusable set in the project's existing styling system. Example:

```css
:root {
  --color-page: #f7f7f4;
  --color-surface: #ffffff;
  --color-text: #20211f;
  --color-muted: #6b6e68;
  --color-border: #dedfd9;
  --color-primary: #235b48;
  --color-primary-contrast: #ffffff;
  --font-body: system-ui, sans-serif;
  --font-display: system-ui, sans-serif;
  --text-small: 0.875rem;
  --text-body: 1rem;
  --text-lead: 1.25rem;
  --text-heading: clamp(2rem, 5vw, 4.5rem);
  --space-1: 0.25rem;
  --space-2: 0.5rem;
  --space-3: 0.75rem;
  --space-4: 1rem;
  --space-6: 1.5rem;
  --space-8: 2rem;
  --space-12: 3rem;
  --space-16: 4rem;
  --radius-control: 0.5rem;
  --radius-card: 0.875rem;
  --content-width: 72rem;
}
```

These values are examples, not a mandatory palette. Reuse existing tokens when sound; do not create a parallel system unnecessarily.

## 4. Define layout rules

Specify main content width and page gutters, grid columns and gaps, section rhythm, image aspect ratios and cropping, responsive transitions, and readable text measure. Use fluid sizing where useful. Do not mechanically shrink a desktop layout if mobile needs a different order or structure.

## 5. Define component behaviour

For recurring components, establish default, hover, focus, active, disabled and loading states. Define button hierarchy, form labels and validation, cards, navigation, dialogs, menus, empty states and success/failure feedback. Components should have a reason to exist and predictable behaviour.

## 6. Apply the system

Implement tokens in the appropriate files. Use existing stack and conventions. Keep one source of truth for shared styles. Avoid unrelated refactors and replacing working components without need.

## 7. Validate

Review a representative page. Check heading hierarchy, readability on narrow screens, contrast, spacing rhythm, repeated component consistency, visible focus, meaningful image alternatives and support for real content.

## Deliverable

Summarize the visual direction, tokens and layout rules, files changed, assumptions and remaining design decisions. Include a concise validation note.

## 8. Reference-led art direction

When the user supplies screenshots, websites or visual references, inspect them for specific qualities such as composition, density, typography, image treatment, colour relationships and interaction cues. Separate the qualities the user wants from details that should remain original. Do not reproduce logos, proprietary copy, distinctive illustrations or a complete protected layout as a shortcut. If several references conflict, identify the conflict and prioritize the user's stated goal.

## 9. Anti-generic quality check

Before implementation, name at least two design decisions that make this direction appropriate to this particular product. Avoid defaulting to the same hero, gradient, rounded-card grid or icon treatment on every project. Use a pattern only when it supports the content or task.

