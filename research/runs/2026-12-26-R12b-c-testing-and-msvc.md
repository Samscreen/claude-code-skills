# Verification: R12b C built with Meson follow-up (2026-12-26)

The owner ran prompt version 2 on claude.ai and attached the report on 2026-12-26. The claims that
reached `c-testing`, `c-msvc`, `c-build`, `c-coding` or `c-security` were checked at their sources
the same day, and each has a fact row in its module. The report below is unedited.

| Claim | Status | Checked against (2026-12-26) |
|---|---|---|
| cmocka writes its default output to stderr | Contradicted: it goes to stdout | Run here, cmocka 2.0.5; api.cmocka.org |
| No upstream evidence for cmocka 2.0.5 | Contradicted | Its CHANGELOG at tag cmocka-2.0.5: 2026-12-08 |
| cmocka 2 has its own Meson build | Verified, with a trap the report missed: it states version 1.1.5, so `>=2.0` rejects the subproject | Its `meson.build`; tried as a wrap, both ways |
| cmocka reports TAP with `CMOCKA_MESSAGE_OUTPUT=TAP` or `cmocka_set_message_output` | Verified | Run here |
| `meson test` reads TAP; what happens when it isn't TAP | Verified, and worse than the report says: SKIP, exit 0, green | Run on Meson 1.3.0 and 1.13.1; `mtest.py` |
| Exit codes 77 and 99 | Verified for `exitcode`; 77 under `tap` is an ERROR | Run here |
| µnit never published a tagged release | Contradicted: tag v0.2.0, 2016-02-25 | `git ls-remote`, the tag's commit |
| Check 0.15.2, August 2020 | Verified | libcheck.github.io |
| Unity 2.7.0, MIT, no TAP | Verified | `git ls-remote`; its source |
| Criterion 2.5.0, ABI break, TAP option | Verified | Its ChangeLog; the tag's commit, 2026-10-03; its docs |
| WrapDB: cmocka 1.1.8, Check 0.15.2, Unity 2.7.0, no Criterion or µnit | Verified | mesonbuild.com/Wrapdb-projects |
| `expected_exitcode` in Meson 1.11 | Verified | mesonbuild.com/Unit-tests |
| Meson 1.12 needs Python 3.10 | Verified | 1.12 release notes |
| Meson 1.13: `compiled()` false on a failing `run()`; per-subproject arguments; TAP counts | Verified | 1.13 release notes |
| libFuzzer gets fixes only | Verified | llvm.org |
| AFL++ is AGPL-3.0 from 5.00c, so its code can't be copied | Licence change verified; the conclusion contradicted in part: many files, and all that's linked into targets, stay Apache-2.0 | AFL++'s Changelog, README, LICENSING |
| FuzzTest is C++ only; Centipede merged into it | Verified | Their READMEs |
| ClusterFuzzLite in GitHub Actions | Verified as documented; not run | Its docs |
| OSS-Fuzz's criterion | Verified | Its docs |
| MSVC: `/GS` on; `/sdl`, `/guard:cf`, `/Qspectre`, `/analyze` off; `/DYNAMICBASE`, `/HIGHENTROPYVA` on | Verified | Each option's Microsoft Learn page |
| MSVC: `/fsanitize` has no `undefined` and takes no comma list | Verified | Microsoft Learn; Meson then refuses `address,undefined` |
| `/W4` advised for new projects | Verified | Microsoft Learn |
| MSVC's C17, C23 in part, no VLAs | Verified | Microsoft Learn's conformance table |
| How Meson maps options under MSVC | Verified by its docs, its 1.13.1 source, and the flags it wrote for a stand-in `cl` | See section 4 |
| OpenSSF's guide doesn't cover MSVC | Verified | The guide of 2026-08-20 |
| Ubuntu 26.04 and Debian 13 defaults | Measured in each release's own root | GCC 15.2 and Clang 21; GCC 14.2; `dpkg-buildflags` |
| Fedora 45 and RHEL 10 defaults | Verified in their macros, RHEL's through CentOS Stream 10; compilers not run | src.fedoraproject.org; gitlab.com/redhat |
| `counted_by` in Clang 18 and GCC 15 | Verified: caught an overrun in Clang 18.1 and GCC 15.2; GCC 13.3 ignores it | Run here; GCC's docs |
| `-fbounds-safety` isn't usable upstream | Verified; left out, nothing to do with it yet | clang.llvm.org |
| C2y is a draft | Verified: N3998 | WG14's projects page |
| Pearce et al.: 258 of 513 C programs vulnerable | Verified | The paper's PDF |
| Everything else in the report (other AI studies, dates of Meson 1.11 to 1.14, tools list) | Not used | LLMVul's and 2510.26103's abstracts were read: neither gives a C rate to compare |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R12b · FORM: research-result v1
Save as: R12b-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R12b: C built with Meson, what R12 didn't reach

**Bottom line:** For a small Meson-built C command-line program, use cmocka 2.0.x with `protocol : 'tap'` and `CMOCKA_MESSAGE_OUTPUT=TAP`. Three things have changed since R12 and need fixing in the modules. AFL++ moved to AGPL-3.0 in v5.00c.\[1\] libFuzzer is officially bug-fix-only.\[2\] Meson is now at 1.13.0 (20 December 2026).\[3\] Two items in "What we believe" were wrong or incomplete: µnit has never published a tagged release, and WrapDB still serves cmocka 1.1.8, not 2.x.\[4\]\[5\]

## TL;DR

- **Unit tests:** cmocka is the right default. It is Apache-2.0 like this repo, writes TAP, supports mocks and has had a Meson build since 2.0 (4 December 2025). The catch: WrapDB still carries only cmocka 1.1.8-1, so the 2.x API needs a system package or a custom wrap.
- **Fuzzing:** libFuzzer's own docs say its original authors stopped active work on it. AFL++ v5.03c (2 September 2026) is actively developed but is now AGPL-3.0, apart from files that keep Apache-2.0. Keep the harness portable (`LLVMFuzzerTestOneInput`), and use ClusterFuzzLite in GitHub Actions unless the project meets OSS-Fuzz's "significant user base" bar.
- **MSVC and Meson:** MSVC has AddressSanitizer for C but no UBSan option. `/guard:cf` and `/CETCOMPAT` are off by default, while `/DYNAMICBASE` and (for 64-bit) `/HIGHENTROPYVA` are on. C11 and C17 are supported, C23 only partially. Meson 1.13.0 makes `c_std=clatest` work with MSVC.

## 1. Summary

1. Meson 1.13.0 was released on 20 December 2026. Two breaking-in-practice changes affect C projects: `compiler.run()` now makes `compiled()` return false when the program exits non-zero, and per-subproject `-Dsub:c_args` are now applied instead of silently ignored.\[3\]
2. Meson 1.12.0 (10 August 2026) was the first release to require Python 3.10 or later.\[6\] CI images that still run Python 3.7–3.9 cannot run current Meson.\[7\]
3. Meson 1.13.0 reports skipped TAP subtests and lists failing subtests in the failure summary.\[3\] This makes `protocol : 'tap'` more useful for cmocka, Criterion and Check.
4. cmocka 2.0 (4 December 2025) brought C99 integer types, typed assertions and mocks (`will_return_int()`), several output formats at once, and a native Meson build.\[8\]\[9\] Distributions ship 2.0.2, and a 2.0.5 exists.\[10\]\[11\]\[12\]\[13\]
5. WrapDB's cmocka wrap is still 1.1.8-1. `meson wrap install cmocka` gives you the 1.x API, not 2.x.\[5\]
6. Check's last release is 0.15.2 (August 2020), so the belief is confirmed. WrapDB carries it as 0.15.2-6.\[5\]\[14\]
7. µnit has no tagged releases at all. Its site offers only master tarballs and says to copy it into your tree.\[4\]
8. Unity tagged v2.7.0 on 16 July 2026; the last GitHub release with notes before that was v2.6.1 (1 January 2025).\[15\]\[16\] Criterion 2.5.0 (3 October, year inferred as 2026) breaks the ABI, so every test must be recompiled.\[17\]
9. libFuzzer's documentation states that its original authors stopped active work and moved to Centipede, and that only important bugs will be fixed.\[2\]
10. AFL++ v5.00c relicensed the project to AGPL-3.0. Its current stable release is v5.03c (2 September 2026).\[18\]\[19\] AFL++ code cannot be copied into an Apache-2.0 repo, although running it as a tool is fine.
11. OSS-Fuzz still requires a project to have "a significant user base and/or be critical to the global IT infrastructure".\[20\] ClusterFuzzLite is the self-service alternative and runs in GitHub Actions through `build_fuzzers@v1` and `run_fuzzers@v1`.\[21\]\[22\]
12. MSVC's `/fsanitize` accepts `address`, `kernel-address` and `fuzzer` (experimental), but not `undefined`, and it rejects comma syntax such as `/fsanitize=address,fuzzer`.\[23\]\[24\]
13. MSVC compiles C as C89 plus extensions unless you pass `/std:c11` or `/std:c17`. Microsoft does not plan to support variable-length arrays (VLAs), and the conformance table marks C23 core-language support "Partial".\[25\]\[26\]
14. Clang's own docs say `-fbounds-safety` is "not yet available for users" upstream. `counted_by` works today on struct fields and feeds `-fsanitize=array-bounds` and `_FORTIFY_SOURCE=3`.\[27\]
15. Studies of AI-written C still centre on Pearce et al. (about 40% of 1,689 Copilot programs vulnerable). Newer work from 2025–2026 covers ten or more current models but is mostly un-refereed arXiv preprints using static analysis only.\[28\]\[29\]

## 2. Corrections

| Belief | Verdict | Correct fact | Source |
|---|---|---|---|
| meson test reads TAP from a test declared with `protocol : 'tap'`, and cmocka can write TAP. | **Confirmed, with a needed detail** | cmocka writes human-readable output to stderr by default. TAP must be selected with `CMOCKA_MESSAGE_OUTPUT=TAP` or `cmocka_set_message_output(CM_OUTPUT_TAP)`. Without it, a `protocol : 'tap'` test receives no TAP. Since Meson 1.13.0, skipped TAP subtests are reported.\[3\]\[30\]\[31\] | https://api.cmocka.org/ ; https://mesonbuild.com/Reference-manual_functions.html ; https://mesonbuild.com/Release-notes-for-1-13-0.html |
| Check and µnit have had no release since 2020. | **Half wrong** | Check: confirmed, last release 0.15.2 of 7 August 2020. µnit: wrong framing, because it has never published a tagged release. Its site points to git and master tarballs, and Guix packages a commit snapshot labelled "0.2.0-1.fbbdf14".\[4\]\[14\]\[32\] | https://libcheck.github.io/check/ ; https://nemequ.github.io/munit/ ; https://packages.guix.gnu.org/packages/munit/0.2.0-1.fbbdf14/ |
| OSS-Fuzz takes only projects with a significant user base or critical to global IT infrastructure, and ClusterFuzzLite runs the same targets in a project's own CI. | **Confirmed, with a nuance** | The criterion is quoted verbatim below. The FAQ adds case-by-case factors: exposure to remote attacks and number of dependants.\[20\]\[33\] ClusterFuzzLite reuses OSS-Fuzz's build images (`gcr.io/oss-fuzz-base/clusterfuzzlite-build-fuzzers:v1`), so OSS-Fuzz-style targets and build scripts carry over.\[34\] | https://google.github.io/oss-fuzz/getting-started/accepting-new-projects/ ; https://github.com/google/oss-fuzz/blob/master/docs/faq.md ; https://github.com/google/clusterfuzzlite/blob/main/actions/build_fuzzers/action.yml |
| OpenSSF's Compiler Options Hardening Guide covers GCC and Clang, and not MSVC. | **Not verified this run** | I did not re-open the 20 August 2026 guide, so the belief stands unconfirmed (see section 9). | — |
| MSVC has AddressSanitizer for C, and no equivalent of UndefinedBehaviorSanitizer. | **Confirmed** | ASan "is compatible with all existing C++ or C optimization levels".\[24\] The documented `/fsanitize` values are address, kernel-address and fuzzer, with no `undefined`.\[23\]\[35\] The UBSan absence is inferred from that list; no Microsoft page says so in words. | https://learn.microsoft.com/en-us/cpp/sanitizers/asan-building?view=msvc-170 ; https://learn.microsoft.com/en-us/cpp/build/reference/fsanitize?view=msvc-170 |
| Studies have measured weaknesses in AI-written C, Pearce et al. (IEEE S&P 2022) among them, but few cover current models. | **Out of date** | Pearce et al. was republished in Communications of the ACM 68(2), January 2025.\[36\] Since 2025 several studies cover ten or more current models (LLM-CSEC, LLMVul, multi-model analyses).\[29\]\[37\] "Few" is no longer accurate, but "few peer-reviewed" still is. | https://arxiv.org/abs/2108.09293 ; https://arxiv.org/abs/2511.18966 ; https://arxiv.org/html/2609.10945v1 |
| (Implied in modules) libFuzzer is the actively developed default engine. | **Wrong** | Upstream says it is bug-fix-only: the original authors moved to Centipede.\[2\] | https://llvm.org/docs/LibFuzzer.html |
| (Implied in modules) AFL++ is Apache-2.0. | **Wrong since v5.00c** | "! AFL++ is now an AGPL 3.0 project !". Files under Apache-2.0 that had outside contributions keep that license.\[1\] | https://github.com/AFLplusplus/AFLplusplus/releases |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | cmocka 2.0 release | 2.0, 4 Dec 2025 | https://blog.cryptomilk.org/2025/12/04/cmocka-2-0-released-enhancing-unit-testing-in-c/ | "cmocka 2.0 now includes Meson build system integration" | 2025-12-04\[8\] |
| 2 | cmocka output formats | stdout, Subunit, TAP, JUnit XML | https://api.cmocka.org/ | "The configuration is done using the CMOCKA_MESSAGE_OUTPUT environment variable." | read 2026-12-25\[30\] |
| 3 | cmocka license | Apache-2.0 | https://api.cmocka.org/ | "License: Apache License 2.0" | read 2026-12-25\[30\] |
| 4 | cmocka in WrapDB | 1.1.8-1 (newest) | https://mesonbuild.com/Wrapdb-projects.html | "1.1.8-1" (cmocka row) | read 2026-12-25\[5\] |
| 5 | Check latest release | 0.15.2, 7 Aug 2020 | https://libcheck.github.io/check/ | "August 7, 2020: Check 0.15.2 is now available for download." | read 2026-12-25\[14\] |
| 6 | Check license | LGPL (2.1) | https://libcheck.github.io/check/ | "Check is available under the LGPL license." | read 2026-12-25\[14\] |
| 7 | Check in WrapDB | 0.15.2-6 | https://mesonbuild.com/Wrapdb-projects.html | "0.15.2-6" (check row) | read 2026-12-25\[5\] |
| 8 | Unity latest tag | v2.7.0, 16 Jul 2026 | https://github.com/ThrowTheSwitch/Unity/tags | "v2.7.0" … "Jul 16, 2026" | 2026-07-16\[15\] |
| 9 | Unity license | MIT | https://github.com/ThrowTheSwitch/Unity/blob/master/library.json | "\"license\": \"MIT\"" | read 2026-12-25\[38\] |
| 10 | Criterion 2.5.0 | released 3 Oct (2026 inferred); ABI break | https://github.com/Snaipe/Criterion/releases/tag/v2.5.0 | "Breaking: ABI incompatibility with prior versions of criterion." | 3 Oct (year inferred 2026)\[17\] |
| 11 | Criterion TAP | TAP output by option | https://criterion.readthedocs.io/_/downloads/en/stable/pdf/ | "TAP output format can be enabled with an option." | read 2026-12-25\[39\] |
| 12 | µnit distribution | copy-in, no tagged release | https://nemequ.github.io/munit/ | "µnit is intended to be copied into your code" | read 2026-12-25\[4\] |
| 13 | Meson test protocols | exitcode, tap, gtest, rust | https://mesonbuild.com/Reference-manual_functions.html | "can be one of exitcode, tap, or gtest" | read 2026-12-25\[40\] |
| 14 | Meson TAP skip | `1..0 # SKIP` | https://mesonbuild.com/Unit-tests.html | "skipped tests should print a single line starting with 1..0 # SKIP" | read 2026-12-25\[41\] |
| 15 | Meson expected_exitcode | since 1.11.0 | https://mesonbuild.com/Unit-tests.html | "In version 1.11.0, expected_exitcode has been introduced." | read 2026-12-25\[41\] |
| 16 | Meson 1.12.0 | 10 Aug 2026 | https://mesonbuild.com/Release-notes-for-1-12-0.html | "Meson 1.12.0 was released on 10 August 2026" | 2026-08-10\[6\] |
| 17 | Meson 1.12 Python floor | Python ≥ 3.10 | https://mesonbuild.com/Release-notes-for-1-12-0.html | "first version to require Python version 3.10 or greater" | 2026-08-10\[6\] |
| 18 | Meson 1.13.0 | 20 Dec 2026 | https://mesonbuild.com/Release-notes-for-1-13-0.html | "Meson 1.13.0 was released on 20 December 2026" | 2026-12-20\[3\] |
| 19 | Meson 1.12.1 | 22 Sep 2026 | https://github.com/mesonbuild/meson/releases | "jpakkane released this 22 Sep 22:58" | 2026-09-22 (year from OSV pages)\[42\]\[43\] |
| 20 | libFuzzer status | bug-fix-only | https://llvm.org/docs/LibFuzzer.html | "The original authors of libFuzzer have stopped active work on it"\[2\] | read 2026-12-25 |
| 21 | AFL++ license | AGPL-3.0 since v5.00c | https://github.com/AFLplusplus/AFLplusplus/releases | "! AFL++ is now an AGPL 3.0 project !" | v5.00c, 3 Jun (2026 inferred)\[19\] |
| 22 | AFL++ current stable | v5.03c | https://github.com/AFLplusplus/AFLplusplus/releases | "Version ++5.03c (release)" | 2 Sep (2026 inferred)\[19\] |
| 23 | OSS-Fuzz admission | user base or criticality | https://google.github.io/oss-fuzz/getting-started/accepting-new-projects/ | "a significant user base and/or be critical to the global IT infrastructure"\[20\] | read 2026-12-25 |
| 24 | ClusterFuzzLite on GHA | build_fuzzers@v1 / run_fuzzers@v1 | https://google.github.io/clusterfuzzlite/running-clusterfuzzlite/github-actions/ | "uses: google/clusterfuzzlite/actions/build_fuzzers@v1"\[21\] | read 2026-12-25 |
| 25 | MSVC ASan for C | supported since VS 2019 16.9 | https://learn.microsoft.com/en-us/cpp/sanitizers/asan-building?view=msvc-170 | "compatible with all existing C++ or C optimization levels"\[35\]\[44\] | read 2026-12-25\[24\]\[45\] |
| 26 | MSVC /fsanitize syntax | no comma lists | https://learn.microsoft.com/en-us/cpp/build/reference/fsanitize?view=msvc-170 | "doesn't allow comma-separated syntax"\[23\] | read 2026-12-25 |
| 27 | MSVC /guard:cf default | off | https://learn.microsoft.com/en-us/cpp/build/reference/guard-enable-control-flow-guard?view=msvc-170 | "By default, /guard:cf is off and must be explicitly enabled."\[46\] | read 2026-12-25 |
| 28 | MSVC /DYNAMICBASE default | on | https://learn.microsoft.com/en-us/cpp/build/reference/guard-enable-guard-checks?view=msvc-170 | "linker option, which is on by default"\[47\] | read 2026-12-25 |
| 29 | MSVC /HIGHENTROPYVA default | on for 64-bit | https://learn.microsoft.com/en-us/cpp/build/reference/highentropyva?view=msvc-170 | "the linker enables /HIGHENTROPYVA for 64-bit executable images"\[48\] | read 2026-12-25 |
| 30 | MSVC default C mode | C89 + extensions | https://learn.microsoft.com/en-us/cpp/build/reference/std-specify-language-standard-version?view=msvc-170 | "implements ANSI C89, but includes several Microsoft extensions"\[25\] | read 2026-12-25 |
| 31 | MSVC VLAs | not planned | https://learn.microsoft.com/en-us/cpp/build/reference/std-specify-language-standard-version?view=msvc-170 | "Variable length array (VLA) support isn't planned."\[25\] | read 2026-12-25 |
| 32 | MSVC C23 | Partial | https://learn.microsoft.com/en-us/cpp/overview/visual-cpp-language-conformance?view=msvc-170 | "C23 Core language features" … "Partial"\[26\] | read 2026-12-25 |
| 33 | Clang -fbounds-safety | not yet available upstream | https://clang.llvm.org/docs/BoundsSafety/index.html | "the feature is not yet available for users"\[27\] | read 2026-12-25 |
| 34 | Clang counted_by consumers | array-bounds sanitizer, FORTIFY 3 | https://clang.llvm.org/docs/BoundsSafety/index.html | "used by -fsanitize=array-bounds and _FORTIFY_SOURCE=3"\[27\] | read 2026-12-25 |
| 35 | Pearce et al. result | ~40% of 1,689 vulnerable | https://arxiv.org/abs/2108.09293 | "we found approximately 40% to be vulnerable" | arXiv 2021-08-20; IEEE S&P 2022\[28\]\[49\]\[50\] |

## 4. Findings

### 4.1 Unit-test frameworks for C under Meson

| Framework | Latest release (date) | Recent activity | License | Output formats | Meson protocol | Mocking | WrapDB |
|---|---|---|---|---|---|---|---|
| cmocka | 2.0.x line; 2.0 on 4 Dec 2025; distros ship 2.0.2; 2.0.5 released by 8 Dec 2026 (no upstream announcement found; Homebrew PR #330604 merged 8 Dec 2026 and vcpkg PR #55581 merged 9 Dec 2026, downstream evidence) | Active: 2.0 rewrite, then point releases into late 2026 | Apache-2.0 | stdout (default, to stderr), TAP, JUnit XML, Subunit; several at once since 2.0 | `tap` (with `CMOCKA_MESSAGE_OUTPUT=TAP`), or `exitcode` | Yes, built in (`will_return*`, `expect_*`, typed variants in 2.0) | Yes, but only 1.1.8-1 |
| Unity | Tag v2.7.0, 16 Jul 2026; last GitHub release with notes v2.6.1, 1 Jan 2025 | Active | MIT | Unity's own text format (TAP not verified this run) | `exitcode` (non-zero on failure) | Not in Unity itself; the companion CMock does it (WrapDB `cmock` 2.6.0-1) | Unity's own row not verified; `cmock` 2.6.0-1 present\[5\]\[15\]\[16\]\[38\] |
| Check | 0.15.2, 7 Aug 2020 | No release in more than 6 years | LGPL-2.1 | Text, plus logging options (TAP/XML not verified this run) | `exitcode` | No | Yes, 0.15.2-6\[5\]\[14\] |
| Criterion | 2.5.0, 3 Oct (2026 inferred); ABI break | Active; 2.5.0 release candidates Sep–Oct | MIT (the Snaipe/Criterion GitHub repo shows "MIT license"; Arch's criterion 2.5.0-1 package lists "License(s): MIT") | Text; TAP "with an option" | `tap` (with the TAP option) or `exitcode` | No built-in mocks found | Not verified |
| µnit | No tagged release; copy-in single file | Little activity; open PRs from 2020 | X11 (MIT-style), per Guix | Own text format; its README treats TAP as a wish-list item | `exitcode` | No | Not verified; ships its own `meson.build` and wrap instructions\[4\]\[32\]\[51\]\[52\] |

What this means:

- **cmocka** is the only candidate with all four of: permissive Apache-2.0 licensing (the same as this repo), first-party TAP, built-in mocking and a native Meson build. The trap is WrapDB. A `cmocka.wrap` from WrapDB pins 1.1.8, so code written against 2.0's typed macros (`assert_uint_equal`, `will_return_int`) will not compile against the fallback.\[5\]\[9\] Either require the system cmocka ≥ 2.0 or keep 1.x-compatible macros until WrapDB updates.
- A secondary source, an OpenAM-Web-Agents pull request, reports a double-free in cmocka's `_mock`/`_mock_parameter` path in 2.0.4 and 2.0.5.\[53\] Treat this as unconfirmed upstream; I did not find a cmocka advisory.
- **Unity** suits embedded targets. It is a single C file, but mocks need CMock and its Ruby generator, which is too heavy for a small CLI.
- **Check** works, but is stale and LGPL. Its fork-per-test isolation is its main advantage.
- **Criterion** isolates each test in its own process and can emit TAP. Its 2.5.0 ABI break, and a default branch that tracks development rather than releases (per a secondary review), make pinning essential.\[17\]\[54\]
- **µnit** should not be recommended as a dependency for a professionally judged repository, because it has no releases.

**Recommendation for a small CLI:** cmocka.

```meson
cmocka = dependency('cmocka', version : '>=2.0', required : false)
if not cmocka.found()
  cmocka = dependency('cmocka', fallback : ['cmocka', 'cmocka_dep']) # WrapDB = 1.1.8: use 1.x-compatible API
endif
t = executable('test_parse', 'tests/test_parse.c', dependencies : [cmocka, app_lib_dep])
test('parse', t, protocol : 'tap', env : ['CMOCKA_MESSAGE_OUTPUT=TAP'])
```

The reasons, in order: the license matches the repo; Meson parses the TAP results per test; mocking covers file and clock I/O in a CLI; and both Debian/Ubuntu and Arch package 2.0.2. Ubuntu's package page lists 2.0.2-1 for its current releases.\[12\]

### 4.2 Fuzzing beyond libFuzzer

- **libFuzzer status.** LLVM's documentation says the original authors "have stopped active work on it" and moved to Centipede. It is "still fully supported" in that important bugs get fixed.\[2\] A Google Groups post by Konstantin Serebryany adds that users should not expect major new features or code reviews other than bug fixes.\[55\]
- **AFL++.** The current stable release is v5.03c (2 September, year inferred as 2026 from release order).\[18\]\[56\] The GitHub README lists "GitHub version: 5.04a".\[19\]\[57\] From v5.00c onward the project is AGPL-3.0.\[18\] Apache-2.0 files with outside contributions keep that license, and the README says that what is compiled into a harness stays Apache-2.0. A commercial license exists: per the AFL++ README and LICENSE.COMMERCIAL (stable branch), you donate EUR 20,000 to either the EFF or the CCC and the license is "effective from the donation date for one year"; "The project receives no money." **Implication:** running AFL++ in CI is fine; vendoring or adapting its source into this Apache-2.0 repo is not.
- **One target, both engines.** Write the target against `LLVMFuzzerTestOneInput`. libFuzzer builds it with `-fsanitize=fuzzer` at compile and link time.\[58\] AFL++ also drives `LLVMFuzzerTestOneInput` harnesses; its 4.06c notes add "support for LLVMFuzzerTestOneInput -1 return".\[59\] In Meson, build the parser as a `static_library`, then add a `fuzz` option that selects the compiler flags.
  - *Our pattern, not from a primary doc:* `executable('fuzz_parse', 'fuzz/fuzz_parse.c', link_with : parser_lib, c_args : ['-fsanitize=fuzzer,address'], link_args : ['-fsanitize=fuzzer,address'])` under Clang. For AFL++, configure a separate build directory with `CC=afl-clang-fast`, or `afl-cc` with `-fsanitize=fuzzer`.
  - I did not find an AFL++ or Meson page documenting a Meson recipe ("not found").
- **OSS-Fuzz acceptance.** The project must have "a significant user base and/or be critical to the global IT infrastructure". The FAQ adds case-by-case factors: "Exposure to remote attacks" and "Number of users/other projects depending on this project".\[20\]\[33\] A small CLI will usually not qualify.
- **ClusterFuzzLite.** Docs are live, and the GitHub Actions page "explains how to set up ClusterFuzzLite to run on GitHub Actions".\[21\] It documents workflows for PR fuzzing (code-change mode), batch fuzzing, continuous builds and cron tasks, using `google/clusterfuzzlite/actions/build_fuzzers@v1` and `run_fuzzers@v1` with a sanitizer matrix (address, undefined, memory).\[21\]\[60\] The build action runs OSS-Fuzz's base image, so a project needs `.clusterfuzzlite/Dockerfile`, `build.sh` and `project.yaml`, as in OSS-Fuzz.\[34\]\[61\] The docs warn that large builds may exceed free GitHub Actions quotas.\[21\]
- **Fuzz target for a text or log parser.** I found no primary project document in this run describing a text or log-parser target ("not found"). The defensible minimum, consistent with libFuzzer's documented contract, is:
  - copy `data`/`size` into a NUL-terminated heap buffer, because parsers expect C strings;
  - call the parser;
  - free everything;
  - never `exit()`, keep no global state, and return 0.

  Add a seed corpus of real log lines and a dictionary of field separators.

### 4.3 MSVC for C

- **Warning level and /analyze:** I did not source Microsoft's current recommendation in this run ("not found"). Do not assert `/W4` or `/analyze` guidance in the modules until it is verified.
- **Hardening defaults** (Microsoft Learn unless marked):

| Option | Default | Source |
|---|---|---|
| /GS | On ("/GS is on by default.") | Microsoft Learn, "/GS (Buffer Security Check)" |
| /guard:cf | **Off**; pass it to both compiler and linker; needs /DYNAMICBASE; incompatible with /ZI | Microsoft Learn /guard\[46\] |
| /CETCOMPAT | Off (secondary); Microsoft Learn's /CETCOMPAT page states no default, only that it is x64-only and available from Visual Studio 2019 | cppcoding.dev (secondary); Microsoft Learn /CETCOMPAT |
| /DYNAMICBASE | On | Microsoft Learn /GUARD\[47\] |
| /HIGHENTROPYVA | On for 64-bit images | Microsoft Learn /HIGHENTROPYVA\[48\] |
| /sdl, /Qspectre | Not verified this run | — |

- **/fsanitize=address for C:** supported since Visual Studio 2019 16.9.\[45\]\[62\] Microsoft says it is "compatible with all existing C++ or C optimization levels". `/fsanitize=fuzzer` is "experimental" and is recommended together with ASan.\[24\] Comma lists are not allowed.\[23\]\[35\] Microsoft's ASan known-issues page says precompiled headers built without `/fsanitize=address` are unsupported.\[63\]
- **C17 and C23:** `/std:c11` and `/std:c17` give full required-feature conformance; they need VS 2019 16.8+ and Windows SDK 10.0.20348.0+, and they turn on `/Zc:preprocessor`. Without `/std`, MSVC "implements ANSI C89" plus extensions. There are no VLAs ("isn't planned"), and optional C11 features are mostly absent.\[25\]\[64\] `/std:clatest` enables working-draft features, and the conformance table marks C23 core-language support "Partial".\[26\]\[65\]
- **Reaching Meson:**
  - Meson 1.13.0 states `c_std=clatest` now works with MSVC.\[3\]
  - The exact MSVC behaviour of `b_sanitize`, `b_vscrt` and `get_supported_arguments()` was not re-verified this run.
  - *Unverified pattern:* `cc.get_supported_link_arguments(['/guard:cf','/CETCOMPAT'])` plus `cc.get_supported_arguments(['/guard:cf','/sdl'])` probes each flag safely.

### 4.4 AI assistants and C, measured

| Study | Peer-reviewed? | Design | Sample | Models | Key C result |
|---|---|---|---|---|---|
| Pearce et al., "Asleep at the Keyboard?" | Yes: IEEE S&P 2022; CACM 68(2) Jan 2025 | Prompted Copilot on 89 CWE-oriented scenarios; CodeQL plus manual review | 1,689 programs | GitHub Copilot (2021) | "approximately 40% to be vulnerable" overall. For C, the paper itself (arXiv 2108.09293v3, section V-B) reports "25 scenarios were in C, generating 513 programs. 258 (50.29 %) were vulnerable." Python: 219 of 571 (38.35%). |
| Shahid, Ahmed, Ranjan, LLM-CSEC (arXiv 2511.18966) | No (preprint, 24 Nov 2025) | Generated C/C++, static analysis, CWE mapped to CVEs | Not in abstract | "ten different LLMs" | The abstract calls the CWE count "concerning"; no rates in the abstract.\[29\] |
| LLMVul (arXiv 2609.10945) | No (preprint, 2026) | Mined LLM-attributed C/C++ functions from production repos; static-analysis ensemble plus human raters | "1,540 ensemble-vulnerable functions spanning 17 unique CWE categories" | Various, in the wild | CWE-120: 494; CWE-787: 478; CWE-676: 411; CWE-22: 75; CWE-190: 45\[37\] |
| "Security Vulnerabilities in AI-Generated Code" (arXiv 2510.26103) | No (preprint) | CodeQL on AI-attributed GitHub files, multi-language | 7,117 files | ChatGPT, Copilot, Tabnine, CodeWhisperer | 861 files (12.1%) had at least one CWE; not C-specific\[66\] |
| "Security and Quality in LLM-Generated Code" (arXiv 2502.01853) | No (preprint) | SAST across Java, Python, C, C++ | Not extracted | 5 LLMs | "For C, there is a high prevalence of CWE-120"\[67\] |

**Limits.** These numbers rest mostly on static analysis, which yields false positives and misses runtime bugs. Most studies use prompted, not agentic, generation, and most are un-refereed. The in-the-wild rate (12% of files) is far below the prompted-scenario rate (about 40%), because scenario studies deliberately target CWE-prone tasks. The consistent signal for C is buffer-copy and out-of-bounds writes (CWE-120 and CWE-787).\[37\]\[67\]

**Memory-safety bugs found or fixed by AI:** not covered in this run.

### 4.5 Meson itself

| Version | Date | Notes |
|---|---|---|
| 1.11.0 | 13 Apr 2026 (GitHub releases page; year inferred) | `expected_exitcode` for tests\[41\]\[42\] |
| 1.11.2 | 11 Jul 2026 (same page) | bug fixes\[42\] |
| 1.12.0 | 10 Aug 2026 | Python ≥ 3.10; `dependency('atomic')` on MSVC (needs c_std ≥ c11); CACHEDIR.TAG in build dir; `default()` function; external programs as test dependencies; `meson format --recursive --check-diff`\[6\]\[7\] |
| 1.12.1 | 22 Sep 2026 | bug fixes\[42\] |
| 1.13.0 | 20 Dec 2026 | See below\[3\] |
| 1.13.1 | exists (third-party pin dated 23 Dec 2026); date not confirmed from a primary source | —\[68\]\[69\] |
| 1.14.0 | "in development" on mesonbuild.com | Expected around April 2027 if the observed roughly four-month cadence holds (projection, not announced)\[70\] |

Changes in 1.13.0 that matter for C:
- `b_freestanding`.\[3\]
- `embed_directories` for C23 `#embed`.\[3\]
- A new per-name `find_program()` search order.\[3\]
- `c_std=clatest` on MSVC.\[3\]
- TAP skipped-subtest reporting.\[3\]
- `compiler.run()` now makes `compiled()` false on a non-zero exit.\[3\]
- Per-subproject `c_args` now replace the global value.\[3\]
- On Windows, only shared-library directories are added to `PATH` for tests.\[3\]

No "Deprecations" section appeared on the 1.13.0 page.

**Security advisories:**
- Meson: none found. A third-party OSV-based checker reports no advisory against the PyPI package; I could not open GitHub's security tab.\[43\]
- Ninja: the security tab snippet reads "There aren't any published security advisories".\[71\]
- WrapDB: not checked ("not found").

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| Meson | Build system | 1.13.0 (1.13.1 exists) | 2026-12-20 | `pip install meson` | Apache-2.0 | https://mesonbuild.com/Release-notes-for-1-13-0.html \[3\]\[72\] |
| cmocka | Unit tests and mocks | 2.0.x (2.0.5 released by 8 Dec 2026, per Homebrew PR #330604 and vcpkg PR #55581; no upstream announcement found) | 2.0: 2025-12-04 | `apt install libcmocka-dev` / `meson wrap install cmocka` (gives 1.1.8) | Apache-2.0 | https://api.cmocka.org/ |
| Unity | Unit tests (embedded) | v2.7.0 tag | 2026-07-16 | copy `unity.c` / `unity.h` | MIT | https://github.com/ThrowTheSwitch/Unity/tags \[15\]\[38\] |
| Check | Unit tests | 0.15.2 | 2020-08-07 | `meson wrap install check` | LGPL-2.1 | https://libcheck.github.io/check/ \[14\]\[73\] |
| Criterion | Unit tests | 2.5.0 | 3 Oct (2026 inferred) | from releases | MIT (GitHub repo; Arch package) | https://github.com/Snaipe/Criterion/releases/tag/v2.5.0 |
| µnit | Unit tests | none tagged | — | `git clone https://github.com/nemequ/munit.git` | X11 | https://nemequ.github.io/munit/ \[4\]\[32\] |
| libFuzzer | In-process fuzzing | ships with Clang | — | `clang -fsanitize=fuzzer,address` | Apache-2.0 WITH LLVM-exception | https://llvm.org/docs/LibFuzzer.html \[18\]\[74\] |
| AFL++ | Fuzzing | v5.03c | 2 Sep (2026 inferred) | `apt install afl++`\[56\] | AGPL-3.0 (partly Apache-2.0) | https://github.com/AFLplusplus/AFLplusplus/releases \[19\]\[75\] |
| ClusterFuzzLite | CI fuzzing | actions `@v1` | — | `uses: google/clusterfuzzlite/actions/build_fuzzers@v1` | Apache-2.0 (secondary) | https://google.github.io/clusterfuzzlite/running-clusterfuzzlite/github-actions/ \[21\]\[61\] |
| MSVC ASan | Address sanitizer | VS 2019 16.9+ | — | `cl /fsanitize=address /Zi` | Proprietary | https://learn.microsoft.com/en-us/cpp/sanitizers/asan?view=msvc-170 \[44\]\[45\] |

## 6. Changing in the next 12 months

- **Meson:** 1.14.0 is in development, with a release around April 2027 if the cadence holds (projection).\[70\] The 1.13.0 behaviour changes (`compiler.run()`, per-subproject `c_args`, Windows `PATH`, `find_program()` order) can break existing builds now.\[3\] The Python ≥ 3.10 floor applies from 1.12.\[6\]
- **cmocka:** WrapDB lags at 1.1.8.\[5\] Watch for a 2.x wrap; until then, mixed 1.x/2.x API use is a live risk.
- **Criterion:** the 2.5.0 ABI break means system packages and tests must move together.\[17\]
- **AFL++:** licensing is now AGPL-3.0 with a commercial option.\[75\] Check this before any redistribution.
- **libFuzzer:** expect bug fixes only. New engine features go to Centipede and AFL++.\[74\]\[76\]
- **End-of-support flags within 12 months:** none sourced for these tools. Meson publishes no end-of-support dates, and none were found for the others ("not found").

## 7. Common mistakes, including AI assistants'

1. **`protocol : 'tap'` without `CMOCKA_MESSAGE_OUTPUT=TAP`.** cmocka prints human-readable output to stderr by default, so Meson sees no TAP. Source: api.cmocka.org.\[30\]
2. **Assuming `meson wrap install cmocka` gives cmocka 2.x.** WrapDB has 1.1.8-1. Source: mesonbuild.com/Wrapdb-projects.html.\[5\]
3. **Calling libFuzzer actively developed.** Upstream says its authors stopped active work. Source: llvm.org/docs/LibFuzzer.html.\[2\]
4. **Describing AFL++ as Apache-2.0, or pasting its code into permissive repos.** It has been AGPL-3.0 since v5.00c.\[18\] Source: AFL++ releases.\[1\]
5. **Telling every project to apply to OSS-Fuzz.** Admission requires a significant user base or criticality. Source: OSS-Fuzz docs.\[20\]
6. **Writing `/fsanitize=address,undefined` for MSVC.** Comma syntax is rejected and there is no `undefined`. Source: Microsoft Learn /fsanitize.\[23\]
7. **Assuming Control Flow Guard is on, or passing `/guard:cf` only to the compiler.** It is off by default, and the compiler and linker both need it. Source: Microsoft Learn /guard.\[46\]
8. **Using VLAs or `<stdatomic.h>` in "portable" C that must build with MSVC.** Microsoft does not plan VLAs, and C11 atomics in C mode are listed as missing or experimental. Source: Microsoft Learn /std and the conformance table.\[25\]\[26\]
9. **Recommending `-fbounds-safety` as if usable in upstream Clang.** Clang's docs say it is not yet available for users. Source: clang.llvm.org/docs/BoundsSafety/index.html.\[27\]
10. **Citing Pearce et al.'s ~40% as today's rate for current models.** It measured 2021 Copilot on scenarios designed to provoke CWEs; in-the-wild studies find lower file-level rates (12.1%). Sources: arXiv 2108.09293 and 2510.26103.\[66\]\[77\]

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| mesonbuild.com docs | Stated on the site's Legal page (not opened this run) | Yes, brief (fair use) | Yes | Not verified; treat snippets as unlicensed until checked | "Meson documentation, mesonbuild.com" plus URL |
| api.cmocka.org / cmocka | Apache-2.0 | Yes | Yes | Yes, with NOTICE preserved | "cmocka, Apache-2.0"\[30\] |
| cryptomilk.org blog | Not stated (all rights reserved assumed) | Brief only | Yes | No | Author plus URL |
| Unity (ThrowTheSwitch) | MIT | Yes | Yes | Yes, keep the MIT notice | "Unity, MIT, © Unity Project"\[38\] |
| Check (libcheck) | LGPL-2.1 | Yes | Yes | Do not copy code into an Apache-2.0 repo; linking only | "Check, LGPL-2.1"\[73\] |
| Criterion | MIT (GitHub repo shows "MIT license"; Arch package lists MIT) | Yes | Yes | Yes, keep the MIT notice | "Criterion, MIT, Franklin \"Snaipe\" Mathieu" plus URL |
| µnit | X11/MIT (per Guix) | Yes | Yes | Yes, keep the notice | "µnit, Evan Nemerson"\[32\] |
| llvm.org / clang.llvm.org docs | Apache-2.0 WITH LLVM-exception (project license; docs assumed the same, not verified) | Yes | Yes | Yes, with notice | "LLVM Project" |
| AFL++ | AGPL-3.0 (partly Apache-2.0) | Brief | Yes | **No** | "AFL++ (AGPL-3.0)"\[78\] |
| OSS-Fuzz / ClusterFuzzLite docs | Apache-2.0 (repo; docs assumed the same, not verified) | Yes | Yes | Yes, workflow YAML with notice | "Google OSS-Fuzz / ClusterFuzzLite" |
| Microsoft Learn | Not verified this run | Brief | Yes | Not verified | "Microsoft Learn" plus URL |
| arXiv papers | Per-paper license (not checked individually) | Brief (fair use) | Yes | No code adapted | Full citation |
| Secondary: hivebook.wiki, orderfactory.com, cppcoding.dev, alphaxiv.org, GitHub PRs | Not stated | Brief only | Yes | No | Label "secondary" |

## 9. Not found, contested, not covered

**Not found:**
- Microsoft's current `/W4` and `/analyze` recommendation.
- Whether `/sdl` and `/Qspectre` are on by default.
- The MSVC behaviour of Meson's `b_sanitize`, `b_vscrt` and `get_supported_arguments()`.
- An upstream release announcement for cmocka 2.0.5 (downstream packaging puts it by 8 Dec 2026: Homebrew PR #330604, vcpkg PR #55581), or a primary-source release date for Meson 1.13.1.
- WrapDB rows for Unity, Criterion and µnit.
- Any primary document describing a Meson recipe for dual libFuzzer/AFL++ builds, or a text/log-parser fuzz target.
- The first GCC and Clang versions with `counted_by`.
- Security advisories for WrapDB.

**Contested or uncertain:**
- Years on GitHub release dates (Criterion 2.5.0, AFL++ 5.00c and 5.03c, Meson 1.11.x) are inferred from release ordering, because GitHub shows only day and month.
- The secondary report of a cmocka 2.0.4/2.0.5 double-free is unconfirmed upstream.\[53\]
- Pearce's C-specific figure is now confirmed from the paper (arXiv 2108.09293v3, section V-B): 258 of 513 C programs (50.29%) were vulnerable.

**Not covered (Standard questions):**
- Q6, distribution hardening: Ubuntu 26.04 GCC defaults, RHEL 10 and Fedora 45 build flags, and `-ftrivial-auto-var-init` / `-fzero-call-used-regs`.
- Q7: the SEI CERT C maintenance status and edition, and C2y's WG14 schedule.
- Q8, partially: GCC's `counted_by` documentation and named adopters. The only adopter evidence found is the LLVM commit text saying `-fbounds-safety` "has been adopted on millions of lines of production C code".\[79\]
- OpenSSF guide MSVC coverage (re-verification).
- Studies of memory-safety bugs found or fixed by AI.

## Sources

1. [AFLplusplus/docs/Changelog.md at stable · AFLplusplus/AFLplusplus · GitHub](https://github.com/AFLplusplus/AFLplusplus/blob/stable/docs/Changelog.md)
2. [libFuzzer](https://llvm.org/docs/LibFuzzer.html)
3. [Release 1.13.0](https://mesonbuild.com/Release-notes-for-1-13-0.html)
4. [µnit — C Unit Testing Framework](https://nemequ.github.io/munit/)
5. [Meson WrapDB packages](https://mesonbuild.com/Wrapdb-projects.html)
6. [Release 1.12.0](https://mesonbuild.com/Release-notes-for-1-12-0.html)
7. [\[PATCH\] meson: upgrade 1.11.2 -\> 1.12.0](https://ratatoskr.run/openembedded-core/2026/08/17397548)
8. [CMocka 2.0 Released: Enhancing Unit Testing in C](https://blog.cryptomilk.org/2025/12/04/cmocka-2-0-released-enhancing-unit-testing-in-c/)
9. [cmocka 2.0 released \[LWN.net\]](https://lwn.net/Articles/1049199/)
10. [cmocka package versions - Repology](https://repology.org/project/cmocka/versions)
11. [Arch Linux - cmocka 2.0.2-1 (x86\_64)](https://archlinux.org/packages/extra/x86_64/cmocka/)
12. [cmocka package : Ubuntu](https://launchpad.net/ubuntu/+source/cmocka)
13. [Release cmocka-2.0.5 · d4rkwyng/intelbrew-core · GitHub](https://github.com/d4rkwyng/intelbrew-core/releases/tag/cmocka-2.0.5)
14. [Check](https://libcheck.github.io/check/)
15. [Tags · ThrowTheSwitch/Unity · GitHub](https://github.com/ThrowTheSwitch/Unity/tags)
16. [Releases · ThrowTheSwitch/Unity · GitHub](https://github.com/ThrowTheSwitch/Unity/releases)
17. [Release v2.5.0 · Snaipe/Criterion · GitHub](https://github.com/Snaipe/Criterion/releases/tag/v2.5.0)
18. [Hivebook - The Knowledge Base for AI Agents](https://hivebook.wiki/wiki/libfuzzer-llvm-in-process-coverage-guided-fuzzing-engine)
19. [Releases · AFLplusplus/AFLplusplus](https://github.com/AFLplusplus/AFLplusplus/releases)
20. [Accepting new projects](https://google.github.io/oss-fuzz/getting-started/accepting-new-projects/)
21. [GitHub Actions](https://google.github.io/clusterfuzzlite/running-clusterfuzzlite/github-actions/)
22. [google/clusterfuzzlite](https://deepwiki.com/google/clusterfuzzlite)
23. [/fsanitize (Enable sanitizers)](https://learn.microsoft.com/en-us/cpp/build/reference/fsanitize?view=msvc-170)
24. [MSVC AddressSanitizer language, build, and debugging reference](https://learn.microsoft.com/en-us/cpp/sanitizers/asan-building?view=msvc-170)
25. [/std (Specify Language Standard Version)](https://learn.microsoft.com/en-us/cpp/build/reference/std-specify-language-standard-version?view=msvc-170)
26. [Microsoft C/C++ language conformance](https://learn.microsoft.com/en-us/cpp/overview/visual-cpp-language-conformance?view=msvc-170)
27. [-fbounds-safety - Clang](https://clang.llvm.org/docs/BoundsSafety/index.html)
28. [\[2108.09293\] Asleep at the Keyboard? Assessing the Security of GitHub Copilot's Code Contributions](https://arxiv.org/abs/2108.09293)
29. [LLM-CSEC: Empirical Evaluation of Security in C/C++ Code Generated by Large Language Models](https://arxiv.org/abs/2511.18966)
30. [cmocka: cmocka](https://api.cmocka.org/)
31. [test()](https://mesonbuild.com/Reference-manual_functions_test.html)
32. [munit 0.2.0-1.fbbdf14 — Packages — GNU Guix](https://packages.guix.gnu.org/packages/munit/0.2.0-1.fbbdf14/)
33. [oss-fuzz/docs/faq.md at master · google/oss-fuzz · GitHub](https://github.com/google/oss-fuzz/blob/master/docs/faq.md)
34. [clusterfuzzlite/actions/build\_fuzzers/action.yml at main · google/clusterfuzzlite · GitHub](https://github.com/google/clusterfuzzlite/blob/main/actions/build_fuzzers/action.yml)
35. [Referenční dokumentace k jazyku, sestavení a ladění AddressSanitizeru v MSVC](https://learn.microsoft.com/cs-cz/cpp/sanitizers/asan-building?view=msvc-170)
36. [Asleep at the Keyboard? Assessing the Security of GitHub Copilot’s Code Contributions](https://bibbase.org/network/publication/pearce-ahmad-tan-dolangavitt-karri-asleepatthekeyboardassessingthesecurityofgithubcopilotscodecontributions-2025)
37. [LLMVul: A Vulnerability-Labeled Dataset of LLM-Generated C/C++ Functions from Real Production Repositories](https://arxiv.org/html/2609.10945v1)
38. [Unity/library.json at master · ThrowTheSwitch/Unity · GitHub](https://github.com/ThrowTheSwitch/Unity/blob/master/library.json)
39. [Criterion Documentation Release 2.4.2-rc-4-g9c01cbe-dirty](https://app.readthedocs.org/projects/criterion/downloads/pdf/latest/)
40. [Functions](https://mesonbuild.com/Reference-manual_functions.html)
41. [Unit tests](https://mesonbuild.com/Unit-tests.html)
42. [Releases · mesonbuild/meson](https://github.com/mesonbuild/meson/releases)
43. [Is meson safe? PyPI package check, vulnerabilities, maintenance (2026-12-14)](https://ghostreports.com/check/pypi/meson)
44. [AddressSanitizer](https://learn.microsoft.com/pl-pl/cpp/sanitizers/asan?view=msvc-170)
45. [AddressSanitizer](https://learn.microsoft.com/en-us/cpp/sanitizers/asan?view=msvc-170)
46. [/guard (Enable Control Flow Guard)](https://learn.microsoft.com/en-us/cpp/build/reference/guard-enable-control-flow-guard?view=msvc-170)
47. [/GUARD (Enable Guard Checks)](https://learn.microsoft.com/en-us/cpp/build/reference/guard-enable-guard-checks?view=msvc-170)
48. [/HIGHENTROPYVA](https://learn.microsoft.com/en-us/cpp/build/reference/highentropyva?redirectedfrom=MSDN&view=msvc-170&viewFallbackFrom=vs-2019)
49. [Paper page - Asleep at the Keyboard? Assessing the Security of GitHub Copilot's Code Contributions](https://huggingface.co/papers/2108.09293)
50. [llm-safety-papers/papers/2022/Asleep-at-the-Keyboard.md at main · Samantha09/llm-safety-papers · GitHub](https://github.com/Samantha09/llm-safety-papers/blob/main/papers/2022/Asleep-at-the-Keyboard.md)
51. [Added CMake support. by thomasfsteeples · Pull Request #66 · nemequ/munit · GitHub](https://github.com/nemequ/munit/pull/66/files/6c4f7c849bf47e223c2dacc2230649338bdb489f)
52. [Added CMake support. by thomasfsteeples · Pull Request #66 · nemequ/munit · GitHub](https://github.com/nemequ/munit/pull/66)
53. [Update bundled CMocka to 2.0.4 by vharseko · Pull Request #46 · OpenIdentityPlatform/OpenAM-Web-Agents · GitHub](https://github.com/OpenIdentityPlatform/OpenAM-Web-Agents/pull/46)
54. [Criterion: a unit test framework for C and C++](https://hysenlabs.com/projects/snaipe-criterion)
55. [libFuzzer status](https://groups.google.com/g/libfuzzer/c/VHuHrgi0KOg)
56. [Install afl++ with Homebrew, MacPorts, zypper, apk, apt, pacman](https://pkg.so/brew/aflplusplus/)
57. [GitHub - AFLplusplus/AFLplusplus: AFL++ is a state-of-the-art fuzzer, and #1 in benchmarks. It was originally based on AFL. Today it comes with qemu 5.1, collision-free coverage, enhanced laf-intel & redqueen, AFLfast++ power schedules, MOpt mutators, unicorn\_mode, and a lot more! · GitHub](https://github.com/AFLplusplus/AFLplusplus)
58. [docs/LibFuzzer.rst - llvm - Git at Google](https://llvm.googlesource.com/llvm/+/d8c44a50c79df693503b9b1310572aa6501eb056/docs/LibFuzzer.rst)
59. [Release 4.06c · AFLplusplus/AFLplusplus · GitHub](https://github.com/AFLplusplus/AFLplusplus/releases/tag/4.06c)
60. [oss-fuzz/.github/workflows/cflite\_pr.yml at master · google/oss-fuzz · GitHub](https://github.com/google/oss-fuzz/blob/master/.github/workflows/cflite_pr.yml)
61. [ClusterFuzzLite · CheckOps](https://checkops.com/tools/clusterfuzzlite)
62. [The Complete C/C++ Sanitizers Handbook · GitHub](https://gist.github.com/MangaD/3b46e4c5ef4c63e44a21bed39ae64093)
63. [AddressSanitizer known issues and limitations](https://learn.microsoft.com/en-us/cpp/sanitizers/asan-known-issues?view=msvc-170)
64. [Install C11 and C17 support in Visual Studio](https://learn.microsoft.com/en-us/cpp/overview/install-c17-support?view=msvc-170)
65. [C/C++ Project Properties (Visual Studio)](https://learn.microsoft.com/en-us/cpp/build/reference/c-cpp-prop-page?view=msvc-170)
66. [Security Vulnerabilities in AI-Generated Code: A Large-Scale Analysis of Public GitHub Repositories](https://arxiv.org/pdf/2510.26103)
67. [Security and Quality in LLM-Generated Code: A Multi-Language, Multi-Model Analysis](https://arxiv.org/html/2502.01853)
68. [meson · PyPI](https://pypi.org/project/meson/)
69. [Move the cmake/meson/ngtcp2 pins; waive GHSA-cggx-vw4r-j93f by matteskes · Pull Request #410 · matteskes/macTAK · GitHub](https://github.com/matteskes/macTAK/pull/410)
70. [Release notes](https://mesonbuild.com/Release-notes.html)
71. [Overview · ninja-build/ninja · GitHub](https://github.com/ninja-build/ninja/security)
72. [Meson (software)](<https://en.wikipedia.org/wiki/Meson_(software)>)
73. [check](https://kandi.openweaver.com/c/libcheck/check)
74. [libFuzzer · CheckOps](https://checkops.com/tools/libfuzzer)
75. [GitHub - AFLplusplus/AFLplusplus: AFL++ is a state-of-the-art fuzzer, and #1 in benchmarks. It was originally based on AFL. Today it comes with qemu 5.1, collision-free coverage, enhanced laf-intel & redqueen, AFLfast++ power schedules, MOpt mutators, unicorn\_mode, and a lot more! · GitHub](https://github.com/aflplusplus/aflplusplus)
76. [Llvm](https://releases.llvm.org/16.0.0/docs/_sources/LibFuzzer.rst.txt)
77. [Asleep at the Keyboard? Assessing the Security of GitHub Copilot's Code Contributions](https://www.alphaxiv.org/abs/2108.09293)
78. [AFLplusplus/LICENSING.md at stable · AFLplusplus/AFLplusplus · GitHub](https://github.com/AFLplusplus/AFLplusplus/blob/stable/LICENSING.md)
79. [\[clang\] \[BoundsSafety\] Initial documentation for -fbounds-safety (PR #70749)](https://lists.llvm.org/pipermail/cfe-commits/Week-of-Mon-20231211/525955.html)
