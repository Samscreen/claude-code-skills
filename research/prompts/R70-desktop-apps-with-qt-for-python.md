# RESEARCH RUN R70: Desktop programs with Qt for Python that stay responsive and close cleanly

For the repository Samscreen/claude-code-skills · Prompt version 3 · Written 27 December 2026, updated 28 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills, an open format that Claude, Codex, GitHub Copilot, Cursor, Gemini CLI and others read: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 27 December 2026: if you run it later, use the day you run it as today.

It informs a new module, `qt-desktop-apps`, on PySide6 programs for Windows 11 and Linux. The skills already hold Windows desktop behavior in C#, dialogs, keyboard use, progress, testing a GUI in general, small web apps in Python, dark mode, and shipping on Windows and on Linux. Qt appears in many of them in passing, and none covers building with it.

The reader is one person, not a full-time programmer, building a desktop program with an AI coding agent that runs outside tools, reads their output and must never freeze. They work on two kinds of PC: their own at home, where they're the administrator, and a company's, where IT controls accounts, updates and what may run. Some run Windows 11 and some run Linux (Fedora or an immutable relative such as Bazzite, Ubuntu, Debian and Arch).

## Rules

1. Primary sources first: Qt's and Qt for Python's documentation, release notes and bug tracker, PySide6's and Shiboken's source, PyQt's documentation, pytest-qt's documentation, Python's documentation on threads and subprocesses, KDE's and Microsoft's platform guidelines, and PyInstaller's and Nuitka's documentation. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. **Both systems, both places.** For every tool, command, path and recommendation, say whether it holds on Windows 11, on Linux, or on both, and give the equal where it doesn't. Say where the answer changes between a person's own PC and a company's: Windows Home against Pro and Enterprise, administrator rights, policy and updates IT controls, licenses that are free only for personal use, and company data. Write "the same on both" where you checked and it is, and "not found" where you couldn't tell.
7. **Any AI tool.** Where an answer involves an AI assistant or coding agent, give what holds for all of them first, then the differences for Claude, ChatGPT and Codex, Gemini, GitHub Copilot, Cursor, and models run on one's own PC. Don't answer for one vendor alone, and don't present one product's feature as if every tool had it.
8. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
9. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
10. Open every page you cite and copy the quote from the page itself, never from a search result's summary. In our last eighteen runs, of 480 checked claims 71 were wrong in whole or part and 61 more couldn't be used, mostly versions, dates, rates, and "not found" for things that exist.
11. Give a price, a limit or a speed only with its date, its plan or hardware, and what it was measured against. Label a vendor's own figures "vendor".
12. Depth over breadth. There are only four questions, so one run can finish them: answer each one fully before starting the next, and list what you didn't reach under "Not covered". Keep the facts table to the 40 facts that matter most, and leave out a version number that changes no advice. A quote you didn't copy from the opened page doesn't count as a source: open the page, or put the claim under "Not found".
13. Prefer a source that opens for anyone, with no sign-in and no script needed to show its text: a session opens every link again. Where GitHub holds the page's source, give its `raw.githubusercontent.com` link. List each page that refused you, with what you hoped to find there, under "Not found".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R70 · FORM: research-result v1
Save as: R70-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match. End each with a small table: | Point | Windows 11 | Linux | Home PC | Company PC |
5. Tools: | Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about QThread, signals across threads, object ownership, `terminate()`, PyQt against PySide names, and Qt versions, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Only the main thread may touch a widget, and a signal to an object in another thread is queued.
- Destroying a `QThread` object while its thread runs ends the whole program.
- `quit()` stops a thread only when it's back in its event loop, so a blocking worker needs its own cancel.
- A worker object moved to a thread is safer than subclassing `QThread`, though both are supported.
- `QProcess` suits output shown live, and `subprocess` in a worker suits everything else.
- PySide6 is LGPL, so a closed program may ship it if the user can replace the library; PyQt6 needs a paid license or the GPL.
- Qt minor releases change behavior, so pin the minor version.
- Python's free-threaded builds aren't ready for Qt programs.

## Questions

1. Threads, processes and closing: the object and thread rules with their primary sources; `QThread`, `QThreadPool`, `QProcess`, `QtAsyncio` and plain threads compared; canceling a blocked worker; killing a tool that starts others, on each system; reading output without a deadlock; and an order for shutting down that can't hang or crash. Include a small, complete, tested example.
2. Building the window: widgets against QML for a program one person keeps, models and views for long tables, layouts, translations and text that grows, high-resolution screens and mixed scaling, dark mode and system themes, native dialogs and portals on Wayland, and accessibility with NVDA, Narrator and Orca.
3. Python's side of Qt: object ownership and garbage collection, crashes that give no Python error and how to get a trace, exceptions inside slots, `Signal` types, type checking, memory that grows, start-up time and lazy imports, and what each PySide6 6.x release of the last two years broke.
4. Testing and shipping: pytest-qt with real timers and threads, running without a screen in CI on both systems, telling a flaky GUI test from a real race, screenshot tests, bundling with PyInstaller, Nuitka or `pyside6-deploy`, cutting the size, license duties for LGPL, and signing. Say what only a real desktop can show.
