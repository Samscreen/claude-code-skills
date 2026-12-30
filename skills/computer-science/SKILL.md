---
name: computer-science
description: "Computer science behind the code: algorithms, discrete math, parsers, proving programs right, operating systems, servers sharing work, computer hardware, firmware. Read it before designing or buying any, and for any question on them."
license: Apache-2.0
metadata:
  reviewed: "2026-12-29"
---

# Computer science

**This page is an index. Before you answer, open the module file below that fits the request and read it** (`references/<module>.md` in this skill's folder, and each one the request spans): the module holds the facts, versions and checks an answer needs, and this page doesn't.

What a program stands on, at about fifth-year level: the algorithm, the math, the language, the
operating system, the network between machines, and the hardware. Each module says which method
fits, where it stops, and what goes wrong with no error shown. Language style and web security
belong to `coding`, making existing code faster to `performance`, tables and SQL to `data`, layout
and APIs to `architecture`, and running servers and PCs to `operations`.

## What applies to every module

These summarize the modules; they hold the cases, the facts and the reasons, so read the one that
fits before answering.

1. **Ask for the size and the failure before the design:** how much data, how often, what may be
   lost, and what happens when a part of it stops halfway.
2. **The simplest thing that meets those numbers wins.** One program, one server, one database and a
   sorted list are answers, not beginnings.
3. **Name the guarantee exactly.** "Safe", "atomic", "consistent" and "exactly once" each mean
   several things. Say which, and who promises it.
4. **A timeout means you don't know.** The work may have been done. Design the retry first.
5. **Written isn't saved.** Data survives a power cut only after the right flush, on a drive that
   honors it.
6. **Test the edges before the average:** empty, one, equal, largest, out of order, twice.
7. **Say what a proof or a benchmark leaves out,** beside what it shows.
8. **Versions, limits and defaults change.** Give the version an answer holds for, and check the
   dated facts.

## What to know first

`discrete-mathematics` comes before `algorithms-and-data-structures` and `proving-programs-correct`.
`operating-systems` and `computer-hardware` come before `distributed-systems`. `electronics` in
`mechanical-and-electrical-engineering` comes before `digital-and-embedded-systems`. Open the
earlier one too when a request leans on it.

## Modules

Read the module that fits the request, and each one a request spans. Each holds its rules,
mistakes, audit checks, reasons, dated facts and sources.

Then search [assets/related.md](assets/related.md) for that module's line. It names what to read
first, and what's usually needed with it: open those the request needs, not all of them.

| Module | Read it for |
|---|---|
| [`operating-systems`](references/operating-systems.md) | How Windows and Linux behave where programs go wrong: files lost or empty after a power cut, locks that vanish, out-of-memory kills, page files, priorities, timers and sleep, signals, stuck processes, container limits, and reading a hang or crash |
| [`distributed-systems`](references/distributed-systems.md) | Several programs or servers sharing work or data: timeouts that may have worked, duplicate messages, exactly-once claims, outbox, sagas, queues, replication, failover, split brain, locks and leases, isolation and consistency names, retry storms, and when one server is enough |
| [`computer-hardware`](references/computer-hardware.md) | How computers are built, for buying and for programming: data sheets and benchmarks, memory channels, ECC, PCIe, GPUs, NPUs, SSD and hard drive traps, RAID rebuilds, Windows 11 needs and support dates, crashes from bad hardware, choosing a workstation, server or shop PC, bottleneck sums |
| [`digital-and-embedded-systems`](references/digital-and-embedded-systems.md) | Logic timing, clock crossings, FPGA or microcontroller or small computer, interrupts, volatile, DMA and cache, RTOS deadlines, watchdogs, flash and firmware updates, I2C, SPI, UART, RS-485, CAN FD, IO-Link faults, chip errata, EU cyber rules for devices, a small board on a machine |
| [`algorithms-and-data-structures`](references/algorithms-and-data-structures.md) | Which algorithm or structure fits, and what it costs: sorting, hashing, graphs, shortest paths, dynamic programming, files bigger than memory, Bloom filters and sketches, rounding and NaN in sorts, input made to be slow, and when a problem is too hard to solve exactly |
| [`discrete-mathematics`](references/discrete-mathematics.md) | Logic, counting and proof for programs: whether rules cover every case once, what "unless" means, NULL logic, equal and ordered done right, how many combinations, chance of an ID clash, repeating cycles, remainders, induction and invariants, recurrences, state machines |
| [`languages-and-parsers`](references/languages-and-parsers.md) | Reading or writing a small language, format, formula box or compiler: grammars, tokens, operator precedence, parser generators, error messages, regexes that hang, scope and types, interpreters, garbage collectors, undefined behavior, safe parsing, and whether to invent a language at all |
| [`proving-programs-correct`](references/proving-programs-correct.md) | Showing code or a design right, and what that's worth: types, property tests, model checkers (TLA+, Alloy, P), solvers (Z3), proof assistants (Lean, Rocq, Dafny), specifications that aren't empty, what a proof leaves out, current versions, and checking a proof an AI wrote |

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
