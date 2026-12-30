---
name: performance
description: "Program speed and cost: slow code, start-up or web pages, memory, size, traffic, threads, async tasks, multicore, cache, benchmarks, AI-tuned code. Read it before making a thing faster or smaller, or for questions on it."
license: Apache-2.0
metadata:
  reviewed: "2026-12-28"
---

# Performance

**This page is an index. Before you answer, open the module file below that fits the request and read it** (`references/<module>.md` in this skill's folder, and each one the request spans): the module holds the facts, versions and checks an answer needs, and this page doesn't.

How to make a program faster, smaller or lighter on the PC it runs on, and to show that it still
gives the same answers. The `coding` skill has the code itself and services that are slow to
answer, the `data` skill has slow SQL and indexes, and the `testing` skill has property tests and
oracles.

## What applies to every module

1. **Find out where the time or memory goes before changing anything.** A guess at the slow part is
   often wrong, and a change there adds code for nothing.
2. **Write the goal first,** as a number a person would notice, on the slowest PC that has to run
   it. Stop when it's met.
3. **Keep the simple version** as the one that says what's right, and check the fast one against it.
4. **Take the cheap wins first:** less work, a better algorithm, no repeated work, data read in
   order. Then every core, then vector code or a graphics chip.
5. **Spend memory, cores and bandwidth only where a measurement shows it buys something.** The rest
   belongs to the other programs on the PC.
6. **Measure before and after the same way,** with the hardware, versions, input and number of runs
   written beside the result. A gain smaller than the noise isn't a gain: take the change out.
7. **A number holds for the system it was taken on.** Windows 11 and Linux start programs, scan
   files and schedule cores differently, and a company's PC runs more security software than a home
   one. Measure on each that matters, and say which one a figure is from.

## Modules

Read the module that fits the request, and each one a request spans. Each holds its rules,
mistakes, audit checks, reasons, dated facts and sources.

Then search [assets/related.md](assets/related.md) for that module's line. It names what to read
first, and what's usually needed with it: open those the request needs, not all of them.

| Module | Read it for |
|---|---|
| [`performance-and-concurrency`](references/performance-and-concurrency.md) | Slow code, and code that runs at once: reading a profile or flame graph, a job that slows as it goes, the wrong data structure, asyncio tasks that vanish, Go contexts and cancellation, a blocked event loop, races, free-threaded Python and the GIL |
| [`using-every-core`](references/using-every-core.md) | Heavy work on one core: whether to split it, chunks, how many workers, processes or threads per language, many copies of a tool at once, vector code, false sharing, graphics cards |
| [`one-core-speed`](references/one-core-speed.md) | More from one core: memory layout, compiler flags and profiles, vector code that runs on every PC, NumPy, Numba and Cython, and small graphics chips |
| [`benchmarking`](references/benchmarking.md) | Benchmarking code: harnesses, warm-up and sinks, how many runs, medians and significance tests, baselines, and catching regressions in CI on noisy runners |
| [`caching`](references/caching.md) | Adding or reviewing a cache: an owner, invalidation and a bound, TTLs with jitter, atomic loaders, stampedes, negative caching, keys, hit rates, and libraries per language |
| [`resource-budgets`](references/resource-budgets.md) | Too much memory, disk, network traffic or work while idle, or a slow start: setting limits, measuring memory on Windows and Linux, spending spare RAM, work lost when a long job dies, package size, idle use, size checks in CI |
| [`windows-program-cost`](references/windows-program-cost.md) | A Windows desktop program that starts slowly, idles busily or ships large: Defender, toolkits compared, helper programs that outlive yours (job objects), timers and wake-ups |
| [`web-speed`](references/web-speed.md) | A slow web page, or a server that sends too much: Core Web Vitals, long tables, turning on compression in FastAPI, nginx, IIS and others, polling or live updates, pages left open for weeks |
| [`optimizing-with-agents`](references/optimizing-with-agents.md) | Having AI agents make code faster or smaller: a frozen reference, a timer they can't touch, how they cheat, proving equal answers and parallel code, search tools, when to stop |
| [`proving-fast-code`](references/proving-fast-code.md) | Proof that a tuned version matches the simple one: provers and their limits, keeping a candidate from its judge, thread orderings, tuning settings, upkeep |

## When something here is wrong

If the person says advice here is wrong, out of date, failed or doesn't fit, answer their
problem first. Then say in one sentence whether the fault looks like this skill's, and why: a
fact past its check-by date, an example that fails, two rules that disagree, or a case the skill
doesn't cover. If the fault is elsewhere, such as their setup, say that instead.

When the fault is the skill's own, draft a full report they can paste as a new issue at
https://github.com/Samscreen/claude-code-skills/issues.
Give the skill and module, the plugin's version or the skill's date in its frontmatter, their
request word for word, the line of the skill that misled, what happened, what's right with its
source, and the fix you'd suggest. Leave out their private data, company detail and repository
names. File it only if they ask you to.
