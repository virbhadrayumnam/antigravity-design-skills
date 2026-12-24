---
name: modern-web-guidance
description: Guides modern, standards-based web implementation across semantic HTML, CSS, JavaScript, responsive layouts, accessibility, performance, SEO, security and browser compatibility. Use when building or reviewing modern web pages and interfaces, or when implementation quality depends on current browser capabilities and web platform practices.
---

# Modern Web Guidance

Apply current web platform capabilities to create robust, accessible, maintainable and fast experiences. This skill is implementation guidance, not a mandate to adopt a framework, build tool or CSS methodology.

## 1. Inspect before choosing

- Inspect the repository, existing markup, styles, scripts, build process, dependencies and supported browsers before changing implementation.
- Follow the project's established conventions when they remain sound.
- Prefer platform-native capabilities when they meet the requirement. Add a dependency only when it provides meaningful value.
- Check current official documentation for version-sensitive APIs, browser support and security guidance. Do not assume a feature is universally supported.
- Avoid replacing working architecture simply because a newer tool exists.

## 2. Semantic HTML and document structure

- Use HTML elements according to meaning and purpose: landmarks, headings, lists, buttons, links, forms, tables and disclosure elements.
- Maintain a logical heading hierarchy and a useful page title.
- Use a real link for navigation and a button for an action. Do not use clickable generic containers as substitutes.
- Associate form controls with visible labels. Group related controls and provide clear instructions and error messages.
- Use native elements such as `details`, `summary`, `dialog` and form validation where they provide suitable behaviour, while checking accessibility and browser support.
- Keep DOM structure understandable. Avoid unnecessary wrapper elements and invalid nesting.
- Provide useful alternative text for informative images; use empty alt text for decorative images.

## 3. Modern CSS

- Prefer CSS Grid and Flexbox for layout. Use normal flow and intrinsic sizing before reaching for absolute positioning.
- Use custom properties for shared design tokens and repeated values.
- Use fluid sizing, `min()`, `max()`, `clamp()`, logical properties and intrinsic layout where they improve resilience.
- Use container queries when a component should respond to its available space rather than the viewport.
- Use media queries for viewport-level changes, user preferences and supported feature conditions.
- Choose breakpoints based on content and layout failure, not a fixed device list.
- Use responsive images and appropriate aspect ratios to reduce layout shifts and preserve intended crops.
- Avoid brittle selectors, excessive specificity, duplicated overrides and unnecessary `!important`.
- Respect writing direction with logical properties such as `margin-inline` and `padding-block` where appropriate.
- Keep focus styles visible. Do not remove outlines without providing an equally clear replacement.

## 4. JavaScript and interaction

- Use modern JavaScript features supported by the project's target browsers and toolchain.
- Prefer ES modules and small, focused modules where the project supports them.
- Keep behaviour separate from presentation and avoid global state where a narrower scope works.
- Use event listeners and native browser APIs appropriately. Avoid inline event-handler attributes in new code.
- Ensure controls work with keyboard and assistive technology, not only pointer input.
- Handle asynchronous work, loading, empty, success and failure states explicitly.
- Prevent duplicate submissions where relevant and provide useful feedback.
- Use progressive enhancement: core content and essential tasks should remain available when optional scripting fails.
- Avoid unnecessary JavaScript for interactions already handled well by native HTML and CSS.

## 5. Responsive and adaptive experience

- Start with the content, task and smallest practical layout, then expand when space allows.
- Test narrow, intermediate and wide layouts, including long text, translated labels and real content.
- Ensure controls have comfortable target areas and are not crowded.
- Prevent horizontal overflow, clipped focus rings and content hidden behind sticky or fixed elements.
- Reconsider information order and navigation on small screens rather than merely scaling desktop layouts down.
- Support orientation and zoom without loss of content or functionality.

## 6. Accessibility

- Treat WCAG 2.2 AA as a useful target unless the project specifies another applicable standard. Verify requirements against the official standard rather than relying on memory.
- Use semantic HTML first, then ARIA only when native semantics do not provide what is needed.
- Give controls accessible names, instructions and programmatically associated error messages.
- Preserve logical keyboard order and visible focus. Manage focus deliberately in dialogs, menus and dynamic updates.
- Do not rely on colour, position, sound or motion alone to communicate important information.
- Respect `prefers-reduced-motion`; avoid motion that causes discomfort or blocks task completion.
- Support text resizing, reflow and sufficient contrast.
- Test important flows with keyboard navigation and, where available, screen-reader tooling. Automated scans alone do not establish accessibility.

## 7. Performance and Core Web Vitals

- Measure before optimizing and use representative pages and devices.
- Pay attention to Largest Contentful Paint (LCP), Interaction to Next Paint (INP) and Cumulative Layout Shift (CLS), using current definitions and measurement guidance.
- Optimize the actual critical rendering path. Avoid shipping large scripts or styles that are not needed.
- Serve appropriately sized, compressed images in modern formats where supported. Use responsive image sources when useful.
- Lazy-load below-the-fold images and embeds; do not lazy-load the likely Largest Contentful Paint image.
- Set image dimensions or aspect ratios to reserve layout space.
- Load fonts thoughtfully, limit unnecessary families and weights, and use sensible fallbacks.
- Defer or split non-critical JavaScript when the build and runtime support it.
- Avoid expensive layout thrashing, excessive observers and unnecessary third-party scripts.
- Use caching and compression appropriate to the hosting stack.
- Report measured results with the tool, page and conditions used. Do not claim a performance score without measurement.

## 8. SEO and discoverability

- Provide unique, descriptive page titles and useful meta descriptions where appropriate.
- Use semantic page structure and descriptive link text.
- Ensure important content is accessible to crawlers without depending unnecessarily on client-only rendering.
- Use canonical URLs, robots directives, sitemap and redirects correctly for the site's architecture.
- Add structured data only when the content genuinely qualifies and the markup follows the relevant schema specification.
- Keep social sharing metadata accurate and aligned with the visible page.
- Do not promise rankings or add keyword-stuffed copy.

## 9. Security and privacy

- Treat user input, query parameters, remote data and third-party content as untrusted.
- Avoid unsafe DOM insertion such as `innerHTML` for untrusted strings. Prefer text APIs and safe templating.
- Validate data on the server even when client-side validation exists.
- Encode output for its context and use established sanitization libraries when rich HTML is required.
- Protect state-changing requests against CSRF using the project's supported mechanisms.
- Do not expose secrets, private tokens or sensitive data in client-side code, logs or URLs.
- Use secure transport and appropriate cookie settings. Apply a Content Security Policy where feasible.
- Keep dependencies updated and review the source and permissions of third-party scripts.
- Collect only the data needed and explain relevant user-facing data handling.

## 10. Browser compatibility and progressive enhancement

- Establish the real browser support target from project requirements and analytics when available.
- Check compatibility for newer CSS and JavaScript features before depending on them.
- Use feature detection and graceful fallbacks when required. Avoid user-agent sniffing unless there is a specific justified need.
- Use polyfills only when the support target requires them and the cost is justified.
- Ensure essential content and actions remain usable when optional effects or enhancements are unavailable.

## 11. Verification

Choose checks proportionate to the task:

- Inspect rendered output at representative viewport sizes.
- Exercise navigation, forms, menus, dialogs and other key interactions.
- Check keyboard flow, focus visibility, labels and error handling.
- Run available lint, type, build and automated tests.
- Use browser developer tools, Lighthouse or other suitable tools for performance and diagnostics when available.
- Check console errors and failed network requests.
- Review responsive images, font loading and layout stability.
- Record what was verified, what was only inspected and what remains untested.

Never state that a site is fully accessible, secure, compatible or performant based only on source inspection or one automated score.

## 12. Working with existing platforms

- For WordPress, preserve WordPress APIs, escaping, sanitization, enqueue practices, template hierarchy and plugin/theme responsibilities. Consult `wordpress-design` for platform-specific design and architecture.
- For other CMSs and frameworks, follow their official conventions and current documentation.
- Do not impose a framework on a static site or introduce a new stack without a clear requirement.

## Supporting reference

Use [`references/modern-web-implementation.md`](references/modern-web-implementation.md) for a concise decision table and practical HTML, CSS, JavaScript, performance and verification checks. Confirm version-sensitive details against current official documentation.

## Deliverable

Summarize the implementation choices, standards or browser features used, files changed, checks actually performed and remaining compatibility or verification limits.
