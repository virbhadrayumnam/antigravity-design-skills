---
name: wordpress-design
description: Design, customize or improve WordPress websites, themes, templates and plugin-powered interfaces. Use for WordPress front ends, existing theme adaptations, custom design systems and CMS/plugin compatibility.
---

# WordPress Design

Create a strong front-end experience while respecting WordPress conventions and the responsibilities of the active theme, child theme, plugins and content model.

## 1. Inspect the project

Identify WordPress and PHP versions, active theme, template hierarchy, hooks, enqueue strategy, plugin responsibilities, custom post types, fields and taxonomies, editor workflow, WooCommerce integrations, design options and deployment constraints.

Read relevant files. Do not assume a plugin or builder is installed. Do not add dependencies without a clear reason.

## 2. Protect WordPress responsibilities

Keep presentation in the theme and reusable business functionality in the appropriate plugin when that matches the architecture.

- Use template hierarchy and template parts.
- Use hooks and filters instead of editing WordPress core.
- Enqueue styles and scripts properly.
- Use WordPress APIs for URLs, assets, escaping, sanitization and localization.
- Respect roles, capabilities, nonces and data validation.
- Preserve plugin-owned content and data structures.
- Avoid duplicate post types, settings or booking/commerce logic.

Never edit core or vendor-managed files. Prefer a child theme or the project's custom theme structure where appropriate.

## 3. Define the interface

Identify page types and shared components: header, navigation, search, footer, homepage, archives, single content, products, cart, checkout, account, booking and form screens.

Choose layouts that reflect the content model. Do not force every type into the same card grid.

## 4. Implement safely

Use semantic PHP templates and escape output in the correct context. Use WordPress functions rather than hard-coded paths. Scope CSS to intended components and reuse tokens.

Follow the supported PHP version and project conventions. Avoid deprecated functions and unsafe SQL. Prepare query values safely and restore global post data when applicable.

Enqueue assets through the theme or plugin. Avoid loading them site-wide when only one template needs them. Namespace selectors and JavaScript events. Preserve dependencies and script order.

## 5. Preserve CMS usability

Keep editor-managed content editable. Respect featured images, excerpts, menus, custom fields, taxonomies and plugin settings. Use the existing settings framework or a clear WordPress-native mechanism. Avoid building a second settings system for a feature already managed by a plugin.

## 6. WooCommerce and plugin interfaces

Inspect active templates, hooks and extension points. Preserve cart, checkout, account, variation, stock, shipping, tax and payment behaviour. Avoid copying large plugin templates unless an override is necessary and maintainable.

Test actual workflows after visual changes. A page that looks correct but breaks checkout, booking or account actions is not complete.

## 7. Responsive and accessible implementation

Verify menus, grids, forms, tables, account screens and important flows at narrow widths. Support keyboard access, visible focus, labels, validation feedback and adequate touch targets.

Use responsive images and avoid oversized assets. Maintain readable typography and prevent horizontal overflow.

## 8. Validate

Where the environment allows, run PHP syntax checks, check debug notices, inspect browser console and network errors, test logged-in and logged-out states, exercise plugin-dependent actions, review desktop and mobile layouts, and confirm editable content remains editable.

Do not claim compatibility with a version that was not checked.

## Deliverable

Summarize architecture inspected, files changed, theme/plugin boundaries preserved, interactions tested and environment-dependent checks remaining.

## 9. Reference-led theme customization

When a screenshot or visual reference is supplied, translate its layout and visual qualities into the active theme architecture. Identify whether a change belongs in a template, template part, stylesheet, theme option or plugin-owned component. Do not hard-code content that editors need to maintain, and do not bypass plugin APIs to imitate a screenshot.

## 10. WordPress handoff checklist

Before finishing, state which templates and hooks changed, whether content remains editable, which plugins or integrations were affected, and what was tested. If the local site or plugin environment was unavailable, clearly list the unverified behaviour.

