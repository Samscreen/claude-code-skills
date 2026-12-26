# RESEARCH RUN R27b: User experience, what R27 didn't reach

For the repository rmccann-hub/claude-code-skills · Prompt version 2 · Updated 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professional developers and designers will judge it, so it must be current, precise and sourced. Today is 26 December 2026.

This run informs four existing modules: windows-and-dialogs, usability-review, gui-testing and settings-and-options. It follows R27 (10 November 2026). They already cover Nielsen's heuristics and severity ratings, dialogs on four platforms, choice overload, progressive disclosure, wall displays, in-app help, and GUI test drivers for Qt, GTK and the web. WCAG is covered elsewhere. UX writing, keyboard use and onboarding belong to a later run. Leave those out.

## Rules

1. Primary sources first: each platform's own design guidelines, each project's own documentation and release notes, and original papers. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it). Date each guideline page.
3. Never guess. Write "not found" when you can't source something, and name each page you read before saying so. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every tool, give the current stable version and its release date, how active it is, and any release due within 6 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. For every study, give the design, sample, effect size and limits, and say whether it's peer-reviewed.
7. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
8. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R27b · FORM: research-result v1
Save as: R27b-RESULT.md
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

- Five users find about 85% of a design's usability problems (Nielsen and Landauer, 1993), and later studies found that five users' yield varies widely by product and task.
- Thinking aloud while working is the method NN/g recommends for most qualitative usability tests.
- Microsoft no longer maintains WinAppDriver, so Windows GUI tests go through UI Automation libraries such as FlaUI or pywinauto.
- No platform guideline says a window shouldn't show before its content is ready. We suspect one does, so this may be wrong.
- GNOME keeps notifications for events a person should see while in another app, and toasts for brief notices inside the app.

## Questions

### Priority

1. Progress, status and notifications on each platform: GNOME's, KDE's, Microsoft's and Apple's rules on determinate against indeterminate progress, how long work runs before progress shows, canceling, announcing that work is done, and telling a person who has switched away. Quote each.
2. Testing with people: how many participants, from Nielsen and Landauer (1993), Virzi (1992), Faulkner (2003) and any later meta-analysis; think-aloud during against after the task, from Ericsson and Simon, Boren and Ramey (2000) and NN/g's current guidance; writing task scenarios; and testing a first run. Say what a team of one or two can do with two or three coworkers, and what such a test can't show.
3. Driving Windows and macOS programs by machine: WinAppDriver's status, FlaUI, pywinauto and Appium's Windows drivers; XCUITest and Appium's Mac2 driver; and whether GitHub-hosted runners give these a desktop session, quoting the runner docs.
4. A window before it's ready, and after its subject is gone: any rule on showing a window before its content is ready, a placeholder that could be taken for real data, stale data shown as current, or a window whose file or device has gone.
5. AI in usability work, measured: studies from 2023 to 2026 of language models doing heuristic evaluations, standing in for test participants or driving an interface to find problems: how many real problems they found, how many false ones, and against what baseline.

### Standard

6. Cognitive walkthrough and the evaluator effect: Wharton and others (1994), Spencer's streamlined walkthrough (2000), and Hertzum and Jacobsen (2001) with any later replication: how far evaluators' problem lists and severity ratings agree.
7. Where settings live: GNOME's, KDE's, Microsoft's and Apple's rules on what belongs in settings rather than beside the feature, one setting reachable from two places, and applying at once against an Apply button.
8. Undo against confirmation: each platform's rule on when to confirm, when to offer undo instead, and any measured evidence that people click through repeated confirmations.
