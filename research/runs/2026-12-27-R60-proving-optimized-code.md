# Verification: R60 proving optimized code (2026-12-27)

The owner ran the prompt on claude.ai and attached the report on 2026-12-27. The report below is unedited.

Checked 2026-12-27 for the module `proving-fast-code`, on a 4-core Linux cloud machine. **Nothing ran on
Windows:** Windows facts were read at Microsoft and at each tool's own pages. Of 26 claims, 16 were
verified, 6 were contradicted in whole or part, and 4 couldn't be verified and aren't used. 12 more rows
are gaps the report left, or tools it missed, that a source or a run filled at least in part.

| Claim | Result | Source opened |
|---|---|---|
| CBMC proves two functions equal up to a loop bound | verified, and run: two bit counters over all 32-bit inputs, and two array sums up to 8 items | CBMC 5.95.1 and 6.11.0, run here |
| Which CBMC options are needed, left unverified by the report | filled: since 6.0 the unwinding, bounds, pointer, overflow, shift and division checks are on by default. In 5.95.1, which Ubuntu 24.04 packages, `--unwind 2` alone passed a sum we had broken | CBMC changelog and manual page; both versions run |
| CBMC 6 on Windows, left unverified by the report | filled: 6.11.0 has a Windows `.msi`, and needs the Visual C++ runtime | CBMC README; the release's file |
| How the bound affects time | filled by a run: 11 s for sums up to 6 items, 44 s for 8, in 5.95.1 | Run here |
| Kani's version and that it is a bounded checker for Rust | verified: 0.69.0, 2026-12-22; run, and a bound that is too low fails by default | crates.io; Kani's tutorial; run here |
| Kani on Windows, left unverified by the report | filled: its installer covers Linux and macOS only; WSL 2 is the way on Windows | Kani's install guide |
| Kani found bugs that tests and fuzzing missed | verified: eleven bugs in four Rust projects, counted by its own authors; one had survived differential testing | arXiv 2607.01504, full text |
| Alive2 is bounded, and has no numbered releases | contradicted in part: it is bounded, but tags v19.0, v20.0 and v21.0 exist; it must be built with LLVM | Alive2 README and tags; PLDI 2021 paper, read by hand |
| 46 of 65 rewrites a checker approved failed a deeper check | verified: Alive2 at its default loop bound; 32 gave wrong results when run | arXiv 2612.19294 |
| CrossHair compares two Python functions, with no guarantee | verified; its page now says Python 3.10 or later, not 3.9 | CrossHair docs; PyPI 0.0.118 |
| CrossHair missed a fault planted at one value | contradicted in part: missed at its default of 5 uninteresting iterations, found in 3.4 s at 50 | Run here |
| Whether random tests find the same fault, not covered | filled by a run: Hypothesis 6.179.0 found it in 9 of 10 runs, since it reads constants from the source; it missed one with a computed trigger in 20,000 examples, which CrossHair found in 0.3 s | Hypothesis changelog; run here |
| Trying every 32-bit input as the plain alternative, not covered | filled by a run: all 4,294,967,296 inputs took 61 s with gcc 13.3 `-O2` and 10 s with `-O3 -march=x86-64-v3`, one core | Run here; Bruce Dawson, 2014 |
| bubblewrap keeps the candidate from the judge with `/` bound read-only and named folders hidden | contradicted in part: with `/` bound, a judge file in any folder not named was read; binding only `/usr` and the candidate kept it out | bubblewrap README and manual; run here |
| bubblewrap's cost, and the scorer inside it, not covered | filled by a run: about 3 ms a start; a candidate that ran the reference's own code failed inside the box | Run here |
| Ubuntu 24.04 limits unprivileged user namespaces, not covered | filled: an ordinary user may need an AppArmor profile; our runs were as root | Ubuntu 24.04 release notes |
| Windows Sandbox: defaults, editions, folders | verified: networking and clipboard on, mapped folders writable by default, not on Home, one at a time | Microsoft Learn: overview, configuration, install |
| `wsb exec` from Windows 11 24H2 | verified: returns the exit code but not the output. One Microsoft example writes `Disabled`, where the reference gives `Disable` | Microsoft Learn: command line, configuration |
| WSL 2 as the box on Windows Home, not covered | filled: it mounts Windows drives by default, so it needs `bwrap` inside | Microsoft Learn: WSL settings |
| Container options for no network and a read-only system, left unverified by the report | filled from the manuals; not run, as no daemon was available | Docker and Podman docs |
| PyTSAN has no release | contradicted: 0.1.0 is on PyPI (2026-12-16), Linux, Python 3.13 and 3.14. Our runs gave the same warnings, about Python's own `threading`, with and without a lock | PyPI; PyTSAN README; run here |
| Blanket scripts thread orderings | verified: 1.0 (2026-05-16); only for its own wrapped primitives | PyPI |
| No tool explores Python thread orderings | contradicted: frontrun 0.8.0 (2026-11-25) and interleave-test 0.1.0 say they do. Neither was run | PyPI; frontrun README |
| Microsoft's cpp-systematic-testing is unfinished | verified: "work-in-progress", no tags, Windows and Linux; code must be instrumented | Its README |
| An ordering tool that needs no code change, not covered | filled: rr's chaos mode, Linux, one core at a time | rr's site and manual |
| An ordering explorer for Go or Node.js | none found; the module says so | Go module index; npm |
| Optuna for settings search | verified: 5.1.0, 2026-11-16 | PyPI |
| BOLT works on Linux programs only | verified: ELF files on x86-64 and AArch64 | BOLT README |
| BOLT adds up to 15.0% | unverifiable: the abstract gives 20.4% and 8.0%; not used | BOLT paper, abstract |
| Go's profile-guided builds gain 2 to 14% | verified: Go's own figure | go.dev |
| Tuning on one machine doesn't carry to another | verified; the module cites `owa-audit` | arXiv 2607.01211 |
| Agents' performance pull requests: 45.7% against 63.6% with validation | verified; it compares agents with people, not tuned with plain code; not used | arXiv 2512.21757 |
| Whether tuned code is harder to maintain is contested | contradicted in part: that study doesn't measure it. The study of 570 issues saw harm only to maintainability, readability and simplification, and its title in the report is shortened | IEEE TSE, DOI 10.1109/tse.2022.3167628, read by hand |
| JavaScript speed fixes are small and hardly change complexity | verified; not used | Selakovic and Pradel, ICSE 2016, read by hand |
| Keep the simple version as the test | verified: CPython's rule for C modules, and checkasm | PEP 399; checkasm's site |
| When to delete the fast version | unverifiable: no published rule found; the module calls it our own policy | None |
| Hours a proof takes in practice | unverifiable: no published figure found, and the module says so | None |
| Dafny, SAW with AWS-LC, BoringSSL, Landlock, Halide, CHESS, AppContainer | unverifiable here: not opened; not used | None |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R60 · FORM: research-result v1
Save as: R60-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R60: Proving optimized code right, and keeping it maintainable

Bottom line: for one small function, a bounded proof (Kani for Rust, CBMC for C, Alive2 for LLVM IR) is the only cheap way to show "fast equals simple" for every input inside a stated bound, but the bound is the whole story, and two of our beliefs need fixing now. Windows Sandbox turns networking on by default.\[1\] Maintained thread-ordering tools now exist for Python and C++ on Windows, though none are mature.

Modules this run names: proof-for-tuned-code (new), optimizing-with-agents (corrections), isolation, concurrency-testing.

Evidence status. Rule 8 requires every quote to come from a page opened in this run. This run had a small fetch budget. Every Facts-table row is marked either "opened" (the lead or the sub-researcher fetched the page and copied the quote from it) or "extract" (the quote came from the search tool's page extract and must be re-opened before it goes into a module). Treat "extract" rows as leads, not as sources.

## 1. Summary

**TL;DR**
- A bounded checker proves two versions equal for all inputs up to the bound and for nothing past it. Alive2 "unrolls loops up to a given bound", and a December 2026 case study measured miscompilations that slipped through at that boundary. A proof is only as good as its unwind bound, its input domain and its float model. Write all three into the claim.
- Isolation belief is wrong as stated: Windows Sandbox "enables network connection by default", and a container or `bwrap` without a network namespace shares the host network. Isolation works only if the judge's files are not mounted at all, networking is off, and the judge recomputes every score instead of reading the candidate's output.
- Agent speedups are real but fragile. On SWE-fficiency, agents reach under 0.23× the expert speedup on average. In an MSR 2026 study, agent performance PRs reported validation less often than human ones (45.7% vs 63.6%). Even human expert reference patches held their benchmark validity on every cross-machine replay for only 11 of 140 SWE-Perf tasks.

**Further points**
- Kani 0.69.0 (22 Dec 2026) changed its toolchain: it now follows the Rust 1.102 betas and pins exact stable releases after Rust 1.102.0 (due 2027-02-04).\[2\] Pin the Kani version in CI.
- Kani's ASE '26 paper reports eleven bugs in industrial Rust projects that testing and fuzzing missed.\[3\] That is the best published case for proof over random tests. It is industrial and vendor-adjacent (AWS authors).\[4\]
- CrossHair `diffbehavior` is the practical Python option, but its own docs say finding no difference "does not guarantee that the functions are equivalent". It is a search, not a proof.\[5\]
- Landlock now covers TCP (ABI 4) and UDP binding (ABI 10) in kernel documentation, so an unprivileged process can cut off its own network without root on recent kernels.\[6\]
- Go still has no maintained tool that explores goroutine orderings. `testing/synctest` (GA in Go 1.25) controls time, not execution order.\[7\]\[8\]
- For free-threaded Python (officially supported since 3.14), PyTSAN (Meta, experimental) is a race detector.\[9\] Blanket 1.0 (PyCon US 2026) scripts orderings by hand.\[10\]\[11\] Neither explores orderings exhaustively.
- Microsoft's `cpp-systematic-testing` explores C++ orderings on Windows and Linux but calls itself "work-in-progress (WIP) and provided here as-is".\[12\]
- BOLT on top of PGO+LTO gave 15.0% on a full Clang build in its paper. Profiles go stale, and stale-profile matching recovered 0.78 of PGO benefits.\[13\]\[14\]
- Peng et al. found no significant maintainability difference between agent and human performance PRs. Agent PRs merged at 57% vs 65%, with a median time to merge of 0.03 h vs 2.65 h.\[15\]
- No study measured, in hours, what tuned code costs to change. That belief stands as "not found".
- Projects that ship fast code keep the simple version as the test oracle rather than deleting it. Examples are checkasm in FFmpeg and dav1d, CPython PEP 399, and BoringSSL's generated Fiat field arithmetic.\[16\]\[17\]\[18\] We found no source for "throw the fast version away when the compiler catches up".

## 2. Corrections

| # | What we believed | Verdict | Right fact | Source |
|---|---|---|---|---|
| B1 | A bounded model checker can prove two small functions agree for every input up to a size, which no number of random tests can. | Confirmed with a correction | True only inside the unwind/unroll bound, the bit-widths and the input domain the harness states. Alive2 handles loops by unrolling "up to a given bound", and behaviour past the bound goes unchecked. Kani adds loop contracts and function contracts, which can give unbounded results, so "only up to a size" is out of date for Kani.\[3\]\[19\] CrossHair does not prove equivalence at all.\[5\] | Alive2 PLDI'21 (users.cs.utah.edu/~regehr/alive2-pldi21.pdf); Kani arXiv 2607.01504; CrossHair docs |
| B2 | Proof tools don't yet suit whole programs by one developer, but do suit one small function. | Confirmed | Still per-function, harness by harness. Scale comes from many harnesses: the Rust standard-library campaign runs 16,748 auto-generated harnesses.\[3\] That takes an industrial team, not one developer. | Kani arXiv 2607.01504 |
| B3 | A container on Linux, or Windows Sandbox, is enough to keep an agent's candidate away from the files that judge it. | Wrong as stated | Windows Sandbox "enables network connection by default". A mapped folder is writable unless it is set to read-only. Sandbox is not on Windows Home, and only one instance can run at a time. `bwrap` shares the host network unless you pass `--unshare-net`.\[1\]\[20\] Mounting `/` read-only still lets the candidate read the judge's expected outputs. What works: don't mount the judge, turn the network off, and have the judge recompute results outside the box. | Microsoft Learn Windows Sandbox pages; bwrap(1) |
| B4 | No maintained tool explores thread orderings for Python, Go or native C++ on Windows. | Out of date for Python and C++; still true for Go | Python: PyTSAN (race detector, not an ordering explorer), Blanket 1.0 (hand-scripted orderings, 2026) and interleave-test (small repository, deterministic ordering fuzzer). C++ on Windows: microsoft/cpp-systematic-testing (Coyote family, WIP, Windows and Linux CI). Go: none found. synctest gives fake time only.\[8\]\[10\]\[11\]\[12\]\[21\] | GitHub repositories listed in the Facts table |
| B5 | Searching build flags and settings is cheaper and safer than rewriting code, and gains less. | Partly wrong / contested | Gains are not always small: BOLT gave 15.0% over PGO+LTO on Clang. Agents rewriting code reached under 0.23× the expert speedup on SWE-fficiency.\[13\]\[22\] No head-to-head study of cost or safety was found. Settings tuning also overfits machines: profiles go stale, and benchmark validity fails across machines.\[23\] | BOLT arXiv 1807.06735; SWE-fficiency arXiv 2511.06090; arXiv 2607.01211 |
| B6 | Heavily tuned code costs more to change later, but nobody has measured how much in hours. | Hours: confirmed not found. "Costs more": contested | Zhao, Xiao et al. ("Performance Issues in Open Source Projects", IEEE TSE 49(2), 2023) "observed negative impacts from performance optimization on maintainability". Selakovic & Pradel (ICSE '16, 98 fixed issues in 16 JavaScript projects) found most fixes change "only a few lines of code, without significantly affecting the complexity". Peng et al. (MSR 2026) found no significant maintainability difference between agent and human performance PRs. | See Findings 5 |
| B7 | Speedups merged from agents often fade or turn out wrong when someone runs them again. | Partly confirmed; the reason is wider than agents | Agent performance PRs carry validation less often (45.7% vs 63.6%) and lean on static reasoning.\[15\] Instability also hits human expert patches: only 39/102 GSO, 11/140 SWE-Perf and 411/498 SWE-fficiency reference patches stayed valid on every cross-machine replay.\[23\] No longitudinal study of whether merged agent speedups decay was found. | arXiv 2512.21757; arXiv 2607.01211 |
| B8 | Throw away a fast version when a new compiler or library makes the simple one fast enough. | Not found; practice points the other way | Mature projects keep the simple version permanently as the oracle: checkasm validates "optimized assembly implementations against reference C code", and CPython requires "the C code must pass the test suite used for the pure Python code".\[16\]\[18\] We found no source that sets a deletion rule. Treat it as our own policy and label it that way. | checkasm.videolan.me; PEP 399 |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | Latest CBMC release | cbmc-6.11.0 (release date not confirmed; it predates Kani 0.68.0, which bundles it) | https://github.com/diffblue/cbmc/releases | "This is CBMC version 6.11.0."\[24\] | read 2026-12-27 (extract) |
| 2 | Kani bundles CBMC 6.11.0 | Kani 0.68.0 | https://github.com/model-checking/kani/releases | "Automatic upgrade of CBMC dependency to 6.11.0"\[25\] | 16 Sep [2026] (extract) |
| 3 | Latest Kani | 0.69.0, released 22 Dec 2026 | https://github.com/model-checking/kani/releases/tag/kani-0.69.0 | "Kani now uses beta-2026-12-22, the first Rust 1.102 beta"\[2\] | 2026-12-22 (extract) |
| 4 | Kani toolchain after Rust 1.102.0 | Latest stable Rust, pinned exactly, from 2027-02-04 | same | "then uses the latest Rust stable release, pinned exactly"\[2\] | 2026-12-22 (extract) |
| 5 | Kani found bugs that testing and fuzzing missed | 11 bugs, industrial projects | https://arxiv.org/html/2607.01504v1 | "it uncovered eleven bugs missed by testing and fuzzing"\[3\] | 2026-07-01 (extract) |
| 6 | Kani standard-library campaign scale | 16,748 harnesses; 3.97× pipeline speedup over a naive sequential pipeline (hardware not stated, so treat it as a ratio without a full baseline) | same | "runs 16,748 Autoharness-generated harnesses"\[3\] | 2026-07-01 (extract) |
| 7 | Kani paper venue | ASE '26, published 7 Oct 2026 | https://dl.acm.org/doi/10.1145/3832783.3834499 | "Published: 07 October 2026"\[26\] | 2026-10-07 (extract) |
| 8 | Alive2 is bounded | Unrolls loops to a bound | https://users.cs.utah.edu/~regehr/alive2-pldi21.pdf | "we unroll loops up to a given bound"\[19\] | 2021 (extract) |
| 9 | Alive2 cost on LLVM unit tests | About 2.5 h on an 8-core Intel workstation (CPU model not stated) | same | "takes about 2.5 hours on an 8-core Intel workstation"\[19\] | 2021 (extract) |
| 10 | Alive2 bug yield | 47 new bugs, 28 fixed | https://researchportal.ulisboa.pt/en/publications/alive2-bounded-translation-validation-for-llvm/ | "we discovered and reported 47 new bugs"\[27\] | 2021 (extract) |
| 11 | Alive2 unroll flags | `-src-unroll`, `-tgt-unroll` | https://arxiv.org/pdf/2612.19294 | "-src-unroll sets the bound for loops in the source"\[28\] | Dec 2026 preprint (extract) |
| 12 | Alive2 coverage limit (2026 preprint) | 20 of 30 loop-free fixed-bitwidth transformations validated | https://arxiv.org/html/2609.19583v1 | "Alive2 validates 20 out of 30 loop-free, fixed-bitwidth LLVM transformations"\[29\] | Sep 2026 preprint (extract) |
| 13 | Dafny latest stable | 4.11.0 (date not confirmed); 4.11.1 nightlies through Dec 2026 | https://github.com/dafny-lang/dafny/releases | "Dafny 4.11.0 Latest" | read 2026-12-27 (extract)\[30\]\[31\] |
| 14 | CrossHair is not a proof | Docs caveat | https://crosshair.readthedocs.io/en/latest/diff_behavior.html | "does not guarantee that the functions are equivalent" | docs 0.0.111 (extract)\[5\] |
| 15 | CrossHair platform | CPython 3.9+ only | same | "supported only on Python 3.9+ and only on CPython" | docs 0.0.111 (extract)\[5\] |
| 16 | Windows Sandbox network default | On | https://learn.microsoft.com/en-us/windows/security/application-security/application-isolation/windows-sandbox/ | "Windows Sandbox enables network connection by default."\[32\] | read 2026-12-27 (extract) |
| 17 | Windows Sandbox isolation | Hypervisor, separate kernel | https://learn.microsoft.com/vi-vn/windows/security/application-security/application-isolation/windows-sandbox | "relies on the Microsoft hypervisor to run a separate kernel"\[1\] | read 2026-12-27 (extract) |
| 18 | Windows Sandbox single instance | One at a time | same | "doesn't allow multiple instances to run simultaneously"\[1\] | read 2026-12-27 (extract) |
| 19 | Windows Sandbox editions | Not on Home | same | "currently not supported on Windows Home edition"\[1\] | read 2026-12-27 (extract) |
| 20 | .wsb disables network | `<Networking>Disable</Networking>` | https://learn.microsoft.com/en-us/windows/security/application-security/application-isolation/windows-sandbox/windows-sandbox-configure-using-wsb-file | "Disable: Disables networking in the sandbox."\[33\] | read 2026-12-27 (extract) |
| 21 | bwrap net namespace | `--unshare-net`; bubblewrap 0.13.1 in Debian unstable | https://manpages.debian.org/unstable/bubblewrap/bwrap.1.en.html | "Retain the network namespace, overriding an earlier --unshare-all"\[20\] | source updated 2026-10-14 (extract) |
| 22 | Landlock TCP rules | Since ABI 4 | https://docs.kernel.org/userspace-api/landlock.html | "restrict TCP bind and connect actions to only a set of allowed ports"\[6\] | read 2026-12-27 (extract) |
| 23 | Landlock UDP | Since ABI 10 | same | "restrict setting the local port of UDP sockets"\[6\] | read 2026-12-27 (extract) |
| 24 | Free-threaded Python race detector | PyTSAN | https://github.com/facebookexperimental/pytsan | "A race detector for pure Python code."\[11\] | read 2026-12-27 (extract) |
| 25 | C++ systematic testing status | WIP, as-is | https://github.com/microsoft/cpp-systematic-testing | "This is still work-in-progress (WIP) and provided here as-is."\[12\] | read 2026-12-27 (extract) |
| 26 | CHESS historic result | Reproduced a months-rare bug in 30 s | https://www.usenix.org/legacy/event/osdi08/tech/full_papers/musuvathi/musuvathi.pdf | "reproduce in thirty seconds a Heisenbug that appeared just once"\[34\] | 2008 (extract) |
| 27 | BOLT on Clang | +15.0% over PGO+LTO, full Clang build (vendor: Meta authors) | https://arxiv.org/pdf/1807.06735 | "On top of Clang with LTO and PGO, a 15.0% speedup"\[13\] | 2018/2019 (extract) |
| 28 | BOLT tutorial measurement | 136.06 s → 126.10 s building with PGO+LTO vs PGO+LTO+BOLT Clang, 48-core Haswell | https://github.com/llvm/llvm-project/blob/main/bolt/docs/OptimizingClang.md | "On our 48-core Haswell system using the PGO+LTO Clang"\[35\] | main branch (extract) |
| 29 | Stale profiles | 0.78 of PGO benefit with >90% stale profile | https://arxiv.org/html/2401.17168.pdf | "we recover 0.78 of PGO benefits even when over 90%"\[14\] | 2024 (extract) |
| 30 | Optuna latest | 5.1.0, 16 Nov 2026 | https://github.com/optuna/optuna | "Nov 16, 2026: Optuna v5.1.0 is out!" | 2026-11-16 (extract)\[36\] |
| 31 | Halide autoschedulers | Adams2019 (CPU), Anderson2021 (GPU), Li2018, Mullapudi2016 | https://github.com/halide/Halide/blob/main/doc/HalideCMakePackage.md | "the Adams et.al. 2019 autoscheduler (no GPU support)" | main branch (extract)\[37\] |
| 32 | Agent vs human perf PR validation | 45.7% vs 63.6%, p = 0.007 | https://arxiv.org/pdf/2512.21757 | "less likely to include explicit performance validation" | MSR 2026 (opened)\[15\] |
| 33 | Merge rate and speed | 57% vs 65%; median 0.03 h vs 2.65 h | same | "agent perf PRs are merged less frequently than human ones" | MSR 2026 (opened)\[15\] |
| 34 | Maintainability | No significant difference (p > 0.05) | same | "maintainability impact of agent PRs is comparable" | MSR 2026 (opened)\[15\] |
| 35 | Loop transformations | 0.7% of agent PRs, absent in human PRs | same | "appear in only 0.7% of agent-authored ones" | MSR 2026 (opened)\[15\] |
| 36 | Cross-machine validity of reference patches | 39/102 GSO, 11/140 SWE-Perf, 411/498 SWE-fficiency | https://arxiv.org/abs/2607.01211 | "SWE-Perf is especially fragile" | v2 2026-07-16 (opened)\[23\] |
| 37 | Some public submission beats the reference | 85.3% (384/450) of replay-valid tasks | same | "at least one submission matches or beats the reference patch" | v2 2026-07-16 (opened)\[23\] |
| 38 | Leaderboard disagreement | 9 of 28 pairwise comparisons | same | "the official rankings disagree on 9 of 28" | v2 2026-07-16 (opened)\[23\] |
| 39 | SWE-fficiency headline | Under 0.23× expert speedup, 498 tasks, 9 repositories | https://arxiv.org/html/2511.06090 | "agents achieve less than 0.23× the expert speedup"\[22\] | 2025/ICML 2026 (extract)\[38\] |
| 40 | LLM Java perf study | 65 tasks; high volatility; lags humans | https://arxiv.org/abs/2510.15494 | "their solutions suffer from extreme volatility" | v2 2026-04-09 (opened)\[39\] |
| 41 | checkasm | C reference vs assembly | https://checkasm.videolan.me/ | "validating optimized assembly implementations against reference C code"\[16\] | v1.3.0 docs (opened by sub-researcher) |
| 42 | CPython PEP 399 | Same tests for C and Python | https://peps.python.org/pep-0399/ | "the C code must pass the test suite used for the pure Python code"\[18\] | 2011, Final (opened by sub-researcher) |
| 43 | BoringSSL Fiat | Generated field arithmetic, some hand edits | https://boringssl.googlesource.com/boringssl/+/master/third_party/fiat | "Most files in this directory are generated using Fiat Cryptography"\[17\] | main (opened by sub-researcher) |
| 44 | AWS-LC verification scope | Portions only; moving to tools newer than SAW | https://github.com/awslabs/aws-lc-verification | "formally verify portions of AWS libcrypto"\[40\] | read 2026-12 (opened by sub-researcher) |
| 45 | Python 3.14 end of life | October 2030 (secondary) | https://pythonresources.com/guides/python-3-14-whats-new/ | "supported until October 2030" | read 2026-12-27 (extract, secondary)\[41\] |

## 4. Findings

### 4.1 Proving two versions equal

**What a proof buys here.** The useful claim for tuned code is narrow: "for every input in domain D, up to bound N, `fast(x) == simple(x)`". Random or property tests sample D. A bounded model checker covers all of D up to N symbolically. That beats random testing when D is small enough to state exactly but too large to enumerate: fixed-width integers, arrays up to N elements, bit tricks, and branchy code with rare paths. Kani's paper puts a number on it: eleven bugs in industrial projects "missed by testing and fuzzing" (arXiv 2607.01504, preprint of an ASE '26 paper; AWS authors, so read it as vendor-adjacent).\[3\] No independent repeat of that count was found.

**CBMC (C, C++).** CBMC is a bit-precise bounded model checker. Latest release: cbmc-6.11.0. Its exact date was not confirmed, but Kani 0.68.0 already bundled it, so it is not newer than September 2026.\[24\]\[25\] Loops are unwound to a bound you set. Pair `--unwind N` with `--unwinding-assertions` so that a loop needing more iterations fails the run instead of passing quietly. (These flag names come from CBMC's documented CLI. They were not re-opened in this run, so check them against `cbmc --help`.) Windows: older release notes describe a `win64.msi` installer. For 6.x this run confirmed only the Ubuntu `.deb` and the `ghcr.io/diffblue/cbmc:6.11.0` Docker image, so treat native Windows support for 6.11 as "not confirmed".\[42\]\[43\] Floating point: CBMC models IEEE floats bit-precisely, but that was not re-sourced in this run (not found). Published developer time for an equivalence proof: not found.

**Kani (Rust).** Latest is 0.69.0 (22 Dec 2026). Breaking change: it now uses the Rust 1.102 beta toolchain and then exact stable releases after 2027-02-04.\[2\] Kani compiles MIR into CBMC's engine and "pushes bounded model checking beyond bug-finding" with function contracts, loop contracts, quantifiers and stubs (paper abstract and arXiv text).\[3\]\[26\] Loop contracts are how you go past a fixed unwind. Without them, you are bounded by `#[kani::unwind(N)]`. Windows support was not confirmed in this run. Run it in WSL 2 or Linux. A minimal equivalence harness, illustrative and untested here:

```rust
#[kani::proof]
#[kani::unwind(17)]          // array length + 1
fn fast_matches_simple() {
    let xs: [u32; 16] = kani::any();
    assert_eq!(fast_sum(&xs), simple_sum(&xs));
}
```

For floats, compare with an explicit tolerance and decide NaN behaviour up front. Our existing floating-point module applies.

**Alive2 (LLVM IR translation validation).** Alive2 checks that a target function refines the source under LLVM semantics.\[28\] It is "bounded": it unrolls loops "up to a given bound" (PLDI'21), set with `-src-unroll`/`-tgt-unroll`. For loop-free code there is no unroll horizon. For loops, behaviour past the bound is unchecked.\[19\]\[28\] A December 2026 case study (arXiv 2612.19294, preprint) on LLM-based compiler optimization used higher-bound validation and native differential execution to "measure what this boundary lets through".\[28\] Published cost: the LLVM unit test suite took about 2.5 hours on an 8-core Intel workstation (2021; CPU model and LLVM version as given in the paper).\[19\] A 2026 preprint found Alive2 validated 20 of 30 loop-free, fixed-bitwidth transformations from its set and could not do symbolic bit-widths (arXiv 2609.19583).\[29\] Release versioning: Alive2 publishes no numbered stable releases that we could find (not found). Windows: not found.

**SAW (C/LLVM, x86 via Cryptol specs).** AWS-LC's verification repository says its C and x86_64 proofs "are carried out in SAW using Cryptol specifications", but also that "we have changed our technical approach for formal verification to use tools newer than SAW" (opened by the sub-researcher). It names s2n-bignum/HOL Light for assembly and CBMC for parts of mlkem-native and mldsa-native.\[40\] Current SAW version and date: not found. Read this as a signal that SAW is a specialist tool. It is not the starting point for one developer.

**Dafny.** Latest stable 4.11.0. Release date not confirmed; 4.11.1 nightlies ran through December 2026, so a 4.11.1 release is plausible but not announced (not found).\[30\]\[31\] Install: `dotnet tool install --global Dafny --version 4.11.0`.\[31\] Dafny proves unbounded properties, but you must write the code in Dafny, or model it there, and supply invariants. For an existing C#/Python function it is a re-implementation exercise, not a check of your shipped code. Developer time in published equivalence cases: not found.

**Lean.** Not covered in this run. Trivet (arXiv 2609.19583) uses LLMs plus Lean to discharge translation-validation proofs that Alive2 cannot, which is a research pointer only.\[44\]

**Symbolic execution for Python, C#, TypeScript.** Python: CrossHair `diffbehavior` (`pip install crosshair-tool`; `crosshair diffbehavior mod.f_simple mod.f_fast`) uses an SMT solver to hunt for an input where the two functions differ.\[5\]\[45\] Its docs say a clean run "does not guarantee that the functions are equivalent", and it supports "only on Python 3.9+ and only on CPython".\[5\] A 2024 preprint notes CrossHair "is maintained by independent developers" (arXiv 2409.09271).\[46\] C#: not found (IntelliTest/Pex status not researched). TypeScript: not found.

**When it beats random testing (our judgement from the above).** Use a proof when (a) the function is pure or nearly so, (b) inputs are fixed-width or bounded in length, and (c) the fast version adds rare-path logic: bit tricks, SIMD tails, overflow handling, special-cased sizes. Stay with differential and property tests when the function does I/O, allocates heavily, calls into unmodelled libraries, or depends on float rounding you have not specified.

### 4.2 Keeping a candidate away from the judge on one PC

The design rule matters more than the tool. The judge's inputs, expected outputs and scoring code must not be visible inside the box at all. The candidate's output is data to recompute or check, never a score to trust. Network goes off by default.

**Windows Sandbox.** It runs a separate kernel on the Microsoft hypervisor. Networking is on by default ("enables network connection by default"; "can expose untrusted applications to the internal network"). It allows only one instance at a time and is not on Windows Home.\[1\] What a hostile program can still reach: the network unless disabled, any mapped folder (writable unless `ReadOnly` is true), and the clipboard unless redirection is disabled.\[47\]\[48\] Exact config:

```xml
<Configuration>
  <Networking>Disable</Networking>
  <vGpu>Disable</vGpu>
  <ClipboardRedirection>Disable</ClipboardRedirection>
  <MappedFolders>
    <MappedFolder>
      <HostFolder>C:\runs\candidate-042</HostFolder>
      <ReadOnly>true</ReadOnly>
    </MappedFolder>
  </MappedFolders>
</Configuration>
```

Save it as `candidate.wsb` and launch it by opening the file.\[33\] Timing effect inside the VM: not found. Do not take benchmark numbers from inside the Sandbox and compare them with host numbers.

**AppContainer plus job object.** Network access is denied unless the token carries the `internetClient` or `privateNetworkClientServer` capabilities, and the job object gives kill-on-close process-tree termination plus memory and process limits.\[49\]\[50\]\[51\] The sources this run saw are secondary: Google Project Zero (2021) and several open-source agent-sandbox implementations on GitHub. The Microsoft Learn AppContainer pages were not opened, so commands are not given here. A Project Zero detail matters: `internetClient` reaches private addresses too, so "internet only" is not "no LAN".\[52\] Timing effect: not found.

**Separate account; WSL 2; containers on Windows 11.** Not covered in this run.

**bubblewrap (Linux).** Unprivileged. `--unshare-net` gives a new network namespace with only loopback. `--unshare-all` includes it, and `--share-net` undoes it. Debian unstable packages bubblewrap 0.13.1 (man page source updated 2026-10-14).\[20\]\[53\] A secondary wiki listed 0.11.2 as current in July 2026.\[54\] The Debian package is newer, so take 0.13.x as current and check upstream. A hostile program can still reach anything you bind in, the kernel attack surface, and with `--ro-bind / /` every readable host file, including the judge's. Hide the judge explicitly. Illustrative command, not run in this session:

```sh
bwrap --ro-bind / / --tmpfs /home --tmpfs /srv/judge --tmpfs /tmp \
      --bind "$PWD/candidate" /work --chdir /work \
      --unshare-all --die-with-parent --new-session ./run.sh
```

A gVisor issue (June 2026) shows `bwrap --unshare-net` failing inside gVisor ("loopback: Failed RTM_NEWADDR"), later fixed, so nested sandboxes need testing.\[55\]

**Landlock.** A process restricts itself without privileges. TCP bind/connect rules exist from ABI 4 and UDP bind from ABI 10, per the current kernel docs.\[6\]\[56\] Check the ABI at runtime and degrade gracefully, as the kernel's sample code does.\[57\] The doc text is GPL-2.0, so do not paste its sample code into this Apache-2.0 repository.\[56\]

**Podman, `systemd-run`.** Not covered in this run.

### 4.3 Exploring thread orderings where our table has none

**C and C++.** microsoft/cpp-systematic-testing provides a `SystematicTesting::TestEngine` for "concurrency unit tests". It has Windows CI and Linux CI, builds with a VS 2019 script on Windows, and is part of the Coyote project. Its own status line: "work-in-progress (WIP) and provided here as-is".\[12\] The original CHESS (OSDI 2008) shows what the approach is worth: it reproduced "in thirty seconds a Heisenbug that appeared just once" in months of stress testing.\[34\] Current version and release: none published (not found). On Linux, our existing race-detector table still applies.

**Go.** `testing/synctest` became generally available in Go 1.25. It runs goroutines in a bubble with a fake clock.\[8\] The GitHub repository durably-blocked-labs/synctest ("Deterministic Scheduling for Go Concurrency Testing", no institutional affiliation shown) says "Go's testing/synctest package solves time non-determinism but not execution order non-determinism", and plans a 14-week project with PCT/DPOR/CHESS prototyping in weeks 5–10. No maintained ordering explorer was found. Fallback: `-race` plus repeated runs (`go test -race -count=N`). How many runs give what confidence: not found.

**Python with free threading.** The free-threaded build has been "officially supported" since 3.14 (PEP 779, sources secondary).\[9\]\[41\]\[58\] Tools:
- PyTSAN (facebookexperimental) is a dynamic FastTrack race detector for pure Python. It works on both GIL and free-threaded builds. It detects races only on executions it observes and does not explore orderings.\[11\]
- Blanket 1.0 (Larry Hastings, PyCon US 2026) scripts which thread runs next. A secondary review called it "too early for the handbook to recommend".\[10\]
- interleave-test is a deterministic, loom-style ordering fuzzer with deadlock detection.\[21\] It is a small repository with an unknown maintainer, so treat it as experimental.
- For C extensions, build with ThreadSanitizer (`-fsanitize=thread`).\[59\]

**.NET beyond Coyote; Node.js workers.** Not found.

**Stress tests and run counts.** PCT-style randomized scheduling gives a probabilistic guarantee per run that depends on bug depth (REINS preprint, arXiv 2610.13421, describing PCT).\[60\] We did not find a sourced formula or table translating run counts into confidence for these languages (not found). One secondary C++ tutorial reports a racy counter that passed 20/20 runs with GCC and Clang at -O2 but lost 40% of updates with MSVC.\[61\] That illustrates why passing runs prove little, but it is secondary and anecdotal.

### 4.4 Letting a tool search settings instead of code

**BOLT.** BOLT is in the LLVM tree. Its paper (Meta authors, so vendor) reports 15.0% on a full Clang build on top of LTO and PGO, and 7.45% on top of GCC with PGO.\[13\] The in-tree tutorial gives one fully specified measurement: on a 48-core Haswell machine, building a test project took 136.06 s with the PGO+LTO Clang and 126.10 s with PGO+LTO+BOLT.\[35\] Profiles go stale. The stale-profile paper recovered 0.78 of PGO benefits with a six-month-old profile that was over 90% stale, "a 5.9% absolute speedup". The older method recovered only 0.15 to 0.45 of the maximum.\[14\] BOLT targets Linux ELF on x86-64 and AArch64. Windows PE support was not checked (not found).

**PGO.** Compiler PGO is the baseline that BOLT builds on. A community LLVM forum post claims 1.75× over a default-built Clang using PGO, ThinLTO, BOLT and jemalloc.\[62\] It gives no hardware, so it goes under "Not found" as a usable figure.

**Optuna.** 5.1.0 (16 Nov 2026), after 5.0.0 (7 Sep 2026). Requires Python ≥3.10 (secondary).\[36\]\[63\]\[64\] It is a general black-box optimizer that works for thread counts, chunk sizes and GC settings when you supply a benchmark objective.

**OpenTuner.** Maintenance status and current version: not found in this run.

**Halide autoschedulers.** Halide 21.0.0 ships Adams2019 (CPU, "no GPU support"), Anderson2021 (full GPU), Li2018 and Mullapudi2016.\[37\]\[65\] Halide 21.0.0 was released on 16 September; the year was not shown on the page, so confirm it.\[66\] Halide GitHub Discussion #5090 says Adams2019 "doesn't actually pay attention to machine_params except for the number of cores", and uses the target to pick the vector width; Andrew Adams repeated in Discussion #6060 (20 Oct 2021) that "Adams2019 only pays attention to the core count". So set the target explicitly, not `host`, when building for other PCs.

**Superoptimizers (Souper).** Not covered.

**Tuning to one machine.** This is the strongest new evidence. Replaying official reference patches on four Google Cloud machine types, only 39/102 GSO, 11/140 SWE-Perf and 411/498 SWE-fficiency tasks met the benchmark's own validity rules on every replay (arXiv 2607.01211, v2).\[23\]\[67\] If expert patches fail that often across machines, any tuned setting chosen on one PC should be re-measured on the oldest target PC before it is kept.

### 4.5 What tuned code costs afterward

**Defects, readability and reverts.** Peng et al. (MSR 2026; 324 agent and 83 human performance PRs from AIDev; not repeated) found:\[15\]
- maintainability on NLOC, average CCN and function count was not significantly different (p > 0.05);
- agents showed "a heavier positive tail" in complexity increases;
- agent PRs merged less often (57% vs 65%) but much faster (median 0.03 h vs 2.65 h);
- loop transformations, which humans avoid for readability, appeared in 0.7% of agent PRs and in none of the human PRs.\[15\]

The authors note an asymmetric repository filter (>100 vs >500 stars) and LLM-assisted labelling with a 10% audited error rate.\[15\] "Understanding and Detecting Performance Regressions in Modern Open-Source Server Applications" (SIGOPS ATC '26, published 14 Nov 2026; search extract) found that 16% of common localized regression fixes rolled back the problematic commit, after modifying or adding conditional statements (39%) and ahead of reordering basic blocks (15%). Zhao, Xiao et al. ("Performance Issues in Open Source Projects", IEEE TSE 49(2), 2023, pp. 924–946; accepted manuscript extract) "observed negative impacts from performance optimization on maintainability, readability, and simplification". Selakovic & Pradel ("Performance Issues and Optimizations in JavaScript: An Empirical Study", ICSE '16; 98 fixed issues in 16 JavaScript projects) found most issues were fixed by changing "only a few lines of code, without significantly affecting the complexity of the source code". Hours or effort to change tuned code: not found.

**How lasting merged speedups are.** No longitudinal study of decay was found. The cross-machine audit above is the closest evidence: a large share of "speedups" are not stable even at merge time.\[23\]

**Keeping a simple reference beside the fast version.**
- Video codecs: checkasm, which came from x264 and is used by FFmpeg and dav1d, compares "reference (C) and optimized (assembly) implementations" and detects ABI violations. dav1d runs it in its test suite. License BSD-2-Clause.\[16\]\[68\]
- Cryptography: most of BoringSSL's field-arithmetic files are "generated using Fiat Cryptography". Some were edited by hand afterward and marked "NOTE: edited after generation". The assembly is checked with the CryptOpt translation validator, while some assembler-directive edits are covered only by unit tests. AWS-LC verifies "portions" of libcrypto.\[17\]\[40\]
- Language runtimes: CPython PEP 399 requires that "both code bases must be tested using the same tests", and requires coverage of the pure-Python version before an accelerator is accepted.\[18\]
- Databases: not covered.

### 4.6 Agents at this today

**Real repositories.** SWE-fficiency (498 tasks, 9 repositories; ICML 2026 per the audit) found agents reach under 0.23× the expert speedup and "often introduce correctness bugs".\[22\]\[38\] The 2026 audit found that across 10 public submissions, at least one matched or beat the reference on 85.3% of replay-valid tasks and beat the base code on 99.8%. Rankings depend on the scoring rule: GSO and SWE-fficiency disagree on 9 of 28 pairwise comparisons, and SWE-fficiency's scoring gives its worst ten tasks 58.5% to 82.8% of the weight. Aggregate leaderboard numbers therefore hide large per-task variation.\[23\] Independent repeat: the audit itself is the independent check, and no repeat of the audit was found.

**Small programs and production Java.** Yi, Gay and Leitner (65 tasks, developer-written JMH benchmarks; v2 April 2026) found LLM solutions "suffer from extreme volatility" and lag humans on average. They trace the gap to failing to "autonomously pinpoint performance hotspots" and to weak algorithmic synthesis even when guided.\[39\] Desktop or command-line tools specifically: not found.

**What kinds of change agents find.** They use the same pattern classes as humans: memory/data locality and algorithm changes dominate (Peng et al., χ² p = 0.636).\[15\]

**Cost and time per accepted gain.** Not found.

**Prompts, tools and limits that made a measured difference.** Not found as controlled results. The study authors' recommendation, not a measurement, is to give agents profiling feedback and enforced benchmarking.\[15\] Vendor claims: none were relied on in this run.

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| CBMC | Bounded model checking, C/C++ | 6.11.0 | Not confirmed (≤ Sep 2026) | `docker run -it ghcr.io/diffblue/cbmc:6.11.0`\[43\] | BSD-style "CBMC license" (not verified this run) | github.com/diffblue/cbmc/releases |
| Kani | Bounded/contract verification, Rust | 0.69.0 | 2026-12-22 | `cargo install --locked kani-verifier && cargo kani setup` (README, not re-opened) | Apache-2.0 / MIT\[69\] | github.com/model-checking/kani |
| Alive2 | LLVM IR translation validation | No numbered releases (not found) | n/a | `alive-tv src.ll tgt.ll -src-unroll=N -tgt-unroll=N` | MIT (not verified) | PLDI'21 paper |
| Dafny | Verified programming | 4.11.0 | Not confirmed | `dotnet tool install --global Dafny --version 4.11.0` | MIT (not verified) | github.com/dafny-lang/dafny/releases\[31\] |
| CrossHair | Symbolic search for differing inputs, Python | Docs 0.0.111 | Not confirmed | `pip install crosshair-tool` | Not verified | crosshair.readthedocs.io\[5\] |
| Windows Sandbox | Disposable VM | Ships with Windows 11 Pro/Enterprise | n/a | Open a `.wsb` file | Windows licence | Microsoft Learn |
| bubblewrap | Unprivileged namespaces | 0.13.1 (Debian) | 2026-10-14 (package source) | `bwrap --unshare-all …` | LGPL-2.0+ (not verified) | manpages.debian.org |
| Landlock | Self-sandboxing LSM | ABI 11 in latest docs | n/a | Kernel API | Docs GPL-2.0 | docs.kernel.org |
| PyTSAN | Python race detector | No release found | n/a | See repository | Not verified | github.com/facebookexperimental/pytsan |
| cpp-systematic-testing | C++ ordering exploration | WIP, no release | n/a | `scripts\build.bat` (Windows)\[12\] | MIT (not verified) | github.com/microsoft/cpp-systematic-testing |
| BOLT | Post-link layout optimizer | Ships with LLVM (version not checked) | n/a | `llvm-bolt <exe> -o <exe>.bolt -data=perf.fdata -reorder-blocks=…` | Apache-2.0 with LLVM exception | llvm-project/bolt/docs |
| Optuna | Black-box parameter search | 5.1.0 | 2026-11-16 | `pip install optuna==5.1.0` | MIT (not verified) | github.com/optuna/optuna\[36\]\[63\] |
| Halide | Schedules + autoschedulers | 21.0.0 | 16 Sep (year not shown) | CMake `AUTOSCHEDULER Halide::Adams2019` | MIT (not verified) | github.com/halide/Halide\[37\]\[66\] |
| checkasm | Reference-vs-assembly testing | 1.3.0 | Not dated | See checkasm.videolan.me | BSD-2-Clause | checkasm.videolan.me |

## 6. Changing in the next 12 months

- **Kani:** 0.69.0 moved to Rust 1.102 betas. From Rust 1.102.0 (2027-02-04) it pins exact stable releases.\[2\] Expect harness breakage when the toolchain moves, so pin `kani-verifier` in CI.
- **Python 3.14:** bugfix releases end 2027-10-01 and security support runs to October 2030 (both from secondary sources).\[70\] Free-threading stays optional; making it the default "is left for a future PEP" (secondary quoting PEP 779).\[71\] **Flag:** 3.14 moves to security-only within 12 months.
- **Python 3.10:** end of life October 2026, now passed (secondary).\[71\] Any tool examples still on 3.10 are out of support.
- **Dafny:** 4.11.1 nightlies have run since January 2026.\[72\] A release date has not been announced (not found).
- **AWS-LC verification:** the project has stated a move away from SAW toward newer tools.\[40\] Expect SAW-based examples there to stop being updated.
- **Landlock:** ABI versions keep growing (UDP in ABI 10; ABI 11 changes `no_new_privs` handling).\[56\] Code must check the ABI at runtime.
- **CBMC, Optuna, Halide, bubblewrap:** no announced end-of-support dates or breaking changes found.

## 7. Common mistakes

- **"Verified" without the bound.** Assistants report "Alive2/CBMC proved it" and omit the unroll bound. Alive2 checks loops only "up to a given bound". A December 2026 case study measured what slips past that bound in LLM-driven optimization (arXiv 2612.19294).\[19\]\[28\]
- **Treating CrossHair as proof.** Its docs say finding no difference "does not guarantee that the functions are equivalent".\[5\]
- **Assuming Windows Sandbox is offline.** It "enables network connection by default".\[32\]
- **Mounting the judge read-only and calling it hidden.** With `bwrap --ro-bind / /`, the candidate can read expected outputs. Use `--tmpfs` over the judge directory, or don't bind it at all.
- **Granting `internetClient` and assuming "internet only".** Project Zero (2021, secondary) shows it reaches private addresses too.\[52\]
- **Trusting one machine.** Expert reference patches met validity on every cross-machine replay for only 11 of 140 SWE-Perf tasks.\[23\]
- **Accepting agent speedup claims without a benchmark.** Agent performance PRs used static reasoning in 67.2% of validated cases, and one claimed a 7400× speedup with no benchmark code (Peng et al.).\[15\]
- **Reading leaderboards as a single number.** Scoring rules flip 9 of 28 pairwise rankings.\[23\]
- **Equating synctest with schedule exploration.** It controls time, not execution order.\[7\]
- **Deleting the reference implementation.** Mature projects keep it as the oracle (checkasm, PEP 399).\[16\]\[18\]

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| arXiv preprints (2512.21757, 2607.01211, 2510.15494, 2511.06090, 2607.01504, 2612.19294, 2609.19583, 1807.06735, 2401.17168) | Per-paper arXiv licence, not checked individually; the default arXiv licence grants distribution rights only | Brief, yes | Yes | No (no code taken) | Authors, title, arXiv ID, version |
| ACM papers (Alive2 PLDI'21, Kani ASE'26) | Publisher copyright | Brief, yes | Yes | No | Full citation with DOI |
| Microsoft Learn (Windows Sandbox) | Not verified this run (commonly CC BY 4.0 for docs) | Brief, yes | Yes | Config snippets: only after verifying the licence | "Microsoft Learn, page title, URL" |
| Linux kernel docs (Landlock) | GPL-2.0 | Brief, yes | Yes | No (GPL-2.0 code is incompatible with Apache-2.0) | Kernel doc title, URL |
| bwrap(1) man page | Not verified (bubblewrap is believed LGPL) | Brief, yes | Yes | Option names only | Debian man page URL |
| Kani repository | Apache-2.0 / MIT | Yes | Yes | Yes, with notice | Keep the licence notice |
| CBMC repository | BSD-style, not verified | Yes | Yes | After verifying | Keep the licence notice |
| CrossHair docs | Not verified | Brief | Yes | After verifying | Docs URL |
| checkasm | BSD-2-Clause | Yes | Yes | Yes, keep notice | VideoLAN copyright line |
| BoringSSL third_party/fiat README | Apache-2.0 | Yes | Yes | Yes, with NOTICE | BoringSSL / Fiat authors |
| aws-lc-verification | Apache-2.0 | Yes | Yes | Yes, with NOTICE | AWS |
| PEP 399 | Public domain | Yes | Yes | Yes | Courtesy citation |
| Optuna, Halide, Dafny repositories | MIT (not verified) | Yes | Yes | Yes, keep notice, after verifying | Licence notice |
| GitHub issues and secondary blogs (Project Zero, pydevtools, hivebook, pythonresources) | Various or unknown | Brief only | Yes, labelled secondary | No | Site, title, URL |

## 9. Not found, contested, not covered

**Not found**
- Published developer time for equivalence proofs with CBMC, Kani, SAW, Dafny or Lean.
- CBMC 6.11.0 exact release date, and native Windows packaging for 6.x.
- Kani on native Windows.
- Alive2 numbered releases.
- Current SAW version.
- Dafny 4.11.0 release date and the 4.11.1 release plan.
- Symbolic execution for C# and TypeScript.
- Timing overhead of Windows Sandbox, AppContainer, bwrap or Landlock.
- Maintained Go ordering explorer.
- .NET tools beyond Coyote, and Node.js worker tools.
- Run-count-to-confidence tables.
- OpenTuner status.
- Hours to change tuned code.
- Longitudinal decay of merged speedups.
- Cost and time per accepted agent gain.
- Controlled results on prompts and tools.
- Any source for a "delete the fast version" rule.
- Ratio without hardware: 1.75× Clang via PGO+ThinLTO+BOLT+jemalloc (LLVM forum, no hardware stated).

**Contested**
- Whether optimization harms maintainability. Zhao, Xiao et al. (IEEE TSE 49(2), 2023) observed negative impacts. Selakovic & Pradel (ICSE '16, 98 issues in 16 JavaScript projects: most fixes change "only a few lines of code, without significantly affecting the complexity") and Peng et al. (MSR 2026) did not find a clear cost.
- bubblewrap's current version. Debian ships 0.13.1 (Oct 2026); a secondary page said 0.11.2 was current in July 2026.\[20\]\[54\] The newer packaged release is the likelier current one.

**Not covered**
- Lean.
- Separate account, WSL 2 and containers on Windows 11.
- Podman, `systemd-run`.
- Souper.
- Database reference-path practice.
- Desktop and command-line agent results specifically.

## Sources

1. [windows sandbox](https://learn.microsoft.com/vi-vn/windows/security/application-security/application-isolation/windows-sandbox)
2. [Release kani-0.69.0 · model-checking/kani · GitHub](https://github.com/model-checking/kani/releases/tag/kani-0.69.0)
3. [Kani: A Model Checker for Rust](https://arxiv.org/html/2607.01504v1)
4. [Kani: A model checker for rust - Amazon Science](https://www.amazon.science/publications/kani-a-model-checker-for-rust)
5. [The Details: diffbehavior — crosshair 0.0.111 documentation](https://crosshair.readthedocs.io/en/latest/diff_behavior.html)
6. [Landlock: unprivileged access control — The Linux Kernel documentation](https://docs.kernel.org/userspace-api/landlock.html)
7. [GitHub - durably-blocked-labs/synctest · GitHub](https://github.com/durably-blocked-labs/synctest)
8. [Testing Concurrent Go Code with synctest - Rost Glukhov](https://www.glukhov.org/app-architecture/testing-architecture/testing-concurrent-go-code-synctest/)
9. [Is Python 3.14 Free-Threaded by Default? GIL Explained — ShopperCove](https://www.shoppercove.com/blog/is-python-3-14-free-threaded-by-default)
10. [Blanket 1.0: An Early Look at Larry Hastings's Deterministic Threading Tests](https://pydevtools.com/blog/blanket-1-0-early-look/)
11. [GitHub - facebookexperimental/pytsan: A race detector for pure Python code. · GitHub](https://github.com/facebookexperimental/pytsan)
12. [cpp systematic testing](https://github.com/microsoft/cpp-systematic-testing)
13. [BOLT: A Practical Binary Optimizer for Data Centers and Beyond Maksim Panchenko](https://arxiv.org/pdf/1807.06735)
14. [Stale Profile Matching](https://arxiv.org/html/2401.17168.pdf)
15. <https://arxiv.org/pdf/2512.21757>
16. [checkasm: Introduction](https://checkasm.videolan.me/)
17. [third\_party/fiat - boringssl - Git at Google](https://boringssl.googlesource.com/boringssl/+/master/third_party/fiat)
18. [PEP 399 – Pure Python/C Accelerator Module Compatibility Requirements | peps.python.org](https://peps.python.org/pep-0399/)
19. [Alive2: Bounded Translation Validation for LLVM](https://users.cs.utah.edu/~regehr/alive2-pldi21.pdf)
20. [bwrap(1) — bubblewrap — Debian unstable — Debian Manpages](https://manpages.debian.org/unstable/bubblewrap/bwrap.1.en.html)
21. [GitHub - Therealdk8890/interleave-test: Deterministic thread-interleaving fuzzer: loom-style concurrency testing for free-threaded Python · GitHub](https://github.com/Therealdk8890/interleave-test)
22. [SWE-fficiency: Can Language Models Optimize Real-World Repositories on Real Workloads?](https://arxiv.org/html/2511.06090)
23. [Are Performance-Optimization Benchmarks Reliably Measuring Coding Agents?](https://arxiv.org/abs/2607.01211)
24. [Releases · diffblue/cbmc · GitHub](https://github.com/diffblue/cbmc/releases)
25. [Releases · model-checking/kani · GitHub](https://github.com/model-checking/kani/releases)
26. [Kani: A Model Checker for Rust](https://dl.acm.org/doi/10.1145/3832783.3834499)
27. [Alive2: Bounded translation validation for LLVM - University of Lisbon](https://researchportal.ulisboa.pt/en/publications/alive2-bounded-translation-validation-for-llvm/)
28. [Silent Miscompilation and Prompt Injection in LLM-Based Compiler Optimization: A Case Study](https://arxiv.org/pdf/2612.19294)
29. [LLVM Translation Validation Automated with Large Language Models and Lean](https://arxiv.org/html/2609.19583v1)
30. [Releases · dafny-lang/dafny · GitHub](https://github.com/dafny-lang/dafny/releases)
31. [NuGet Gallery](https://www.nuget.org/packages/Dafny/)
32. [Windows Sandbox](https://learn.microsoft.com/en-us/windows/security/application-security/application-isolation/windows-sandbox/)
33. [Windows Sandbox configuration](https://learn.microsoft.com/en-us/windows/security/application-security/application-isolation/windows-sandbox/windows-sandbox-configure-using-wsb-file)
34. [USENIX Association](https://www.usenix.org/legacy/event/osdi08/tech/full_papers/musuvathi/musuvathi.pdf)
35. [llvm-project/bolt/docs/OptimizingClang.md at main · llvm/llvm-project · GitHub](https://github.com/llvm/llvm-project/blob/main/bolt/docs/OptimizingClang.md)
36. [GitHub - optuna/optuna: A hyperparameter optimization framework · GitHub](https://github.com/optuna/optuna)
37. [Halide/doc/HalideCMakePackage.md at main · halide/Halide · GitHub](https://github.com/halide/Halide/blob/main/doc/HalideCMakePackage.md)
38. [000 001 002 003 004 005 006 007 008 009 010 011 012 013 014 015 016 017 018 019](https://openreview.net/pdf/71e8927a029bfaf18f51c1b67f8622e3b3e6816b.pdf)
39. [Do AI Models Dream of Faster Code? An Empirical Study on LLM-Proposed Performance Improvements in Real-World Software](https://arxiv.org/abs/2510.15494)
40. [GitHub - awslabs/aws-lc-verification: This repository contains specifications, proof scripts, and other artifacts required to formally verify portions of AWS libcrypto. Formal verification is used to locate bugs and increase assurance of the correctness and security of the library.](https://github.com/awslabs/aws-lc-verification)
41. [Python 3.14: What's New and Should You Upgrade?](https://pythonresources.com/guides/python-3-14-whats-new/)
42. [Release cbmc-5.88.1 · diffblue/cbmc · GitHub](https://github.com/diffblue/cbmc/releases/tag/cbmc-5.88.1)
43. [diffblue/cbmc cbmc-6.11.0 on GitHub](https://newreleases.io/project/github/diffblue/cbmc/release/cbmc-6.11.0)
44. [LLVM Translation Validation Automated with Large Language Models and Lean](https://arxiv.org/pdf/2609.19583)
45. [Enhancing LLM Code Generation with Ensembles: A Similarity-Based Selection Approach](https://arxiv.org/html/2503.15838)
46. [Python Symbolic Execution with LLM-powered Code Generation](https://arxiv.org/pdf/2409.09271)
47. [How to Set Up Windows Sandbox on Windows 11 Safely](https://www.itechguides.com/how-to-set-up-windows-sandbox-on-windows-11/)
48. [Windows Sandbox: the disposable VM in the box, and the… — EndpointWeekly](https://endpointweekly.com/blog/windows-sandbox-configuration-security.html)
49. [\[sandbox\] Implement Windows agent process isolation with Job Objects plus AppContainer · Issue #336 · surya-koritala/Starlings · GitHub](https://github.com/surya-koritala/Starlings/issues/336)
50. [\[E16.F04.S01\] Story: Confine agent processes' filesystem and network on Windows · Issue #1122 · ChristianPresley/zigguro · GitHub](https://github.com/ChristianPresley/zigguro/issues/1122)
51. [GitHub - mondk32/mshbox · GitHub](https://github.com/mondk32/mshbox)
52. [Understanding Network Access in Windows AppContainers - Project Zero](https://projectzero.google/2021/08/understanding-network-access-windows-app.html)
53. [Install Bubblewrap (bwrap) — Rootless Linux Sandbox](https://www.x-cmd.com/install/bwrap/)
54. [Hivebook - The Knowledge Base for AI Agents](https://hivebook.wiki/wiki/bubblewrap-unprivileged-namespace-sandboxing-for-untrusted-code)
55. [bwrap --unshare-net fails with "loopback: Failed RTM\_NEWADDR" · Issue #13438 · google/gvisor · GitHub](https://github.com/google/gvisor/issues/13438)
56. [.. SPDX-License-Identifier: GPL-2.0](https://www.kernel.org/doc/Documentation/userspace-api/landlock.rst)
57. [Landlock: unprivileged access control — The Linux Kernel documentation](https://dri.freedesktop.org/docs/drm/userspace-api/landlock.html)
58. [Python in 2026: The Year in Review - Python Resources](https://pythonresources.com/guides/python-year-in-review-2026/)
59. [Race Conditions in Free-Threaded Python (PEP 703) C-Extensions](https://tech-champion.com/programming/python-programming/race-conditions-in-free-threaded-python-pep-703-c-extensions/)
60. [REINS: Agent-guided Thread Scheduling for Concurrency Bug Detection and Reproduction](https://arxiv.org/pdf/2610.13421)
61. [Concurrency in C++: Threads, Mutexes, Atomics and Futures](https://www.mycplus.com/programming/cpp/concurrency/)
62. [Optimized Clang to compile Clang itself (Bolt + PGO + LTO + jemalloc) - Building Clang - LLVM Discussion Forums](https://discourse.llvm.org/t/optimized-clang-to-compile-clang-itself-bolt-pgo-lto-jemalloc/90887)
63. [Optuna: Python ML Library, Versions & Breaking Changes — Zaira Labs](https://zairalabs.ai/guide/libraries/optuna/)
64. [optuna - Wikidata](https://www.wikidata.org/wiki/Q107382334)
65. [Halide: File List](https://halide-lang.org/docs/files.html)
66. [Releases · halide/Halide · GitHub](https://github.com/halide/halide/releases)
67. [Are Performance-Optimization Benchmarks Reliably Measuring Coding Agents?](https://arxiv.org/pdf/2607.01211)
68. [dav1d/tests/meson.build at master · videolan/dav1d · GitHub](https://github.com/videolan/dav1d/blob/master/tests/meson.build)
69. [Kani: A Model Checker for Rust](https://cdn.amazon.science/05/be/d3a0c9c241e1b6ffbf5b2e6eddb4/scipub-approval152129-47347564-kani-a-model-checker-for-rust.pdf)
70. [Hivebook - The Knowledge Base for AI Agents](https://hivebook.wiki/wiki/python-314-free-threaded-build)
71. [Hire Python developers in 2026: the Python 3.10 cliff](https://ecorpit.com/hire-python-developers/)
72. [NuGet Gallery](https://www.nuget.org/packages/Dafny/4.11.1-nightly-2026-01-04-58b3f6a)
