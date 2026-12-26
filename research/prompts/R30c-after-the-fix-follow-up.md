# RESEARCH RUN R30c: After the fix: telling people, words in one place, screenshots and careful rollout, what R30b didn't reach

For the repository rmccann-hub/claude-code-skills · Prompt version 1 · Written 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professional developers will judge it, so it must be current, precise and sourced. Today is 26 December 2026.

This run informs these modules: feedback-loop, crash-reporting, gui-testing, versioning-and-releases, internationalization, configuration. They already hold issue forms, triage, crash hooks, minidumps, symbols, hosting Sentry, GlitchTip and Bugsink, how many people a before-and-after comparison needs, Playwright screenshot baselines, Keep a Changelog, support windows, ICU plurals and right-to-left text, so leave those out. The reader is a small company or a single developer with no support team and little or no budget.

## Rules

1. Primary sources first: each project's and vendor's own documentation and pricing pages, Microsoft's, Apple's and Google's store guidance, GNOME, KDE, GOV.UK, the Unicode Consortium, and published studies. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
7. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
8. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R30c · FORM: research-result v1
Save as: R30c-RESULT.md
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

- GNOME and KDE both ask for release notes written for users, in AppStream metadata, apart from a developer's changelog.
- Chromatic, Percy and Argos each have a free tier counted in snapshots, and all three compare images after rendering in their own browsers or yours.
- Most false alarms in screenshot tests come from fonts, animation and antialiasing, so one pinned container fixes more than a tolerance does.
- OpenFeature is a CNCF incubating project, and flagd, Unleash, Flagsmith and GO Feature Flag can be self-hosted.
- Old feature flags are rarely removed, and one trading firm's 2012 loss came from reusing one.
- MessageFormat 2.0 is part of CLDR and ICU as a stable specification.
- A Windows triage minidump leaves out most memory and can still hold a file path, a user name or an environment variable.

## Questions

### Priority

1. Release notes people read: guidance from GNOME, KDE, Microsoft's, Apple's and Google's stores and GOV.UK, quoted; what's-new notices inside a program, and any measurement of who reads them; and writing to the person whose report was fixed.
2. Words kept out of code: .resx, Qt's tr and .ts files, gettext, Fluent, i18next and MessageFormat 2.0, with current versions and licenses; how each handles plurals, a missing translation and a changed source string; and the lint rules that catch a string written in code.
3. Screenshot tests: Playwright, Percy, Chromatic, Argos, Lost Pixel, BackstopJS, and pixel-difference libraries, plus Qt and Windows desktop programs: method, handling of noise, price, license, how baselines are approved, and what teams publish about false alarms.
4. Careful rollout for a program that a few dozen people use: feature flags, rings, a pilot PC and an automatic way back. Cover OpenFeature's status and servers that can be self-hosted, a flag that is only a setting, and removing flags, with documented failures in the owners' words.
5. What a crash dump gives away: what Windows minidump types, .NET's createdump types and Linux core dumps hold, from primary sources; published findings of secrets in dumps; and tools that strip them.

### Standard

6. Updating a desktop program people have open: how current updaters handle files in use, a failed update and going back, and what users say about forced restarts, from studies.
7. Telling people about an outage or a known fault: status pages, banners and email for a small internal tool, from published practice.
8. Reports from people who don't write bug reports: phone calls, hallway remarks and screenshots, and how support teams turn those into something that can be reproduced.
