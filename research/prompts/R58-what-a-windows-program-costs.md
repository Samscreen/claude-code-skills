# RESEARCH RUN R58: What a Windows program costs: start-up, memory, idle use and size

For the repository rmccann-hub/claude-code-skills · Prompt version 1 · Written 27 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 27 December 2026: if you run it later, use the day you run it as today.

This run follows R55, which didn't reach these questions. It informs a new module on measuring and cutting what a desktop program costs on Windows 11. The skills already hold setting budgets, what each memory figure means, a cache that shrinks, runtime memory limits, a size check in CI, PyInstaller's one-file cost, ReadyToRun, trimming's limits for Windows Forms and WPF, code signing and installers, so leave those out except where a question asks. The reader is one developer who builds with AI coding agents. The programs are desktop apps, command-line tools and small in-house web tools, for 1 to 50 users, in Python, C, C#, TypeScript, Go, Rust and SQL. They run on ordinary Windows 11 and Linux PCs with 4 to 16 cores, some of them old, and now and then on one modest server.

## Rules

1. Primary sources first: Microsoft Learn (the Windows Performance Toolkit, Defender, app performance, job objects, memory compression), the .NET, Qt, PySide6, Avalonia, WinUI, Electron, Tauri and WebView2 documentation and release notes, packaging tools' documentation (PyInstaller, Nuitka, `dotnet publish`, MSIX), and peer-reviewed papers. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
7. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
8. Open every page you cite and copy the quote from the page itself, never from a search result's summary. In our last 26 runs about one checked claim in five didn't match its source, mostly versions, dates and "not found" for things that exist.
9. Give a speed or memory figure only with the hardware, the software version, the input size and the baseline it was measured against. Label a vendor's own figures "vendor". A ratio with no baseline goes under "Not found".
10. Depth over breadth. There are six questions: answer each one fully before starting the next, and list what you didn't reach under "Not covered". A quote you didn't copy from the opened page doesn't count as a source: open the page, or put the claim under "Not found".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R58 · FORM: research-result v1
Save as: R58-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Tools: | Tool | Purpose | Current version | Released | Install or run command | License | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about Defender exclusions, trimming, start-up and Task Manager, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- The first start after a reboot is several times slower than the next, because nothing is in the file cache, and Defender scans what it hasn't seen.
- Many small files start slower than a few large ones on Windows, because each one is opened and scanned.
- Asking people to exclude a program's folder from Defender is the wrong fix.
- A signed program isn't scanned less, but gets fewer warnings.
- Windows Performance Recorder and Analyzer show where start-up time goes, for any language.
- A PySide6 program can lose more than half its size by leaving out Qt modules it doesn't use.
- WPF and Windows Forms programs use less memory than Electron ones, and Tauri's WebView2 processes are easy to forget when counting.
- Windows compresses memory and moves idle programs' pages out, so a program that touches everything it holds slows the whole PC.
- A job object can cap a program's memory and processor use, and closes its child processes with it.
- An idle program should wake the processor less than once a second.

## Questions

1. Where start-up time goes: a method with Windows Performance Recorder and Analyzer (exact commands, profiles and graphs) for a first and a later start, telling processor, disk and Defender time apart, for programs in Python, .NET and web shells. How to repeat a first start without rebooting, and what that misses.
2. Defender and start-up: what is scanned, when, and what is remembered. The performance analyzer (`New-MpPerformanceRecording`), what a developer can do honestly (fewer files, signing, folder instead of one file, Dev Drive for builds), what Microsoft says about exclusions, and measured costs.
3. Desktop toolkits compared: PySide6, WPF, Windows Forms, WinUI 3, Avalonia, Electron, Tauri, and one small native choice. Published measurements of installed size, first and later start, and memory after opening an empty window and a 10,000-row table, with versions and hardware. Where none can be trusted, say so and describe a fair test we can run.
4. Cutting size safely: unused Qt modules and plugins, Python's standard library and wheels, .NET trimming and native AOT by toolkit, Electron's locales, shared against bundled runtimes, compression such as UPX and its cost with antivirus. Give before and after sizes, and what each one breaks.
5. Memory limits and pressure on Windows: job objects (memory, processor and lifetime), memory compression and page files on a 4 GB and an 8 GB PC, `MemoryResourceNotification` levels, `EmptyWorkingSet` and why it's usually wrong, WebView2's memory settings, and the current calls from C#, Python and Rust.
6. Idle use and what people notice: finding wake-ups and redraws with Windows' own tools, Efficiency mode and EcoQoS with measured effects, timers in Qt, .NET and Chromium, and published evidence on which delays in opening a program or a window people notice or leave over.
