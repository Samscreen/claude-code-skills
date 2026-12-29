# Proving programs correct

Read this for whether code or a design can be shown right, and what the showing is worth: choosing
between types, tests, model checking (TLA+, Alloy, P), solvers (Z3) and proof assistants (Lean,
Rocq, Dafny); writing a specification that isn't empty; what a proof leaves out; where each tool
stands now; and checking a proof or specification an AI wrote.

CBMC, Kani and CrossHair, with their commands and bounds, are `proving-fast-code`'s; what tests
compare against, `test-oracles`'s; property-based test tools, `testing-patterns`'s. It builds on
`discrete-mathematics` for quantifiers, induction and invariants, and on `distributed-systems` for
the designs most often model checked. The rules cover how a green check mark can mislead.

## Rules

1. **Write the question first, in one sentence,** such as "can two workers ever hold the lock at
   once?" Then take the cheapest tool below that answers it.
2. **Say what was proved, under what assumptions, up to what size, by which tool and version.**
   "It's verified" alone means nothing.
3. **A proof is about the specification,** and no tool knows whether it's the one you meant (fact
   `prf-statement`).

### The cheapest tool that answers it

| The question | Tool | A pass means | Stops when |
|---|---|---|---|
| Can this mix-up be written? | Types | None compiles without a cast | Values matter, not kinds |
| Does it hold on inputs like ours? | Property-based tests | None of the cases tried failed | Failures are rare |
| Does it hold on every small input? | All of them, or CBMC, Kani | True to that loop count | Sizes grow |
| Which input reaches this line? | KLEE; CrossHair only searches | KLEE: true of finished paths | Loops |
| Can it deadlock or lose data? | TLC, `quint verify`, `p check --mode pex` | If it ends, true of a model that size | `p check` alone tries one run |
| Can this structure exist? | Alloy | Found: yes. If not: none so small | You need big numbers |
| Is this formula always true? | A solver: Z3, cvc5 | True, if it says `unsat` to the opposite | It says `unknown` |
| Does this function meet its contract, at any size? | Dafny, Verus | True, given its assumptions | The proof needs hints you can't find |
| Is this theorem true, checked to the bottom? | Lean, Rocq | Follows from its axioms | Cost: weeks, not hours |

4. **For most teams the order is** types, then property tests, then a model of the one risky design.
### A specification that isn't empty

5. **Say what must stay the same as well as what must change.** "The result is sorted" is met by
   filling it with zeros. Add "and holds the same items, counted": the same set isn't enough, since
   1, 1, 2 could become 1, 2, 2.
6. **Attack the specification four ways:**
   - **Write the laziest wrong program:** return zero, or the input. It must fail.
   - **Break the right program** in one place. That must fail too.
   - **Show one real case that meets the preconditions.** If none exists, everything is true.
   - **Try known answers** by hand against it, good and bad.
7. **Prove that good things happen, not only that bad ones don't.** A lock nobody can take is
   perfectly safe.
8. **Know each tool's silent pass:**

| Tool | Passes for the wrong reason when | Look with |
|---|---|---|
| Any | The precondition can't be met | A reachable example |
| TLA+ | The start or a step is never enabled | `-coverage`, and a false invariant that must fail |
| Alloy | Overflow is hidden, as below | A `run` that must find an instance |
| Z3 | Code treats `unknown` as proved | Test for `unsat` by name |
| Dafny | Assumptions contradict (fact `prf-contradict`) | `--warn-contradictory-assumptions`, then `dafny audit` |
| Lean, Rocq | `sorry`, `Admitted`, axiom, skipped check | `lake check`; `Print Assumptions` |
| Bounded checkers | The bound cut the loop short | A deeper bound: 46 of 65 approved rewrites failed one (fact `pfc-shallow`) |

### Where the tool's mathematics isn't yours

9. **Division by zero has an answer.** Z3 lets it be anything (fact `prf-z3div`), so
   `y = 0 and x / y = 5` has a solution. On bits: all ones, but signed −5/0 = 1. Lean's library has
   1/0 = 0, and for natural numbers 0 − 1 = 0, so `(n − 1) + 1 = n` is false at 0.
10. **Use fixed-width bits for machine numbers.** In Z3, `x + 1 > x` is proved for whole numbers and
    fails for 32 bits at 2,147,483,647.
11. **Alloy's whole numbers run from −8 to 7,** and other things to three of each, by default. Its
    window also starts with *Prevent overflows* on (fact `prf-alloy-pref`), which skips every case
    that overflows and can hide a plainly false claim (fact `prf-alloy-hide`). Its library and
    command line start with it off, so they can disagree.
12. **A TLA+ system may stop forever unless you say otherwise** (fact `prf-stutter`). "Stuttering"
    in a failed check means missing fairness, or, with fairness, a real stop. Add weak
    fairness per process. Fairness on a crash or a user's click proves things that won't happen.

### What a proof leaves out

13. **List what's trusted:** the specification, the model's match to the code, the compiler, the
    hardware, the code around the edges and the checker. Researchers found 16 bugs in and around
    three verified systems (fact `prf-sixteen`).
14. **"Verified" belongs to one configuration.** seL4, a proved kernel, assumes its boot code (fact
    `prf-sel4-boot`), its assembly, its caches and well-behaved direct memory access. Its 64-bit Arm
    security proofs were finished in August 2026 (fact `prf-sel4-arm`). Running on several cores
    isn't proved, and its newer real-time scheduler is proved for RISC-V only (fact `prf-sel4-mcs`).

### Proofs and specifications an AI wrote

15. **Write the statement yourself, in a file the prover can't change.** Read every definition it
    uses: redefining a word changes a theorem without touching its text.
16. **Being accepted isn't being right.** In one 2026 study of contracts written by language models,
    24% of those accepted failed known cases; 42% passed all three checks (fact `prf-veruseval`).
17. **In Lean, run both commands** from 4.35. `lake check` tests default targets, failing any axiom
    past the standard three (fact `prf-lake`). `lake comparator` checks a solution against your own
    statement. `--paranoid` adds four other checkers. Their sandbox is Linux only: on Windows, use
    WSL 2 or a virtual machine.
18. **Search for the cheats by name:** `sorry`, `admit`, `axiom`, `native_decide`, `assume`,
    `{:axiom}`, `{:verify false}`, `external_body`, `set_option`, a new `instance` or notation.
    `native_decide` now adds an axiom with its own name, so a search for `Lean.ofReduceBool` misses
    it.
19. **Use two checkers, both kept current.** In July 2026 a fault in Lean's core let false be
    proved, even through its comparator (fact `prf-lean-hole`). Version 4.32.2 fixed it. Suspect the
    tool when the result is startling.

### Where the tools stand

All are free (fact `prf-versions`).

| Tool | Version | Know this |
|---|---|---|
| Lean | 4.37.1, 2026-12-17 | A release about monthly; pin it |
| Rocq | 9.3 | Coq's new name since 9.0 |
| Dafny, P | 4.11.0, 3.1.0 | |
| TLA+ tools | 1.7.4; "1.8.0" is rebuilt at every change (fact `prf-tla`) | Its Toolbox is unmaintained: use an editor extension |
| Alloy | 6.2.0 | Needs Java 17 |
| Z3 | 5.5.0 | Its notes list wrong answers fixed; cvc5 is a second opinion |

### Worked examples

Each was solved two ways. The numbers are made up.

- **How much is a clean test run worth?** A fault hits 1 input in 5,000. One run of 100 random cases
  finds it **2.0%** of the time, and a 95% chance takes **14,978** cases. After 100,000 clean ones,
  the rate is under **1 in 33,000** at 95%, for inputs like the generator's alone.
- **A lock that looks first, then takes.** A checker small enough to read finds the clash in 4
  steps:

```python
def explore(start, steps):  # every reachable state, with a shortest path to it
    paths, queue = {start: [start]}, [start]
    for state in queue:
        for following in steps(state):
            if following not in paths:
                paths[following] = [*paths[state], following]
                queue.append(following)
    return paths


def workers(atomic):
    def steps(state):  # (worker 0, worker 1, lock taken)
        *places, taken = state
        for me, place in enumerate(places):
            if place == "idle" and taken:
                continue
            if place == "idle":
                new = ("in", True) if atomic else ("saw free", taken)
            else:
                new = ("in", True) if place == "saw free" else ("idle", False)
            yield (*places[:me], new[0], *places[me + 1 :], new[1])

    return steps


start = ("idle", "idle", False)
broken = explore(start, workers(atomic=False))
clash = next(path for state, path in broken.items() if state[:2] == ("in", "in"))
assert len(clash) - 1 == 4

fixed = explore(start, workers(atomic=True))
assert not any(state[:2] == ("in", "in") for state in fixed)  # safe
assert len(fixed) == 3 and all(start in explore(s, workers(True)) for s in fixed)  # live
```

## Mistakes

- **Checking the model, then changing the code.** Trace real runs against the model, or say it's
  stale.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Claim | "Proved" with no statement, bound, assumptions or version | `GAP` | Rule 2 |
| Specification | No failing case shown, or a do-nothing program passes | `BLOCKER` | Rule 6 |
| AI proof | The prover could edit the statement, or axioms weren't listed | `BLOCKER` | Rules 15 and 17 |
| Solver | `unknown` or a timeout counted as a pass | `BLOCKER` | Rule 8 |
| Numbers | Whole-number proof of fixed-width code | `GAP` | Rule 10 |

## Why

### Attack the specification before the program

- **The advice:** spend the first hour trying to satisfy it wrongly.
- **The reason:** a tool finds errors in the program for you. Nothing finds them in the
  specification.
- **What others do, and why:** they stop at the green mark: it was hard to reach.
- **What it costs:** an hour, and sometimes a rewrite.
- **When to choose differently:** the specification is a simple program you already trust.

### Stay low on the ladder

- **The advice:** use the cheapest tool that answers the question.
- **The reason:** many designs modeled beat one function proved in the same time.
- **What others do, and why:** some prove all of a kernel or a cipher, since it's worth it there.
- **What it costs:** you get "none found", where a proof says "none".
- **When to choose differently:** a fault could hurt someone, or can't be patched. Then a standard
  and a qualified assessor say which method is allowed.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `prf-statement` | Proved, but is it what you meant? | [Lean manual](https://lean-lang.org/doc/reference/latest/ValidatingProofs/) | "Lean can establish that a statement has been proven, but not whether it is the intended statement." | 2026-12-29 | 2027-12-29 |
| `prf-contradict` | Dafny's warning | [Dafny manual](https://dafny.org/latest/DafnyRef/DafnyRef) | "any assertion that was proved through the use of contradictions between assumptions" | 2026-12-29 | 2027-12-29 |
| `prf-z3div` | Division by zero | [Z3 guide](https://microsoft.github.io/z3guide/docs/theories/Arithmetic/) | "division by zero is allowed, but the result is not specified" | 2026-12-29 | 2028-12-29 |
| `prf-alloy-pref` | On at first start | [Alloy 6.2.0 source](https://raw.githubusercontent.com/AlloyTools/org.alloytools.alloy/v6.2.0/org.alloytools.alloy.core/src/main/java/edu/mit/csail/sdg/alloy4/A4Preferences.java) | "new BooleanPref("NoOverflow", "Prevent overflows", true)" | 2026-12-29 | 2027-12-29 |
| `prf-alloy-hide` | What it hides | [Practical Alloy](https://practicalalloy.github.io/chapters/structural-topics/topics/integers/index.html) | "where any overflow occurs, which may give a false sense of security" | 2026-12-29 | 2027-12-29 |
| `prf-stutter` | A system may halt | [Learn TLA+](https://learntla.com/core/temporal-logic.html) | "If we do not explicitly say a system can’t crash, TLA+ will assume the system can crash at the worst possible time." | 2026-12-29 | 2028-12-29 |
| `prf-sixteen` | Bugs around proofs | [Fonseca and others, 2017](https://homes.cs.washington.edu/~pfonseca/papers/eurosys2017-dsbugs.pdf) | "we found a total of 16 bugs" | 2026-12-29 | 2028-12-29 |
| `prf-sel4-boot` | Start-up assumed | [seL4 assumptions](https://sel4.systems/Verification/assumptions.html) | "the kernel after it has been loaded correctly into memory and brought into a consistent, minimal initial state" | 2026-12-29 | 2027-12-29 |
| `prf-sel4-arm` | 64-bit Arm, August 2026 | [seL4 news](https://sel4.systems/news/) | "AArch64 enforces security isolation of the applications running on top" | 2026-12-29 | 2027-12-29 |
| `prf-sel4-mcs` | The newer scheduler | [seL4 roadmap](https://sel4.systems/roadmap.html) | "C verification completed for RISC-V, to complete for AArch64 Q3/27" | 2026-12-29 | 2027-09-29 |
| `prf-veruseval` | Accepted, not right | [VerusEval, 2026](https://arxiv.org/pdf/2610.26464) | "only 42.3% of the accepted artifacts complete all three semantic checks without a flag" | 2026-12-29 | 2027-12-29 |
| `prf-lake` | `lake check` | [Lean 4.35 notes](https://lean-lang.org/doc/reference/latest/releases/v4.35.0/) | "fails if anything uses an axiom other than the standard ones" | 2026-12-29 | 2027-12-29 |
| `prf-lean-hole` | False proved, July 2026 | [Lean 4.32.2 notes](https://lean-lang.org/doc/reference/latest/releases/v4.32.2/) | "The bug can be exploited even when using comparator." | 2026-12-29 | 2027-12-29 |
| `prf-versions` | Six tools | [Lean](https://lean-lang.org/doc/reference/latest/releases/), [Rocq](https://rocq-prover.org/releases), [Alloy](https://alloytools.org/), [Z3](https://pypi.org/pypi/z3-solver/json), [Dafny](https://api.nuget.org/v3-flatcontainer/dafny/index.json), [P](https://api.nuget.org/v3-flatcontainer/p/index.json) | "Lean 4.37.1" and "Rocq Prover 9.3.0" and "Alloy 6.2.0" and "5.5.0" and "4.11.0" and "3.1.0" | 2026-12-29 | 2027-03-29 |
| `prf-tla` | The rolling 1.8.0 | [TLA+ README](https://raw.githubusercontent.com/tlaplus/tlaplus/master/README.md) | "every commit to the master branch is built & uploaded to the" | 2026-12-29 | 2027-06-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| Tool manuals and release notes, in the table | Behavior and versions | Apache-2.0, MIT and their projects' own; short quotes |
| seL4's pages and papers, in the table | What proofs leave out | Short quotes |

The Z3 results were run here, in 5.5.0, and the lock in Python. No Lean, Dafny, Alloy or
TLA+ was run: their behavior is from their documents. KLEE, `external_body` and `admit` are from
memory. No academic or licensed expert in the field has reviewed this.
