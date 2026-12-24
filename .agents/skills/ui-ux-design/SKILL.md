---
name: ui-ux-design
description: Design or improve product interfaces, application screens, navigation, user flows and interaction states. Use for usability, information architecture, interface components, forms, dashboards or responsive application UX.
---

# UI/UX Design

Design interfaces around the user's task and context. A polished screen is not successful if people cannot understand what to do, recover from errors or complete the intended workflow.

## 1. Understand the user and task

Identify who is using the interface, their goal, starting point, knowledge, context, constraints, main journey, product rules and technical limitations.

Use supplied research and product evidence. Do not invent personas or user-test findings. Where evidence is limited, state working assumptions.

## 2. Map the flow

Describe entry point, information or decision required, user action, system response, confirmation or next step, and recovery route. Reduce unnecessary steps and repeated data entry. Explain progress and consequences for destructive, financial or irreversible actions.

## 3. Structure information

Group information by user goal and relationship. Give important actions semantic and visual priority. Use familiar patterns when they reduce learning effort. Do not hide essential functions behind unexplained icons.

Use progressive disclosure for complex screens. Do not overwhelm the initial view with every control.

## 4. Design the interface system

Define page regions, layout grid, content hierarchy, navigation, primary and secondary actions, forms, controls, validation, data presentation, responsive transformations and reusable patterns.

Use semantic HTML and native controls where suitable. Custom controls must support keyboard operation, focus, labels and states reliably.

## 5. Specify interaction states

For each meaningful component, consider default, hover, focus-visible, pressed/selected, disabled, loading/pending, success, error/invalid and empty/unavailable states.

Make state changes perceivable. Explain what happened and what users can do next. Do not rely on colour alone. Prevent confusing duplicate submissions and preserve entered data after recoverable failures.

## 6. Accessibility

Consider keyboard operation, logical focus order, visible focus, programmatic labels, semantic landmarks, heading structure, contrast, target sizes, dynamic announcements, zoom, text resizing, reduced motion and plain-language errors.

Do not add ARIA where native HTML semantics already provide the behaviour. Verify accessibility in implementation, not only in the design description.

## 7. Responsive behaviour

Preserve task continuity across viewports. Reflow layouts and adapt dense data deliberately. Do not assume desktop navigation, multi-column tables or hover-only affordances work on touch devices.

Test long labels, translated text, empty data, large text settings and narrow screens where relevant.

## 8. Validate

When useful, build the smallest working flow rather than a static screen. Verify that controls perform their stated actions, errors are recoverable and completion is clear.

If usability testing is available, define a task and observe completion. Otherwise distinguish heuristic review from tested findings.

## Deliverable

Document user goal, flow, screen structure, interaction states, accessibility considerations, implementation changes and validation status. Highlight unresolved product questions.

## 9. Evidence and design rationale

For important interface decisions, connect the choice to a user task, supplied evidence or a clearly stated assumption. Do not present a heuristic opinion as a user research finding. When references are supplied, extract interaction and hierarchy principles rather than copying their visual identity.

## 10. Interaction acceptance criteria

For each critical flow, define what a successful completion looks like, what errors can occur, how users recover and what state is persisted. Use these criteria to verify the implementation rather than relying on a static visual review.

