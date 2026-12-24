# Design Quality Gates

Use this checklist for substantial pages, flows, redesigns and component systems. It is a review aid, not a requirement to run every check on every small task.

## Brief and content

- [ ] Audience, user task and primary outcome are understood.
- [ ] Scope and constraints are explicit.
- [ ] Content is accurate and supported by supplied facts.
- [ ] Missing assets or evidence are identified instead of fabricated.
- [ ] Calls to action describe their actual destination or result.

## Visual direction

- [ ] The design direction is specific to the project.
- [ ] Typography has a clear hierarchy and readable measure.
- [ ] Colour roles are consistent and accessible.
- [ ] Spacing and alignment follow a deliberate rhythm.
- [ ] Images have appropriate quality, crop, aspect ratio and alternative text.
- [ ] Decoration does not compete with content or actions.
- [ ] The design does not fall back to a generic pattern without a reason.

## Responsive behaviour

- [ ] Narrow mobile, intermediate and wide layouts are considered.
- [ ] Content order remains logical.
- [ ] No unintended horizontal overflow or clipping exists.
- [ ] Navigation and controls work with touch and keyboard.
- [ ] Dense data has a deliberate small-screen presentation.
- [ ] Fixed and sticky elements do not cover content or focus.
- [ ] Layout responds to content and available space, not only named device widths.

## Interaction and states

- [ ] Links and buttons perform the action their labels promise.
- [ ] Forms have labels, validation and useful error recovery.
- [ ] Loading, empty, disabled, success and failure states are considered where relevant.
- [ ] Destructive actions are clear and appropriately guarded.
- [ ] Keyboard focus is visible and logical.
- [ ] Status is not communicated by colour alone.
- [ ] Essential tasks remain usable without optional scripting where practical.

## Accessibility and motion

- [ ] Semantic elements and heading hierarchy are appropriate.
- [ ] Text and controls have adequate contrast.
- [ ] Images and non-text controls have meaningful accessible names.
- [ ] Reduced-motion preferences are respected.
- [ ] Essential information and functionality do not depend on hover or animation.
- [ ] Keyboard interaction and focus management are checked for key flows.
- [ ] Automated accessibility scans are not treated as complete proof.

## Modern web implementation

- [ ] HTML uses semantic elements and valid, understandable structure.
- [ ] CSS uses resilient layout techniques and avoids brittle overrides.
- [ ] JavaScript is proportionate and uses appropriate native capabilities.
- [ ] Browser support is checked for features the implementation depends on.
- [ ] Images, fonts and scripts are loaded with appropriate performance priorities.
- [ ] Layout space is reserved for media to reduce unexpected shifts.
- [ ] SEO metadata and structured data, when applicable, reflect real page content.
- [ ] Untrusted data is handled safely and secrets are not exposed client-side.
- [ ] Performance claims are supported by measurements under stated conditions.

## Engineering and continuity

- [ ] Existing architecture and conventions were inspected.
- [ ] Shared components and tokens are reused appropriately.
- [ ] Existing URLs, content, CMS editability and integrations are preserved where required.
- [ ] No unnecessary dependency or unrelated refactor was introduced.
- [ ] Relevant console, syntax, build or test checks were run when available.
- [ ] Unavailable or unrun checks are explicitly disclosed.

## Evidence standard

For every reported validation result, distinguish:
- **Verified:** directly checked in the running implementation or by a command/test.
- **Inspected:** reviewed in source or static output but not exercised at runtime.
- **Not checked:** environment, access or time prevented verification.

Never turn an assumption into a test result.
