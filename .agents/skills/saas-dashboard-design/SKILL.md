---
name: saas-dashboard-design
description: Design or improve SaaS applications, admin panels and data-rich dashboards. Use for application shells, analytics screens, tables, filters, settings, account areas and multi-step product workflows.
---

# SaaS Dashboard Design

Design dashboards as working tools. Optimize for orientation, comprehension and task completion rather than filling the screen with charts and cards.

## 1. Understand the product model

Identify user roles, permissions, key entities, recurring tasks, important metrics, data freshness, empty states and the actions users can take. Inspect existing routes, components and data structures before proposing changes.

Never invent metrics, records, permissions or business rules. Use representative placeholder data only when clearly labelled as sample content.

## 2. Establish application navigation

Create a stable information architecture for primary sections, contextual navigation and account controls. Make the current location obvious. Use labels that describe destinations and group related tasks.

Consider role-based visibility without treating hidden navigation as a substitute for authorization. The backend must still enforce permissions.

## 3. Design dashboard content

Start with the questions users need answered. Choose metrics, charts, tables or summaries only when they support a decision or action.

- Define each metric, unit, period and comparison.
- Show the date range and data freshness.
- Label chart axes and series.
- Avoid misleading scales and unsupported causal claims.
- Provide an accessible tabular or textual alternative when useful.
- Explain empty, delayed and unavailable data states.

Do not add charts merely to make a dashboard look sophisticated.

## 4. Design dense data interfaces

Tables should support scanning, sorting and filtering without hiding essential context. Consider column priority, sticky headers only when helpful, pagination or virtualization where justified, bulk actions and responsive alternatives.

Use consistent formatting for dates, currencies, percentages and statuses. Make destructive actions explicit and reversible where possible.

## 5. Design forms and settings

Group settings by user intent. Explain consequential options and provide clear save, cancel, reset and confirmation behaviour. Distinguish saved values from unsaved edits. Prevent accidental loss of changes.

For multi-step workflows, show progress and preserve state when users navigate backward.

## 6. Define system states

Cover loading, empty, populated, partial, error, permission denied, offline and success states. Use skeletons only when they improve perceived continuity. Provide retry or recovery guidance when possible.

## 7. Responsive and accessible behaviour

Do not simply squeeze desktop tables into a phone. Reprioritize columns, use focused detail views or provide a deliberate horizontal-scroll treatment when appropriate. Ensure keyboard operation, focus visibility, labels, contrast and non-colour status indicators.

## 8. Implement within the existing architecture

Reuse established routing, authentication, authorization, data-fetching, component and styling patterns. Keep sensitive business rules server-side. Avoid duplicating state or introducing a second component system without a reason.

## 9. Validate

Test role differences, navigation, filters, sorting, pagination, form validation, save/cancel behaviour and failure states. Check representative data volumes and viewport sizes. Confirm that charts and tables communicate the same underlying values.

## Deliverable

Document roles and tasks considered, navigation model, key screens, data assumptions, interaction states, implementation changes and checks performed.
