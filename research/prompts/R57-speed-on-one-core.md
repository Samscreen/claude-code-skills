# RESEARCH RUN R57: More speed from one core, and from an ordinary graphics card

For the repository rmccann-hub/claude-code-skills · Prompt version 1 · Written 27 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 27 December 2026: if you run it later, use the day you run it as today.

This run follows R54, which didn't reach these questions. It informs a new module on making one core do more before work is split. The skills already hold profilers, flame graphs, choosing data structures, benchmarking statistics, splitting work over cores, worker counts, false sharing between threads, and which flags let GCC and LLVM vectorize a floating-point sum, so leave those out. The reader is one developer who builds with AI coding agents. The programs are desktop apps, command-line tools and small in-house web tools, for 1 to 50 users, in Python, C, C#, TypeScript, Go, Rust and SQL. They run on ordinary Windows 11 and Linux PCs with 4 to 16 cores, some of them old, and now and then on one modest server.

## Rules

1. Primary sources first: compiler documentation (GCC, Clang, MSVC, rustc, Go, .NET's JIT, V8, CPython), Intel's, AMD's and Arm's optimization guides, Agner Fog's manuals, library documentation and release notes (NumPy, Numba, Cython, mypyc, Polars, Highway, ISPC), Khronos and Microsoft for graphics APIs, and peer-reviewed papers. Use secondary sources only where no primary source covers the point, and label them "secondary".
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

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R57 · FORM: research-result v1
Save as: R57-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Tools: | Tool | Purpose | Current version | Released | Install or run command | License | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about vector code, compiler flags, Numba, Cython and graphics cards, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Laying out data so it's read in order often gains more than any vector instruction written by hand.
- Compilers vectorize simple loops over arrays by themselves, and an early exit, a function call or possible overlap between arrays stops them.
- A program built for the newest processor can crash on an older one, so vector code has to check the processor when it runs, or be built for a common baseline such as x86-64-v2 or v3.
- Windows 11's supported processors nearly all have AVX2, but no Microsoft page promises it.
- In Python, moving a hot loop to NumPy, Polars, Numba or Cython gains far more than any change to the loop itself.
- Python's own JIT and free-threaded builds don't yet replace those tools for heavy arithmetic.
- Profile-guided and link-time optimization give 5 to 20% with no change to the code.
- Allocating memory in a hot loop is often the largest avoidable cost in .NET, Go, Node.js and Python.
- Branches the processor can't predict cost more than the work they skip.
- An integrated graphics chip shares memory with the processor, so the copying cost that rules out small jobs is lower.

## Questions

1. Memory and layout: arrays of structures against structures of arrays, compact types, reading in order, blocking for the cache, and allocating less, in C, C#, Rust, Go, Python and TypeScript. Give measured effects with their conditions, and the tool that shows cache misses on Windows and on Linux.
2. What compilers do alone: what each one vectorizes, how to see what it refused and why, what stops it, and what link-time and profile-guided optimization gain, with the exact commands for GCC, Clang, MSVC, rustc, Go and .NET (tiered PGO, ReadyToRun, native AOT).
3. Vector code that runs on every PC: .NET's `Vector<T>` and `Vector128` to `Vector512`, Rust's `std::arch`, `std::simd` and stable crates, Go's `simd` package, C and C++ (Highway, `std::simd` in C++26, function multiversioning), and WebAssembly SIMD. Its state today, how each checks the processor when the program runs, and which baseline is safe on Windows 11 and on 10-year-old PCs, with evidence.
4. Fast Python for numbers: NumPy, Polars, Numba, Cython, mypyc, Rust through PyO3, and Python 3.15's JIT. Which to pick for which job, how each ships inside a packaged Windows program, compile and start-up cost, support for current Python versions, and measured results on the same task.
5. An ordinary PC's graphics chip or neural processor for work outside games and AI: what gains (image filters, large arrays, compression, hashing), integrated against separate cards, today's portable choices (Vulkan compute, WebGPU through wgpu or Dawn, OpenCL, Direct3D 12 compute, DirectML's status, CUDA), how to estimate the gain before writing it, and falling back when there isn't one.
6. The order of work: a short method from a profile to the cheapest fix, what each kind of change typically gains with evidence, its cost in readability and portability, and when to stop. Include published cases where the clever version was slower.
