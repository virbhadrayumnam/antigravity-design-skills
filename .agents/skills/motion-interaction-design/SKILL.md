---
name: motion-interaction-design
description: Design or implement purposeful animation, transitions and micro-interactions for websites and applications. Use when adding motion, improving interaction feedback or defining animation standards.
---

# Motion & Interaction Design

Motion should explain a change, guide attention or provide feedback. It should not make the interface slower, harder to use or visually noisy.

## 1. Define the purpose

For every proposed animation, state what it communicates: state change, spatial relationship, continuity, progress, feedback or emphasis. If the purpose is unclear, remove the motion.

## 2. Establish motion principles

Define a small set of durations, easing curves and distance ranges. Use consistent patterns for entering, exiting, expanding, collapsing and confirming. Avoid arbitrary timing on every component.

Keep most interface feedback brief. Longer movement needs a clear narrative purpose and must not block essential interaction.

## 3. Choose the right technique

Prefer CSS transitions and keyframes for straightforward interface motion. Use JavaScript or an animation library only when sequencing, gesture control or complex timelines justify the added dependency.

Animate properties that avoid unnecessary layout work where possible. Avoid animating large areas continuously without a strong reason.

## 4. Design interaction feedback

Provide immediate feedback for button presses, selection, toggles, validation, loading and completion. Keep the state understandable without animation. Ensure focus and selected states are not replaced by decorative motion.

## 5. Respect accessibility

Support `prefers-reduced-motion`. Reduce or remove non-essential movement for users who request it. Avoid flashing, rapid repeated motion and effects that can cause discomfort. Never communicate critical information only through animation.

## 6. Preserve usability

Do not hijack scrolling, trap pointer movement, delay navigation or make controls difficult to target. Ensure animations can complete or be interrupted sensibly. Keep keyboard and touch behaviour equivalent.

## 7. Validate performance

Check frame smoothness, layout shifts, CPU usage and behaviour on lower-powered devices. Avoid unnecessary observers, timers and animation loops. Test reduced-motion settings and interrupted transitions.

## Deliverable

Document motion purpose, timing and easing rules, affected states, accessibility behaviour, implementation choices and performance checks.
