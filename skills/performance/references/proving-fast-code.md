# Proving fast code

Read this for showing that a tuned function gives the same answers as the simple one: trying every
input, random tests, proof tools (CBMC, Kani, CrossHair) and what their bound leaves out; for
keeping a candidate away from the files that judge it; for tools that try thread orderings; for
letting a tool search settings; and for what tuned code costs later.

The scorer, how agents cheat, numeric tolerance and race detectors per language are
`optimizing-with-agents`'; run counts are `benchmarking`'s. The testing skill has oracles in
`test-oracles` and comparing implementations in `test-strategy`.

## Rules

1. **Keep the simple version,** readable and tested. It says what's right.
2. **Try every input if there are 4 billion or fewer.** It checks the compiled program itself and
   needs no tool.
3. **Prove a small function on whole numbers or short arrays** when inputs are too many to try and
   the fast version has rare paths: bit tricks, leftover items, overflow.
4. **State what a proof covers:** the bound, the input types, every assumption and the tool's
   version. "Proved" alone claims too much.
5. **Break the fast version on purpose first.** If the check still passes, it isn't checking.
6. **Compare on random and recorded inputs as well,** using the shipped build. A source-level proof
   doesn't cover the compiler, its flags or the libraries it calls.
7. **Keep the judge's files out of the candidate's box,** not read-only inside it. No network, and
   the judge compares the answers itself.
8. **Measure a tuned setting again,** in fresh runs, on the oldest PC that must run it.
9. **Comment the fast version** with what was measured, and delete it when it no longer pays.

### Which check

| The function takes | Do this | It covers |
|---|---|---|
| One 32-bit value, one `float`, two 16-bit values | Try every one | Every input |
| Whole numbers, or an array with a small limit, in C or Rust | CBMC or Kani, then random tests at real sizes | Every input up to the bound |
| Python integers, lists and branches | CrossHair, then Hypothesis | The inputs it reached |
| Anything else: files, long arrays, `double`, database calls | Random, recorded and worst-case inputs | The inputs you ran |

### Try every input

```c
#include <stdint.h>

uint32_t simple(uint32_t x);
uint32_t fast(uint32_t x);

int main(void) {
    uint32_t x = 0;
    do {
        if (fast(x) != simple(x)) return 1; /* print x here */
    } while (++x != 0);
    return 0;
}
```

For two bit counters this took 61 s on one core with gcc 13 `-O2`, and 10 s with `-O3
-march=x86-64-v3`. For a `float`, walk the bit patterns, and decide first how NaN and minus zero
compare. A published fast `ceil` was wrong for many inputs, and this found it (fact `pfc-floats`).

### Prove it up to a bound

CBMC reads C, and has a Windows installer. This checks every value of every item, at each length up
to 6:

```c
#include <assert.h>
#include <stdint.h>
#define MAX 6

uint32_t nondet_value(void); /* CBMC: any value at all */

static uint32_t simple(const uint32_t *a, int n) {
    uint32_t sum = 0;
    for (int i = 0; i < n; i++) sum += a[i];
    return sum;
}
static uint32_t fast(const uint32_t *a, int n) {
    uint32_t odd = 0, even = 0;
    int i = 0;
    for (; i + 2 <= n; i += 2) {
        even += a[i];
        odd += a[i + 1];
    }
    if (i < n) even += a[i];
    return even + odd;
}
int main(void) {
    uint32_t a[MAX];
    for (int i = 0; i < MAX; i++) a[i] = nondet_value();
    for (int n = 0; n <= MAX; n++) assert(fast(a, n) == simple(a, n));
}
```

```sh
cbmc sum.c --unwind 8 --unwinding-assertions
```

- **Pass both options.** `--unwind` is one more than the longest loop runs, which is 7 times here.
  `--unwinding-assertions` fails the run when that isn't enough. We made `fast` skip the last item
  and ran only `--unwind 2`: CBMC 5.95.1, Ubuntu 24.04's package, warned, then said
  `VERIFICATION SUCCESSFUL`. CBMC 6 turns the second option on itself (fact `pfc-cbmc`), and said
  `FAILED`.
- **Time grows fast with the bound:** 11 s for 6 items, 44 s for 8. Stop once past the special
  cases, such as two full steps plus the leftovers.

**Kani** does this for Rust with `#[kani::proof]` and `#[kani::unwind(n)]`, and fails a bound that's
too low. It proved a two-at-a-time sum for up to 8 items in 16 s. An `assume` that's never true
makes any proof pass (fact `pfc-kani`). On Windows, use WSL 2.

### Python: search, not proof

```sh
crosshair diffbehavior fast.simple fast.tuned --max_uninteresting_iterations 50
```

At the default of 5, CrossHair missed a fault we planted at the value 4711; at 50 it found it in 3.4
s. "No differences found" isn't a proof (fact `pfc-crosshair`). It runs your code: give it pure
functions.

Hypothesis, at its default 100 examples, found it in 9 of 10 runs, because it reads constants out of
the source (fact `pfc-hypothesis`). With the trigger hidden behind a multiplication, it missed it in
20,000 examples and CrossHair found it in 0.3 s. Use both.

### Keep the judge out of reach

| On | Use | Watch for |
|---|---|---|
| Linux, or WSL 2 | `bwrap`, below | It protects only what you leave out (fact `pfc-bwrap`). Ubuntu limits it for ordinary users: test it as yours (fact `pfc-ubuntu`) |
| Windows, not Home | Windows Sandbox | Network on and mapped folders writable unless you say otherwise (fact `pfc-sandbox`) |
| Windows Home | WSL 2 with `bwrap` | WSL 2 alone sees your drives under `/mnt` (fact `pfc-wsl`) |
| Docker, Podman | `--network none --read-only --cap-drop ALL`, one folder `:ro` | Never mount Docker's socket (fact `pfc-container`) |
| Any | A second account with no rights to the judge's folder | It stops reading, not the network |

```sh
bwrap --ro-bind /usr /usr --symlink usr/bin /bin --symlink usr/lib /lib \
  --symlink usr/lib64 /lib64 --proc /proc --dev /dev --tmpfs /tmp \
  --ro-bind "$PWD/try-1" /work --chdir /work \
  --unshare-all --die-with-parent --new-session --clearenv \
  /usr/bin/python3 candidate.py < input.json > answer.json
```

We put this in front of the command in `optimizing-with-agents`' scorer. A candidate that ran the
reference's own code gave right answers unboxed; boxed, it couldn't open the file. The box added
about 3 ms a start: box the reference too, so both pay. A program in your home folder, or linked
through `/etc/alternatives`, isn't there: name the real file under `/usr`.

For Windows Sandbox, save this as `try.wsb`. It's from Microsoft's pages; we haven't run it:

```xml
<Configuration>
  <Networking>Disable</Networking>
  <ClipboardRedirection>Disable</ClipboardRedirection>
  <MappedFolders>
    <MappedFolder><HostFolder>C:\runs\try-1</HostFolder><ReadOnly>true</ReadOnly></MappedFolder>
    <MappedFolder><HostFolder>C:\runs\answers</HostFolder><ReadOnly>false</ReadOnly></MappedFolder>
  </MappedFolders>
</Configuration>
```

Both folders land on its desktop. The value is `Disable`, though one Microsoft page writes
`Disabled`: check from inside that the network is off. Map a portable copy of any program it needs.
`wsb exec`, from Windows 11 24H2, returns no output, so read the answers folder.

### Thread orderings

These add to the table in `optimizing-with-agents`. A clean run is a hint, not a proof.

| Language | Tool | Limits |
|---|---|---|
| Python | frontrun 0.9.0 tries orderings and replays the bad one | Blind inside NumPy and other C extensions; no Windows wheels; not run here |
| Python | Blanket 1.0: you script who runs next | You must know the ordering, and use its locks |
| Python | PyTSAN 0.1.0, a race detector | Linux. It warned us about Python's own `threading`, not our unlocked counter |
| C++ | cpp-systematic-testing | Windows and Linux, but "work-in-progress" |
| C, C++, Go | `rr record --chaos` shuffles, then replays | Linux; runs on one core, so it misses faults that need two |
| Go, Node.js | None found | Compare answers at 1, 2 and many threads |

(Facts `pfc-python-order`, `pfc-order`.)

### Let a tool search settings

- **Start by hand,** with three values each. Use Optuna when several settings affect each other.
- **The winner looks better than it is.** With 5% noise, the best of 50 equal settings looks about
  11% faster. Time it again against the old one.
- **Profile-guided builds** need a run like real use, or they gain little. Go claims 2 to 14%. BOLT
  rearranges a finished program, on Linux only (fact `pfc-pgo`).
- **One machine's best isn't another's** (fact `owa-audit`). Ship a setting the oldest PC also
  likes, or work it out at startup.

### What tuned code costs later

This is our own policy; we found no published rule. Above the fast version write the simple one's
name, the test that compares them, before and after, machine, input, compiler and date. CI runs that
test. At each major compiler or library upgrade, time both, and delete the fast one when nobody
would notice the difference. The simple one stays.

## Mistakes

- **"CBMC proved it" with no bound,** or a pass from CBMC 5 without `--unwinding-assertions`.
- **Changing the simple version to match the fast one.** Find which is right first.
- **`--ro-bind / /`.** Read-only, the expected answers can still be read.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| No simple version | Bit tricks or SIMD with no reference and test | `GAP` | Rule 1 |
| A proof with no bound | "Verified", with no command or limit | `GAP` | Rule 4 |
| Loops cut short | `cbmc --unwind` without `--unwinding-assertions` | `BLOCKER` where it gates a merge, else `GAP` | Both options |
| The judge in the box | `--ro-bind / /`, or its folder mapped | `BLOCKER` where the score decides a merge, else `GAP` | Rule 7 |

## Why

### A proof, and its bound

- **The reason:** Kani's own authors count eleven bugs that tests and fuzzing missed (fact
  `pfc-kani`).
- **The limit:** of 65 loop rewrites a proof tool approved at its default bound, 46 failed a deeper
  check (fact `pfc-shallow`).
- **What it costs:** a harness per function and a wait in CI. We found no published hours.
- **When to choose differently:** if you can try every input.

### Keeping the simple version

- **What others do:** CPython makes its C code pass the Python version's tests, and FFmpeg and dav1d
  check assembly against C with checkasm (fact `pfc-reference`).
- **What it costs:** two versions to change. Where speed fixes harmed anything else in one study, it
  was maintainability, readability or simplicity (fact `pfc-later`).
- **When to choose differently:** if the fast version is as simple, keep only that.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `pfc-floats` | Every `float` | [Dawson](https://randomascii.wordpress.com/2014/01/27/theres-only-four-billion-floatsso-test-them-all/) | "in about ninety seconds" | 2026-12-27 | 2027-12-27 |
| `pfc-cbmc` | CBMC 6.11.0; loop checks on by default | [Changes](https://raw.githubusercontent.com/diffblue/cbmc/develop/CHANGELOG), [manual](https://raw.githubusercontent.com/diffblue/cbmc/develop/doc/man/cbmc.1), [README](https://raw.githubusercontent.com/diffblue/cbmc/develop/README.md) | "# CBMC 6.11.0" and "generate unwinding assertions (which are enabled by default" and "install cbmc binaries via the .msi's" | 2026-12-27 | 2027-03-27 |
| `pfc-kani` | Kani 0.69.0 (2026-12-22): Linux and macOS | [crates.io](https://crates.io/api/v1/crates/kani-verifier), [install](https://raw.githubusercontent.com/model-checking/kani/main/docs/src/install-guide.md), [paper](https://arxiv.org/html/2607.01504) | "\"max_stable_version\":\"0.69.0\"" and "Other platforms are either not yet supported" and "makes the proof vacuously true" and "eleven bugs missed by testing and fuzzing" | 2026-12-27 | 2027-03-27 |
| `pfc-shallow` | Alive2, which compares compiler output, at its default bound | [arXiv:2612.19294](https://arxiv.org/abs/2612.19294) | "46 of 65 checker-approved loop rewrites (71%) fail a deeper check" | 2026-12-27 | 2027-12-27 |
| `pfc-crosshair` | CrossHair 0.0.119 (2026-12-28) | [PyPI](https://pypi.org/pypi/crosshair-tool/json), [docs](https://crosshair.readthedocs.io/en/latest/diff_behavior.html) | "\"version\":\"0.0.119\"" and "does not guarantee that the functions are equivalent" and "by default, 5 iterations" | 2026-12-29 | 2027-03-29 |
| `pfc-hypothesis` | Since 6.131.1; we ran 6.179.0 | [Changes](https://raw.githubusercontent.com/HypothesisWorks/hypothesis/master/hypothesis/docs/changelog.rst) | "Hypothesis now looks for constant values in the source code of your program" | 2026-12-27 | 2027-12-27 |
| `pfc-bwrap` | bubblewrap is as strong as its options | [README](https://raw.githubusercontent.com/containers/bubblewrap/main/README.md) | "is entirely determined by the arguments passed to bubblewrap" | 2026-12-27 | 2027-12-27 |
| `pfc-ubuntu` | Since 24.04 | [Ubuntu](https://documentation.ubuntu.com/release-notes/24.04/) | "now restricts the use of unprivileged user namespaces" | 2026-12-27 | 2027-12-27 |
| `pfc-sandbox` | Unsafe defaults; `wsb exec` | [settings](https://learn.microsoft.com/en-us/windows/security/application-security/application-isolation/windows-sandbox/windows-sandbox-configure-using-wsb-file), [commands](https://learn.microsoft.com/en-us/windows/security/application-security/application-isolation/windows-sandbox/windows-sandbox-cli) | "Networking is enabled by default" and "Defaults to false" and "no way to retrieve the output of a command" | 2026-12-27 | 2027-06-27 |
| `pfc-wsl` | Windows drives appear in WSL | [WSL settings](https://learn.microsoft.com/en-us/windows/wsl/wsl-config) | "to be automatically mounted with DrvFs" | 2026-12-27 | 2027-12-27 |
| `pfc-container` | Docker | [Network](https://docs.docker.com/engine/network/drivers/none/), [security](https://docs.docker.com/engine/security/) | "only the loopback device is created" and "only trusted users should be allowed to control your Docker daemon" | 2026-12-27 | 2027-12-27 |
| `pfc-python-order` | Versions as of 2026-12-29 | [frontrun](https://pypi.org/pypi/frontrun/json), [its README](https://raw.githubusercontent.com/lucaswiman/frontrun/main/README.md), [Blanket](https://pypi.org/pypi/blanket/json), [PyTSAN](https://pypi.org/pypi/pytsan/json) | "Development Status :: 5 - Production/Stable" and "is not tracked at all" and "it can only detect bugs by observing a" | 2026-12-29 | 2027-03-29 |
| `pfc-order` | C++ and rr | [README](https://raw.githubusercontent.com/microsoft/cpp-systematic-testing/main/README.md), [rr](https://rr-project.org/) | "This is still work-in-progress (WIP) and provided here as-is." and "emulates a single-core machine" | 2026-12-27 | 2027-06-27 |
| `pfc-pgo` | Go's own figure; BOLT needs ELF | [Go](https://go.dev/doc/pgo), [BOLT](https://raw.githubusercontent.com/llvm/llvm-project/main/bolt/README.md) | "improves performance by around 2-14%" and "BOLT operates on X86-64 and AArch64 ELF binaries" | 2026-12-27 | 2027-12-27 |
| `pfc-reference` | Kept as the test | [PEP 399](https://peps.python.org/pep-0399/), [checkasm](https://checkasm.videolan.me/) | "tested using the same tests" and "against reference C code" | 2026-12-27 | 2027-12-27 |
| `pfc-later` | 13 projects, 570 speed issues | [Zhao and others](https://par.nsf.gov/servlets/purl/10332839) | Checked by hand, 2026-12-27: “negative impacts from performance optimization on maintainability” | 2026-12-27 | 2027-12-27 |

## Sources

| Source | Used for | License |
|---|---|---|
| Tool documentation and registries | Versions, limits | Various: short quotes |
| Microsoft Learn | Sandbox, WSL | CC BY 4.0 |
| Papers; Dawson; Docker; Ubuntu | Studies, floats, containers | Not all checked: short quotes |
| Our runs, 2026-12-27, 4-core Linux cloud machine | Every "we", "ours" and timing | Our own words |
