# RESEARCH RUN R30b: From user issues to fixes, what R30 didn't reach

For the repository rmccann-hub/claude-code-skills · Prompt version 2 · Updated 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professional developers will judge it, so it must be current, precise and sourced. Today is 26 December 2026.

This run informs these modules: feedback-loop, gui-testing, logging-and-observability, releases-and-versions. They already hold GitHub issue forms, Sentry's feedback widget and symbol uploads, Windows Error Reporting's local dumps, consent under the ePrivacy Directive, severity against priority, Playwright screenshot baselines, and Keep a Changelog, so leave those out. The reader is a small company or a single developer with no support team and little or no budget.

## Rules

1. Primary sources first: each project's own documentation, triage guide, repository, release notes and advisories, and published studies. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
7. Prices and limits: give the amount, the currency, what the free plan holds and the date you read it.
8. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
9. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R30b · FORM: research-result v1
Save as: R30b-RESULT.md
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

- Mozilla, Kubernetes, GNOME and Visual Studio Code each publish a triage guide covering reproduction, duplicates and replying to the reporter.
- Closing stale issues automatically annoys reporters, and studies found it leaves real defects open.
- Python's faulthandler writes a traceback on a native crash and uploads nothing.
- Sentry's self-hosted server needs at least 16 GB of memory, and GlitchTip and Bugsink accept the same client libraries on a far smaller one.
- A PyInstaller or Nuitka build keeps readable Python tracebacks, but a crash inside a compiled extension needs separate symbols.
- A before-and-after comparison with fewer than about 20 people can show only a large change.

## Questions

### Priority

1. Triage in practice: Mozilla's, Kubernetes', GNOME's, Visual Studio Code's and one other large project's guides on reproducing, labels, duplicates, stale reports and replying to the reporter, quoted; studies of stale bots; and what a project with one maintainer should keep.
2. Crash reports for desktop programs in Python, Qt (PySide6) and .NET: faulthandler, sys.excepthook and threading.excepthook, Qt's message handler, Crashpad or Breakpad, AppDomain.UnhandledException and .NET's createdump, Sentry's libraries for each, and symbols for frozen builds, with current versions.
3. Collecting reports without a paid service: Sentry self-hosted, GlitchTip, Bugsink and others, with versions, licenses, memory needs and support for minidumps; and a file the person sends by hand, with what it should hold and leave out.
4. Issues AI writes and AI triages: the rate and cost of machine-written reports in open-source projects, what curl and others changed, tools that label or answer issues and their measured accuracy, and the prompt-injection risk of letting an agent read them.
5. Did the fix help: task success, time on task, error rates, support tickets and repeat reports in published practice; how many people or events a comparison needs, with the formula and a worked example; and what a program used by 10 people can still measure.

### Standard

6. Release notes people read: guidance from GNOME, KDE, Microsoft's, Apple's and Google's stores and GOV.UK on telling users what changed, against a developer's changelog.
7. Words and settings in one place: .resx, Qt's tr and .ts files, gettext and Fluent, with current versions, how each handles plurals, and lint for a string written in code.
8. Screenshot testing services and tools: Percy, Chromatic, Argos, Playwright's own and pixel-difference libraries: method, how each deals with noise, price and license.
9. Feature flags and gradual rollout as a way to limit harm: OpenFeature's status, self-hosted servers, and removing a flag afterwards.
