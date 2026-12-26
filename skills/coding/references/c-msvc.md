# C with MSVC

Read this for building and checking C on Windows with Microsoft's compiler or `clang-cl`: the flags
to turn on and what each is by default, which of them Meson sets, sanitizers and `/analyze`, the C
runtime, which C the compiler speaks, and what breaks in code written for GCC.

Meson, GCC, Clang and the shipped-flags rules are `c-build`'s; the language `c-coding`'s; tests and
fuzz targets `c-testing`'s. Installers and signing are `windows-app-shipping`'s, and how a desktop
program behaves `windows-desktop-apps`'.

## Rules

1. **Build with `cl` and with `clang-cl`,** each a CI job. `cl` is what most Windows users have;
   `clang-cl` adds UndefinedBehaviorSanitizer and C23, for the same ABI and libraries.
2. **Write portable C17.** MSVC has no variable-length arrays and only part of C23.
3. **Ask for the security flags:** `/sdl`, `/guard:cf` and `/Qspectre` are off by default.
4. **Sanitize with `address` alone under `cl`,** and `address,undefined` under `clang-cl`.
5. **Run `/analyze` in CI,** and fail on what it finds: warnings alone leave the build green.
6. **Choose the C runtime once,** with `b_vscrt`, for the program and every library it links.
7. **Prove each flag from the binary or the build log,** not from `meson.build`.

### The project

This goes in the root `meson.build`, before any target:

```meson
project('reader', 'c',
  meson_version : '>=1.3.0',
  default_options : ['c_std=gnu17,c17', 'warning_level=3',
    'buildtype=debugoptimized', 'b_vscrt=static_from_buildtype'])

cc = meson.get_compiler('c')
if cc.get_argument_syntax() == 'msvc'  # cl and clang-cl
  add_project_arguments(cc.get_supported_arguments('/sdl', '/guard:cf', '/Qspectre',
    '/D_CRT_SECURE_NO_WARNINGS', '/D_CRT_NONSTDC_NO_WARNINGS'), language : 'c')
  link_flags = ['/GUARD:CF', '/CETCOMPAT']  # /CETCOMPAT: x64 only
  if get_option('b_sanitize') != 'none'
    link_flags += '/INCREMENTAL:NO'  # ASan doesn't support it
  endif
  add_project_link_arguments(link_flags, language : 'c')
endif
```

- **Test the syntax, not the compiler's name:** `get_id()` is `msvc` for one and `clang-cl` for
  the other, and GCC on Windows takes neither set.
- **`c_std=gnu17,c17`** gives `/std:c17` under `cl`, and GNU C17 under `clang-cl`. With no
  standard named, `cl` compiles C89 with extensions (fact `cm-c89`).
- **`meson setup build --vsenv`** finds Visual Studio from any shell. Without it Meson looks only
  when no other compiler is found (fact `cm-vsenv`), so a runner with GCC on `PATH` builds with
  GCC.

What Meson turns its options into:

| Option | Under `cl` |
|---|---|
| `warning_level` 1, 2, 3, `everything` | `/W2`, `/W3`, `/W4`, `/Wall` (fact `cm-meson-warn`) |
| `werror=true` | `/WX`, for the linker too from Meson 1.12 |
| Always | `/nologo /utf-8`, so the source is UTF-8 |
| `buildtype=debug` | `/Od /Z7`, `/MDd` |
| `debugoptimized`, `release` | `/O2`, `/MD`; `/Z7` in the first alone |
| `b_vscrt=static_from_buildtype` | `/MT`, or `/MTd` in a debug build (fact `cm-vscrt`) |
| `b_sanitize=address` | `/fsanitize=address` |
| `b_pie`, `b_coverage`, `b_lundef` | Nothing: not offered under `cl` |

### Warnings

`/W4` is Microsoft's advice for new projects (fact `cm-w4`), and the command line's default is
`/W1`. `/Wall` adds warnings that are off by default, too many for a gate. The counting gate in
`c-build` works with the pattern `'\([0-9]+(,[0-9]+)?\): warning'`, which both compilers' warnings
match.

`/sdl` makes nine warnings errors, C4996 among them (fact `cm-sdl`). C4996 covers `strcpy`,
`fopen` and `getenv`, whose suggested `_s` replacements other compilers lack: the two `/D` defines
above keep them in portable code (fact `cm-c4996`), and `c-security`'s rules on bounds still apply.

### Hardening

| Flag | Default | What it does |
|---|---|---|
| `/GS` | On | A stack cookie, for buffers it judges at risk (fact `cm-gs`) |
| `/sdl` | Off | A stricter `/GS`, and the nine errors |
| `/guard:cf`, and `/GUARD:CF` to the linker | Off | Checks each indirect call's target (fact `cm-cfg`) |
| `/Qspectre` | Off | Barriers against Spectre variant 1, for code that handles outside data (fact `cm-spectre`) |
| `/DYNAMICBASE`, `/HIGHENTROPYVA` | On | Address randomization (fact `cm-aslr`) |
| `/CETCOMPAT` | Ask for it | Marks the program ready for shadow stacks (fact `cm-cet`) |

- **`/guard:cf` needs both halves.** With the compiler's alone, the program has no protection.
- **There's no `_FORTIFY_SOURCE` under `cl`:** `c-build`'s Linux flags don't carry over, and
  OpenSSF's guide doesn't cover MSVC yet (fact `cm-openssf`).
- **Check the program:** `dumpbin /headers /loadconfig reader.exe` lists `Guard` and `CF
  Instrumented` when Control Flow Guard is in it (fact `cm-cfg`).
- **`clang-cl` 18 ignores `/Qspectre`** with a warning, so the filter drops it there.

### Sanitizers

- **`cl` has AddressSanitizer and no UndefinedBehaviorSanitizer** (fact `cm-fsanitize`). It
  refuses comma lists, so `-Db_sanitize=address,undefined` stops `meson setup` with "does not
  support sanitizer arguments". Pass `address`.
- **ASan excludes** `/RTC`, incremental linking and Edit and Continue (fact `cm-asan-limits`).
  Meson's `debug` builds pass `/DEBUG`, which turns incremental linking on, hence the option above.
- **The run needs its DLL,** `clang_rt.asan_dynamic-x86_64.dll`, even with `/MT` (fact
  `cm-asan-dll`). Run `meson test` in the Visual Studio environment, which `--vsenv` gives.
- **Leaks aren't on Microsoft's list** of what MSVC's ASan finds: look for them on Linux.
- **`clang-cl` takes `-Db_sanitize=address,undefined`** and refuses ASan with the debug runtime,
  so build it `debugoptimized` or with `-Db_vscrt=md`.
- **`/fsanitize=fuzzer` is experimental** (fact `cm-fsanitize`): fuzz on Linux.

### Static analysis

`/analyze` is off by default and reports C6000-series warnings (fact `cm-analyze`). Give it a build
of its own, and count its warnings with the gate, or add `/WX` if the code is clean:

```powershell
meson setup build-analyze --vsenv --buildtype=debugoptimized "-Dc_args=/analyze"
meson compile -C build-analyze
```

`clang-cl` rejects `/analyze`: use clang-tidy with it. Annotations such as `_In_reads_(size)` tell
`/analyze` a buffer's size; put them behind a macro that's empty elsewhere.

### C standards

| Feature | MSVC |
|---|---|
| C11 and C17 | From Visual Studio 2019 16.8, with a Windows SDK that supports them |
| Variable-length arrays | No, and none planned (fact `cm-vla`) |
| `<stdatomic.h>` | Experimental, behind `/experimental:c11atomics` |
| `<threads.h>` | From 2022 17.8 |
| C23: `typeof`, `{}`, `__VA_OPT__`, `[[nodiscard]]` | From 2022 17.9, with `/std:clatest` |
| C23: `nullptr`, `constexpr`, `auto`, `#embed`, `_BitInt`, `true` as a keyword | No (fact `cm-c23`) |

`c_std=c23` isn't offered under `cl`; `clatest` is. `clang-cl` has what its Clang has.

### What breaks in code from Linux

- **`long` is 32 bits** in 64-bit programs (fact `cm-long`): `ftell` and `strtol` stop at 2 GiB. Use
  `int64_t`, `strtoll` and `_ftelli64`.
- **Files open in text mode,** which rewrites line endings (fact `cm-text`): `"rb"` and `"wb"` for
  data, and `_setmode(_fileno(stdout), _O_BINARY)` before writing bytes to standard output.
- **GNU extensions fail under `cl`:** `__attribute__`, statement expressions, `__builtin_*`, `case`
  ranges. Put the ones you need behind macros in one header.
- **`<unistd.h>`, `ssize_t`, `fork` and `getopt` aren't there.** Keep each platform's calls in a
  file of its own, chosen by `host_machine.system()`.
- **A DLL exports nothing by default:** mark functions `__declspec(dllexport)`, or pass
  `vs_module_defs`.

## Mistakes

- **`if cc.get_id() == 'msvc'` around the Windows flags:** `clang-cl` builds go out without them.
- **Flags unfiltered:** `cl` only warns about one it doesn't know (D9002), so a GCC flag looks
  accepted. `get_supported_arguments` drops it.
- **A `/MT` library in a `/MD` program:** two C runtimes and two heaps, so freeing the other's
  memory corrupts both.
- **`/WX` in shipped options:** the next Visual Studio update breaks the user's build.

## Audit

Severity uses the standard's status words. On Linux, mark what needs the binary
`UNVERIFIABLE-HERE`.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Windows job | Windows supported, and no CI job with `cl` | `GAP` | A job with `--vsenv` |
| Hardening | No `/guard:cf`, or one half; no `/sdl` | `GAP` | The project above |
| Spectre | Parses outside data without `/Qspectre` | `GAP` | Add it, and measure |
| Sanitizer | No ASan build on Windows | `GAP` | `b_sanitize=address` |
| Analysis | `/analyze` run, its warnings ignored | `BLOCKER` | The gate |
| Runtime | Dependencies on another `b_vscrt` | `BLOCKER` | One value for all |
| Portability | VLAs, `long` for sizes, text mode for data | `DRIFT`; `BLOCKER` where it loses data | The list above |

## Why

**Two compilers.** Each finds what the other can't: `cl` has `/analyze` and its users' bugs,
`clang-cl` has UBSan. Others build with one, or with MinGW's GCC. Cost: two CI jobs. Otherwise:
`cl` alone for a small tool with Linux sanitizer jobs.

**`/sdl` with the CRT warnings off.** The other eight errors find real faults, such as an
uninitialized variable. The `_s` functions would tie the code to one runtime. Cost: `strcpy` passes
unremarked, so review for it. Otherwise: in Windows-only code, use them and leave C4996 on.

**`/Qspectre`.** Microsoft advises it where data crosses a trust boundary. Cost: speed, by an amount
that depends on the code, and it can't promise to find every case. Otherwise: leave it off in a
tool that reads only its owner's files.

**A static runtime.** One `.exe` runs on a machine with no Visual C++ redistributable. Cost: a fix
in the runtime means a rebuild. Otherwise: `/MD`, Meson's default, for a DLL or a program with
plug-ins.

**C17, not C23.** `typeof` works and `nullptr` doesn't, so C23 code compiles in part and fails in
part. Otherwise: C23 with `clang-cl` as the only Windows compiler.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `cm-c89` | `cl`'s default is C89 | [/std](https://learn.microsoft.com/en-us/cpp/build/reference/std-specify-language-standard-version) | "implements ANSI C89, but includes several Microsoft extensions" | 2026-12-26 | 2027-12-26 |
| `cm-vla` | No VLAs | [/std](https://learn.microsoft.com/en-us/cpp/build/reference/std-specify-language-standard-version) | "support isn't planned" | 2026-12-26 | 2027-12-26 |
| `cm-c23` | C23 in part | [Conformance](https://learn.microsoft.com/en-us/cpp/overview/visual-cpp-language-conformance) | "C23 Core language features" | 2026-12-26 | 2027-04-26 |
| `cm-vsenv` | When Meson finds Visual Studio | [Options](https://mesonbuild.com/Builtin-options.html) | "forces Visual Studio activation even when other compilers are found" | 2026-12-26 | 2027-12-26 |
| `cm-meson-warn` | Warning levels | [Options](https://mesonbuild.com/Builtin-options.html) | "/Wall" | 2026-12-26 | 2027-12-26 |
| `cm-vscrt` | `b_vscrt` | [Options](https://mesonbuild.com/Builtin-options.html) | "The default value of b_vscrt is from_buildtype." | 2026-12-26 | 2027-12-26 |
| `cm-w4` | `/W4` advised | [Warnings](https://learn.microsoft.com/en-us/cpp/build/reference/compiler-option-warning-level) | "For a new project, it may be best to use /W4 in all compilations." | 2026-12-26 | 2027-12-26 |
| `cm-sdl` | `/sdl`: off; errors | [/sdl](https://learn.microsoft.com/en-us/cpp/build/reference/sdl-enable-additional-security-checks) | "a superset of the baseline security checks" and "Enables the strict mode of /GS" | 2026-12-26 | 2027-12-26 |
| `cm-c4996` | Turning C4996 off | [C4996](https://learn.microsoft.com/en-us/cpp/error-messages/compiler-warnings/compiler-warning-level-3-c4996) | "To turn off deprecation warnings for these functions in the CRT, define" | 2026-12-26 | 2027-12-26 |
| `cm-gs` | `/GS` on | [/GS](https://learn.microsoft.com/en-us/cpp/build/reference/gs-buffer-security-check) | "/GS is on by default." | 2026-12-26 | 2027-12-26 |
| `cm-cfg` | Control Flow Guard | [/guard](https://learn.microsoft.com/en-us/cpp/build/reference/guard-enable-control-flow-guard) | "is off and must be explicitly enabled" and "to the compiler and /GUARD:CF to the linker" | 2026-12-26 | 2027-12-26 |
| `cm-spectre` | `/Qspectre` | [/Qspectre](https://learn.microsoft.com/en-us/cpp/build/reference/qspectre) | "option is off by default" and "operates on data that crosses a trust boundary" and "there's no guarantee that all possible instances" | 2026-12-26 | 2027-12-26 |
| `cm-aslr` | ASLR on | [/HIGHENTROPYVA](https://learn.microsoft.com/en-us/cpp/build/reference/highentropyva-support-64-bit-aslr) | "for 64-bit executable images" | 2026-12-26 | 2027-12-26 |
| `cm-cet` | Shadow stacks | [/CETCOMPAT](https://learn.microsoft.com/en-us/cpp/build/reference/cetcompat) | "only applicable to the x64 architecture" | 2026-12-26 | 2027-12-26 |
| `cm-openssf` | No MSVC in the guide | [OpenSSF](https://best.openssf.org/Compiler-Hardening-Guides/Compiler-Options-Hardening-Guide-for-C-and-C++.html) | "such as Microsoft MSVC" | 2026-12-26 | 2027-06-26 |
| `cm-fsanitize` | Sanitizers; fuzzer | [/fsanitize](https://learn.microsoft.com/en-us/cpp/build/reference/fsanitize) | "option doesn't allow comma-separated syntax" and "enables experimental support for LibFuzzer" | 2026-12-26 | 2027-06-26 |
| `cm-asan-limits` | ASan's limits | [Known issues](https://learn.microsoft.com/en-us/cpp/sanitizers/asan-known-issues) | "options are incompatible with AddressSanitizer and should be disabled" | 2026-12-26 | 2027-06-26 |
| `cm-asan-dll` | ASan's DLL | [Runtime](https://learn.microsoft.com/en-us/cpp/sanitizers/asan-runtime) | "Address runtime binary" | 2026-12-26 | 2027-06-26 |
| `cm-analyze` | `/analyze` | [/analyze](https://learn.microsoft.com/en-us/cpp/build/reference/analyze-code-analysis) | "is the default behavior" and "Analysis defaults to 256 paths." | 2026-12-26 | 2027-12-26 |
| `cm-long` | `long` is 4 bytes | [Types](https://learn.microsoft.com/en-us/cpp/cpp/data-type-ranges) | "-2,147,483,648 to 2,147,483,647" | 2026-12-26 | 2027-12-26 |
| `cm-text` | Text mode | [_setmode](https://learn.microsoft.com/en-us/cpp/c-runtime-library/reference/setmode) | "translated into a single line feed character on input" | 2026-12-26 | 2027-12-26 |

## Sources

**MSVC wasn't run.** On 2026-12-26 each of its flags was read on Microsoft Learn, and Meson 1.13.1
was run on Linux against a stand-in that prints `cl`'s banner, to see the flags it passes.
`clang-cl` 18 compiled with each flag; nothing was linked or run on Windows.

| Source | Used for | License |
|---|---|---|
| [Microsoft Learn](https://learn.microsoft.com/en-us/cpp/) | Flags, C support | CC BY 4.0: short quotes |
| [Meson](https://mesonbuild.com/Builtin-options.html), and its 1.13.1 source | What each option passes | CC BY-SA 4.0; Apache-2.0: short quotes |
| [OpenSSF](https://best.openssf.org/) | Its scope | CC BY 4.0: short quotes |
