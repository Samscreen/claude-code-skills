# C build

Read this for building and checking C: Meson's `project()`, options, versions and wraps, warnings
and the CI gate, hardening and what distributions already add, sanitizers and Valgrind, and static
analysis.

The language, memory, errors and test exit codes: c-coding. Tests, coverage and fuzzing:
c-testing. Microsoft's compiler: c-msvc. Outside data: c-security. Layout
and the options file's name: project-bootstrap-and-audit (*Language toolchains*). CI files:
git-workflows.

## Rules

1. **Set `meson_version` to the oldest Meson that builds the project,** and prove it in CI.
2. **Configure in `project()`, and add flags with `add_project_arguments`.**
3. **Ship without `werror`; the only `-Werror=` flags are the four below,** which OpenSSF
   recommends (fact `cb-openssf`). Under Clang, `incompatible-pointer-types` also fails a dropped
   `const`. **CI counts warnings under the shipped flags** and fails above a limit.
4. **Ask for hardening yourself,** filtered by `cc.get_supported_arguments`.
5. **Test under ASan and UBSan, and Valgrind on a plain build;** ask the binary if it's
   instrumented.
6. **Make every checker fail on a finding.** Most exit 0 by default.
7. **Run a static analyzer in CI.**
8. **Pin each wrap.**

### The project

```meson
project('reader', 'c',
  meson_version : '>=1.3.0',  # c_std's fallback list
  default_options : ['c_std=gnu17,c17', 'warning_level=3',
    'buildtype=debugoptimized', 'b_ndebug=if-release', 'b_pie=true'])

cc = meson.get_compiler('c')
flags = ['-Wformat=2', '-Wconversion', '-Wimplicit-fallthrough',
  '-Werror=format-security', '-Werror=implicit',
  '-Werror=incompatible-pointer-types', '-Werror=int-conversion',
  '-fstack-protector-strong', '-fstack-clash-protection',
  '-fstrict-flex-arrays=3', '-fcf-protection=full', '-U_FORTIFY_SOURCE']
# FORTIFY needs -O1 or more; sanitizers don't support it.
if get_option('b_sanitize') == 'none' and get_option('optimization') not in ['0', 'plain']
  flags += '-D_FORTIFY_SOURCE=3'
endif
if cc.has_function('strlcpy', prefix : '#include <string.h>')
  flags += '-DHAVE_STRLCPY=1'
endif
add_project_arguments(cc.get_supported_arguments(flags), language : 'c')
if get_option('fuzzing')  # Clang: cover the code the fuzzer drives
  add_project_arguments('-fsanitize=fuzzer-no-link', language : 'c')
endif
add_project_link_arguments(cc.get_supported_link_arguments(
  '-Wl,-z,relro', '-Wl,-z,now', '-Wl,-z,noexecstack'), language : 'c')
add_test_setup('valgrind', timeout_multiplier : 10,
  exe_wrapper : ['valgrind', '--error-exitcode=1', '--leak-check=full'])

subdir('src')    # parse = static_library('parse', 'parse.c'); the executable
subdir('tests')  # test('parse', exe, suite : 'unit', timeout : 30)
subdir('fuzz')   # the corpus replay always, the targets with -Dfuzzing=true: c-testing
```

- **The root** holds `project()`, the flags (before any target) and `subdir()`; each
  directory's `meson.build`, its targets.
- **The floor:** Meson warns of newer features (fact `cb-feature-new`), but 1.12.1 passed a
  `c_std` list under `>=1.2`, which 1.2 rejects. CI also builds with `meson==1.3.0`.
- **`c_std=gnu17,c17`** falls back to ISO C on MSVC, where a bare `gnu17` will be an error
  (fact `cb-c-std`).
- **Defaults:** `buildtype` `debug` (`-O0`), `b_pie` and `werror` off; `-Ddebug=false` leaves
  `NDEBUG` out (fact `cb-meson-defaults`). `default_options` reach new build directories only;
  `c_args` there drops the packager's `CFLAGS` (fact `cb-default-options`), which otherwise come
  last and win: `-D_FORTIFY_SOURCE=2` there lowers the level.
- **Tests:** `meson test --setup valgrind` uses the setup above.

### Newer versions

- **1.12 needs Python 3.10** (fact `cb-meson-python`): on an older system, pin `meson<1.12`.
- **1.13: `compiled()` on a `cc.run()` result is false when the program fails,** where it was true
  (fact `cb-meson-run`), so a configure check that read it alone can change its answer.
- **1.13: arguments set for one subproject,** `-Dreader:c_args=...`, take effect, and replace the
  global ones (fact `cb-meson-subargs`). Before, Meson ignored them: look for forgotten ones.

### Warnings and the CI gate

The set is a subset of OpenSSF's (fact `cb-openssf`): add its production flags where speed
allows, such as `-ftrivial-auto-var-init=zero`, `-fno-strict-overflow`, and
`-mbranch-protection=standard` on aarch64. Turn on `-Wconversion` in old code by degrees. The
gate builds fresh, like the release, and counts:

```bash
set -euo pipefail
meson setup build-ci --buildtype=release -Db_colorout=never
meson compile -C build-ci 2>&1 | tee build-ci.log
count=$(grep -c -E ':[0-9]+:[0-9]+: warning:' build-ci.log || true)
limit=$(<.warning-limit)
if ((count > limit)); then
  printf 'compiler warnings: %d, limit %d\n' "$count" "$limit" >&2
  exit 1
fi
```

Ninja shows warnings only for files it compiles; color breaks the pattern. A gate under
`meson test` takes `meson.project_build_root()` as an argument, never a fixed `build/`.

### Hardening

What a distribution adds, and to which builds:

| Distribution | Its compilers, for anyone | Its packages |
|---|---|---|
| Ubuntu 26.04 | GCC 15.2: FORTIFY at 3, stack protector, clash, CET, PIE, `now`; Clang 21: PIE | FORTIFY at 3 |
| Debian 13 | GCC 14.2: PIE | FORTIFY at 2; no `now` |
| Fedora 45, RHEL 10 | Not checked | FORTIFY at 3, `now` |

Ubuntu and Debian were measured on 2026-12-26 (facts `cb-ubuntu`, `cb-debian`); the others are
from their build macros, RHEL's by CentOS Stream 10 (facts `cb-fedora`, `cb-rhel`). So a program
built outside a package on Debian has only PIE.

Ask any compiler: `echo | gcc -O2 -dM -E - | grep FORTIFY`. Level 3 needs GCC 12 and glibc 2.35,
or Clang 9 and glibc 2.33 (fact `cb-fortify3`). Check the binary: `readelf -h` shows `DYN`,
`readelf -d` `BIND_NOW`, `readelf -l` `GNU_RELRO`.

### Run-time checks

- **`-Db_sanitize=address,undefined`,** and `-Db_lundef=false` under Clang (fact `cb-sanitize`).
  `meson test` makes ASan and UBSan abort (fact `cb-test-env`). Run alone, a UBSan binary
  reports and exits 0 (fact `cb-sanitizers`): set `UBSAN_OPTIONS=halt_on_error=1`.
- **Ask the binary, not the log:** `nm build/tests/test-parse | grep -c __asan_init`, or
  `__ubsan_handle_`; `grep -q` stops early, which `pipefail` fails.
- **Threaded code** gets a `-Db_sanitize=thread` job; TSan can't join ASan (fact `cb-sanitizers`).
- **Valgrind returns the program's status** without `--error-exitcode` (fact `cb-valgrind`),
  so a leaking test passes. On an ASan build it stops at once.

### Static analysis

- **`-fanalyzer`** is for C, and slow (fact `cb-analyzer`): its own job.
- **clang-tidy** is Meson's `clang-tidy` target with a `.clang-tidy`, failing only on checks
  named in `WarningsAsErrors` (fact `cb-clang-tidy`).
- **scan-build** is `SCANBUILD='scan-build --status-bugs' ninja -C build scan-build`, or a
  versioned `scan-build-NN`; the target takes none (fact `cb-scan-build`).
- **cppcheck** needs `--error-exitcode=1`, with `--project=build/compile_commands.json` (fact
  `cb-cppcheck`).

### Wraps

`revision = HEAD` in a `wrap-git` follows upstream: name a tag or commit, or use a `wrap-file`
with `source_hash`. Given `subprojects/wrapdb.json`, Meson downloads missing dependencies;
`--wrap-mode=nodownload` stops it (fact `cb-wrap`).

## Mistakes

- **`werror=true` in shipped `default_options`:** a newer compiler fails the user's build, and
  since Meson 1.12 a linker warning (fact `cb-werror-linker`).
- **`-D_FORTIFY_SOURCE=2` in project flags:** silently lowers Ubuntu's GCC from 3.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Floor | A feature above `meson_version` | `DRIFT` | Raise it; build on it |
| Shipped flags | `werror=true` or `c_args` in `default_options`; a broad `-Werror=` group (`format`); `add_global_arguments` | `GAP` | Move them; narrow `-Werror=` |
| Warning gate | None, or flags other than the release's; a `meson test` gate assuming `build/` | `GAP`; `DRIFT` for the path | The count gate |
| Hardening | Flags missing, or `_FORTIFY_SOURCE=2` | `GAP` | The set above |
| Sanitizer job | None, or unchecked by `nm` | `GAP`; `BLOCKER` if uninstrumented | `b_sanitize` |
| Valgrind, threads | No Valgrind setup; threads with no TSan job | `GAP` | The setup above; `b_sanitize=thread` |
| Static analysis | No analyzer in CI | `GAP` | A job above |
| Silent checkers | A checker that can't fail | `BLOCKER` | The flags above |
| Wraps | `revision = HEAD`; no `source_hash` | `DRIFT` | Pin |

## Why

**The count gate.** OpenSSF keeps blanket `-Werror` to development: in shipped source it ties
the build to one compiler (fact `cb-openssf`). Counting under the release's flags is this
repository's own lesson (L23): a CI-only `-Werror` job at `-O0` misses warnings GCC gives only
when optimizing (fact `cb-gcc-opt-warnings`), and a limit lets old code ratchet down. Cost: a
pattern per compiler family (c-msvc has MSVC's). Otherwise: OpenSSF's `-Dwerror=true` in CI, on a
pinned compiler.

**Hardening.** Distribution defaults vary, as above; a build's flags reach every user, at a cost
in speed.

**Sanitizers, and asking the binary.** They catch what tests pass over, when built in: a test
log once looked sanitized while the binary wasn't (L23). Cost: tests run 2 to 4 times slower,
20 to 50 under Valgrind (fact `cb-openssf`).

**Checkers that fail.** Exiting 0 on a finding reports success, measuring nothing.

**Pinned wraps** build the same code each day. Cost: updating by hand.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `cb-feature-new` | Newer features warn | [0.47](https://mesonbuild.com/Release-notes-for-0-47-0.html) | "newer than the version specified inside project()" | 2026-10-27 | 2027-10-27 |
| `cb-c-std` | `c_std` lists, 1.3; `gnuXX` on MSVC | [Options](https://mesonbuild.com/Builtin-options.html) | "Since 1.3.0 c_std and cpp_std options now accept a list of values." and "will become an hard error" | 2026-10-27 | 2027-04-27 |
| `cb-meson-python` | 1.12 drops Python 3.7 to 3.9 | [1.12](https://mesonbuild.com/Release-notes-for-1-12-0.html) | "Support for Python 3.7, 3.8, and 3.9 dropped" | 2026-12-26 | 2027-12-26 |
| `cb-meson-run` | `compiled()`, 1.13 | [1.13](https://mesonbuild.com/Release-notes-for-1-13-0.html) | "It now returns false" | 2026-12-26 | 2027-12-26 |
| `cb-meson-subargs` | Per-subproject arguments | [1.13](https://mesonbuild.com/Release-notes-for-1-13-0.html) | "Per-subproject language arguments are now applied" | 2026-12-26 | 2027-12-26 |
| `cb-meson-defaults` | Defaults | [Options](https://mesonbuild.com/Builtin-options.html) | "werror false" and "b_pie false" and "does not cause the compiler preprocessor macro NDEBUG to be defined" | 2026-10-27 | 2027-04-27 |
| `cb-default-options` | First run; `c_args` | [project()](https://mesonbuild.com/Reference-manual_functions.html) | "only used when running Meson for the first time" and "the CFLAGS environment variable is not used" | 2026-10-27 | 2027-10-27 |
| `cb-werror-linker` | 1.12: linker too | [1.12](https://mesonbuild.com/Release-notes-for-1-12-0.html) | "fatal-warnings flag to the linker" | 2026-10-27 | 2027-10-27 |
| `cb-sanitize` | `b_lundef`, Clang ASan | [Options](https://mesonbuild.com/Builtin-options.html) | "incompatible with the address sanitizer when building shared libraries with clang" | 2026-10-27 | 2027-04-27 |
| `cb-test-env` | Aborts | [test()](https://mesonbuild.com/Reference-manual_functions.html) | "set to enable aborting on detected violations" | 2026-10-27 | 2027-04-27 |
| `cb-sanitizers` | UBSan continues; TSan alone | [GCC](https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html) | "may indicate success even when errors have been reported" and "cannot be combined with -fsanitize=address" | 2026-10-27 | 2027-10-27 |
| `cb-fortify3` | Level 3 floors | [2.33](https://sourceware.org/pipermail/libc-announce/2021/000030.html), [2.35](https://savannah.gnu.org/news/?id=10075) | "available only on LLVM 9 and later" and "compiling with glibc and gcc 12 and later" | 2026-12-24 | 2027-12-24 |
| `cb-valgrind` | Passes status on | [Valgrind](https://valgrind.org/docs/manual/manual-core.html) | "the return value of the process being simulated" | 2026-10-27 | 2027-10-27 |
| `cb-openssf` | Guide of 2026-08-20 | [OpenSSF](https://best.openssf.org/Compiler-Hardening-Guides/Compiler-Options-Hardening-Guide-for-C-and-C++.html) | "2026-08-20" and "should not be used in this blanket form when distributing source code" and "treating obsolete C constructs as errors" and "Requires -O1 or higher" and "2× to 4× slowdown" and "20× to 50×" and "CC BY 4.0" | 2026-10-27 | 2027-04-27 |
| `cb-gcc-opt-warnings` | Warnings need `-O` | [GCC](https://gcc.gnu.org/onlinedocs/gcc/Warning-Options.html) | "may not be issued at all unless optimization is enabled" | 2026-10-27 | 2027-10-27 |
| `cb-ubuntu` | Ubuntu patches GCC | [Ubuntu](https://documentation.ubuntu.com/security/docs/security-features/security-features-overview/) | "Built with Fortify Source gcc patch" | 2026-10-27 | 2027-04-27 |
| `cb-debian` | Debian 13 | [dpkg-buildflags](https://manpages.debian.org/trixie/dpkg-dev/dpkg-buildflags.1.en.html) | "during build of Debian packages" and "adds -D_FORTIFY_SOURCE=2" and "since dpkg 1.16.1; disabled by default" | 2026-12-26 | 2027-06-26 |
| `cb-fedora` | Fedora 45 | [Macros](https://src.fedoraproject.org/rpms/redhat-rpm-config/raw/f45/f/macros) | "%_fortify_level 3" | 2026-12-26 | 2027-06-26 |
| `cb-rhel` | RHEL 10, by CentOS Stream 10 | [Macros](https://gitlab.com/redhat/centos-stream/rpms/redhat-rpm-config/-/raw/c10s/macros) | "%_fortify_level 3" | 2026-12-26 | 2027-06-26 |
| `cb-analyzer` | `-fanalyzer`: C, costly | [GCC](https://gcc.gnu.org/onlinedocs/gcc/Static-Analyzer-Options.html) | "much more expensive than other GCC warnings" and "only suitable for use on C code" | 2026-10-27 | 2027-04-27 |
| `cb-clang-tidy` | Target; errors | [0.52](https://mesonbuild.com/Release-notes-for-0-52-0.html), [clang-tidy](https://clang.llvm.org/extra/clang-tidy/) | "automatically define a clang-tidy target" and "Upgrades warnings to errors" | 2026-10-27 | 2027-10-27 |
| `cb-scan-build` | `SCANBUILD`; `--status-bugs` | [Meson](https://mesonbuild.com/howtox.html), [man](https://raw.githubusercontent.com/llvm/llvm-project/main/clang/tools/scan-build/man/scan-build.1) | "use the SCANBUILD environment variable" and "Set exit status to 1 if it found potential bugs" | 2026-10-27 | 2027-10-27 |
| `cb-cppcheck` | Exits 0 by default | [cppcheck](https://raw.githubusercontent.com/danmar/cppcheck/main/cli/cmdlineparser.cpp) | "If errors are found, integer [n] is returned instead of" | 2026-10-27 | 2027-10-27 |
| `cb-wrap` | `HEAD`; WrapDB fetch | [Wrap](https://mesonbuild.com/Wrap-dependency-system-manual.html), [wraptool](https://mesonbuild.com/Using-wraptool.html) | "HEAD to track upstream's default branch" and "available in WrapDB will automatically be downloaded" | 2026-10-27 | 2027-10-27 |

## Sources

The rules and examples are this module's own, run on 2026-10-27; the distributions' compilers on
2026-12-26.

| Source | Used for | License |
|---|---|---|
| [Meson](https://mesonbuild.com/) | Meson | CC BY-SA 4.0: short quotes |
| [OpenSSF](https://best.openssf.org/) | Flags | CC BY 4.0 (fact `cb-openssf`): attributed |
| [GCC](https://gcc.gnu.org/onlinedocs/gcc/), Valgrind, glibc | Sanitizers, FORTIFY | GFDL: short quotes |
| [LLVM](https://clang.llvm.org/extra/clang-tidy/), cppcheck | Analysis | Apache-2.0 with LLVM exceptions; GPL: short quotes |
| [Ubuntu](https://documentation.ubuntu.com/security/), Debian, Fedora, CentOS | Distribution flags | CC BY-SA 3.0; site terms: short quotes |
