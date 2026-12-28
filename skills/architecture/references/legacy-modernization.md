# Legacy modernization

Read this for taking over old code nobody understands, writing tests around it before a change,
deciding whether to retire, keep, wrap, upgrade or rewrite it, moving off it a piece at a time
(the strangler fig), running old and new side by side, cutting over and rolling back, and judging
a tool or a model that translates old code.

What a legacy language does and which versions have support is `coding`'s `legacy-languages`.
Refactoring steps, expand and contract, and choosing services or a monolith are
`architecture-and-design`. Kinds of oracle and differential tests in depth are `testing`'s
`test-oracles` and `test-strategy`; moving a schema is `data`'s. An old spreadsheet turned into a
small tool is `from-request-to-tool`'s.

## Rules

1. **Ask what the old system is for, and whether anyone still needs it,** before how to replace
   it. A screen, report or job nobody uses is deleted, not ported.
2. **Learn it from what runs:** source, build, schedule, logs, data and users, in that order of
   trust. Comments and documents describe what somebody once meant.
3. **Pin what it does today before changing it,** with characterization tests (fact
   `lm-characterization`). A wrong result is pinned too, then changed on its own, by decision.
4. **Replace a piece at a time, each one released and used,** rather than all at once (fact
   `lm-strangler`).
5. **One change of kind at a time.** Move the platform, the language, the data model and the
   behavior in separate steps, so that a difference has one cause.
6. **Run old and new on the same input and compare,** and let the old answer win until the
   differences are explained (fact `lm-scientist`).
7. **Every step can be undone, and the way back is rehearsed.** Say what makes you go back, who
   decides, and until when it's possible.
8. **Finish: turn the old part off, and delete it.** A move that stops at 80% leaves two systems.
9. **Generated translations are drafts.** They pass the same tests and comparisons as a person's
   (facts `lm-llm-cobol`, `lm-judge`).

### Choosing what to do

| Choice | When | Watch for |
|---|---|---|
| Retire | Nobody uses it, or another system does the job | Yearly jobs, and records the law makes you keep |
| Keep, isolated | It works, changes rarely, and few can reach it | An owner and a review date, in writing |
| Wrap | Its logic is sound and its interface is the trouble | The layer needs an owner too |
| Upgrade in place | The maker has a supported path, and tests exist | Breaking changes per version: go one at a time |
| Replace piece by piece | It's large, in use, and calls to it can be routed | Data owned by two systems |
| Rewrite at once | It's small, and its behavior is known in full (fact `lm-strangler-limits`) | Rules found after the switch |

### Reading a system nobody knows

1. **Build it and run it** from what's in the repository. What's missing is the first finding.
2. **List what goes in and out:** files, tables, screens, reports, schedules, other programs.
3. **Follow one real transaction from end to end,** then the odd ones: month end, a refund, a
   leap year.
4. **Find the seams,** places where behavior can change without an edit there (fact `lm-seam`): a
   call through an interface, a linked library, a file one program writes and another reads.
5. **Write down each rule you find, with the line that proves it,** and ask the people who use it
   which are wanted.
6. **Ask a model for a map, not for the truth.** Check each claim against the line it names.

### Characterization tests

Call the code, assert something false, read the real answer from the failure, and make that the
assertion. For a report or a file, store the whole output as an approved snapshot:

```python
from pathlib import Path


def check_approved(name: str, actual: str, folder: Path) -> None:
    """Fail when output differs from the approved file, and keep the new one beside it."""
    approved = folder / f"{name}.approved.txt"
    expected = approved.read_text(encoding="utf-8") if approved.exists() else None
    if actual != expected:
        received = folder / f"{name}.received.txt"
        received.write_text(actual, encoding="utf-8")
        raise AssertionError(f"compare {received} with {approved}, then approve or fix")
```

- **Fix the clock, the random seed, the locale and the row order first,** or each run differs.
- **Choose inputs from real use,** with personal data removed, plus the edges: empty, zero,
  negative, the largest, a bad record.
- **Break the code once to see a test fail.** A snapshot approved unread pins nothing.
- **Libraries:** ApprovalTests and Verify (facts `lm-approvaltests`, `lm-verify`). Verify asks
  organizations with revenue for a fee.

### Moving a piece at a time

- **Strangler fig:** a facade takes each call and sends it to the old part or the new (fact
  `lm-strangler`). It needs calls that can be intercepted (fact `lm-strangler-limits`).
- **Branch by abstraction:** inside one program, put an interface over the part, move callers to
  it, then swap what's behind it (fact `lm-branch-abstraction`).
- **Anti-corruption layer:** translate between the old model and the new at one place, so the old
  names don't spread. It adds latency (fact `lm-acl`).
- **Data:** one system owns each field at any moment. Name the owner, copy one way, and compare
  counts and totals daily. Two-way sync is the last choice.
- **First piece:** small, really used, with few ties. It proves the route, not the design.

### Comparing old and new

Send the same input to both, return the old answer, and record differences. GitHub's Scientist
does this in Ruby (fact `lm-scientist`). Only compare calls that write nothing: a second order or
email is real. Normalize what may differ, such as time stamps, and list each accepted difference
with its reason. Agree beforehand how long, and through which events (a month end, a year end),
the results must match.

### Cutting over

Rehearse on a copy, and time it. Keep the old system able to take over, and know what happens to
records entered in the new one if you go back. TSB moved its customers in 2018; the data arrived
and the new platform failed at once, ending in fines of £48.65 million (fact `lm-tsb`).

### Tools and models

- **.NET:** Microsoft deprecated the Upgrade Assistant for a Copilot agent that works with every
  Copilot tier (facts `lm-upgrade-assistant`, `lm-copilot-tiers`). For ASP.NET, incremental
  migration is the documented path for large sites (fact `lm-aspnet`). App domains, Remoting and
  code access security have no successor (fact `lm-net-unavailable`): find them before estimating.
- **COBOL to Java:** in one study of 326 small programs, a rule-based translator passed 86.4% of
  tests, and a small general model 22.4%, though 89% of its output compiled (fact
  `lm-llm-cobol`).
- **A model judging a translation isn't an oracle.** In IBM's own example, it called a
  translation with three planted faults mostly right (fact `lm-judge`). Compile, run, compare.
- **jQuery:** go to 3.x with jQuery Migrate, then 4.x (fact `lm-jquery-migrate`).

## Mistakes

- **Starting with the new architecture.** Start with what the old system does and who needs it.
- **"It's a mess, rewrite it."** The mess holds years of fixes that nobody wrote down.
- **Fixing bugs during a port.** Then no difference can be read. List them, and fix them after.
- **Tests written from the new code.** They prove it agrees with itself. Take expected results
  from the old system.
- **"It compiles" or "the tests the model wrote pass" as proof.**
- **A freeze on the old system for a year.** The business won't wait. Move smaller pieces.
- **Copying the old tables and screens one for one,** with every limit they had.
- **Leaving the facade, the flags and the old code for good.** Put the removal in the plan.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Changed with no pinned behavior | A port or fix with no test from the old output | `BLOCKER` | Characterization tests first (rule 3) |
| No way back | No rollback steps, or steps never rehearsed | `BLOCKER` before a cutover | Rehearse, with a named decider (rule 7) |
| Two owners of one field | Old and new both write it | `BLOCKER` | One owner, one-way copy |
| Translated code merged on trust | No comparison with the old program | `BLOCKER` | Run both on the same input (rule 6) |
| Several kinds of change at once | Platform, language and behavior in one step | `DRIFT` | Split them (rule 5) |
| A stalled move | Old and new paths live, no commits to the move, no end date | `DRIFT` | Finish it or roll it back (rule 8) |
| Rules found, not recorded | Magic numbers and special cases with no note | `GAP` | A list of rules, each with its line |
| Unused parts ported | No usage evidence for a screen or a job | `OVER` | Measure use, then retire (rule 1) |

## Why

### A piece at a time

- **The reason:** Fowler has seen replacements at one go "go down in flames most of the time",
  while users keep needing changes (fact `lm-strangler`). Small steps put value and mistakes in
  view early.
- **What others do:** Microsoft documents the pattern for Azure and ASP.NET (facts
  `lm-strangler-limits`, `lm-aspnet`). Spolsky calls the rewrite from scratch the "single worst
  strategic mistake" (fact `lm-spolsky`). That's an essay, not a study.
- **What it costs:** a facade and two systems to run for a time, and scaffolding thrown away.
- **When to choose differently:** a small system whose whole replacement is simple, or one whose
  calls can't be intercepted (fact `lm-strangler-limits`).

### Pin behavior first

- **The reason:** other programs depend on what it does, not on what it should do. Feathers: such
  a test documents "actual behavior" (fact `lm-characterization`).
- **What it costs:** days with no visible result, and tests that hold bugs in place for a while.
- **When to choose differently:** the piece is being retired, or a specification people really
  use can be the oracle.

### Compare in production

- **The reason:** real input holds cases nobody thinks of, and a judge that only reads code
  misses faults (fact `lm-judge`).
- **What it costs:** double the load, and work to explain each difference.
- **When to choose differently:** calls that write, or a batch job: replay recorded input offline.

## Facts

Each named elsewhere in this module by its ID. Checked 2026-12-24.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `lm-strangler` | Fowler: replace gradually; one-go replacements mostly fail | [Strangler fig](https://martinfowler.com/bliki/StranglerFigApplication.html) | "gradual approach to legacy modernization" and "flames most of the time" | 2026-12-24 | 2027-12-24 |
| `lm-strangler-limits` | When the pattern doesn't fit | [Azure](https://learn.microsoft.com/en-us/azure/architecture/patterns/strangler-fig) | "Requests to the back-end system can't be intercepted." and "You migrate a small system and replacing the whole system is simple." | 2026-12-24 | 2027-12-24 |
| `lm-branch-abstraction` | Branch by abstraction | [Fowler](https://martinfowler.com/bliki/BranchByAbstraction.html) | "for making a large-scale change to a software system in gradual way" | 2026-12-24 | 2027-12-24 |
| `lm-seam` | Feathers' seam | [Fowler](https://martinfowler.com/bliki/LegacySeam.html) | "a seam is a place where you can alter behavior in your program without editing in that place" | 2026-12-24 | 2027-12-24 |
| `lm-characterization` | What a characterization test is for | [Feathers](https://michaelfeathers.silvrback.com/characterization-testing) | "document your system's actual behavior, not check for the behavior you wish your system had" | 2026-12-24 | 2027-12-24 |
| `lm-acl` | The layer's cost | [Azure](https://learn.microsoft.com/en-us/azure/architecture/patterns/anti-corruption-layer) | "The anti-corruption layer adds latency to calls between the two systems." | 2026-12-24 | 2027-12-24 |
| `lm-scientist` | Scientist runs both and returns the old result | [README](https://raw.githubusercontent.com/github/scientist/main/README.md) | "will always return whatever the `use` block returns" | 2026-12-24 | 2027-06-24 |
| `lm-approvaltests` | approvaltests for Python, 21.1.3, needs Python 3.11 | [PyPI](https://pypi.org/pypi/approvaltests/json) | "\"version\":\"21.1.3\"" and "\"requires_python\":\">=3.11\"" | 2026-12-24 | 2027-03-24 |
| `lm-verify` | Verify for .NET, 33.9.4: a fee for versions after 2026-09-01 | [README](https://raw.githubusercontent.com/VerifyTests/Verify/main/readme.md), [NuGet](https://api.nuget.org/v3-flatcontainer/verify/index.json) | "fee for organizations that generate revenue, and for government agencies" and "33.9.4" | 2026-12-24 | 2027-03-24 |
| `lm-tsb` | TSB's 2018 migration | [FCA](https://www.fca.org.uk/news/press-releases/tsb-fined-48m-operational-resilience-failings) | "fined £48.65m" and "While the data itself migrated successfully, the platform immediately experienced technical failures." | 2026-12-24 | 2027-12-24 |
| `lm-upgrade-assistant` | Upgrade Assistant is deprecated | [Microsoft](https://learn.microsoft.com/en-us/dotnet/core/porting/upgrade-assistant-overview) | ".NET Upgrade Assistant is officially deprecated." | 2026-12-24 | 2027-06-24 |
| `lm-copilot-tiers` | The Copilot agent works on the free tier | [FAQ](https://learn.microsoft.com/en-us/dotnet/core/porting/github-copilot-app-modernization/faq) | "The agent works with all Copilot subscription tiers, including the free tier." | 2026-12-24 | 2027-03-24 |
| `lm-aspnet` | ASP.NET's incremental path | [Microsoft](https://learn.microsoft.com/en-us/aspnet/core/migration/fx-to-core/) | "Incremental migration is an implementation of the Strangler Fig pattern. It's best for larger projects" | 2026-12-24 | 2027-06-24 |
| `lm-net-unavailable` | What .NET dropped | [Microsoft](https://learn.microsoft.com/en-us/dotnet/core/porting/net-framework-tech-unavailable) | "such as app domains, remoting, and code access security (CAS)" | 2026-12-24 | 2027-06-24 |
| `lm-llm-cobol` | 326 programs, three translators, test pass rates | [UCL, PDF](https://discovery.ucl.ac.uk/id/eprint/10231229/1/main.pdf) | "best approached as a hybrid pipeline" | 2026-12-24 | 2027-12-24 |
| `lm-judge` | IBM: a model judge missed two of three planted faults | [arXiv 2507.23356, PDF](https://arxiv.org/pdf/2507.23356) | "did not detect the first and third injected faults" | 2026-12-24 | 2027-12-24 |
| `lm-jquery-migrate` | jQuery 4 comes after 3 | [jQuery Migrate](https://raw.githubusercontent.com/jquery/jquery-migrate/main/README.md) | "To upgrade to jQuery 4.x, you first need version 3.x." | 2026-12-24 | 2027-12-24 |
| `lm-spolsky` | Spolsky on rewriting from scratch | [Essay, 2000](https://www.joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i/) | "single worst strategic mistake that any software company can make" | 2026-12-24 | 2027-12-24 |

## Sources

| Source | Used for | License |
|---|---|---|
| Fowler, Feathers, Spolsky, linked in Facts | Patterns, seams, characterization tests | Authors' copyright: short quotes, our own words |
| Microsoft Learn | Azure patterns, .NET and ASP.NET moves | CC BY 4.0: quoted with attribution |
| Scientist, Verify, ApprovalTests, jQuery Migrate | What each does | MIT; MIT-style with a fee; Apache-2.0; MIT |
| UCL and IBM papers; FCA | Translation results; TSB | Authors' licenses; Crown terms: short quotes |
| This repository's practice | Rules 1, 2, 5, 7 and 8; data ownership | Our own words |
