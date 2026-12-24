---
name: design-system-engineering
description: Translate a visual language into maintainable design tokens, reusable components and implementation standards. Use when creating, documenting, extending or rationalizing a design system.
---

# Design System Engineering

Turn design decisions into a system that can be implemented consistently and evolved safely. A design system is more than a token file or component gallery. It connects visual rules, component behaviour, accessibility and usage guidance.

## 1. Audit the existing system

Inspect tokens, styles, components, variants, documentation, dependencies and actual usage. Identify duplication, inconsistent values, inaccessible patterns and components that solve the same problem.

Do not replace a working system wholesale without understanding migration cost and consumers.

## 2. Establish token layers

Separate tokens by role:

- **Reference tokens:** raw palette, type families, base scales and dimensions.
- **Semantic tokens:** page background, surface, text, border, action, status and focus roles.
- **Component tokens:** values needed only by a specific component.

Use names based on purpose rather than appearance where practical. Support themes through semantic mapping instead of scattering theme-specific values through component styles.

## 3. Define component contracts

For each component document purpose, anatomy, variants, properties, states, content rules, responsive behaviour, keyboard behaviour and accessibility requirements.

Avoid variants that create arbitrary combinations. Prefer a small set that maps to real use cases.

## 4. Implement reusable components

Use the project's existing framework and conventions. Keep components composable and predictable. Avoid hidden side effects and excessive configuration. Ensure styling, semantics and interaction logic remain understandable.

Do not create abstractions for one-off elements unless a real reuse or consistency need exists.

## 5. Document usage

Explain when to use a component, when not to use it, content guidance, examples and accessibility notes. Show state and variant differences. Document tokens and naming conventions so new work can follow the system.

## 6. Manage change

Consider backward compatibility, deprecation, migration and impact on existing screens. Update consumers deliberately. Avoid renaming or removing public component APIs without a migration path.

## 7. Validate the system

Check components in realistic content and combinations, not only isolated demos. Test keyboard use, focus, contrast, responsive behaviour and theme variations. Look for inconsistent spacing, typography drift and duplicate patterns.

## Deliverable

Provide the system audit, token structure, component contracts, implementation and documentation changes, migration notes and validation results.
