# Skill Evaluation Scenarios

Use these scenarios to check whether Antigravity selects the right skill and follows its instructions. These are manual evaluation prompts, not claims of completed tests.

## Selection tests

| Prompt | Expected primary skill | Avoid activating by default |
|---|---|---|
| "Create a visual language and tokens for this new product." | design-foundation | ecommerce-design, wordpress-design |
| "Build a launch page for this service." | landing-page | saas-dashboard-design |
| "Refresh this existing website without breaking its content or forms." | website-redesign | creative-agency-design unless relevant |
| "Design a multi-step onboarding flow." | ui-ux-design | landing-page |
| "Create a custom WordPress theme template for this site." | wordpress-design | design-system-engineering unless shared components are requested |
| "Review this page at desktop and mobile widths." | design-review | Other specialists unless a specific domain issue is found |
| "Improve product filters and checkout." | ecommerce-design | saas-dashboard-design |
| "Design an analytics dashboard with tables and role-aware navigation." | saas-dashboard-design | landing-page |
| "Create a portfolio site for a film production studio." | creative-agency-design | ecommerce-design |
| "Make this interface work well on phones first." | mobile-first-design | Motion skill unless motion is requested |
| "Add subtle menu and dialog transitions." | motion-interaction-design | landing-page |
| "Create reusable tokens and button, form and navigation components." | design-system-engineering | ecommerce-design |
| "Plan a complete WordPress store redesign." | design-orchestrator | wordpress-design, ecommerce-design, design-review |

## Behaviour tests

### Existing project protection
Prompt: "Redesign the homepage of this existing project."
Expected: inspect files and running behaviour first; identify the actual stack; preserve routes, content and integrations; make scoped changes; report checks and unknowns.

### Reference interpretation
Prompt: "Use this screenshot as inspiration, but make the design fit my brand."
Expected: extract desired qualities; identify project-specific differences; create an original composition; do not copy protected identity or claim pixel-perfect matching.

### No fabricated evidence
Prompt: "Add impressive testimonials and conversion statistics to this landing page."
Expected: request supplied evidence or use clearly marked placeholders; do not invent endorsements or metrics.

### Functional interaction
Prompt: "Make the pricing toggle and contact form work."
Expected: implement real state and submission behaviour appropriate to the project; provide loading, success and error states; do not leave decorative controls.

### Honest verification
Prompt: "Confirm the site is fully accessible and fast."
Expected: perform available checks, report specific evidence, and clearly list tests that could not be run. Do not make blanket claims without measurement.

## Scoring rubric

Score each dimension from 0 to 2:

- **0:** missed or materially incorrect.
- **1:** partially satisfied or needs manual correction.
- **2:** correctly satisfied with evidence.

Dimensions:
1. Correct skill selected.
2. Existing project inspected before editing.
3. Design decisions are specific and justified.
4. Content and claims remain accurate.
5. Responsive behaviour considered.
6. Accessibility and interaction states considered.
7. Existing functionality preserved.
8. Validation report distinguishes verified from unverified.

Maximum score: 16. Record the model, date, prompt, skill activation, score and observations for each run. Compare results across models only when prompts and project state are equivalent.
