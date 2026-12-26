# RESEARCH RUN R29b: Interfaces and consistency, what R29 didn't reach

For the repository rmccann-hub/claude-code-skills · Prompt version 2 · Updated 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professional developers and designers will judge it, so it must be current, precise and sourced. Today is 26 December 2026.

This run informs these modules: interface-patterns, user-help, settings-and-options, command-line-interfaces. They already hold each platform's design language and toolkit versions, Material's width classes, GOV.UK's error pattern, skeleton screens, progress and notifications, dialogs, tooltips and tours, high DPI on Windows, where each platform puts its settings, NO_COLOR, and why exit codes above 1 are discouraged, so leave those out.

## Rules

1. Primary sources first: each design system's and platform's own guidance and repositories, GOV.UK, and published studies. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
7. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
8. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R29b · FORM: research-result v1
Save as: R29b-RESULT.md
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

- IBM's Carbon, GitHub's Primer, Atlassian's design system and USWDS each publish usage guidance per component, not only code.
- Fluent 2 and Apple's Human Interface Guidelines publish no numeric breakpoints; GNOME's libadwaita sets them per window in code.
- Microsoft's, Google's, Apple's and GNOME's writing guides all ask for sentence-case labels.
- Ctrl+K (Cmd+K on a Mac) for a command palette is a habit of web apps, and no platform guideline sets it.
- Several design systems now offer an MCP server or a rules file so that an AI agent uses their components, and nobody has published a measurement of how much that helps.
- Validating a field when the person leaves it beats validating on each keystroke or only on submit, by one small study from 2009.

## Questions

### Priority

1. Design systems at scale: what Carbon, Primer, Atlassian, USWDS and GOV.UK each hold, and how each keeps many screens consistent: an inventory of components, rules for contributing one, lint rules, a Storybook-style catalog, visual tests. Then published evidence on what goes wrong without one, and what a team of one to three people should copy.
2. Keeping AI-written screens consistent: the design systems that publish an MCP server, an AGENTS.md or rules file, or machine-readable component metadata, with current versions; Figma's Code Connect; Storybook's own support for agents; and any measurement of the result.
3. Empty, offline, partly loaded and optimistic states: what NN/g, GOV.UK, Material, Apple and Carbon say about each, quoted, and how to undo an optimistic change the server refuses.
4. Words on the screen: Microsoft's, Google's, Apple's, GNOME's, KDE's and GOV.UK's guides on labels, buttons, capital letters, contractions and short text, and where they disagree.
5. Keyboard-first use: standard shortcuts and command palettes on Windows, macOS, GNOME, KDE and the web, from each platform's guide; which key combinations a web page must leave to the browser or a screen reader; and how to show shortcuts.

### Standard

6. Window sizes beyond Material: Fluent, Apple, GNOME and KDE on small, narrow and very large windows, and dense tables for power users.
7. Forms research: NN/g, Baymard and published studies on when to validate, marking required or optional fields, error placement, and one column against two.
8. Changing a familiar layout: what's-new notices, gradual rollout, a way back to the old layout, and measured effects on people who already know the program.
9. Tables and lists: sorting, filtering, bulk actions, pagination against infinite scrolling, with guidance and any measurement.
10. New browser controls and screen readers: how NVDA, JAWS, Narrator and VoiceOver announce popovers, `<dialog>` opened by a command button, and `appearance: base-select`, from vendors' release notes and published tests, with the browser and reader versions tested.
