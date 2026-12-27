# RESEARCH RUN R60: Proving optimized code right, and keeping it maintainable

For the repository rmccann-hub/claude-code-skills · Prompt version 1 · Written 27 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 27 December 2026: if you run it later, use the day you run it as today.

This run follows R56, which didn't reach these questions. It informs a new module on proof for code that agents or people have tuned, and it may correct our module on optimizing with agents. The skills already hold a scorer with held-out inputs, how agents cheat a speed goal, property, differential and mutation testing, floating-point tolerance, race detectors by language, loom, shuttle, Coyote, Fray and Lincheck, and OpenEvolve and ShinkaEvolve, so leave those out except where a question asks. The reader is one developer who builds with AI coding agents. The programs are desktop apps, command-line tools and small in-house web tools, for 1 to 50 users, in Python, C, C#, TypeScript, Go, Rust and SQL. They run on ordinary Windows 11 and Linux PCs with 4 to 16 cores, some of them old, and now and then on one modest server.

## Rules

1. Primary sources first: the tools' own documentation, repositories and release notes (CBMC, Kani, Alive2, SAW, Dafny, Halide, BOLT, OpenTuner, Souper), Microsoft Learn and Linux documentation on isolation, language documentation, and peer-reviewed papers or preprints, saying which. Use secondary sources only where no primary source covers the point, and label them "secondary".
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

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R60 · FORM: research-result v1
Save as: R60-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Tools: | Tool | Purpose | Current version | Released | Install or run command | License | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about proofs, isolation, benchmarks and optimized code, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- A bounded model checker can prove that two small functions agree for every input up to a size, which no number of random tests can.
- Proof tools don't yet suit whole programs written by one developer, but do suit one small function.
- A container on Linux, or Windows Sandbox, is enough to keep an agent's candidate away from the files that judge it.
- There's no maintained tool that explores thread orderings for Python, Go or native C++ on Windows.
- Trying build flags and settings automatically is cheaper and safer than rewriting code, and gains less.
- Heavily tuned code costs more to change later, but nobody has measured how much in hours.
- Speedups merged from agents often fade or turn out to be wrong when somebody runs them again.
- A fast version should be thrown away when a new compiler or library makes the simple one fast enough.

## Questions

1. Proving two versions equal: bounded model checking and translation validation for one function, with CBMC, Kani, Alive2, SAW, Dafny or Lean, and symbolic execution for Python, C# and TypeScript. For each: what it proves and up to what size, floating-point and loop limits, whether it runs on Windows, current version, and the time a developer needed in published cases. Say when it beats random testing.
2. Keeping a candidate away from the judge on one PC: Windows Sandbox, a separate account, AppContainer or a job object, WSL 2 and containers on Windows 11; bubblewrap, Podman, `systemd-run` and Landlock on Linux. For each: what a hostile program can still reach, how to cut off the network, its effect on timing, and the exact commands.
3. Exploring thread orderings where our table has none: C and C++ on Windows and Linux, Go, Python with free threading, .NET beyond Coyote, and Node.js workers. Tools kept up today, stress tests as a fallback with their evidence, and how many runs give what confidence.
4. Letting a tool search settings instead of code: compiler flags, build modes, runtime and garbage collector settings, thread counts and chunk sizes. OpenTuner, Optuna, BOLT, PGO, superoptimizers and Halide's autoscheduler: what is kept up today, typical gains with their conditions, and the risk of tuning to one machine.
5. What tuned code costs afterward: published evidence on defects, readability, time to change and reverts for performance changes, by people and by agents; how lasting merged speedups are; and how known projects keep a simple reference beside a fast version (video codecs, cryptography, databases, language runtimes).
6. Agents at this today: results from 2026 on real repositories, small programs and desktop or command-line tools above all, independent repeats, cost and time for each accepted gain, what kinds of change they find, and which prompts, tools and limits made a measured difference. Mark vendors' claims.
