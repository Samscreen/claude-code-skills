# RESEARCH RUN R10b: TypeScript and the web, what R10 didn't reach

For the repository rmccann-hub/claude-code-skills · Prompt version 2 · Updated 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professional developers will judge it, so it must be current, precise and sourced. Today is 26 December 2026.

This run informs four existing modules: web-security, html-coding, javascript-coding and javascript-security. It follows R10 (26 October 2026). They already cover strict CSP, Trusted Types, setHTML, DOMPurify, subresource integrity, CSRF tokens, WCAG 2.2, light-dark(), TypeScript 6 and 7, ES modules, type stripping and Node's built-in replacements for packages. CORS, sessions and passwords, cookie consent and package supply chain are covered elsewhere, so leave them out.

## Rules

1. Primary sources first: the specifications, MDN, the web-features data behind Baseline, OWASP, and each project's own documentation, release notes and advisories. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. For each web platform feature, give its Baseline status (limited, newly available or widely available), the date it got there, and the first supporting version of Chrome, Edge, Firefox and Safari.
7. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
8. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R10b · FORM: research-result v1
Save as: R10b-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Tools: | Tool | Purpose | Current version | Released | Install or run command | License | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI coding assistants make, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Chromium browsers treat a cookie without SameSite as Lax, and Firefox and Safari don't.
- RFC 6265bis, the cookie specification's revision, is still an Internet-Draft.
- X-XSS-Protection and Expect-CT should be dropped, and CSP's frame-ancestors replaces X-Frame-Options.
- The popover attribute and showModal() are safe to use today, and customizable select isn't in every browser.
- Temporal is in ECMAScript 2026, and not every current browser ships it.
- Node's permission model (--permission) is stable in Node 26, and its docs say it isn't a defense against malicious code.

## Questions

### Priority

1. Response headers and cookies: Secure, HttpOnly, SameSite and each engine's default without it, the __Host- and __Secure- prefixes, Partitioned, and RFC 6265bis's status; HSTS and the preload list's requirements, with how to leave the list; X-Content-Type-Options, Referrer-Policy and Permissions-Policy; COOP, COEP and CORP; and which old headers to drop. End with one recommended set for a small internal web app and one for a public site.
2. HTML that replaces scripts: dialog with showModal(), popover, invoker commands (command and commandfor), customizable select, details with name, inert, and hidden="until-found", each with its known accessibility problems from MDN, the WHATWG or the ARIA Authoring Practices Guide.
3. CSS features: nesting, :has(), container queries, @layer, @scope, anchor positioning, view transitions and text-wrap: balance, with a safe fallback for any that isn't widely available. Also Tailwind CSS's current version and its CSS-first configuration.
4. Temporal and explicit resource management (using): the ECMAScript edition holding each, browser support, support in Node 24 and 26, TypeScript's support with the version, and the best-kept polyfill for Temporal.
5. Node's permission model: its status in Node 24 and 26, what each --allow-* flag controls, and what Node's docs say it doesn't protect against, quoted. Also any Node security releases since October 2026.

### Standard

6. Hidden and bidirectional characters in JavaScript sources: ESLint's no-irregular-whitespace, and any ESLint, Biome or oxlint rule that flags bidirectional controls (Trojan Source, CVE-2021-42574).
7. What assistants get wrong on the web, measured: published studies of accessibility faults, security faults and outdated APIs in generated front-end code, with method and rates.
8. Testing a page for these: current versions of axe-core, Lighthouse and Playwright's accessibility checks, and what share of WCAG faults each vendor or study says automation finds.
