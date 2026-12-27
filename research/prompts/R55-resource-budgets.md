# RESEARCH RUN R55: Budgets for memory, size, startup, idle use and bandwidth

For the repository rmccann-hub/claude-code-skills · Prompt version 1 · Written 27 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 27 December 2026: if you run it later, use the day you run it as today.

This run informs a new module on setting limits for what a program uses, measuring them, and stopping them from creeping up. The skills already hold cache expiry and size bounds, profilers for speed, benchmarking statistics, CI speed, and packaging a Windows app, so leave those out except where a question asks. The reader is one developer who builds with AI coding agents. The programs are desktop apps, command-line tools and small in-house web tools, for 1 to 50 users, in Python, C, C#, TypeScript, Go, Rust and SQL. They run on ordinary Windows 11 and Linux PCs with 4 to 16 cores, some of them old, and now and then on one modest server.

## Rules

1. Primary sources first: Microsoft Learn and the Linux kernel's and systemd's documentation, language and runtime documentation, the packaging tools' own documentation and release notes (PyInstaller, Nuitka, .NET, Electron, Tauri, AppImage, Flatpak, Docker), the W3C and web.dev on page weight, and peer-reviewed papers. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
7. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
8. Open every page you cite and copy the quote from the page itself, never from a search result's summary. In our last 23 runs about one checked claim in five didn't match its source, mostly versions, dates and "not found" for things that exist.
9. Give a speed or memory figure only with the hardware, the software version, the input size and the baseline it was measured against. Label a vendor's own figures "vendor". A ratio with no baseline goes under "Not found".
10. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R55 · FORM: research-result v1
Save as: R55-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Tools: | Tool | Purpose | Current version | Released | Install or run command | License | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about memory, package size and polling, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Free memory that the operating system uses to cache files isn't wasted: it's given back when a program needs it. Memory a program holds for itself isn't.
- A large use of memory should buy a measured speedup, have a limit, and shrink when the PC runs short.
- Task Manager's default memory column shows a program's private working set, which isn't all it has asked for. Commit size is what runs out.
- On Linux, resident size counts shared libraries once for each process, so proportional set size is the fairer figure.
- Reading a file a piece at a time keeps memory flat whatever the file's size, and usually costs little speed.
- Garbage-collected runtimes hold memory after the work is done, and most have a setting that limits it.
- A one-file PyInstaller program unpacks itself on every start, so a one-folder build starts faster.
- A program that shows its window first and loads the rest afterward feels faster than one that is faster in total.
- An Electron app ships its own browser, so it is far larger, and uses more memory, than one that uses the system's.
- Checking for changes on a timer keeps a laptop's processor awake. Waiting for an event doesn't.
- Compressing answers, fetching only what changed, and paging cut bandwidth more than a faster format does.
- A size limit checked on every change stops slow growth that nobody notices in one change.

## Questions

### Priority

1. Setting the budgets: which figures to limit for a desktop app, a command-line tool, a small web tool and a background service (peak and idle memory, installed and download size, cold and warm start, idle processor use, wakeups, disk writes, data sent). How to choose numbers from the weakest PC that must run it, and published targets with their evidence.
2. Measuring memory honestly on Windows and Linux: working set, private bytes, commit, resident, proportional and peak size, what each misleads about, and the command or call for each. Then finding what holds the memory, by language: Python, .NET, Node.js, Go, Rust, and C and C++.
3. Using less memory: reading in pieces, compact types and arrays, sharing instead of copying, memory-mapped files, and giving memory back. When using more is right, and how a program notices that the PC is short of memory and shrinks: Windows' and Linux's pressure signals, job objects and cgroups, and the runtimes' limits.
4. Size and startup: what makes a packaged Python, .NET, Node.js, Electron, Tauri, Go or Rust program large or slow to start, and what removes it safely, with measured before and after sizes and times. Include unused dependencies, trimming, ahead-of-time compiling, lazy imports, antivirus scanning on Windows, and what trimming breaks.
5. Idle use: timers against events, wakeups, screen redraws, background polling, and Windows' and Linux's tools that show what keeps a processor awake. The effect on battery, heat and fan noise, and what Windows' efficiency mode does.

### Standard

6. Bandwidth: compression choices today, conditional requests, sending only changes, paging and batching, image and font weight, metered connections, and measuring what a program really sends.
7. Disk: write amplification, small random writes, fsync's cost and when it can't be skipped, temporary files, log growth, and wear on SSDs and SD cards.
8. Keeping it from creeping: checks in CI for size, memory, startup and requests, with current tools and versions, a threshold above normal noise, and how a person approves an increase on purpose.
9. Old and small PCs: what the oldest supported Windows 11 processor and 8 GB of memory mean for a program today, testing on a limited virtual machine, and what to turn off by itself on a weak PC.
10. What it's worth: published evidence that size, startup or memory changes what users do, and where cutting further stops paying.
