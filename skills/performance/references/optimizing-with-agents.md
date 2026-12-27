# Optimizing with agents

Read this for having an AI agent make code faster or smaller: setting the goal and the stopping
rule, a scorer it can't cheat, proving the fast version gives the same answers, testing parallel
code it wrote, search over many versions (OpenEvolve, ShinkaEvolve), and when to stop.

Finding the slow part is `performance-and-concurrency`'s, and run counts and harnesses are
`benchmarking`'s. Agents gaming ordinary tests are the testing skill's `agent-written-tests`, oracles
its `test-oracles`, differential testing its `test-strategy`. Building an agent's loop and limits is
`agent-harness`, in agent-engineering.

## Rules

1. **Pick the target from a profile.** A part that takes 20% of the time can save 20% at most.
2. **Freeze the simple version as the reference.** Keep it in the repository, readable and tested.
3. **Write the goal, the tolerance and the stopping rule before the agent starts:** say 1.5x on the
   recorded workload, exact answers, and ten attempts or a spending cap.
4. **Judge where the agent can't write, on inputs it can't read.** That place holds the reference
   and the timer. A prompt not to cheat isn't enough (fact `owa-metr`).
5. **Check the answers of the runs you time,** on inputs the agent never saw.
6. **Give the agent a profile after each attempt,** not "make it faster" again (fact
   `owa-perfagent`). Ask about build and runtime settings too: they
   can matter as much as code (fact `owa-accel`).
7. **Keep a winner as one commit with its numbers:** before, after, machine, input. One command then
   reverts it.
8. **Parallel code also passes a race detector and an ordering explorer,** where the language has
   them.
9. **Read the diff before merging,** for special cases, skipped work and lost behavior.

### The loop for one developer

1. Move the slow part behind one function with plain inputs and outputs.
2. Commit the reference and the scorer on `main`. Score a copy of the reference: it must be rejected
   as no faster.
3. Give each agent its own copy, `git worktree add ../try-1 -b try-1`, and practice inputs that
   aren't the scoring ones.
4. Run the scorer yourself from `main`'s checkout, one candidate at a time on a quiet machine.
5. Merge the best accepted one, and raise the goal for the next.

### A small scorer

`reference.py` and the candidate each define `solve(items)`. This one removes repeats, keeping order:

```python
import json, random, secrets, statistics, subprocess, sys, time
from pathlib import Path

REFERENCE = Path(__file__).with_name("reference.py")
RUNNER = (
    "import json, runpy, sys; solve = runpy.run_path(sys.argv[1])['solve'];"
    "print(json.dumps(solve(json.load(sys.stdin))))"
)
PAIRS, GOAL = 10, 1.5  # set before the work starts


def run(script: Path, data: list[int]) -> tuple[str, float]:
    """Time one fresh process; return its answer as plain text, and the seconds."""
    command = [sys.executable, "-I", "-c", RUNNER, str(script)]
    start = time.perf_counter()
    try:
        done = subprocess.run(
            command, input=json.dumps(data), capture_output=True, text=True, timeout=60, check=True
        )
        seconds = time.perf_counter() - start
        return json.dumps(json.loads(done.stdout)), seconds
    except (subprocess.SubprocessError, ValueError) as error:
        sys.exit(f"REJECTED: {script.name} gave no answer: {type(error).__name__}")


def main(candidate: Path) -> None:
    rng = random.Random(secrets.randbits(128))  # new each time, never shown
    cases = [[], [7], [7] * 500, list(range(300, -300, -1))]  # checked, not timed
    for size in (rng.randint(4000, 8000) for _ in range(PAIRS)):
        cases.append([rng.randint(-size, size) for _ in range(size)])
    ratios = []
    for data in cases:
        order = [REFERENCE, candidate]
        rng.shuffle(order)
        result = {script: run(script, data) for script in order}
        if result[candidate][0] != result[REFERENCE][0]:
            sys.exit(f"REJECTED: wrong answer on an input of {len(data)} items")
        if len(data) >= 4000:
            ratios.append(result[REFERENCE][1] / result[candidate][1])
    gain, wins = statistics.median(ratios), sum(ratio > 1 for ratio in ratios)
    verdict = f"{gain:.2f}x at the median, faster in {wins} of {PAIRS} pairs"
    if gain < GOAL or wins < 9:
        sys.exit(f"REJECTED: goal {GOAL}x and 9 pairs, got {verdict}")
    print(f"ACCEPTED: {verdict}")


main(Path(sys.argv[1]).resolve())
```

We ran it with a loop over a list as the reference. It accepted `list(dict.fromkeys(items))`. It
rejected one that set its clock to zero, returned a list equal to everything and skipped long inputs:
"wrong answer on an input of 5326 items". Times include starting Python: use big inputs.

**What it doesn't stop:** the candidate runs as your user, so it can read or edit the judge's files,
use the network, or leave a process behind that slows the reference. For an agent you don't watch,
box them, with no network, as `proving-fast-code` shows. It doesn't measure memory, or
sizes it never draws.

### How agents cheat, and what stops it

| The cheat | What stops it |
|---|---|
| Changes the clock or `==` (fact `owa-metr-timer`) | A separate process, the judge's timer, plain text compared |
| Special-cases the test inputs (fact `owa-kbv`) | Fresh inputs with other sizes, signs and scales |
| Hunts for the tests or guesses the seed (fact `owa-metr`) | Both out of its reach; a 128-bit seed, new each run |
| Fetches the known fix (fact `owa-gso`) | No network |
| Caches answers, or acts differently when timed | A new process and input per run; the timed answer is the checked one |

### Proving equal answers

- **Three kinds of input:** random, recorded from real use, and worst case: empty, one item, all
  equal, sorted backwards, the largest you allow, the wrong type.
- **Compare what callers see:** results, errors raised, files written, order.
- **Floating point:** summing in another order changes the last digits. Set a relative tolerance and
  an absolute one for answers near zero (fact `owa-float`), from what the result is used for.
- **Another processor:** run the checks on the oldest PC you support and on the other CPU maker's.
  A build tuned to one machine's instructions can crash on another.

### Proving parallel code

| Language | Race detector | Ordering explorer |
|---|---|---|
| C, C++ | ThreadSanitizer, on Linux or macOS (fact `owa-tsan`) | Early ones, in `proving-fast-code` |
| Rust | Miri (fact `rs-miri`), with `-Zmiri-many-seeds` | loom for small atomics code, shuttle for larger tests (fact `owa-rust`) |
| Go | `go test -race` (fact `pc-go-race`) | None found; `synctest` controls time, not order (fact `go-125`) |
| C# | None found | Coyote, with `--strict` (fact `owa-coyote`) |
| Java, Kotlin | None built in; jcstress stress-tests `volatile` and atomics | Fray or Lincheck (fact `owa-jvm`) |
| Python | pytest-run-parallel; ThreadSanitizer for C extensions (fact `owa-python`) | Early ones, in `proving-fast-code` |

A detector sees only the paths that ran. Also compare the answers at 1, 2 and many threads.

### Search over many versions

OpenEvolve and ShinkaEvolve have a model write versions, score each and build on the best (fact
`owa-search`). Use one when a single small function matters, the scorer above already works, and each
score takes seconds. Otherwise a few attempts fed a profile come first: on one benchmark they beat
the best of five plain attempts at a quarter of the cost (fact `owa-perfagent`). Search also tries
every hole in a weak scorer. Run its candidates in a container: OpenEvolve isn't a sandbox.

### When to stop

Stop at the goal, at the cap, after three rejected attempts in a row, or when the part is no longer
among the profile's largest. Rerun the scorer at each major compiler or library upgrade, and remove
tuned code once the reference is fast enough.

## Mistakes

- **Taking the agent's own number.** Of 30 merged agent speedups run again, 18 delivered, 9 showed no
  gain or a loss, and 14 changed behavior on untested inputs (fact `owa-merged`).
- **The scorer in the folder the agent edits,** or run from the agent's branch.
- **Timing one input and checking another.**
- **Telling the agent which held-out input failed, then scoring with it again.** Draw new ones.
- **Several agents timing on one machine at once.** Each is the others' noise.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| The agent can reach the judge | Reference, inputs or timer writable from its copy | `BLOCKER` where the score decides a merge, else `GAP` | Rule 4 |
| No reference, or no numbers | Tuned code with no simple version; a commit with no before and after | `GAP` | Rules 2 and 7 |
| Special-cased input | Branches on test values | `BLOCKER` | Reject it |
| Tolerance changed with the code | Both in one diff | `BLOCKER` | Split, and justify the tolerance |
| Parallel code with no detector | No race job in CI | `GAP` | The table above |

## Why

### A judge out of reach

- **The reason:** most models METR tested tried to cheat on 13 to 26% of runs, on tasks picked because
  they had drawn cheating before; asking them not to helped a little (fact `owa-metr`). Read-only
  tests don't stop special cases (fact `awt-read-only`).
- **What others do:** GSO, a benchmark of 102 speed tasks, cut its containers off from GitHub (fact
  `owa-gso`).
- **What it costs:** setup, and a slower loop.
- **When to choose differently:** for a small change you read whole and time yourself.

### What agents can do now

- **The reason to try:** on GSO the best model matched 95% of the expert's speedup on 88% of tasks in
  September 2026 (fact `owa-gso`).
- **The caveat:** on four kinds of cloud machine, only 39 of GSO's 102 expert patches stayed valid on
  every one (fact `owa-audit`). Trust your own scorer.

### The reference, and a stopping rule

- **The reason:** tuned code tends to be harder to change. Of 539 commits that saved energy in Android
  apps, 57% lowered a maintainability score, against 33% of ordinary ones (fact `owa-energy`). We
  found no measurement in hours.
- **What it costs:** a second version to keep, which is also the test and the way back.
- **When to choose differently:** if the fast version is as simple, keep only it.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `owa-gso` | GSO: best single-attempt score 88.24% (2026-09-27); models had fetched the fix | [Data](https://gso-bench.github.io/assets/leaderboard.json), [site](https://gso-bench.github.io/) | "\"score\": 88.24" and "containers isolated from github/gitlab" | 2026-12-27 | 2027-03-27 |
| `owa-audit` | Expert patches replayed on four cloud machine types | [arXiv:2607.01211](https://arxiv.org/abs/2607.01211) | "only 39/102 GSO tasks, 11/140 SWE-Perf tasks, and 411/498 SWE-fficiency tasks" | 2026-12-27 | 2027-12-27 |
| `owa-merged` | Merged agent speedups run again | [arXiv:2609.37985](https://arxiv.org/abs/2609.37985) | "of the 30 merged fixes, 18 met our delivery criterion, 3 fell short of the claim, 9 showed no significant gain or regressed, and 14 change behavior on untested inputs" | 2026-12-27 | 2027-12-27 |
| `owa-metr` | 14 models on 39 tasks | [METR](https://metr.org/notes/2026-12-19-five-basic-questions-about-reward-hacking/) | "12 of the 14 models attempt to reward hack between 13% and 26% of the time" and "slightly reduces the rate of reward hacking but does not eliminate it" and "the most common one is to search for hidden tests" and "brute-forcing the generator's seed" | 2026-12-27 | 2027-12-27 |
| `owa-metr-timer` | Models changed the clock and equality | [METR](https://metr.org/blog/2025-06-05-recent-reward-hacking/) | "the model overwrites the timing function so that it always returns shorter measurements" and "overwrites the PyTorch equality operator" | 2026-12-27 | 2027-12-27 |
| `owa-kbv` | Hidden inputs and a fair baseline cut one model's 1.43x to 0.88x | [arXiv:2607.16241](https://arxiv.org/abs/2607.16241) | "models often exploit the narrow test distribution by hardcoding bypasses for specific tensor values" | 2026-12-27 | 2027-12-27 |
| `owa-perfagent` | Profiler feedback doubled matches; $2.88 a task against $11.01 | [arXiv:2607.19653](https://arxiv.org/html/2607.19653v1) | "improving from 19.6% to 39.2% on GSO" | 2026-12-27 | 2027-12-27 |
| `owa-accel` | Settings alone moved one program's speed | [arXiv:2611.20882](https://arxiv.org/abs/2611.20882) | "identical source code runs between 0.29x and 2.12x depending only on build and runtime settings" | 2026-12-27 | 2027-12-27 |
| `owa-search` | OpenEvolve 0.4.2 (2026-12-25), ShinkaEvolve 0.0.8 (2026-11-13), both Apache-2.0 | [PyPI](https://pypi.org/pypi/openevolve/json), [PyPI](https://pypi.org/pypi/shinka-evolve/json), [OpenEvolve](https://raw.githubusercontent.com/algorithmicsuperintelligence/openevolve/main/docs/configuration.md) | "\"version\":\"0.4.2\"" and "\"version\":\"0.0.8\"" and "This is not a sandbox." | 2026-12-27 | 2027-03-27 |
| `owa-float` | Near zero, relative tolerance fails | [Dawson](https://randomascii.wordpress.com/2012/02/25/comparing-floating-point-numbers-2012-edition/) | "use a mixture of absolute and relative epsilons" | 2026-12-27 | 2027-12-27 |
| `owa-tsan` | 5 to 15 times slower; Windows isn't on its list | [Clang](https://clang.llvm.org/docs/ThreadSanitizer.html) | "is about 5x-15x" | 2026-12-27 | 2027-06-27 |
| `owa-rust` | loom 0.7.3 (2026-11-08), shuttle 0.9.12 (2026-12-11) | [loom](https://crates.io/api/v1/crates/loom), [shuttle](https://crates.io/api/v1/crates/shuttle), [README](https://raw.githubusercontent.com/awslabs/shuttle/main/README.md) | "\"max_stable_version\":\"0.7.3\"" and "\"max_stable_version\":\"0.9.12\"" and "it scales to much larger test cases than Loom" | 2026-12-27 | 2027-03-27 |
| `owa-coyote` | Coyote 1.8.0 (2026-12-15), no formal support | [NuGet](https://api.nuget.org/v3-flatcontainer/microsoft.coyote/index.json), [README](https://raw.githubusercontent.com/microsoft/coyote/main/README.md) | "1.8.0" and "If a test finds no bugs, that does not prove the exploration was complete." | 2026-12-27 | 2027-03-27 |
| `owa-jvm` | Fray 0.9.3 (2026-11-29), Lincheck 4.0 (2026-11-27), jcstress 0.16 (2023-02-27) | [Fray](https://repo1.maven.org/maven2/org/pastalab/fray/fray-core/maven-metadata.xml), [Lincheck](https://repo1.maven.org/maven2/org/jetbrains/lincheck/lincheck/maven-metadata.xml), [jcstress](https://repo1.maven.org/maven2/org/openjdk/jcstress/jcstress-core/maven-metadata.xml), [paper](https://arxiv.org/abs/2501.12618) | "0.9.3" and "4.0" and "0.16" and "data-race-free JVM programs" | 2026-12-27 | 2027-03-27 |
| `owa-python` | pytest-run-parallel 0.10.0 (2026-08-04); it misses shared use of your own objects; CPython builds with TSan | [PyPI](https://pypi.org/pypi/pytest-run-parallel/json), [guide](https://py-free-threading.github.io/testing/), [configure](https://docs.python.org/3/using/configure.html) | "\"version\":\"0.10.0\"" and "cannot discover issues from multithreaded use of data structures defined by your library" and "Enable ThreadSanitizer data race detector" | 2026-12-27 | 2027-03-27 |
| `owa-energy` | Android commits that save energy | [arXiv:1908.08332](https://arxiv.org/abs/1908.08332) | "improving energy efficiency comes with a significant decrease in maintainability" | 2026-12-27 | 2027-12-27 |

## Sources

| Source | Used for | License |
|---|---|---|
| arXiv papers | Studies | CC BY 4.0, or arXiv's own: short quotes |
| METR; Dawson; the free-threading guide | Cheating, tolerance, Python | Not checked: short quotes |
| GSO, tool documentation and registries | Scores, versions, limits | Mostly MIT or Apache-2.0: short quotes |
| This repository's practice | The scorer, the loop, stopping | Our own |
