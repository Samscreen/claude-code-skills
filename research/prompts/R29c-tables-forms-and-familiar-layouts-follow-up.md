# RESEARCH RUN R29c: Tables, forms and layouts people already know, what R29b didn't reach

For the repository rmccann-hub/claude-code-skills · Prompt version 1 · Written 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professional developers and designers will judge it, so it must be current, precise and sourced. Today is 26 December 2026.

This run informs these modules: interface-patterns, settings-and-options, keyboard-and-commands, accessibility, html-coding. They already hold design systems, words on the screen, shortcuts, loading, empty and offline states, optimistic changes, Windows width classes, GOV.UK's error pattern, one 2009 study on when to validate, skeleton screens, dialogs and tooltips, so leave those out. The programs in mind are desktop and web tools that the same people use all day: schedules, job lists, order entry and settings.

## Rules

1. Primary sources first: each platform's and design system's own guidance, GOV.UK, the W3C's ARIA Authoring Practices, screen reader makers' release notes, and published studies. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
7. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
8. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R29c · FORM: research-result v1
Save as: R29c-RESULT.md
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

- GOV.UK, NN/g and Baymard all advise one column for a form, on the strength of eye tracking and one CXL Institute test.
- NN/g advises marking required fields; GOV.UK marks the optional ones.
- Baymard found that validating while a person types, before they finish, causes errors and abandonment.
- Pagination suits finding and comparing, and infinite scrolling suits browsing: guidance says so, with little measurement.
- People who know a program lose speed when its layout changes, and most get it back within days or weeks. We know of no good measurement for office software.
- `role="grid"` is wrong for a table people only read, and AG Grid, TanStack Table and Qt's model views differ widely in what a screen reader hears.
- No screen reader maker publishes how it announces the popover attribute or `appearance: base-select`.

## Questions

### Priority

1. Tables people work in all day: guidance and measurements on sorting, filtering, frozen headers and columns, row height, zebra stripes, column choice and saved views, editing in place against a form, selecting many rows, bulk actions with undo, and totals. Then what current grid components (AG Grid, TanStack Table, Tabulator, Qt's QTableView, WPF and WinUI) do by default, with versions, licenses and keyboard support.
2. Forms, from studies: when to validate, required against optional marking, where an error goes, one column or two, field length, default values, dates typed or picked, and long forms split into steps. Give the sample and effect for each, and what was tested on work software and not on shopping.
3. Changing a layout people know: measured effects of a redesign on experienced users, how long the dip lasts, and what helped: notices, gradual rollout, a way back, keeping positions and shortcuts. Include published cases where a company reversed a redesign, in its own words.
4. Finding things in long lists: search, filters, pagination, infinite scrolling and virtual scrolling, with their costs for keyboard, screen reader and browser find, and any measurement.
5. Screen readers and new browser controls: how NVDA, JAWS, Narrator and VoiceOver treat popovers, `<dialog>` opened by a command button, `appearance: base-select`, and grids, from release notes and published tests, with the browser and reader versions tested.

### Standard

6. Entry by keyboard and scanner: heads-down data entry, Enter against Tab to move on, barcode scanners that type, and number pads, from guidance or studies of warehouse, order or shop-floor systems.
7. Window sizes beyond Windows: Apple, GNOME and KDE on narrow and very large windows, and several monitors.
8. Printing a screen or a table: page breaks, repeated headers and what print stylesheets still can't do in Chromium, Firefox and Safari.
