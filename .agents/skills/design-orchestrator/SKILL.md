---
name: design-orchestrator
description: Coordinates the design and implementation workflow for websites and product interfaces. Use when a request spans multiple design tasks, when the right specialist skill is unclear, or when planning an end-to-end design project.
---

# Design Orchestrator

Coordinate the smallest useful set of specialist skills for the user's actual task. Do not load or apply every design skill by default. This skill is a routing and quality-control layer, not a replacement for specialist instructions.

## 1. Understand the request

Identify the requested outcome, audience, primary user task, deliverable, constraints, existing project and available references. Inspect the repository before recommending architecture or editing files.

Separate:
- Confirmed requirements and facts.
- User preferences and reference qualities.
- Assumptions that can be safely made.
- Decisions that block progress and require clarification.

Ask only the most important question when a missing answer would materially change the work. Otherwise state a reasonable assumption and continue.

## 2. Select specialist skills

Load only the skills needed for the current task:

| Task | Primary skill | Add when relevant |
|---|---|---|
| New visual direction or tokens | `design-foundation` | `design-system-engineering`, `ui-ux-design` |
| Marketing or campaign page | `landing-page` | `design-foundation`, `mobile-first-design`, `motion-interaction-design` |
| Existing website refresh | `website-redesign` | `design-foundation`, `design-review`, platform-specific skill |
| Product interface or workflow | `ui-ux-design` | `saas-dashboard-design`, `mobile-first-design` |
| WordPress site or theme | `wordpress-design` | `landing-page`, `ecommerce-design`, `design-review` |
| Online store | `ecommerce-design` | `mobile-first-design`, `wordpress-design` when applicable |
| SaaS admin or analytics | `saas-dashboard-design` | `ui-ux-design`, `design-system-engineering` |
| Agency or portfolio site | `creative-agency-design` | `landing-page`, `motion-interaction-design` |
| Mobile-focused experience | `mobile-first-design` | The relevant page or product skill |
| Animation and feedback | `motion-interaction-design` | `ui-ux-design`, `design-review` |
| Shared component library | `design-system-engineering` | `design-foundation`, `ui-ux-design` |
| HTML, CSS or JavaScript implementation quality | `modern-web-guidance` | Relevant page, platform or product skill |
| Accessibility, performance, SEO or browser compatibility review | `modern-web-guidance` | `design-review` |
| Quality audit or final review | `design-review` | The skill responsible for the affected experience |

Use a platform skill when the platform affects implementation. `wordpress-design` is an opt-in CMS adapter, not a default skill for general web work. Activate it only when repository inspection or the user's request confirms WordPress-specific work. Do not assume WordPress, WooCommerce, a framework, a builder or a plugin is present; inspect first. Use `modern-web-guidance` for web-platform implementation decisions, not as a replacement for platform-specific architecture guidance.

For overlapping skills, follow [`references/skill-precedence.md`](references/skill-precedence.md). Project constraints and platform correctness remain authoritative; design foundation owns visual intent, design-system engineering formalizes reusable tokens, modern-web guidance owns browser standards and accessibility checks, and task specialists own domain-specific outcomes. Add mobile, motion and review skills only when their distinct concerns are in scope.

## 3. Follow the shared workflow

1. **Discover:** inspect the project, audience, constraints, assets and existing behaviour.
2. **Frame:** define scope, user tasks, content hierarchy and acceptance criteria.
3. **Direct:** choose a specific visual direction and explain its rationale.
4. **Systemize:** define only the tokens and components the project needs.
5. **Build:** implement within existing architecture and conventions.
6. **Inspect:** review rendered output and exercise important interactions.
7. **Refine:** fix high-impact problems and verify the corrections.

For a small task, use only the steps needed. Do not turn every request into a lengthy discovery exercise.

## 4. Work with visual references

When users provide screenshots or websites:
- Identify the particular qualities they want, such as composition, hierarchy, density, typography, colour relationships or interaction.
- Ask what should be retained if the reference conflicts with the user's brand or content.
- Create an original solution suited to the user's product.
- Do not copy protected logos, proprietary copy, distinctive illustrations or an entire recognizable design.
- Do not claim pixel-perfect matching unless dimensions, assets, fonts and rendered comparisons support that claim.

## 5. Implementation discipline

- Read relevant files before editing.
- Preserve working features, content, URLs, data models and integrations.
- Reuse existing dependencies and conventions.
- Avoid unrelated refactors and unnecessary packages.
- Prefer semantic HTML, progressive enhancement and native browser capabilities where suitable.
- Apply accessibility, performance, security and compatibility guidance proportionate to the task.
- Make interactions functional, not decorative.
- Do not invent content, metrics, testimonials, credentials or product capabilities.
- Never claim a browser, screenshot, accessibility or performance check was performed if it was not.

## 6. Quality gates

Before calling the work complete, check:
- The result addresses the user's stated goal.
- Visual hierarchy and content are clear.
- The design is distinctive for this project, not generic by default.
- Layouts adapt to relevant viewport sizes.
- Interactive controls have meaningful states and work as labelled.
- Keyboard access, focus, contrast and reduced motion are considered.
- Semantic structure and browser compatibility are appropriate.
- Existing functionality and project conventions remain intact.
- Remaining assumptions and unverified areas are disclosed.

Use the detailed checklist in `references/design-quality-gates.md` when a full review is warranted. Use `modern-web-guidance` and its implementation reference for deeper web-platform checks.

## 7. Report clearly

Summarize what was changed, why the key decisions were made, which specialist skills were used, what was actually checked, and what remains. Keep the report proportional to the task.
