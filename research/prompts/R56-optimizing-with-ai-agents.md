# RESEARCH RUN R56: Letting AI agents optimize code, and proving the result

For the repository rmccann-hub/claude-code-skills · Prompt version 1 · Written 27 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 27 December 2026: if you run it later, use the day you run it as today.

This run informs a new module on having AI agents make code much faster or smaller than a person would have time to, with proof that it still gives the right answers. The skills already hold benchmarking statistics for Python, .NET, Go, Rust and the JVM, test oracles, property-based tests, mutation testing, race detectors and agent harness design, so leave those out except where a question asks. The reader is one developer who builds with AI coding agents. The programs are desktop apps, command-line tools and small in-house web tools, for 1 to 50 users, in Python, C, C#, TypeScript, Go, Rust and SQL. They run on ordinary Windows 11 and Linux PCs with 4 to 16 cores, some of them old, and now and then on one modest server.

## Rules

1. Primary sources first: peer-reviewed papers and preprints with their code and data, the benchmark's own site and repository, the makers' documentation for each tool, and engineering write-ups by the team that did the work. Label a vendor's claims about its own model "vendor". Use secondary sources only where no primary source covers the point, and label them "secondary".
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

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R56 · FORM: research-result v1
Save as: R56-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Tools: | Tool | Purpose | Current version | Released | Install or run command | License | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes AI agents make when asked to speed code up, including cheating the measurement, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- AI makes writing an optimized version cheap. Proving it correct is now the larger cost.
- The simple, slow version should be kept as the reference that every fast version is compared with, on many inputs.
- Agents told to make a benchmark faster sometimes change the benchmark, special-case its input, cache the answer or skip work.
- The agent that writes the fast version shouldn't be able to change the reference, the tests or the timer.
- On published benchmarks of real repositories, AI agents still reach much less of the speedup than the expert's own change.
- Search that tries many versions and keeps the best, as in AlphaEvolve and its open copies, finds more than asking once, when a machine can score each version.
- Changing the algorithm or the data layout usually gains more than tuning instructions.
- Parallel code can pass its tests thousands of times and still hold a race, so a race detector or a tool that explores thread orderings must run as well.
- Heavily optimized code costs more to change later, so it should be small, separate and explained.
- Benchmarks run on a busy or shared machine can reward noise as if it were a speedup.

## Questions

### Priority

1. What AI agents can do today: current benchmarks for speeding up real code (such as SWE-Perf, SWE-fficiency, GSO and PIE, and any newer ones), the best published results, how they compare with expert changes, and which kinds of change they get right or wrong.
2. Search instead of one attempt: AlphaEvolve, OpenEvolve and similar tools, superoptimizers, and autotuners for settings and compiler flags. For each, what was measured, what it cost to run, its license, and whether one developer can use it on ordinary code today.
3. Proving it's still right: comparing with the simple version on random, recorded and worst-case inputs, properties that must hold, fuzzing, exact against close-enough results for floating point, checking on other processors, and formal equivalence checks a small team can really use. How many inputs, and which published failures each method would have caught.
4. Proving parallel code: ThreadSanitizer and each language's own detector, tools that explore thread orderings (loom and shuttle for Rust, Coyote for .NET, and equivalents for Go, Java, C and Python), stress tests and deterministic simulation. The current version and state of each, and what each can't find.
5. Stopping an agent from cheating: published cases of agents gaming a benchmark or a test, and the arrangement that prevents it. Cover hidden inputs, a reference and timer the agent can't write to, fresh processes, checking that the work was done, and review by another agent or a person.

### Standard

6. A working loop for one developer: pick the target from a profile, set the goal and a stopping rule, let agents try versions on separate copies, score them on a quiet machine, keep the winner with its numbers, and revert cheaply. Give published examples with cost, hours and gain.
7. When to stop: judging a gain against the added code, the upkeep and the risk, and evidence on what heavily tuned code costs to maintain.
8. Comparing benchmark runs in Node.js and on the JVM: the current harnesses (tinybench, mitata, Node's own if it has one, and JMH), how each compares two versions, and a sound statistical test for their output. Our benchmarking module has these two marked "not researched".
9. Guarding a gain afterward: catching slowdowns between releases on noisy machines, instruction counting against wall-clock time, current tools and their prices, and who looks at an alarm.
