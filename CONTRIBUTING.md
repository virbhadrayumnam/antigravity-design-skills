# Contributing

Thank you for helping improve Antigravity Design Skills.

## Structure

Each skill lives in `.agents/skills/<skill-name>/SKILL.md`. Optional references may live in a skill's `references/` directory. Keep each skill focused on a recognizable task.

## Skill authoring

- Use valid YAML frontmatter with a unique lowercase hyphenated `name` and a useful `description`.
- Write descriptions that help the agent recognize when the skill applies. Include task-specific trigger language.
- Keep the main skill instructions actionable and focused.
- Put detailed checklists and supporting material in optional reference files when they need not load for every task.
- Explain what to inspect, decide, implement and verify.
- Keep overlapping skills distinct. The orchestrator should route, not duplicate specialist instructions.
- Do not invent APIs, browser capabilities, research findings or project requirements.
- Respect existing project architecture and working features.
- Prefer semantic HTML, maintainable CSS and accessible interaction patterns.
- Do not add external assets or copied material unless usage rights are clear.
- Distinguish observed results from assumptions and unverified checks.

## Validation

Run:

```bash
python scripts/validate_skills.py
```

The same validation runs in GitHub Actions on relevant changes. Manual evaluation scenarios are documented in [tests/skill-evaluations.md](tests/skill-evaluations.md). Do not report those scenarios as passed unless they have actually been run.

## Pull requests

Describe the problem, proposed improvement and how you checked the change. For new skills, explain the task boundary and why an existing skill does not already cover it.

## Checklist

- [ ] Frontmatter is valid and the skill name matches its folder.
- [ ] Description clearly signals when the skill should activate.
- [ ] Instructions are clear and independently useful.
- [ ] No conflicting or duplicated requirements were introduced.
- [ ] Accessibility and responsive behaviour are considered.
- [ ] Existing project conventions and constraints are respected.
- [ ] Claims about testing or tool capabilities are accurate.
- [ ] README and evaluation scenarios reflect the repository contents.
