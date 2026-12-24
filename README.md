# Antigravity Design Skills

A practical collection of original design and implementation skills for building thoughtful, distinctive, accessible web experiences with AI coding agents, including Google Antigravity.

**Published by Mitrang Technologies**

## Part of Mitrang Open Source

This repository is part of **Mitrang Open Source**, a collection of practical, independently maintained resources from [Mitrang Technologies](https://mitrang.com/).

Explore the companion project: [Codex Development Skills](https://github.com/virbhadrayumnam/codex-development-skills).

The projects share contribution and quality principles, but maintain separate scopes, release versions and compatibility claims.


## Version 1.4.0

This release adds **Modern Web Guidance**, a framework-independent skill for standards-based HTML, CSS and JavaScript implementation, accessibility, performance, security, SEO and browser compatibility. The collection now contains fourteen skills.

## Skills

### Coordination
| Skill | Purpose |
|---|---|
| [Design Orchestrator](.agents/skills/design-orchestrator/SKILL.md) | Selects the smallest useful set of skills and coordinates an end-to-end workflow. |

### Core
| Skill | Purpose |
|---|---|
| [Design Foundation](.agents/skills/design-foundation/SKILL.md) | Establishes visual direction, design tokens, typography, colour and layout rules. |
| [Landing Page](.agents/skills/landing-page/SKILL.md) | Plans and builds clear landing pages with strong hierarchy and useful calls to action. |
| [Website Redesign](.agents/skills/website-redesign/SKILL.md) | Audits and improves an existing website while preserving useful content and functionality. |
| [UI/UX Design](.agents/skills/ui-ux-design/SKILL.md) | Designs interfaces, user flows, navigation, states and responsive behaviour. |
| [WordPress Design](.agents/skills/wordpress-design/SKILL.md) | Designs WordPress experiences while respecting theme, plugin and CMS architecture. |
| [Design Review](.agents/skills/design-review/SKILL.md) | Reviews implemented interfaces and guides focused visual and usability improvements. |
| [Modern Web Guidance](.agents/skills/modern-web-guidance/SKILL.md) | Applies modern web standards across HTML, CSS, JavaScript, accessibility, performance, SEO, security and compatibility. |

### Specialist
| Skill | Purpose |
|---|---|
| [E-commerce Design](.agents/skills/ecommerce-design/SKILL.md) | Designs product discovery, product detail, cart and checkout experiences. |
| [SaaS Dashboard Design](.agents/skills/saas-dashboard-design/SKILL.md) | Designs application shells, dashboards, data-dense screens and admin workflows. |
| [Creative Agency Design](.agents/skills/creative-agency-design/SKILL.md) | Creates distinctive agency, studio and portfolio experiences. |
| [Mobile-First Design](.agents/skills/mobile-first-design/SKILL.md) | Designs experiences starting with mobile tasks and constraints. |
| [Motion & Interaction Design](.agents/skills/motion-interaction-design/SKILL.md) | Defines purposeful motion, transitions, feedback and micro-interactions. |
| [Design System Engineering](.agents/skills/design-system-engineering/SKILL.md) | Turns visual rules into reusable tokens, components and implementation standards. |

## Skill precedence and composition

The Design Orchestrator selects the smallest useful set of skills. When multiple skills apply, use the [skill precedence guide](.agents/skills/design-orchestrator/references/skill-precedence.md) to resolve ownership and conflicts.

Key rules:
- Project instructions and existing architecture remain authoritative.
- Task specialists own the requested page or product outcome.
- Design Foundation defines visual intent; Design System Engineering formalizes reusable tokens and components.
- Modern Web Guidance owns browser-platform standards, accessibility, performance, security, SEO and compatibility.
- Mobile-First and Motion skills add focused guidance only when those concerns are in scope.
- WordPress Design is an opt-in CMS adapter, not a default requirement for general web projects.

## Installation

For a quick trial, copy selected skill folders into your project's `.agents/skills/` directory. For repeatable team use, pin a repository tag or commit and use the sync helper below.

```text
your-project/
└── .agents/
    └── skills/
        ├── design-orchestrator/
        ├── design-foundation/
        ├── landing-page/
        ├── website-redesign/
        ├── ui-ux-design/
        ├── wordpress-design/
        ├── design-review/
        ├── modern-web-guidance/
        ├── ecommerce-design/
        ├── saas-dashboard-design/
        ├── creative-agency-design/
        ├── mobile-first-design/
        ├── motion-interaction-design/
        └── design-system-engineering/
```

Copy all skills or only the folders relevant to your project. For a complex request, the Design Orchestrator helps select a focused combination.

### Repeatable installation and updates

Clone or check out this repository at an exact release tag or commit, then run the installer from that checkout:

```bash
git clone https://github.com/virbhadrayumnam/antigravity-design-skills.git
cd antigravity-design-skills
git checkout <release-tag-or-commit>
python scripts/install_skills.py --source . --dest ../your-project --project-root \
  --skills design-orchestrator design-foundation modern-web-guidance
```

To list available skills:

```bash
python scripts/install_skills.py --source . --dest . --list
```

The installer copies only the named skills, including their reference files, and refuses to overwrite existing destination folders by default. To intentionally upgrade selected skills, first pin/check out the desired release or commit, review your existing local changes, then run the same command with `--force`. **Warning:** `--force` deletes and replaces the destination folders for the selected skills, including local edits inside those folders. Back up or commit local changes first. Record the source tag or commit in your project documentation so teammates can reproduce the same skill set. The script does not fetch or select a Git ref for you; pin the checkout with Git before running it.

For personal, machine-wide installation in the Antigravity App, copy skill folders into `~/.gemini/config/skills/`. The cross-tool Agent Skills location `~/.agents/skills/` is also supported. Workspace installation in `.agents/skills/` is recommended when the skills should be version-controlled and shared with a project team.

Skills can be invoked manually with their slash command in compatible Antigravity surfaces, for example `/design-orchestrator`, `/modern-web-guidance` or `/landing-page`. If you add or edit skills while a session is running, refresh the skill list or start a new conversation. In the Antigravity CLI, use `/skills reload` to reload skills without restarting.

## Shared workflow

1. **Discover:** inspect the audience, objective, constraints, assets and existing implementation.
2. **Frame:** define user tasks, content hierarchy, scope and acceptance criteria.
3. **Direct:** choose a specific visual direction and explain its rationale.
4. **Systemize:** establish the tokens and components the project actually needs.
5. **Build:** implement within the existing stack and conventions.
6. **Inspect:** review rendered pages and exercise important interactions.
7. **Refine:** fix high-impact issues, recheck and report what remains unverified.

## Quality and evaluation

- [Design quality gates](.agents/skills/design-orchestrator/references/design-quality-gates.md)
- [Modern web implementation reference](.agents/skills/modern-web-guidance/references/modern-web-implementation.md)
- [Skill evaluation scenarios](tests/skill-evaluations.md)
- [Manifest validation script](scripts/validate_skills.py)

Run the validator locally:

```bash
python scripts/validate_skills.py
```

GitHub Actions runs the same validation when skill files or the validator change.

## Principles

- Design for the audience, task and content, not decoration alone.
- Make the visual direction specific to the project.
- Treat mobile, keyboard use and accessibility as first-class requirements.
- Prefer semantic, standards-based web platform features and progressive enhancement.
- Build real interactions with clear feedback and meaningful states.
- Preserve project conventions and working functionality.
- Use references to understand desired qualities, not to reproduce protected work.
- Never invent testimonials, statistics, credentials or product capabilities.
- Inspect rendered output; source code alone cannot prove visual quality.
- Distinguish verified results from assumptions and untested areas.

## Compatibility

Skills follow the Agent Skills folder convention and are designed for Google Antigravity. Other compatible agent environments may also read them. Available browser, image, design-file and testing capabilities depend on the environment and integrations.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## License

MIT License. See [LICENSE](LICENSE).

---

**Antigravity Design Skills**  
Mitrang Technologies · https://mitrang.com
