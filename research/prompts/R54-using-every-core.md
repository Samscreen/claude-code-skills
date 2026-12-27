# RESEARCH RUN R54: Using every core, and getting more from each one

For the repository rmccann-hub/claude-code-skills · Prompt version 1 · Written 27 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 27 December 2026: if you run it later, use the day you run it as today.

This run informs a new module on splitting heavy work across processor cores, and on vector instructions, memory layout and graphics cards. The skills already hold profilers, flame graphs, choosing data structures, task groups and cancellation, race detectors, checking that Python's global lock is off, benchmarking statistics and caching, so leave those out except where a question asks. The reader is one developer who builds with AI coding agents. The programs are desktop apps, command-line tools and small in-house web tools, for 1 to 50 users, in Python, C, C#, TypeScript, Go, Rust and SQL. They run on ordinary Windows 11 and Linux PCs with 4 to 16 cores, some of them old, and now and then on one modest server.

## Rules

1. Primary sources first: the language and runtime documentation (Python, .NET, Node.js, Go, Rust, OpenMP, C and C++), Microsoft Learn and the Linux kernel's documentation, Intel's, AMD's, Arm's and NVIDIA's optimization guides, library documentation and release notes, and peer-reviewed papers. Use secondary sources only where no primary source covers the point, and label them "secondary".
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

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R54 · FORM: research-result v1
Save as: R54-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Tools: | Tool | Purpose | Current version | Released | Install or run command | License | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about threads, processes, locks and vector code, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Amdahl's law sets the ceiling: if 20% of a job must run in order, no number of cores makes it more than 5 times faster.
- Work limited by memory bandwidth stops gaining well before every core is in use, and simultaneous multithreading adds far less than a second core.
- Splitting at the largest independent unit, such as a whole file, usually beats splitting inside a loop.
- More, smaller chunks than workers even out uneven work, and chunks that are too small lose the gain to overhead.
- Starting several copies of a program that already uses many threads makes both slower. Its own thread option should be set, or the number of copies lowered.
- In Python, processes are still the usual way to use every core. Python 3.14 added `InterpreterPoolExecutor` and made `forkserver` the default start method on Linux.
- Python's `ProcessPoolExecutor` allows at most 61 workers on Windows.
- False sharing, where two threads write to neighboring data on one 64-byte cache line, can make parallel code slower than serial code.
- On processors with fast and efficient cores, equal shares finish unevenly, and Windows may move a background program's work to the efficient ones.
- Compilers vectorize simple loops by themselves, and floating-point sums only when told that the order may change.
- Adding floating-point numbers in a different order gives a slightly different total, so a parallel result may not match the serial one bit for bit.
- A graphics card pays only when the work is large and uniform enough to outweigh copying the data to it and back.

## Questions

### Priority

1. Deciding whether to go parallel: a short method from a profile to a yes or no. Estimating the ceiling (Amdahl and Gustafson), telling work limited by the processor from work limited by memory, disk, network or a device, and published cases where parallel code was slower. Include when staying on one core is right.
2. Splitting the work: by data, by task and by pipeline stage. Choosing chunk sizes, handling uneven work and work stealing, keeping results in order, combining them, back-pressure so a fast producer can't fill memory, stopping cleanly, and one failed piece.
3. How many workers: physical against logical cores, fast and efficient cores, a laptop on battery, a container's or a job's processor limit, leaving room for the person using the PC, and nested parallelism. Give the call that returns the right number in each language, and what it gets wrong. Cover thread priority, Windows' EcoQoS and Linux's `nice` and cgroups.
4. The current way to use every core in each language, with versions and a minimal correct example: Python (processes, subinterpreters, free threading, shared memory, and NumPy or Polars doing it inside), .NET (`Parallel`, PLINQ, channels), Node.js (worker threads and pools), Go, Rust (rayon), C and C++ (OpenMP, standard parallel algorithms, C11 threads and pthreads). For each, what is copied between workers and what that costs.
5. Running many copies of an outside program, such as FFmpeg, FLAC or a converter: how each uses threads itself, how many to run at once, reading their output without a deadlock, limits on disk and memory, and measured results for encoding many audio files at once.

### Standard

6. Getting more from one core: what compilers vectorize by themselves and how to see it, portable vector code in each language, checking the processor's features when the program runs, array layouts that suit the cache, false sharing and branch prediction. Give measured effects.
7. Same answer every time: floating-point order, random seeds, and dictionary or file order in parallel code. How to get identical results with any number of workers, and what that costs.
8. A graphics card or a neural processor on an ordinary PC: which jobs outside games and AI gain, how to estimate the copying cost first, the current portable choices (Vulkan, WebGPU, OpenCL, DirectML's status, CUDA's reach), and falling back when there isn't one.
9. Disk and network as the limit: how many files to read at once on a hard disk, a SATA drive, an NVMe drive and a network share, asynchronous file reading on Windows and Linux, and when reading in order is fastest.
10. Databases that already run in parallel: what SQL Server's, PostgreSQL's, SQLite's and DuckDB's parallel plans do, and when moving the work into the database beats threads in the program.
