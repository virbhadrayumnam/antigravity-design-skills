---
name: mobile-first-design
description: Plan, design and implement responsive experiences starting from mobile tasks and constraints. Use when mobile traffic or touch use is important, or when desktop-first layouts are difficult to adapt.
---

# Mobile-First Design

Start with the smallest practical viewport and the user's most important task. Mobile-first is not simply a narrow version of desktop. It is a deliberate prioritization of content, actions and interaction.

## 1. Understand mobile context

Identify the likely device, usage environment, connectivity, input method, task frequency and content priorities. Consider one-handed use, interruptions, limited attention and variable screen sizes without assuming all users behave the same way.

## 2. Prioritize content and actions

Decide what must be visible immediately, what can follow and what can be progressively disclosed. Keep the primary task easy to find. Avoid removing important information solely to reduce page length.

## 3. Design the small-screen layout

Set sensible page gutters, readable text measures and a clear vertical rhythm. Use flexible grids and content-driven breakpoints. Ensure headings, buttons and form controls wrap without clipping.

Use sticky controls only when they provide clear value and do not obscure content or keyboard focus.

## 4. Design for touch and keyboard

Provide comfortable target sizes and spacing. Do not depend on hover. Ensure controls are keyboard-operable and focus remains visible. Make menus, dialogs and bottom navigation predictable, with accessible names and clear selected states.

## 5. Adapt complex content

For tables, dashboards and wide media, choose an intentional mobile representation: prioritized columns, stacked records, focused detail views or clearly indicated horizontal scrolling. Preserve access to essential data and actions.

## 6. Handle performance constraints

Use appropriately sized responsive images, lazy loading for offscreen media where suitable, limited font weights and restrained scripts. Avoid loading large animation libraries for minor effects. Keep the interface useful during slower loading and handle failures clearly.

## 7. Expand to larger screens

Add columns and richer composition when content benefits from the extra space. Do not stretch mobile components across a wide viewport without reconsidering hierarchy and density.

## 8. Validate

Inspect multiple widths, not just one phone preset. Test orientation changes, long labels, large text, keyboard navigation, form errors, menus and fixed elements. Check for overflow and controls hidden behind browser UI or on-screen keyboards.

## Deliverable

Summarize mobile priorities, responsive rules, interaction decisions, performance considerations and viewport checks performed.
