# C++ coding

Read this for writing, reviewing or fixing C++: C++26's status, compiler defaults, CMake and
`import std`, vcpkg and Conan, formatting and clang-tidy, hardened libraries, sanitizers,
roadmaps, tests, and the stale facts assistants repeat.

What C++ shares with C is in c-coding (undefined behavior), c-build (Meson, hardening flags,
sanitizers, analyzers), c-testing (fuzzing) and c-security (outside data). Errors are
`error-handling`'s, threads `performance-and-concurrency`'s, the supply chain
`supply-chain-security`'s, test design the testing skill's. The standard's *Language
toolchains* names no C++ compiler: take versions from the project's pins.

## Rules

1. **Name the standard in the build, never the compiler's default:** C++20, or C++23 where
   every compiler in CI has each feature used.
2. **Treat C++26 as a draft.** Use its features only behind a feature-test macro.
3. **Build with CMake targets and a version range,** or with Meson by c-build.
4. **Pin dependencies:** a vcpkg `builtin-baseline`, or a Conan lockfile.
5. **Format with a committed `.clang-format` and a pinned clang-format,** checked in CI.
6. **Turn warnings up and fail CI on them;** run clang-tidy with its errors named.
7. **Let types own memory:** containers, `std::unique_ptr`, RAII; no owning `new` or
   `delete`; a view, such as a `std::span`, never outlives its source.
8. **Name the library's checks, test under sanitizers, and fuzz parsers of outside data.**
9. **Test with GoogleTest or Catch2 under CTest.**

### Standards and compilers

C++23, published in 2024, is in force (fact `cpp-gcc-status`). WG21 approved C++26 in March
2026, but its first ISO ballot failed on 2026-10-23, mainly over contracts; the committee kept
them and readied a revised draft for a second ballot (fact `cpp-cxx26-ballot`). Both sources
are secondary, as iso.org can't be read: Herb Sutter, who chaired the committee to 2025, and
Mateusz Pusz, quoting the C committee's convenor.

| Compiler | Current | Default | Reflection, contracts, erroneous behavior (C++26) |
|---|---|---|---|
| GCC | 16.2 (fact `cpp-gcc-release`) | C++20 since 16 | 16; reflection needs `-freflection` (fact `cpp-gcc-status`) |
| Clang | LLVM 23.1.7 (fact `cpp-llvm-release`) | C++17 | None (fact `cpp-clang-status`) |
| MSVC | 14.52, Visual Studio 2026 18.12.1 (fact `cpp-msvc-release`) | C++14 (fact `cpp-msvc-std`) | Not listed |

- **Microsoft's pages disagree:** the release notes give 14.52 `/std:c++23`, the `/std` page
  only `/std:c++23preview`; the conformance table says no `import std`, a tutorial uses it
  from 17.5 (facts `cpp-msvc-std`, `cpp-msvc-import-std`). Try the toolset you ship with.
- **MSVC reports `__cplusplus` as 199711L** without `/Zc:__cplusplus`: test a feature-test
  macro, such as `__cpp_lib_expected`.
- **The library matters too:** Clang 18.1 over GCC 13's libstdc++ has no `std::expected`
  (tried 2026-12-03). CI builds each pairing it supports.

### Building with CMake

Checked with CMake 3.28, Ninja and GCC 13.3:

```cmake
cmake_minimum_required(VERSION 3.28...4.5)
project(reader LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 23)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)  # for clang-tidy

add_library(warnings INTERFACE)
if(MSVC)
  target_compile_options(warnings INTERFACE /W4 /permissive- /Zc:__cplusplus)
else()
  target_compile_options(warnings INTERFACE -Wall -Wextra -Wpedantic -Wconversion)
endif()

add_library(names src/names.cpp)
target_include_directories(names PUBLIC src)
target_link_libraries(names PRIVATE warnings)

enable_testing()
add_executable(names_test tests/names_test.cpp)
target_link_libraries(names_test PRIVATE names warnings)
add_test(NAME names COMMAND names_test)
```

- **Current:** 4.5.1 (fact `cpp-cmake-current`). 4.0 rejects a minimum below 3.5, 3.31
  deprecated below 3.10, and `CMAKE_POLICY_VERSION_MINIMUM` is a stopgap (fact
  `cpp-cmake-compat`).
- **Without `CXX_STANDARD_REQUIRED`** the standard may fall back to an older one, and
  extensions are on by default (fact `cpp-cmake-std`).
- **`import std`** is official from 4.5, for C++20 and later, under Ninja generators only;
  Ubuntu before 26.04 ships broken module metadata (fact `cpp-cmake-import-std`).
- **CI configures with `-DCMAKE_COMPILE_WARNING_AS_ERROR=ON`;** users' builds don't (c-build's
  rule 3). `compile_commands.json` needs a Makefile or Ninja generator.
- **Meson** takes `cpp_std` lists (fact `cb-c-std`); the rest is c-build's.

### Packages, style and analysis

- **vcpkg** 2026.10.16 is the newest (fact `cpp-vcpkg-tag`). A manifest without
  `builtin-baseline` ignores its version constraints (fact `cpp-vcpkg-baseline`): add one with
  `vcpkg x-update-baseline --add-initial-baseline`.
- **Conan** 2.36.0: commit its lockfile, and update it on purpose (fact `cpp-conan`).
- **clang-format:** CI runs `clang-format --dry-run --Werror` at the pinned version.
- **Warnings:** the example's, plus c-build's `-Werror=` flags.
- **clang-tidy:** start with `bugprone-*`, which has `bugprone-use-after-move`, and name the
  checks that fail in `WarningsAsErrors` (fact `cb-clang-tidy`).

### Memory safety

C++26's draft ends undefined behavior for reading an uninitialized local and adds a hardened
library; safety profiles aim at C++29 (fact `cpp-cxx26-safety`). Until then:

- **libstdc++:** `-D_GLIBCXX_ASSERTIONS` checks bounds; it's on by default only without
  optimization, so a release build names it (fact `cpp-glibcxx-assertions`).
- **libc++:** `-D_LIBCPP_HARDENING_MODE=_LIBCPP_HARDENING_MODE_FAST`, recommended for
  production (fact `cpp-libcxx-hardening`). OpenSSF lists both (fact `cb-openssf`).
- **The code:** take a `std::span`, check each length against what's left, and return failure
  as a value. C++23, run under ASan and UBSan with GCC 13.3:

```cpp
#include <cstddef>
#include <expected>
#include <span>
#include <string>
#include <vector>

enum class ParseError { empty_name, past_end };

// Reads names stored as one length byte followed by that many bytes.
std::expected<std::vector<std::string>, ParseError>
read_names(std::span<const std::byte> input)
{
    std::vector<std::string> names;
    while (!input.empty()) {
        const auto length = std::to_integer<std::size_t>(input.front());
        input = input.subspan(1);
        if (length == 0) {
            return std::unexpected(ParseError::empty_name);
        }
        if (length > input.size()) {
            return std::unexpected(ParseError::past_end);
        }
        std::string name;
        for (const std::byte b : input.first(length)) {
            name += static_cast<char>(b);
        }
        names.push_back(std::move(name));
        input = input.subspan(length);
    }
    return names;
}
```

**Roadmaps:** CISA and the FBI asked for a memory-safety roadmap by the end of 2025 (fact
`csec-cisa`), except for products whose support ends before 2030-01-01 (fact
`cpp-cisa-roadmap`). It's non-binding.

### Sanitizers, fuzzing and tests

c-build's rules apply. Clang's CFI also needs `-flto` or `-flto=thin` (fact `cpp-cfi`);
libFuzzer gets important fixes only (fact `cb-libfuzzer`). GoogleTest 1.18 requires C++17
(fact `cpp-gtest`): take it or Catch2 at a pinned version, and run `ctest --output-on-failure`
in CI, in the sanitizer build too.

## Mistakes

Each is a case where a compiler's or tool's own documentation says what's right:

- **C++26 called published,** or Clang credited with reflection or contracts.
- **No `-std`,** so GCC 16 builds C++20, Clang C++17 and MSVC C++14.
- **`__cplusplus` tested on MSVC** without `/Zc:__cplusplus`.
- **`cmake_minimum_required(VERSION 3.0)`,** an error since CMake 4.0.
- **`_GLIBCXX_ASSERTIONS` assumed on** in release because debug caught the bug.
- **Owning `new` and `delete`,** a `string_view` of a temporary, a moved-from object reused.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Standard | No `CMAKE_CXX_STANDARD`, `cpp_std` or `-std`; not required | `GAP` | Name it, required |
| C++26 | Reflection or contracts unguarded | `DRIFT` | Guard, or wait |
| CMake floor | Minimum below 3.10; no range | `BLOCKER` below 3.5, else `DRIFT` | Raise it |
| Pins | vcpkg without `builtin-baseline`; Conan without a lockfile | `GAP` | Add it |
| Gates | No `clang-format --dry-run --Werror`; no `-Wall -Wextra` or `/W4`; warnings or clang-tidy not failing CI | `GAP` | Gate each |
| Ownership | Owning `new`/`delete`; a view kept past its source | `BLOCKER` where outside data reaches it, else `GAP` | Containers, `unique_ptr`, copies |
| Library checks | Release without `_GLIBCXX_ASSERTIONS` or libc++ hardening | `GAP` | Name it |
| Sanitizers | No ASan and UBSan test job; CFI without LTO | `GAP` | Add the job; `-flto` |
| Roadmap | Outside data parsed, support past 2029, no plan | `GAP` | Publish one |

## Why

**1 and 2. A named standard, and C++26 behind guards.** Three compilers have three defaults,
and GCC's moved in 16, so code relying on one builds differently on each. C++26 can change
before its second ballot, and only GCC has its headline features. Cost: features wait. Choose
C++17 where a supported platform's compiler stops there.

**3 and 4. Targets, a range and pins.** A target carries its flags to what links it; a range
names the oldest CMake tested; a pin makes a build repeatable. Cost: deliberate upgrades.

**5 and 6. Formatter and warnings in CI.** A new formatter rewrites files; a warning nothing
fails on goes unread. Users build without `-Werror`, so a new compiler can't break them.

**7 and 8. Owning types and checked libraries.** Types track owners; hardened modes check
indexes cheaply; sanitizers find what tests reach. Cost: slower test builds.

**9. CTest.** A failed assertion fails the job. Cost: a dependency.

## Facts

c-build holds the `cb-` facts named here, but c-testing `cb-libfuzzer`; c-security `csec-cisa`.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `cpp-gcc-status` | C++23 of 2024; GCC 16's default and C++26 support | [GCC](https://gcc.gnu.org/projects/cxx-status.html) | "published in 2024" and "C++20 mode is the default since GCC 16" and "Reflection P2996R13 16 (requires -freflection)" and "Contracts P2900R14 16" and "P2795R5 16" and "expected to be published in 2026" | 2026-12-03 | 2027-03-03 |
| `cpp-cxx26-ballot` | First DIS ballot failed, 2026-10-23; second planned | [Sutter](https://herbsutter.com/2026/11/21/c26-is-done-again-trip-report-november-2026-iso-c-standards-meeting-buzios-brazil/), [Pusz](https://train-it.eu/blog/cpp26-contracts-the-ballot-result/) | "did not pass unanimously" and "second approval ballot" and "C++26 failed its DIS ballot." and "closed on 23 October 2026" | 2026-12-03 | 2027-03-03 |
| `cpp-cxx26-safety` | C++26 safety; profiles for C++29 | [Sutter](https://herbsutter.com/2026/03/29/c26-is-done-trip-report-march-2026-iso-c-standards-meeting-london-croydon-uk/) | "No more undefined behavior (UB) for reading uninitialized local variables." and "hardened standard library" and "targeting C++29" | 2026-12-03 | 2027-06-03 |
| `cpp-gcc-release` | GCC 16.2 | [GCC](https://gcc.gnu.org/) | "GCC 16.2 released [2026-08-07]" | 2026-12-03 | 2027-03-03 |
| `cpp-clang-status` | Clang: C++17; none of the three | [Clang](https://clang.llvm.org/cxx_status.html) | "according to the C++17 standard" and "Reflection P2996R13 No" and "Contracts P2900R14 No" and "P2795R5 No" | 2026-12-03 | 2027-03-03 |
| `cpp-llvm-release` | LLVM 23.1.7 | [LLVM](https://discourse.llvm.org/c/announce/46.json) | "LLVM 23.1.7 Released!" | 2026-12-03 | 2027-03-03 |
| `cpp-msvc-release` | VS 18.12.1; `/std:c++23` | [Notes](https://learn.microsoft.com/en-us/visualstudio/releases/2026/release-notes) | "Version 18.12.1" and "MSVC Build Tools 14.52" and "Use /std:c++23 to select C++23 language rules." | 2026-12-03 | 2027-03-03 |
| `cpp-msvc-std` | C++14 default; preview only; `__cplusplus` | [/std](https://learn.microsoft.com/en-us/cpp/build/reference/std-specify-language-standard-version) | "This option is the default for code compiled as C++." and "will be removed when the /std:c++23 switch is implemented" and "/Zc:__cplusplus" | 2026-12-03 | 2027-06-03 |
| `cpp-msvc-import-std` | `import std`: no, and 17.5 | [Table](https://learn.microsoft.com/en-us/cpp/overview/visual-cpp-language-conformance), [tutorial](https://learn.microsoft.com/en-us/cpp/cpp/tutorial-import-stl-named-module) | "Standard Library Modules std And std.compat no" and "requires Visual Studio 2022 17.5 or later" | 2026-12-03 | 2027-06-03 |
| `cpp-cmake-current` | CMake 4.5.1 | [cmake.org](https://cmake.org/files/v4.5/) | "cmake-4.5.1.tar.gz 2026-11-19" | 2026-12-03 | 2027-03-03 |
| `cpp-cmake-compat` | Below 3.5 removed; below 3.10 deprecated | [4.0](https://cmake.org/cmake/help/latest/release/4.0.html), [3.31](https://cmake.org/cmake/help/latest/release/3.31.html) | "older than 3.5 has been removed" and "to help packagers and end users" and "older than 3.10 is now deprecated" | 2026-12-03 | 2027-06-03 |
| `cpp-cmake-std` | Standard may decay; extensions on | [REQUIRED](https://cmake.org/cmake/help/latest/prop_tgt/CXX_STANDARD_REQUIRED.html), [EXTENSIONS](https://cmake.org/cmake/help/latest/prop_tgt/CXX_EXTENSIONS.html) | "treated as optional and may" and "This property is ON by default." | 2026-12-03 | 2027-12-03 |
| `cpp-cmake-import-std` | `import std`: 4.5, Ninja | [Modules](https://cmake.org/cmake/help/latest/manual/cmake-cxxmodules.7.html), [4.5](https://cmake.org/cmake/help/latest/release/4.5.html) | "Only the Ninja Generators currently support import std" and "Ubuntu prior to 26.04" and "import std is now available" | 2026-12-03 | 2027-06-03 |
| `cpp-vcpkg-tag` | vcpkg 2026.10.16 | `git ls-remote --tags https://github.com/microsoft/vcpkg` | `refs/tags/2026.10.16` | 2026-12-03 | 2027-03-03 |
| `cpp-vcpkg-baseline` | No baseline, no versions | [vcpkg](https://learn.microsoft.com/en-us/vcpkg/users/versioning) | "ignores all versioning information" | 2026-12-03 | 2027-06-03 |
| `cpp-conan` | Conan 2.36.0; lockfiles | [PyPI](https://pypi.org/pypi/conan/json), [Conan](https://docs.conan.io/2/tutorial/versioning/lockfiles.html) | "\"version\":\"2.36.0\"" and "achieve reproducible dependencies" | 2026-12-24 | 2027-03-24 |
| `cpp-glibcxx-assertions` | Off when optimizing | [libstdc++](https://gcc.gnu.org/onlinedocs/libstdc++/manual/using_macros.html) | "undefined by default when compiling with optimization" | 2026-12-03 | 2027-06-03 |
| `cpp-libcxx-hardening` | Fast mode advised | [libc++](https://libcxx.llvm.org/Hardening.html) | "We recommend most projects adopt this." | 2026-12-03 | 2027-06-03 |
| `cpp-cfi` | CFI needs LTO | [CFI](https://clang.llvm.org/docs/ControlFlowIntegrity.html) | "it is required to specify -flto or -flto=thin" | 2026-12-03 | 2027-12-03 |
| `cpp-gtest` | GoogleTest 1.18.0, C++17 | [README](https://raw.githubusercontent.com/google/googletest/main/README.md) | "Release 1.18.0" and "requires at least C++17" | 2026-12-03 | 2027-03-03 |
| `cpp-cisa-roadmap` | Exempt if support ends before 2030 | [CISA](https://www.cisa.gov/resources-tools/resources/product-security-bad-practices) | "prior to Jan. 1, 2030" | 2026-12-03 | 2027-06-03 |

## Sources

The rules and examples are this module's own. The C++ Core Guidelines are not used: their
license allows only personal or internal business use.

| Source | Used for | License |
|---|---|---|
| GCC, libstdc++ | Status, checks | Verbatim pages; GFDL: short quotes |
| LLVM docs | Clang, libc++, CFI | Apache-2.0 with LLVM exception |
| Microsoft Learn | MSVC, vcpkg | CC BY 4.0, attributed |
| CMake, Conan, GoogleTest | Builds, packages, tests | BSD-3-Clause; MIT |
| CISA | Roadmaps | US government work |
| Sutter's and Pusz's blogs | C++26, secondary | All rights reserved: brief quotes |
