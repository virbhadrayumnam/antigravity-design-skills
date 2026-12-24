# Skill Composition and Precedence

Use this guide whenever more than one design skill applies. The orchestrator chooses scope; specialist skills contribute only the guidance relevant to their task.

## Composition order

1. **Project constraints and user requirements** are authoritative. Preserve the existing stack, architecture, supported browsers, brand rules and explicit acceptance criteria unless the user asks to change them.
2. **Platform and implementation constraints** come next. Use `wordpress-design` for WordPress architecture and CMS behaviour. Use `modern-web-guidance` for standards-based browser implementation, accessibility, performance, security, SEO and compatibility.
3. **Task specialist** owns the requested outcome: for example `landing-page`, `ecommerce-design`, `saas-dashboard-design`, or `website-redesign`.
4. **Design foundation and UX** guide visual language and user flows through `design-foundation` and `ui-ux-design`.
5. **Cross-cutting specialists** are added only for a concrete need: `mobile-first-design`, `motion-interaction-design`, `design-system-engineering`, and `design-review`.

This is a decision order, not a requirement to load every layer. Select the smallest useful set.

## Tie-breakers

| Concern | Primary authority | Supporting skill | Rule |
|---|---|---|---|
| Existing architecture, CMS data and plugin boundaries | `wordpress-design` or the actual platform skill | `modern-web-guidance` | Browser guidance must fit the platform's APIs and project conventions. |
| Brand direction, visual tokens and visual consistency | `design-foundation` | `design-system-engineering` | Foundation defines the visual intent; system engineering formalizes reusable tokens and components. |
| Component API, token architecture and migration | `design-system-engineering` | `design-foundation` | Do not create a second token system. Preserve existing public contracts unless migration is in scope. |
| User journeys, information architecture and interaction design | `ui-ux-design` | Task specialist | Task specialist applies the flow to its page or product domain. |
| Responsive behaviour and small-screen priorities | `mobile-first-design` | Task specialist | Mobile-first guidance determines adaptation and prioritization, not a separate brand or token system. |
| Semantic HTML, keyboard semantics, contrast and accessibility | `modern-web-guidance` | `ui-ux-design`, `design-review` | Accessibility requirements are not optional visual preferences. Use native semantics first and verify applicable criteria. |
| Motion timing, transitions and reduced motion | `motion-interaction-design` | `modern-web-guidance` | Motion must preserve task completion, keyboard access and reduced-motion preferences. |
| Performance, browser support, security and SEO | `modern-web-guidance` | Platform/task specialist | Verify against the actual stack, browser targets and available measurements. |
| Final visual and usability inspection | `design-review` | Relevant specialist | Review the implemented result; do not override platform or accessibility requirements for appearance. |

## Conflict resolution

- Explicit user requirements and repository instructions take precedence unless they conflict with safety, security or accessibility obligations.
- Prefer the more specific platform or task instruction over generic advice, provided it does not weaken accessibility, security or correctness.
- If two skills prescribe different values or patterns, inspect the existing project and identify the actual source of truth before changing anything.
- Do not merge conflicting token sets. Reuse the existing design system or propose a deliberate migration.
- When a conflict cannot be resolved from project evidence, state the trade-off and ask one focused question if it blocks implementation.
- Record the chosen resolution in the handoff when it materially affects architecture or behaviour.

## WordPress scope

`wordpress-design` is an opt-in platform adapter, not a prerequisite for the suite. Activate it when the project is WordPress or when WordPress-specific templates, hooks, theme/plugin boundaries, editor workflows or WooCommerce behaviour are involved. Otherwise do not load it. The suite remains framework- and CMS-aware rather than WordPress-first.
