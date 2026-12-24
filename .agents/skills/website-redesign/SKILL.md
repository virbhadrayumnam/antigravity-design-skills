---
name: website-redesign
description: Audit and redesign an existing website while protecting useful content, working features, SEO value and technical conventions. Use when modernizing a live site, improving a theme, restructuring pages or resolving visual inconsistency.
---

# Website Redesign

Improve an existing website through evidence-led changes. A redesign is not a licence to discard useful content, break integrations or replace the stack. Understand the current system first.

## 1. Reconnaissance

Inspect the repository and running site where available. Review the framework, theme, templates, routes, components, shared styles, assets, navigation, page types, forms, search, commerce, booking and other critical flows. Check responsive rules, SEO metadata, CMS models and plugin dependencies.

Identify what works, what is inconsistent and what is broken. Do not assume an unfamiliar implementation is obsolete.

## 2. Establish a baseline

Create a page inventory and identify representative templates. Record important URLs and actions. When browser or screenshot tools are available, capture desktop and mobile states before implementation.

Evaluate message clarity, navigation, visual consistency, readability, responsive behaviour, accessibility, performance and search continuity. Distinguish observed defects from subjective preferences.

## 3. Prioritize

- **Critical:** broken flows, inaccessible essential actions, missing content or severe layout failures.
- **High:** confusing hierarchy, poor mobile usability, navigation problems or inconsistent core components.
- **Medium:** spacing, typography, imagery and secondary component refinements.
- **Low:** decorative details with limited user impact.

Create a change plan. Preserve important URLs, content, metadata and workflows unless migration is part of the brief.

## 4. Define the new direction

Set visual principles and reusable tokens. Define global shell, navigation, typography, spacing, grids, buttons, forms, cards, alerts, page-specific components and responsive states.

Avoid a one-size-fits-all card layout. Choose components based on content meaning.

## 5. Implement in stages

1. Establish tokens and shared layout foundations.
2. Improve global navigation and site shell.
3. Update representative templates.
4. Apply patterns to related pages.
5. Reconnect and test forms and integrations.
6. Refine responsive behaviour.
7. Review rendered pages and correct regressions.

Use small, understandable changes. Do not rewrite unrelated backend logic. Follow project conventions unless there is a documented reason to change them.

## 6. Protect continuity

Check existing URLs and redirects, titles and descriptions, canonical metadata, headings, indexable content, media references, form delivery, analytics, integrations, CMS editability, plugin/theme responsibilities, caching and performance controls.

Never remove a working feature simply because it is not visible in the first viewport.

## 7. Validate

Compare against the baseline. Test representative page types at desktop and mobile widths. Exercise critical flows with keyboard and pointer input. Check console errors, missing assets, broken links, overflow, focus visibility and content loss.

If a complete test is not possible, state the unverified areas.

## Deliverable

Report audit findings, prioritized plan, implemented changes, preserved functionality, files touched and verification performed. List known regressions or remaining risks.

## 8. Reference-driven redesign

When the user provides a screenshot or reference site, extract the intended qualities and translate them into an original design direction. Keep the existing site's real content, brand identity and functional requirements in view. Do not copy another site's logo, text, unique artwork or complete distinctive composition. Record which reference qualities informed the direction and which elements were deliberately adapted.

## 9. Regression discipline

After changing a shared component, inspect every known template that uses it. Keep a short before/after checklist for navigation, forms, content editing, commerce and other critical workflows. Do not mark a regression check complete without opening or exercising the affected experience.

