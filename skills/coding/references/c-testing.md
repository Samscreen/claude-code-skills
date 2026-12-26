# C testing

Read this for testing and fuzzing C built with Meson: which framework, how `meson test` reads it,
tests that pass without testing anything, golden and terminal output, failing allocations, coverage,
mutation testing, and fuzz targets, corpora and fuzzing in CI.

Sanitizers, Valgrind, analyzers and flags are `c-build`'s; `/dev/full`, exit codes 77 and 99, and
the language `c-coding`'s; Windows compilers `c-msvc`'s. What to test, doubles and flaky tests are
the testing skill's.

**Contents:** Rules (with a unit test, output, allocations, coverage, fuzzing), Mistakes, Audit,
Why, Facts, Sources.

## Rules

1. **Use cmocka 2 and TAP for unit tests,** with the format set in code. A plain program that
   exits 0 or 1 is enough for one check.
2. **Return `!= 0`, never the runner's count.** The count becomes the exit status, and `meson test`
   reads 77 failures as a skip.
3. **List the skips you expect, and fail CI on any other.** A TAP test that prints no results is a
   skip, and `meson test` still exits 0 (fact `ct-tap-empty`).
4. **Test the program too:** its output through a pipe against a file, and on a terminal if it
   behaves differently there.
5. **Fail every allocation once,** under AddressSanitizer.
6. **Read coverage for what's missed; judge the tests by mutants.**
7. **Fuzz every parser of outside data,** the code under test instrumented too, and **replay the
   corpus in every `meson test`,** whatever the compiler.
8. **Don't publish `testlog.json`:** it records every test's whole environment, tokens included.

### Choosing a framework

| Framework | Newest release | License | TAP | Mocks | WrapDB |
|---|---|---|---|---|---|
| cmocka | 2.0.5, 2026-12-08 | Apache-2.0 | Built in | Built in | 1.1.8 only |
| Unity | 2.7.0, July 2026 | MIT | No | CMock, a Ruby generator | 2.7.0 |
| Criterion | 2.5.0, 2026-10-03 | MIT | `--tap` | No | None |
| Check | 0.15.2, August 2020 | LGPL | To a file | No | 0.15.2 |
| µnit | 0.2.0, 2016 | MIT | No | No | None |

Facts: `ct-cmocka`, `ct-wrapdb`, `ct-unity`, `ct-criterion`, `ct-check`, `ct-munit`. Unity suits
firmware. Criterion runs each test in a process of its own, and 2.5.0 needs every test recompiled.

**cmocka 2 isn't in WrapDB, and its own Meson project calls itself 1.1.5** (fact
`ct-cmocka-meson`), so as a subproject it fails `version : '>=2.0'`. Take the distribution's
package, or a CMake build.

### A unit test

<!-- example: unchecked, it needs cmocka.h, which CI doesn't install -->
```c
#include <cmocka.h>

#include "parse.h"

static void refuses_a_name_that_fills_the_buffer(void **state)
{
    (void)state;
    char name[5];
    assert_int_equal(parse_record((const uint8_t *)"width=3", 7, name, sizeof name), -1);
}

int main(void)
{
    const struct CMUnitTest tests[] = {
        cmocka_unit_test(refuses_a_name_that_fills_the_buffer),
    };
    cmocka_set_message_output(CM_OUTPUT_TAP);
    return cmocka_run_group_tests(tests, NULL, NULL) != 0;
}
```

```meson
cmocka = dependency('cmocka', version : '>=2.0')
test('parse', executable('test-parse', 'test-parse.c',
    dependencies : [cmocka, parse_dep]),
  protocol : 'tap', suite : 'unit', timeout : 30)
```

- **One group per program:** a second `cmocka_run_group_tests` prints a second plan, an error.
- **`skip()` skips one test;** from Meson 1.13 the count shows, and failures list their subtests
  (fact `ct-meson-113`).
- **Tests run in parallel.** Give each its own temporary directory; `is_parallel : false` is for a
  device or a port only one can hold.
- **A command that must fail** takes `expected_exitcode : 3` from Meson 1.11 (fact
  `ct-expected`), not `expected_fail`, which a crash also satisfies.

What `meson test` 1.13.1 reported for each way a test can go wrong:

| The program | `protocol : 'tap'` | `exitcode` |
|---|---|---|
| Fails a check, or crashes | FAIL or ERROR | FAIL |
| Calls `exit(0)` halfway | ERROR: the plan isn't met | **OK** |
| Prints nothing, or not TAP, and exits 0 | **SKIP** | **OK** |
| Exits 77 | ERROR | **SKIP** |

So CI compares the skips with a list:

```bash
set -euo pipefail
meson test -C build --print-errorlogs
jq -r 'select(.result == "SKIP") | .name' build/meson-logs/testlog.json | sort |
  diff -u tests/expected-skips.txt -
```

### The program's output

Keep the expected output in a file, and compare files: `$(...)` drops the last line break.

```sh
#!/bin/sh
# golden.sh PROGRAM INPUT EXPECTED
set -eu
actual=$(mktemp)
trap 'rm -f "$actual"' EXIT
"$1" < "$2" > "$actual" # a program that fails, fails the test
diff -u "$3" "$actual"
```

`test('golden', find_program('golden.sh'), args : [exe, files('in.txt', 'expected.txt')])` runs it.
Color and prompts appear only on a terminal, so give the program one:

```python
"""on_terminal.py TEXT PROGRAM...: runs PROGRAM on a terminal and looks for TEXT."""

import os
import pty
import sys

shown = bytearray()


def keep(fd: int) -> bytes:
    data = os.read(fd, 1024)
    shown.extend(data)
    return data


status = os.waitstatus_to_exitcode(pty.spawn(sys.argv[2:], keep))
sys.exit(status or (0 if sys.argv[1].encode() in shown else f"not shown: {bytes(shown)!r}"))
```

### Failing every allocation

Link the test with `-Wl,--wrap=malloc` and each `malloc` the code calls comes to the test (fact
`ct-wrap`). Fail the first, then the second, until a run needs no more:

```c
#include <errno.h>
#include <stdlib.h>

char **pair(const char *a, const char *b); /* the code under test */
void pair_free(char **p);
void *__real_malloc(size_t size);
void *__wrap_malloc(size_t size);

static int calls;
static int fail_at;

void *__wrap_malloc(size_t size)
{
    if (calls++ == fail_at) {
        errno = ENOMEM;
        return NULL;
    }
    return __real_malloc(size);
}

int main(void)
{
    for (fail_at = 0; fail_at < 1000; fail_at++) {
        calls = 0;
        char **p = pair("a", "b");
        if (calls <= fail_at) { /* nothing failed, so every path has been tried */
            if (p != NULL)
                pair_free(p);
            return p == NULL || fail_at == 0; /* no call seen: the wrap didn't take */
        }
        if (p != NULL)
            return 1;
    }
    return 1;
}
```

It misses `malloc` inside the C library, such as `strdup`'s, and link-time optimization turned it
off here, which the last check caught. Wrap `calloc`, `realloc` or `write` the same way.

### Coverage and mutants

- **`-Db_coverage=true`,** then `ninja -C build coverage`, which never fails on a low figure.
  For a floor: `gcovr -r . build --filter src/ --fail-under-line 80`.
- **Mull** changes the compiled code, one operator at a time, and fails if the tests still pass
  (fact `ct-mull`). In a build of its own with the matching Clang, set
  `-Dc_args='-fpass-plugin=/usr/lib/mull-ir-frontend-19 -grecord-command-line'`, then run
  `mull-runner` on the test. It exits 0 when it finds no mutants, so read the count.

### Fuzzing

A target hands any bytes to the parser and never calls `exit()` (fact `cb-libfuzzer`). Check the
format's own rules in it too, with `abort()`.

```c
#include <stddef.h>
#include <stdint.h>

int parse_record(const uint8_t *data, size_t size, char *name, size_t name_size);
int LLVMFuzzerTestOneInput(const uint8_t *data, size_t size);

int LLVMFuzzerTestOneInput(const uint8_t *data, size_t size)
{
    char name[64];
    (void)parse_record(data, size, name, sizeof name);
    return 0;
}
```

`replay.c` is a short `main` that reads each file named into a `malloc` block of its exact size,
calls the target, and fails when no file is named:

```meson
replay = executable('replay-parse', 'fuzz-parse.c', 'replay.c', dependencies : parse_dep)
test('corpus-parse', find_program('sh'), suite : 'corpus',
  args : ['-c', 'exec "$0" "$1"/*', replay, meson.current_source_dir() / 'corpus'])
if get_option('fuzzing')
  executable('fuzz-parse', 'fuzz-parse.c', dependencies : parse_dep,
    link_args : '-fsanitize=fuzzer')
endif
```

In the root, before any target, the option also adds `-fsanitize=fuzzer-no-link`: `if
get_option('fuzzing')`, `add_project_arguments('-fsanitize=fuzzer-no-link', language : 'c')`. Then:

```bash
CC=clang meson setup build-fuzz -Dfuzzing=true -Db_sanitize=address,undefined -Db_lundef=false
meson compile -C build-fuzz
mkdir -p found
build-fuzz/fuzz/fuzz-parse -max_total_time=300 -timeout=10 -dict=fuzz/fields.dict \
  found fuzz/corpus
```

- **New inputs go to the first directory,** so name a scratch one, or the corpus fills with
  hashes. `-merge=1 fuzz/corpus found` keeps only what adds coverage.
- **A crash is a file.** Fix it, and commit the file to `corpus/` under a name saying what broke.
- **A dictionary** lists the format's words, one quoted string a line.
- **AFL++ builds the same target:** `CC=afl-clang-fast` with the same options. From 5.00c it's
  AGPL-3.0, though what it links into your program stays Apache-2.0 (fact `ct-afl`): run it
  freely, and copy none of its code without reading the file's header.
- **In CI:** the replay on every push, five minutes of fuzzing on a pull request, longer at
  night. ClusterFuzzLite does that in GitHub Actions (fact `ct-cfl`). OSS-Fuzz takes only
  projects with many users or critical ones (fact `ct-oss-fuzz`).
- **Probe the arguments too,** under the sanitizers: missing, empty, repeated and overlong, with
  values after `=` and apart.

## Mistakes

- **`protocol : 'tap'` with cmocka's format left at its default:** its own text isn't TAP, so the
  whole program is a skip.
- **`return UNITY_END();`:** 256 failures exit 0.
- **`-fsanitize=fuzzer` on the target alone:** the library lacks coverage; `cov:` stays flat.
- **`fuzz-parse -runs=0 corpus` as the replay:** an empty directory passes.
- **FuzzTest for C:** it's C++ only (fact `ct-fuzztest`).

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Counts returned | `return UNITY_END()`, `return cmocka_run_group_tests(...)` | `GAP`; `BLOCKER` at 77 tests or more | `!= 0` |
| Silent skips | `SKIP` in `testlog.json` that no list names | `BLOCKER` | The skip list |
| Allocation failures | No test makes `malloc` fail | `GAP` | The loop above |
| Fuzzing | An outside-data parser with no target; arguments in one shape | `GAP` | A target; a shape probe |
| Corpus | Not replayed by `meson test`; a fixed crash with no file | `GAP` | The replay test |
| Test logs | `testlog.json` or `meson-logs/` uploaded from CI | `BLOCKER` where secrets are set | Upload `testlog.junit.xml` |

## Why

**cmocka and TAP.** TAP states how many tests should run, so a program that stops early fails; an
exit code can't say that. cmocka alone has both TAP and mocks built in. Cost: a dependency WrapDB
lags on. Otherwise: Unity on a microcontroller.

**The skip list.** A missing library or device turns tests off with no red mark. Cost: a line for
each new skip.

**Allocation failures.** Error paths otherwise run first in production. Here, a string leaked on the
second failure showed only in this loop. Cost: seconds. Otherwise: a program that exits on the
first failure needs none.

**Mutants over a percentage.** With every line of this parser covered, Mull changed `>=` to `>` and
the tests passed: a one-byte overflow, which libFuzzer found in seconds. Cost: a test run per
mutant, so start with the riskiest file.

**A corpus as tests.** It keeps each crash fixed on compilers with no fuzzer. libFuzzer gets fixes,
not features (fact `cb-libfuzzer`), but ships with Clang; AFL++, still developed, is an install.
Otherwise: skip fuzzing where no input comes from outside.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `ct-tap-empty` | No TAP results is a skip | [Meson 1.13.1](https://raw.githubusercontent.com/mesonbuild/meson/1.13.1/mesonbuild/mtest.py) | "This includes the case where self.results is empty" | 2026-12-26 | 2027-06-26 |
| `ct-meson-113` | 1.13 counts skipped subtests | [1.13](https://mesonbuild.com/Release-notes-for-1-13-0.html) | "TAP tests report how many subtests were skipped" | 2026-12-26 | 2027-12-26 |
| `ct-expected` | `expected_exitcode`, 1.11 | [Meson](https://mesonbuild.com/Unit-tests.html) | "expected_exitcode has been introduced" | 2026-12-26 | 2027-12-26 |
| `ct-cmocka` | cmocka 2.0.5; TAP 14 | [Changelog](https://gitlab.com/cmocka/cmocka/-/raw/cmocka-2.0.5/CHANGELOG.md) | "[2.0.5] - 2026-12-08" and "Updated Test Anything Protocol output to version 14" | 2026-12-26 | 2027-03-26 |
| `ct-cmocka-meson` | Its Meson project says 1.1.5 | [meson.build](https://gitlab.com/cmocka/cmocka/-/raw/cmocka-2.0.5/meson.build) | "version : '1.1.5'" | 2026-12-26 | 2027-03-26 |
| `ct-wrapdb` | WrapDB's versions | [WrapDB](https://mesonbuild.com/Wrapdb-projects.html) | "1.1.8-1" and "0.15.2-6" | 2026-12-26 | 2027-03-26 |
| `ct-unity` | Unity 2.7.0 | `git ls-remote --tags https://github.com/ThrowTheSwitch/Unity` | `refs/tags/v2.7.0` | 2026-12-26 | 2027-06-26 |
| `ct-criterion` | Criterion 2.5.0 breaks its ABI | [ChangeLog](https://raw.githubusercontent.com/Snaipe/Criterion/v2.5.0/ChangeLog) | "criterion: version 2.5.0" and "ABI incompatibility with prior versions of criterion" | 2026-12-26 | 2027-06-26 |
| `ct-check` | Check 0.15.2 | [Check](https://libcheck.github.io/check/) | "August 7, 2020: Check 0.15.2" | 2026-12-26 | 2027-06-26 |
| `ct-munit` | µnit's one tag | `git ls-remote --tags https://github.com/nemequ/munit` | `refs/tags/v0.2.0` | 2026-12-26 | 2027-12-26 |
| `ct-wrap` | `--wrap` | [ld](https://sourceware.org/binutils/docs/ld/Options.html) | "will be resolved to __wrap_symbol" | 2026-12-26 | 2027-12-26 |
| `ct-mull` | Mull | [Mull](https://raw.githubusercontent.com/mull-project/mull/main/README.md) | "practical mutation testing and fault injection tool for C and C++" | 2026-12-26 | 2027-06-26 |
| `cb-libfuzzer` | Targets; status | [libFuzzer](https://llvm.org/docs/LibFuzzer.html) | "It must not exit() on any input." and "have stopped active work on it" | 2026-12-26 | 2027-06-26 |
| `ct-afl` | AFL++'s licenses | [Changelog](https://raw.githubusercontent.com/AFLplusplus/AFLplusplus/stable/docs/Changelog.md), [README](https://raw.githubusercontent.com/AFLplusplus/AFLplusplus/stable/README.md) | "AFL++ is now an AGPL 3.0 project" and "are licensed under Apache-2.0, and this will not change" | 2026-12-26 | 2027-06-26 |
| `ct-cfl` | ClusterFuzzLite | [GitHub Actions](https://google.github.io/clusterfuzzlite/running-clusterfuzzlite/github-actions/) | "set up ClusterFuzzLite to run on GitHub Actions" | 2026-12-26 | 2027-06-26 |
| `ct-oss-fuzz` | OSS-Fuzz's bar | [OSS-Fuzz](https://google.github.io/oss-fuzz/getting-started/accepting-new-projects/) | "significant user base" | 2026-12-26 | 2027-06-26 |
| `ct-fuzztest` | FuzzTest: C++ only | [FuzzTest](https://raw.githubusercontent.com/google/fuzztest/main/README.md) | "Currently, only C++ is supported." | 2026-12-26 | 2027-06-26 |

## Sources

The rules and examples are this module's own, run on 2026-12-26 with Meson 1.13.1, cmocka 2.0.5,
GCC 13.3, Clang 18, gcovr 8.9, Mull 0.40.0 and AFL++ 5.03c. Criterion and Check weren't run.

| Source | Used for | License |
|---|---|---|
| [Meson](https://mesonbuild.com/) | `meson test` | CC BY-SA 4.0; code Apache-2.0: short quotes |
| [cmocka](https://cmocka.org/), [Criterion](https://github.com/Snaipe/Criterion), [Check](https://libcheck.github.io/check/), [Mull](https://github.com/mull-project/mull) | Versions, formats | Apache-2.0; MIT; LGPL-2.1; Apache-2.0: short quotes |
| [LLVM](https://llvm.org/docs/LibFuzzer.html), [ld](https://sourceware.org/binutils/docs/ld/) | libFuzzer, `--wrap` | Apache-2.0 with LLVM exceptions; GFDL: short quotes |
| [AFL++](https://github.com/AFLplusplus/AFLplusplus) | Its license | AGPL-3.0 and Apache-2.0: short quotes |
| [ClusterFuzzLite](https://google.github.io/clusterfuzzlite/), [OSS-Fuzz](https://google.github.io/oss-fuzz/), FuzzTest | Fuzzing in CI | Apache-2.0: short quotes |
