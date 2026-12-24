# Contributing

Thank you for helping improve Antigravity Design Skills.

## Scope

Contributions should make the skills more useful, specific, accurate and practical. Good contributions include clearer decision-making guidance, stronger responsive and accessibility checks, framework-aware implementation advice, and original examples.

## Skill format

Each skill lives in its own folder under `.agents/skills/` and contains a `SKILL.md` file with YAML frontmatter:

- `name`: lowercase skill identifier using hyphens.
- `description`: concise explanation of what the skill does and when an agent should use it.

Keep the skill focused on a recognizable task. Write instructions that tell the agent what to inspect, decide, implement and verify.

## Guidelines

1. Keep instructions actionable and specific.
2. Preserve the distinction between skills. Avoid duplicating large sections.
3. Do not require a framework unless the skill is explicitly framework-specific.
4. Do not invent APIs, browser capabilities, research findings or project requirements.
5. Prefer semantic HTML, maintainable CSS and accessible interaction patterns.
6. Respect existing project architecture and working features.
7. Do not add external assets or copied material unless usage rights are clear.
8. Keep examples original and practical.
9. Distinguish observed results from assumptions and unverified checks.
10. Consider reduced motion, keyboard use and narrow screens where relevant.

## Pull requests

Describe the problem, proposed improvement and how you checked the change. For new skills, explain the task boundary and why an existing skill does not already cover it.

## Quality checklist

- [ ] Frontmatter is valid and the skill name matches its folder.
- [ ] Instructions are clear and independently useful.
- [ ] No conflicting requirements were introduced.
- [ ] Accessibility and responsive behaviour are considered.
- [ ] Existing project conventions and constraints are respected.
- [ ] Claims about testing or tool capabilities are accurate.
- [ ] README reflects the repository contents.
