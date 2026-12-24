---
name: design-review
description: Review an implemented website or interface for visual quality, usability, responsive behaviour and accessibility. Use after building a screen, comparing screenshots, during redesign iterations or before handoff.
---

# Design Review

Review the interface that exists, not the one the source code appears to describe. Identify observable problems, explain their impact and recommend actionable corrections.

## 1. Gather evidence

Use the available browser, screenshot or preview environment. Inspect representative pages and states at wide desktop, laptop/tablet and narrow mobile widths. Keep viewport and state consistent when comparing iterations.

If only source code is available, perform a code-level review and state that rendered appearance was not verified.

## 2. Evaluate the experience

### Visual hierarchy
Is the purpose clear? Is the primary action easy to find? Do typography, contrast, scale and spacing create reading order? Are repeated patterns consistent?

### Composition
Are alignment and content widths intentional? Are sections balanced? Do images support the message and use sensible crops? Is whitespace useful?

### Content
Are headings descriptive, copy specific, labels understandable and important information visible? Are claims supported by supplied evidence?

### Interaction
Do controls behave as expected? Are focus, active, disabled, loading and error states clear? Can users recover from errors? Are links and buttons used appropriately?

### Responsive behaviour
Does content reflow without clipping or overflow? Is the reading and action order logical? Are touch targets usable? Is navigation understandable?

### Accessibility
Is heading and landmark structure logical? Can the experience be keyboard-operated? Is focus visible? Are labels and status messages meaningful? Is contrast adequate? Is colour not the sole status cue? Does motion respect user preferences?

### Technical quality
Are assets and links valid? Are there layout shifts, console errors, excessive resources or violations of project conventions?

## 3. Write findings with evidence

For each finding include:

1. **Location:** page, component or viewport.
2. **Observation:** what is visibly or functionally wrong.
3. **Impact:** why it matters.
4. **Priority:** critical, high, medium or low.
5. **Correction:** a specific implementation change.

Avoid vague notes such as "make it pop". Translate subjective feedback into hierarchy, contrast, spacing, consistency or action clarity. Label assumptions and suspected issues; do not report untested defects as confirmed.

## 4. Prioritize

Fix broken or inaccessible essential flows first, then severe responsive and content problems, unclear hierarchy and actions, inconsistent shared components, visual refinements, and finally low-impact decoration.

Avoid changing many unrelated elements in one pass.

## 5. Implement and compare

When asked to fix findings, inspect relevant source and make the smallest coherent change. Preserve unrelated functionality and project patterns. Reopen affected pages at the same viewport sizes. Verify the correction and check that it did not create a new problem.

## 6. Review summary

Provide overall assessment, highest-priority findings, responsive and accessibility notes, fixes implemented, checks actually performed, and remaining risks or unverified states.

A review is complete when important issues are corrected and rechecked or clearly documented.

## 7. Screenshot comparison protocol

When comparing screenshots, confirm that the page, content state, viewport dimensions and zoom are comparable. Separate layout differences from browser rendering or content differences. Report findings with location and evidence. Do not infer functionality from a screenshot; use the running interface for interaction checks.

## 8. Distinctiveness review

Check whether the design expresses the project's own brand and content or has fallen into a generic template pattern. Identify repeated visual clichés, unnecessary decoration and components that could be simplified. Recommend a concrete change rather than asking for more visual flair.

