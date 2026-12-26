# RESEARCH RUN R20b: Visual design and charts, what R20 didn't reach

For the repository rmccann-hub/claude-code-skills · Prompt version 3 · Updated 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professional designers and developers will judge it, so it must be current, precise and sourced. Today is 26 December 2026.

This run informs these modules: visual-theme, data-visualization, choosing-charts, readable-charts-and-dashboards, wall-displays. `choosing-charts` and `readable-charts-and-dashboards` were built on 26 December 2026 from the UK government, ONS, Financial Times, Urban Institute, Datawrapper, Power BI, Tableau and NN/g guides and eight studies, so chart choice, axes, how much to show, labels and dashboard layout are covered: answer only the open points below. The modules already hold the Design Tokens format 2025.10 and its Resolver, Style Dictionary, OKLCH, light-dark(), WCAG 2.2 contrast, Windows contrast themes, color-blind-safe palettes, the current versions of the charting libraries, and an Office theme's twelve colors, so leave those out.

## Rules

1. Primary sources first: each platform's own design guidance, W3C, the font makers' and license owners' own pages, published studies, and the named authors' own books with edition and page. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
7. Books: cite the edition and page, quote one sentence at most, and never link an unofficial copy.
8. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
9. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R20b · FORM: research-result v1
Save as: R20b-RESULT.md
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

- Material, Apple and Fluent each recommend dark gray rather than pure black surfaces, and lighter surfaces for raised layers.
- Dark mode is not proven to reduce eye strain, and dark text on a light background is read a little faster by most people.
- WCAG 3 is still a draft with no agreed contrast method, and APCA isn't part of it.
- Aptos may be used on a web page only under a separate license, and isn't installed on machines without Microsoft 365.
- The SIL Open Font License lets a font be bundled and subset, but a changed version can't keep a reserved name.
- The published limits on a chart (four lines, four parts to a stack, five pie slices) are house rules: none cites a test for its number.
- A title that states the finding is remembered better than one that names the axes (Borkin and others, 2016, on what people recall from charts).

## Questions

### Priority

1. Dark mode by platform: what Material 3, Apple, Fluent 2, GNOME and KDE say about dark surfaces, raised layers, saturated colors, images and shadows, quoted, and measured effects on reading speed and eye strain.
2. Contrast beyond WCAG 2.2: WCAG 3's current draft, its date and what it says on contrast; APCA's status and license; and whether any law or platform accepts it.
3. Type: system font stacks per platform, variable fonts and font-display, how to size and space text for reading, tabular figures in tables, the Open Font License's terms on bundling and subsetting, and Aptos's license and availability outside Microsoft 365.
4. Charts, only what we couldn't confirm: studies that measure how many lines, slices or stacked parts people can read; the 2011 study of dual-scale charts by Isenberg and others, and any repeat of it; studies of finding-style titles against descriptive ones; and studies of bullet graphs and sparklines against gauges and plain numbers.
5. Dashboards, only evidence: any study that measures whether a dashboard changed a decision or a result, how many figures people take in at a glance, one screen against scrolling, and showing the age of the data.

### Standard

6. Tokens into Office: a theme's color and font schemes, any maintained tool that builds an Office theme from design tokens, and how charts in Excel and PowerPoint take them.
7. Charts and themes AI assistants make: measured or documented faults, such as invented data, unreadable labels, one stock look, and failing contrast.
8. Charts for people who can't see them: published guidance and studies on text alternatives, data tables, sonification and keyboard use of interactive charts, and each main library's support.
