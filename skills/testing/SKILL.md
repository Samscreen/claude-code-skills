---
name: testing
description: "Tests: strategy, data, doubles, coverage, load tests, checks that can fail, oracles, screenshots, flaky and agent-written tests, hardware, tests a person runs. Read it before writing or fixing tests, if wrong output passes, or for questions on tests."
license: Apache-2.0
metadata:
  reviewed: "2026-12-28"
---

# Testing

**This page is an index. Before you answer, open the module file below that fits the request and read it** (`references/<module>.md` in this skill's folder, and each one the request spans): the module holds the facts, versions and checks an answer needs, and this page doesn't.

How to make a test, a CI gate or a grader worth trusting: one that can fail, checks against
something that didn't produce the output, and is scored by what it misses. It comes from audits
of repositories whose suites and acceptance runs were green while their output was wrong. CI
triggers, required checks and how long CI takes belong to `git-workflows`; the standard's
dimension 5 sets the rules for a repository's gates, and this skill says how to meet them. A GUI's
tests are `user-experience`.

## What applies to every module

These summarize the modules; each module holds the cases, the fixes and the reasons, so read
the one that fits before answering.

1. **A check you've only seen pass proves nothing yet.** See it fail on the defect it exists to
   catch before trusting its pass.
2. **"Couldn't check" is a failure,** never a pass: a missing input, an empty range or a tool
   that isn't there.
3. **Check output against something that didn't produce it,** and read that reference's own
   settings before trusting a match.
4. **Count what's wrong and reported as fine.** A pass rate hides the one result that matters.
5. **A failure that comes and goes is a defect,** in the test or the program, until shown
   otherwise. Never weaken, skip or re-run a test until it passes.
6. **Assert the invariant, not today's output.** A test that copies the current result checks
   only that nothing changed.
7. **A test you hand a person keeps everything in one folder,** `Downloads/output-<what it tests>`,
   such as `output-drive-speed`: the script or file you give them, its working files, logs and the
   results. Nothing goes into the home folder, the desktop or wherever the terminal happened to
   open. Make the folder in the first command, and run the rest from inside it:
   `~/Downloads/output-<test>` on Linux and macOS, `$HOME\Downloads\output-<test>` in PowerShell. A
   tool with its own default folder gets this one as an option. End by naming the one file to send
   back, and say the folder can then be deleted.
8. **A pass on one system says nothing about another.** Run on Windows and on Linux where the
   program is for both, and name in the result which ones ran.
9. **A fix looks for its relatives.** The test that fails without the fix guards one place. Name the
   mistake, search for it everywhere it could be, prove the search finds the first one in the old
   code, and say how many places it looked at (`bug-families`).

## Modules

Read the module that fits the request, and each one a request spans. Each holds its rules,
mistakes, audit checks, reasons, dated facts and sources.

Then search [assets/related.md](assets/related.md) for that module's line. It names what to read
first, and what's usually needed with it: open those the request needs, not all of them.

| Module | Read it for |
|---|---|
| [`test-gates`](references/test-gates.md) | Proving a test, CI gate, script, checker or eval grader can fail: the parent commit, a planted defect, a script that exits 0 on missing input, a grader that passes without the plugin, tests that pass locally and fail in CI, mutating the checker |
| [`test-oracles`](references/test-oracles.md) | What a result is checked against: golden files, independent references and their settings, recorded real samples, eval baselines with and without (every case scoring 1.0), LLM graders, and scoring by the worst case |
| [`flaky-tests`](references/flaky-tests.md) | A test that passes and fails on the same code, on re-run: finding the cause, races in the program, retries, quarantine with an owner and a deadline, keeping a fixed flake fixed. A test that times out because CI is slow is `git-workflows`' `ci-speed` |
| [`screenshot-tests`](references/screenshot-tests.md) | Tests that compare a picture of a screen with a saved one: Playwright's toHaveScreenshot, thresholds and maxDiffPixels, pictures that differ between a laptop and CI, clocks, fonts and animation, reviewing updated baselines, Chromatic, Percy or Argos, and Qt's grab |
| [`testing-patterns`](references/testing-patterns.md) | Writing a test suite: coverage targets and gates, test doubles and adapters, contract tests with Pact, runner settings that let an empty or skipped run pass, property-based and mutation tools, and each language's framework and version |
| [`agent-written-tests`](references/agent-written-tests.md) | Tests an AI coding agent writes, changes or runs: tests first and seen failing, the agent told not to touch them, test diffs reviewed as high risk, gaming by special-casing, holdout tests, a way for the agent to stop, and mutation-testing what it wrote |
| [`acceptance-runs`](references/acceptance-runs.md) | Unattended acceptance runs on real hardware: a health check before the run, a device lost mid-run, rig failures told from product failures, retries, run tiers, the evidence a run keeps; fault injection for disk, memory and network faults on Linux, Windows and macOS |
| [`test-strategy`](references/test-strategy.md) | Choosing what to test and how: the mix of unit, integration and end-to-end tests, test sizes, testing a command-line program, test data and factories, finding what no test covers, tests always skipped, and metamorphic and differential testing where no expected output exists |
| [`load-testing`](references/load-testing.md) | How many people a web tool can serve at once: people into requests a second, open and closed load, coordinated omission, a script that ramps up and stops at the limit, k6 and Locust, permission, sign-in rushes, what to fix when a server falls over |
| [`bug-families`](references/bug-families.md) | After a fix: where else the same mistake is, naming it, searching for its relatives, proving the search would have found the first one, whether to keep the search as a test, and when to change what allows the bug |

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
