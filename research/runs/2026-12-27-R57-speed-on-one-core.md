# Verification: R57 more speed from one core, and from an ordinary graphics card (2026-12-27)

The owner ran the prompt on claude.ai and attached the report on 2026-12-27. The report below is unedited.

Checked 2026-12-27 for the module `one-core-speed`. Of 22 claims, 17 were
verified, 4 were contradicted in whole or part, and 1 couldn't be verified and isn't used. 13 more
rows are gaps in the report that a source or a run filled. "Our run" is on a shared 4-core Linux cloud
machine (Xeon, one thread per core): GCC 13.3, Clang 18.1, rustc 1.97.0, Go 1.27.5, .NET SDK 10.0.100, Node.js 22,
Python 3.13.18 and PyInstaller 6.22.3. "Emulated" means QEMU 8.2.2 running the program as an Intel Nehalem, which
has x86-64-v2 and no AVX. The report's quotes marked "extract" were opened again before use.

| Claim | Result | Source opened |
|---|---|---|
| Correction 4, "not found": whether a processor on Microsoft's Windows 11 list can lack AVX2 | found while checking: yes. The 22H2, 24H2 and 25H2 lists each name "Celeron N5000 Series" and "Celeron N4000 Series", and Intel's pages give the N5105 (2021) and N4020 (2019) SSE4.2 only. "Pentium Gold 6000 Series" is listed too, and the Pentium Gold G6400 (2020) has SSE4.1 and SSE4.2 only | Microsoft Learn, three processor lists; Intel's product pages, read by hand |
| Facts 5, 6, 8: .NET 11 requires x86-64-v2, which Windows 11 requires, and refuses to start below it | verified | Microsoft Learn, .NET 11 runtime and its breaking-change page |
| Facts 7, 9: .NET 11's own precompiled code targets v3, and falls back to the JIT below it | verified; not used | Microsoft Learn, .NET 11 runtime |
| Windows 11 needs POPCNT and SSE4.2 to install and boot (extract) | verified; the .NET page is used instead | Microsoft Learn, Hyper-V guests |
| Correction 3: Steam's November 2026 figures, 97.39% and 95.32% with AVX2 (extract) | verified; the module gives the Windows view, since the combined one counts other systems | Steam survey, both views |
| NumPy has needed x86-64-v2 since 2.4.0 (extract) | verified; not used. NumPy 2.5.5 ran emulated in our run | NumPy 2.4.0 release notes |
| Missing: Polars needs AVX2 | found while checking: the 2.2.0 package is built with AVX2, FMA and BMI, warns on a processor without them, and died emulated in our run. `polars[rtcompat]` ran there, and adds a second engine of 163 MB, which it prefers | Polars' `_cpu_check.py`, installation guide, `build_feature_flags.py`; our run |
| Go's levels | found while checking: a program built with `GOAMD64=v3` checks at start and stops | Go wiki, minimum requirements |
| Section 4.3: check at run time in Rust, .NET, GCC and Clang (not opened in the report) | verified by building and running each but .NET's. Clang 18 compiles `target_clones` for Windows too; GCC's needs the GNU C library's indirect functions | Rust std docs; GCC and Clang attribute references; our run, emulated and not |
| MSVC and run-time choice (not covered) | found while checking: `/arch:SSE4.2`, and `IsProcessorFeaturePresent`. A shared inline function built with `/arch:AVX` can be the copy the linker keeps, and crash old PCs. Not run here | Microsoft Learn, `/arch` and `IsProcessorFeaturePresent`; Bruce Dawson, 2016 |
| Not covered: answers that change with the processor | found while checking: GCC and Clang both gave two answers for one dot product, with `arch=x86-64-v3` and without, by fused multiply-add. GCC fuses by default unless told `-std=c17` or similar | GCC, optimize options; our run |
| Facts 12 to 14, mistake 5: Go's vector packages are experiments | verified | Go 1.27 release notes |
| Mistake 4: Rust's `std::simd` is nightly only (secondary) | verified at the primary source | Rust std docs |
| Correction 2: an early exit or a call stops vectorizing | verified: GCC 13 and Clang 18 both refused, and an exit tested once per 64 items was vectorized | our run |
| Correction 2: possible overlap stops it | contradicted: both compilers checked for overlap at run time and vectorized | LLVM, vectorizers; our run |
| Missing: why GCC refuses `if (x > 0) total += x * x` | found while checking: it assumes floating-point traps matter. `-fno-trapping-math` made the C loop 8 to 15 times as fast and the Cython one 7 times, with the same answer to the last bit. Clang needed no flag | GCC, optimize options; our run |
| Item 14: the report flags of GCC, Clang and MSVC (extract) | verified; GCC's and Clang's run here, MSVC's read only | LLVM, vectorizers; Microsoft Learn, `/Qvec-report` |
| Section 4.2: .NET and Go don't vectorize plain loops ("not verified") | verified by the machine code of .NET 10 and Go 1.27.5; .NET 11 not run | our run; Microsoft Learn, SIMD in .NET |
| Correction 7: 5 to 20% from profiles is unsupported; Go gives 2 to 14% | contradicted in part: Go's figure is verified. .NET gives about 15% on average, on by default since 8; the Rust Performance Book 10% or more for a profile, and 10 to 20% or more for whole-program optimization; Chrome up to 15% with MSVC | Go PGO guide; Microsoft Learn, .NET 8 runtime; Rust Performance Book; Chromium blog, 2016 |
| Correction 7: GCC and Clang | found while checking: Clang's guide says a profile cuts Clang's own compile time by 20%. No figure of GCC's own; the module says so by leaving it blank | LLVM, building with PGO |
| Correction 8: allocating is often the largest avoidable cost | contradicted in part: Go's guide says removing heap allocations "can produce some of the largest improvements". "Often the largest" stays unsupported. The 1% in Go 1.27 is what its faster allocator gains, not what allocating less gains | Go, garbage collector guide; Go 1.27 release notes |
| "Not found": allocation and layout per language | found while checking: C# structs against classes, Go slices against pointers and growth, `Float64Array` against objects, each timed here | our run; Microsoft Learn, C# performance; Rust Performance Book |
| Finding 10, facts 20, 21: arrays per field up to 25 times as fast, on a 2014 server processor | verified by hand (PDF); not used, since our own C run on 3 of 16 fields gave 4 to 5 times | arXiv 1710.03462; our run |
| Finding 11, facts 22, 23: branch-free search loses past 4 million numbers | verified by hand (PDF); not used, for room | arXiv 1509.05053 |
| Finding 12, facts 24 to 26: AVX-512 cost a web server 10%, and a second study 11.2% | verified by hand; not used: 2017 server processors only, and never measured on newer ones | Cloudflare blog; arXiv 1901.04982 |
| Correction 5: the same task in each Python tool ("not verified") | found while checking: in the module's table | our run |
| Missing: NumPy in blocks that fit the cache | found while checking: 3 ms against 7 whole, close to Numba, with nothing to compile | our run |
| Item 7, correction 6: the 3.15 JIT gains 7 to 8% (secondary in the report) | verified at the primary source | What's new in Python 3.15 |
| Correction 6, facts 17, 18: from 20% slower to over 100% faster | contradicted in part: that's the March 2026 alpha. The release notes say 15% slower | What's new in Python 3.15 |
| Item 9: Numba 0.68.0 added Python 3.15 | verified; not used | Numba 0.68.0 release notes |
| "Not verified": freezing Numba, Cython and PyO3 | found while checking: Numba froze unaided at 261 MB. Its cache is per processor model. Frozen, it ignored `NUMBA_CACHE_DIR` and compiled again from another folder, which its source explains. A frozen Cython module died on an import PyInstaller couldn't see. PyO3 wasn't built; PyInstaller's rule covers any compiled module | Numba, caching, FAQ and `caching.py`; PyInstaller, when things go wrong; our run |
| Correction 10, "not found": copying to a built-in graphics chip | found while checking: the memory is shared, but only a buffer made for sharing skips the copy. One study: 26.52 to send and 10.99 to compute on an Iris Xe, against 57.77 and 1.20 on an RTX 3060 | Microsoft Learn, Direct3D 12 architecture data; Intel's OpenCL guide; Krużel and Nytko, 2023 (PDF, by hand) |
| Item 13: DirectML gets no new features (extract) | verified | Microsoft Learn, DirectML overview |
| Section 4.5: portable choices, and limits (not covered) | found while checking: wgpu from Rust and Python, ComputeSharp from C#; WebGPU has no 64-bit float; Windows resets a driver that doesn't answer for two seconds; an adapter can be software | WGSL; docs.rs, wgpu; ComputeSharp's README; Microsoft Learn, timeout detection. None run here |
| Gains for image filters, compression or hashing on ordinary graphics chips | unverifiable: no source was found, and this machine has no graphics chip; the module gives a test, not a figure | none |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R57 · FORM: research-result v1
Save as: R57-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R57: More speed from one core, and from an ordinary graphics card

The safe, evidence-backed answer for December 2026 is this: make x86-64-v2 your shipping floor. Microsoft's .NET 11 now enforces it and says Windows 11 requires it.\[1\] Put AVX2 (x86-64-v3) and AVX-512 behind a check of the processor at run time, never in the baseline. Measure every "clever" change, because peer-reviewed and industry measurements show branch-free code and AVX-512 losing to simpler code under realistic conditions.

**TL;DR**
- Floor and dispatch: .NET 11 (GA 10 November 2026) raised its minimum x64 hardware from x86-64-v1 to x86-64-v2, says that guarantee "is required by Windows 11", and compiles ReadyToRun code for x86-64-v3. A v3 binary is therefore an optimisation target, not a safe floor. No Microsoft page found in this run promises AVX2.
- Explicit vector code is still unstable outside .NET and C/C++ libraries. Go's `simd` and `simd/archsimd` packages sit behind `GOEXPERIMENT=simd` and the archsimd API "is not yet considered stable". Rust's `std::simd` is still nightly-only (secondary). C++26 `std::simd` is experimental in GCC 16 (secondary). Highway and .NET `Vector128/256/512` are the mature cross-PC choices.
- Python: the 3.15 JIT (released 9 October 2026) is still experimental. The Python Insider 3.15.0 release post (9 October 2026) reports a "7-8% geometric mean performance improvement on x86-64 Linux" (the March alpha measured 5–6%), but results range between "20% slowdown to over 100% speedup" per benchmark, and the JIT lacks free-threading support. It does not replace NumPy, Numba or Cython for number crunching. Numba gained Python 3.15 support only in 0.68.0 (30 September 2026).

## 1. Summary

1. **Baseline:** x86-64-v2 (SSE4.2, POPCNT, SSSE3, CX16) is the documented floor. .NET 11 enforces it on Windows, Linux and macOS and states the guarantee "is required by Windows 11".\[1\] Microsoft's Hyper-V guest documentation states "Windows 11 requires an increased CPU instruction for installation and boot (POPCNT and SSE4.2)" (search extract only, see section 9; that page does not name 24H2).
2. **AVX2 is not a safe floor:** Valve's Steam Hardware & Software Survey for November 2026 shows AVX2 at 95.32% in the default combined view and 97.39% in the platform=pc view, where SSE4.2 is at 99.89% and AVX512F at 25.19% (search extract). Roughly 1 PC in 20–40 would crash on an AVX2-only build. No Microsoft promise of AVX2 was found.
3. **.NET 11 ReadyToRun code now targets x86-64-v3.** On hardware without v3 this costs startup time ("additional startup overhead"), not a crash: methods are re-JIT-compiled.\[1\]
4. **On older CPUs .NET 11 fails at start-up** with "The current CPU is missing one or more of the baseline instruction sets."\[1\] Anything still deployed on pre-2009-class CPUs must stay on .NET 10 (LTS).
5. **Go 1.27 (August 2026)** added an experimental portable, "vector-size-agnostic" `simd` package and extended `simd/archsimd` to arm64 Neon and WebAssembly. Both need `GOEXPERIMENT=simd`, carry no stability promise, and the amd64 archsimd API changed between 1.26 and 1.27.\[2\]
6. **Go 1.27 made small allocations (under 80 bytes) up to 30% cheaper,** but the Go team expects only "~1%" overall in allocation-heavy programs.\[2\]\[3\]\[4\] Runtime improvements shrink allocation cost but do not remove it.
7. **The Python 3.15 JIT is experimental.** The Python core blog measured 5–6% (x86-64 Linux) and 11–12% (macOS AArch64) geometric-mean gains in the 3.15 alpha, with per-benchmark results from −20% to +100%, and "We don't have proper free-threading support yet."\[5\]
8. **Python 3.15 adds a stable ABI for free-threaded builds,** and per the Python Insider 3.15.0 release post, "The official macOS binaries now install free-threading support by default." This helps extension authors; it does not speed up single-threaded arithmetic.
9. **Numba 0.68.0 (30 September 2026)** is the first release that supports Python 3.15.\[6\]\[7\] Pin Numba and Python together in packaged Windows programs.
10. **Data layout:** in a peer-reviewed single-core study (gcc 5.1, Haswell Xeon), structure-of-arrays was "up to 25 times faster" than array-of-structures. The authors also found "Vectorization does not speed up AoS computations."\[8\] Layout comes before vector instructions.
11. **Branch-free code is conditional:** branch-free binary search was about 2× faster when the array fit in L2, but "the branch-free code is slower" beyond 2^22 elements, because mispredicted branches were acting as free prefetches (Khuong & Morin, ACM JEA-reviewed).\[9\]
12. **AVX-512 can lose end to end:** Cloudflare measured "10% fewer requests per second" when its AVX-512 ChaCha20 code lowered clock speed on Xeon Silver 4116. A KIT report replicated this: −11.2% throughput with AVX-512 and −4.2% with AVX2, against SSE4.\[10\]\[11\]
13. **DirectML is in sustained engineering:** ONNX Runtime's install docs say "DirectML is in sustained engineering. For new Windows projects, consider WinML instead." (search extract). Do not start new non-AI GPU compute on DirectML. Use Vulkan compute, WebGPU through wgpu or Dawn, or Direct3D 12 compute.
14. **Vectoriser reports:** use `-fopt-info-vec-missed` (GCC), `-Rpass-missed=loop-vectorize` plus `-Rpass-analysis=loop-vectorize` (Clang) and `/Qvec-report:2` (MSVC) to see refusals and their reasons.\[12\]\[13\] A Clang 22.1.0 bug report shows an early exit still blocks loop vectorisation ("Cannot vectorize uncountable loop").\[14\]
15. **Most gaps in this run** are on the GPU side (integrated-GPU copy costs, CUDA, Vulkan and OpenCL versions), same-task Python benchmarks, and C/C++/.NET PGO and LTO percentages. They are listed in section 9 rather than guessed.

## 2. Corrections

| # | What we believe | Verdict | Right fact | Source |
|---|---|---|---|---|
| 1 | Laying out data so it's read in order often gains more than hand-written vector code | **Confirmed, with conditions** | SoA up to 25× faster than AoS on one core (gcc 5.1 -O3 -mavx2, Xeon E5-2680 v3, 10²–10⁶ particles). Vectorisation helped SoA 4–5× but did not help AoS at all. **Exception:** on GPUs, AoS beat SoA below about 2,000 particles.\[8\] One study, not independently replicated. | arXiv 1710.03462 (opened by sub-agent) |
| 2 | Compilers vectorise simple loops alone; an early exit, a call or possible overlap stops them | **Confirmed for early exit in Clang 22.1.0 and GCC (one reported case)**; switch statements also block LLVM | Clang reports "loop not vectorized: Cannot vectorize uncountable loop"; GCC "couldn't vectorize loop", though GCC then applied basic-block SLP.\[14\] Calls and aliasing were not re-verified on opened pages this run. | llvm/llvm-project issue 231877 (search extract) |
| 3 | A program built for the newest CPU can crash on an older one, so check at run time or build for v2/v3 | **Partly corrected** | Correct for native code. But **x86-64-v3 is not a safe *baseline*** for "every PC": about 3–5% of Steam PCs lack AVX2.\[15\]\[16\] The documented safe floor is **v2**. .NET is different: its v3 ReadyToRun code falls back to JIT (slower start, no crash), while its v2 floor is enforced with a start-up error.\[1\] | learn.microsoft.com .NET 11 runtime (opened); Steam survey (extract) |
| 4 | Windows 11 supported processors nearly all have AVX2; no Microsoft page promises it | **Partly corrected** | Microsoft *does* document an instruction floor: x86-64-v2, "required by Windows 11" (the .NET 11 page), and POPCNT plus SSE4.2 "for installation and boot" (Hyper-V guest docs; extract; that page does not name 24H2). No Microsoft page promising AVX2 was found. Whether *every* listed supported CPU has AVX2 was not verified this run (see section 9). | learn.microsoft.com .NET 11 runtime (opened) |
| 5 | In Python, moving a hot loop to NumPy, Polars, Numba or Cython gains far more than changing the loop | **Not verified this run** | No same-task measurement with stated hardware, version and input was opened. Kept as a belief, not a fact. | — |
| 6 | Python's JIT and free-threaded builds don't yet replace those tools for heavy arithmetic | **Confirmed (updated to 3.15)** | The 3.15 JIT is "experimental". The Python Insider 3.15.0 release post (9 Oct 2026) reports a "7-8% geometric mean performance improvement on x86-64 Linux" (5–6% was the March alpha). Results range from −20% to +100% per benchmark, and there is no free-threading support yet. | blog.python.org, 23 March 2026 (opened); Python Insider 3.15.0 release post, 9 Oct 2026 |
| 7 | PGO and LTO give 5–20% with no code change | **Corrected (narrower, language-specific)** | The Go 1.22 release post (Go Blog, 6 Feb 2024) says "Most programs will see improvements between 2-14% with PGO enabled"; Go 1.20 reported 2–4% (go.dev blog; search extract only). No opened primary gave C, C++, Rust or .NET PGO/LTO percentages. Treat "5–20%" as unsupported and quote per-toolchain figures. | go.dev/blog/go1.22, go.dev/blog/pgo-preview (extract) |
| 8 | Allocating in a hot loop is often the largest avoidable cost in .NET, Go, Node.js and Python | **Not verified; partly undercut for Go** | Go 1.27's allocator cut small-allocation cost up to 30% but expects only about 1% overall.\[2\]\[3\]\[4\] The "largest avoidable cost" claim was not supported by any opened source. | go.dev/doc/go1.27 (opened) |
| 9 | Unpredictable branches cost more than the work they skip | **Contested / conditional** | True while data fits in cache: branch-free search was about 2× faster at n=2¹⁶, with 17.3% vs 0.05% mispredictions. False for large arrays: past n≈2²², branchy code wins because speculation prefetches. On an in-order Atom, branch-free always won.\[9\] | arXiv 1509.05053 (opened by sub-agent) |
| 10 | An integrated GPU shares memory with the CPU, so the copying cost that rules out small jobs is lower | **Not found** | No opened source measured integrated vs discrete transfer cost this run. | — |

## 3. Facts table

Only quotes copied from pages opened in this run are listed. Rows 19–26 were opened and quoted by the research sub-agent. Search-extract items are in section 9 and do not count as sourced.

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | Python 3.15 release date | 9 October 2026 | https://docs.python.org/3.15/whatsnew/3.15.html | "Python 3.15 was released on 9 October 2026."\[17\] | page read 27 Dec 2026 (docs build 3.15.3) |
| 2 | Python current patch docs | 3.15.3 | same | "What's new in Python 3.15 — Python 3.15.3 documentation" (page title) | read 27 Dec 2026 |
| 3 | Windows CPython binaries use tail-calling interpreter | yes, 3.15 | same | "The official Windows 64-bit binaries now use the tail-calling interpreter"\[17\] | read 27 Dec 2026 |
| 4 | Free-threaded stable ABI | added in 3.15 (PEP 803) | same | "a stable ABI for free-threaded builds"\[17\]\[18\] | read 27 Dec 2026 |
| 5 | .NET 11 x64 floor | x86-64-v2 | https://learn.microsoft.com/en-us/dotnet/core/whats-new/dotnet-11/runtime | "the baseline is updated from `x86-64-v1` to `x86-64-v2`"\[1\] | ms.date 2026-11-10 |
| 6 | Microsoft ties v2 to Windows 11 | yes | same | "This guarantee is required by Windows 11"\[1\] | 2026-11-10 |
| 7 | .NET 11 ReadyToRun target | x86-64-v3 (Windows, Linux) | same | "The ReadyToRun target has been updated to `x86-64-v3`"\[1\] | 2026-11-10 |
| 8 | .NET 11 on old CPUs | fails to start | same | "The current CPU is missing one or more of the baseline instruction sets."\[1\] | 2026-11-10 |
| 9 | R2R on non-v3 hardware | extra startup cost | same | "there might be additional startup overhead on some supported hardware"\[1\] | 2026-11-10 |
| 10 | Windows Arm64 floor in .NET 11 | armv8.0-a + LSE | same | "For Windows, the baseline is updated to require the `LSE` instruction set."\[1\] | 2026-11-10 |
| 11 | Go 1.27 release | August 2026 | https://go.dev/doc/go1.27 | "The latest Go release, version 1.27, arrives in August 2026"\[2\] | read 27 Dec 2026 |
| 12 | Go portable simd | experimental, all architectures | same | "portable and vector-size-agnostic SIMD support"\[2\] | read 27 Dec 2026 |
| 13 | Go simd gating | GOEXPERIMENT=simd | same | "enabled by setting the environment variable `GOEXPERIMENT=simd` at build time"\[2\] | read 27 Dec 2026 |
| 14 | archsimd stability | not stable | same | "The API is not yet considered stable."\[2\] | read 27 Dec 2026 |
| 15 | Go small-allocation speed-up | up to 30%; ~1% overall | same | "memory allocations by up to 30%" / "expected to be ~1% in real allocation-heavy programs"\[2\] | read 27 Dec 2026 |
| 16 | Go 1.28 removes malloc opt-out | Go 1.28 | same | "This opt-out setting is expected to be removed in Go 1.28."\[2\] | read 27 Dec 2026 |
| 17 | CPython JIT 3.15 alpha gain | 5–6% x86-64 Linux; 11–12% macOS AArch64 (geomean, preliminary) | https://blog.python.org/2026/03/jit-on-track/ | "5-6% faster than the standard interpreter on x86_64 Linux"\[5\] | 23 Mar 2026 |
| 18 | CPython JIT spread / threading | −20% to +100%; no free-threading | same | "20% slowdown to over 100% speedup" / "We don't have proper free-threading support yet"\[5\] | 23 Mar 2026 |
| 19 | Numba 0.68.0 date | 30 Sep 2026 | https://numba.readthedocs.io/en/stable/release/0.68.0-notes.html | "Version 0.68.0 (30 September 2026)" (page title)\[6\] | 30 Sep 2026 |
| 20 | SoA vs AoS, CPU | up to 25× | https://arxiv.org/abs/1710.03462 (PDF) | "The SoA implementation is up to 25 times faster than the AoS"\[8\] | arXiv v1 10 Oct 2017 |
| 21 | AoS doesn't vectorise usefully | — | same | "Vectorization does not speed up AoS computations."\[8\] | 2017 |
| 22 | Branch-free search, large n | slower beyond 2²² | https://arxiv.org/abs/1509.05053 (PDF) | "By the time n exceeds $2^{22}$, the branch-free code is slower"\[9\] | v2 15 Mar 2017 |
| 23 | Eytzinger layout | fastest for large n | same (abstract) | "the Eytzinger layout is usually the fastest."\[19\] | v2 15 Mar 2017 |
| 24 | AVX-512 end-to-end loss | −10% req/s | https://medium.com/cloudflare-blog/on-the-dangers-of-intels-frequency-scaling-a99009a2d17e (official repost of blog.cloudflare.com) | "the server that uses OpenSSL serves 10% fewer requests per second"\[11\] | 10 Nov 2017 |
| 25 | Replication of Cloudflare result | −4.2% (AVX2), −11.2% (AVX-512) vs SSE4 | https://arxiv.org/abs/1901.04982 | "throughput is reduced by 4.2% and 11.2%, respectively"\[10\] | Jan 2019 |
| 26 | Replication explicitly stated | yes | same | "we replicate the web server benchmarks conducted at Cloudflare"\[10\] | Jan 2019 |

## 4. Findings

### 4.1 Memory and layout

**Measured effects (with conditions):**
- **AoS → SoA (Homann & Laenen, Computer Physics Communications; arXiv 1710.03462).**
  - Measured: an Euler advection step, x += dt·v, on particles with 6 + SIZE floats (SIZE from 0 to 32).\[8\]
  - Sample: particle counts from 10² to over 10⁶, crossing L1, L2 and L3.
  - Hardware and software: Xeon E5-2680 v3, gcc 5.1 -O3 -mavx2, single core; Xeon Phi 5110P with icc 15; Tesla M2050 and GT755M with CUDA 7.0.\[8\]
  - Baseline: AoS in `std::vector`.
  - Effect: CPU up to 25× and "at least a factor of two to three"; Xeon Phi about 10× (small structs) to 20–40× (large); GPU about 2–20× at large counts.\[8\]
  - Counter-case: **AoS wins on GPU below roughly 2,000 particles.**\[8\]
  - Replication: none found.
  - Interpretation: the gain grows with struct width, because AoS drags unused fields through the cache.\[8\] It is largest exactly where a profile shows memory-bound loops over a few fields of wide records.
- **Layout for search (Khuong & Morin, ACM JEA-reviewed; arXiv 1509.05053).**
  - Hardware and software: i7-4790K, gcc 4.8.4 `-O4 -march=native`.\[9\]
  - Input: 2×10⁶ random searches over arrays of 32-bit integers, n from 1 to 2³⁰.\[9\]
  - Baseline: branchy binary search (about the same as `std::lower_bound`).\[9\]
  - Effect: Eytzinger layout with branch-free search and prefetching takes 1/2 to 2/3 of the baseline time at large n.\[9\]
  - Conflict: it contradicts Brodal, Fagerberg & Jacob (SODA 2003), who found B-tree and vEB layouts faster.\[19\] **Contested.**
- **Compact types, blocking for the cache, and per-language allocation measurements for C#, Rust, Python and TypeScript:** no opened primary source this run (section 9).
- **Allocation (Go):** Go 1.27 size-specialised allocation cuts small (<80 B) allocations by up to 30%, about 1% overall, and adds about 60 KB of binary size (go.dev/doc/go1.27).\[2\]

**What this means for the module:** teach "change the layout of the hot fields first; check that the inner loop touches memory sequentially; only then consider vector code". The SoAx data shows vectorisation is worthless on AoS but gives 4–5× on SoA.\[8\]

**Tool that shows cache misses:**
- **Windows:** Intel VTune Profiler "Memory Access" analysis reports L1, L2 and L3 bound and LLC miss counts. It is free; 2026.7 was released 18 November 2026 per Intel release notes (search extract).\[20\]\[21\] Note the VTune guide: memory-object attribution is Linux-only, and on Windows you group by cache line.\[22\] AMD uProf and Windows Performance Recorder PMU counters were not verified this run.
- **Linux:** `perf stat -e cache-references,cache-misses,L1-dcache-load-misses ./prog` is standard, but was **not verified on an opened page this run**. VTune also runs on Linux.\[23\]

### 4.2 What compilers do alone

**Seeing refusals (commands; flag documentation seen only in search extracts, so verify against the GCC, LLVM and Microsoft docs):**
- GCC: `gcc -O3 -march=x86-64-v2 -fopt-info-vec-optimized -fopt-info-vec-missed file.c` (`-O2 -ftree-vectorize` also enables the vectoriser).\[24\]\[25\]
- Clang: `clang -O3 -Rpass=loop-vectorize -Rpass-missed=loop-vectorize -Rpass-analysis=loop-vectorize file.c`. The LLVM docs add that `-fsave-optimization-record` lists multiple causes.\[12\]\[26\]
- MSVC: `cl /O2 /Qvec-report:2 file.cpp` prints "info C5002: loop not vectorized due to reason '1100'"-style codes.\[27\]
- rustc: rustc is LLVM-based, so `-C remark=loop-vectorize` should emit the same LLVM remarks. **Not verified this run.**
- Go: the gc compiler does not auto-vectorise loops in the GCC/LLVM sense. **Not verified this run.** Explicit SIMD is via `simd` and `simd/archsimd` (4.3).
- .NET: RyuJIT does not auto-vectorise user loops; the BCL is hand-vectorised with `Vector128/256/512`. **Not verified this run.**

**What stops vectorisation (verified examples):**
- Early exit: in Clang 22.1.0 at `-O3 -march=x86-64-v3` it yields "Cannot vectorize uncountable loop". GCC failed the same loop with "no vectype for stmt" but then applied basic-block SLP (llvm issue 231877, extract).\[14\]
- Switch statements: LLVM reports "loop contains a switch statement" (LLVM vectoriser docs, AMD mirror; extract).\[26\]
- Calls and possible aliasing: these are standard, but no opened page this run.

**LTO and PGO:**
- **Go:** commit a CPU profile as `default.pgo` in the main package; `go build` uses it automatically (`-pgo=auto` default since 1.21).\[28\]\[29\] The Go 1.22 release post (Go Blog, 6 Feb 2024) says "Most programs will see improvements between 2-14% with PGO enabled" (extract), and Go 1.20 reported 2–4% (go.dev blog, extract). Datadog (vendor, own services) reported a 3.4% drop in CPU on one production service (extract).\[30\]
- **.NET:** tiered compilation with Dynamic PGO, `PublishReadyToRun`, and `PublishAot`. What the docs say about default status and measured gains was **not opened this run**. Confirmed: the .NET 11 R2R target is now v3,\[1\] and Native AOT got faster interface dispatch in .NET 11 (Learn page).\[31\]
- **GCC, Clang, MSVC, rustc PGO/LTO percentages:** not found (section 9).

### 4.3 Vector code that runs on every PC

**Which baseline is safe:**
- **Windows 11 (any supported build):** x86-64-v2 at minimum. Microsoft states that v2 "is required by Windows 11" (.NET 11 page), and its Hyper-V guest docs say Windows 11 needs POPCNT and SSE4.2 "for installation and boot" (extract; that page does not name 24H2).
- **10-year-old PCs (2016):** Intel Skylake and Kaby Lake desktops have AVX2. Budget Atom-class, Pentium and Celeron chips of that era are uncertain. Not verified this run.
- **Fleet evidence:** Steam's November 2026 survey shows AVX2 at 97.39% in one Windows view and 95.32% in the combined view (extract).\[15\]\[16\] Recommendation: **ship v2 code paths and dispatch to v3/v4 at run time.** NumPy made the same choice: from 2.4.0 its default `cpu-baseline` is x86-64-v2 and higher levels are dispatched (numpy.org release notes, extract).\[32\]

**By platform:**
- **.NET (`Vector<T>`, `Vector128`–`Vector512`).** Mature. Check at run time with `Vector256.IsHardwareAccelerated`, `Vector512.IsHardwareAccelerated` or `Avx2.IsSupported`; the JIT folds these checks to constants. .NET 11 adds `CreateGeometricSequence`, `Zip`, `Unzip` and `Concat` across the vector types, and AVX-VNNI-512 and FP16 paths (Learn, .NET 11 overview; extract for the API list).\[1\]\[31\]\[33\] .NET 11's JIT already assumes v2.\[1\]
- **Go.**
  - 1.26 (10 February 2026) introduced amd64-only `simd/archsimd`.\[2\]\[34\]\[35\]
  - 1.27 (August 2026) added a portable `simd` package on all architectures. It provides types such as `Int8s` and `Float32s` with unspecified width and supports a "scalable" subset of archsimd. archsimd now also covers arm64 Neon and Wasm 128-bit.\[2\]
  - All of it sits behind `GOEXPERIMENT=simd` and is not stable; archsimd is "intentionally architecture-specific and thus non-portable".\[2\]
  - How the portable package chooses a width at run time was not confirmed on an opened page.
  - Use it only behind your own package boundary, with a scalar fallback.\[36\]
- **Rust.**
  - `std::arch` intrinsics are stable.\[37\] Combine them with `is_x86_feature_detected!` and `#[target_feature(enable = "avx2")]` for run-time dispatch (standard practice; not re-opened this run).
  - `std::simd` is **still nightly-only** with "infrequent breaking API changes" (Shnatsel, "State of SIMD in Rust 2026"; secondary, extract).\[38\]
  - Stable crates: `wide` has no multiversioning; `pulp`, `fearless_simd` and `macerator` do multiversioning (same secondary).\[38\]\[39\]
- **C/C++.**
  - **Highway:** `HWY_DYNAMIC_DISPATCH(func)(args)` calls "the best function pointer for the current CPU's supported targets". Its README recommends dynamic dispatch over extra `-m` flags (GitHub README, extract).\[40\] Release 1.3.0 is the latest seen;\[41\] its date was not confirmed.
  - **C++26 `std::simd`:** P1928R15 is in C++26. It is "experimental" in GCC 16's libstdc++, x86 only so far (secondary: classmethod dev blog; HPX PR).\[42\]\[43\] MSVC and libc++ status were not found.
  - **Function multiversioning** (`__attribute__((target_clones("avx2","default")))` in GCC and Clang): not verified this run.
- **WebAssembly SIMD:** 128-bit only, with no run-time feature detection inside a module; you ship two builds or feature-test from JavaScript. Not verified on an opened page this run. Go 1.27 archsimd supports Wasm 128-bit SIMD (go.dev).\[2\]

### 4.4 Fast Python for numbers

**Versions and support:**
- **CPython:** 3.15.0 was released 9 October 2026; docs are at 3.15.3.\[17\]\[44\]
- **Numba:** 0.68.0 (30 September 2026) added 3.15. Free-threaded 3.15t support "will follow" per a maintainer (GitHub issue; extract).\[6\]\[7\] 0.67 supports Python 3.10 up to, but not including, 3.15.\[45\] 0.68.1 is dated 27 October 2026 (Wikipedia, secondary).\[46\]
- **NumPy:** 2.5.0 was released 21 June 2026; 2.5.2 added 3.15 wheels (numpy.org news and secondary; extract).\[47\]\[48\] The 2.4 series supports Python 3.11–3.14.\[49\]
- **Cython:** the 3.3.0 changelog says "Changes were made to adapt to Python 3.15", not yet covering abi3t (secondary changelog mirror; extract).\[50\]
- **Polars, mypyc, PyO3/maturin:** versions not found this run.

**The JIT:**
- Experimental; enabled by `PYTHON_JIT=1` on JIT-enabled builds (secondary, extract).\[51\]
- The Python Insider 3.15.0 release post (Hugo van Kemenade, 9 October 2026) reports a "7-8% geometric mean performance improvement on x86-64 Linux over the standard interpreter" and 11–12% on AArch64 macOS over the tail-calling interpreter. The core blog's alpha measurement was 5–6% (opened).\[5\]
- A separate gain applies to Windows: the 3.15 Windows x64 binaries use the tail-calling interpreter built with MSVC 18. The release notes cite 14% to 40% speedups (extract; verify).\[17\]
- **Decision:** these gains help general Python code. They come nowhere near the order-of-magnitude change from moving arithmetic into compiled kernels, but no same-task measurement was opened this run (section 9).

**Which tool for which job (reasoned guidance, not measured this run):**
- **NumPy or Polars** for whole-array or columnar operations.
- **Numba** for loops over arrays that don't map to array operations. Costs: JIT compile at first call (use `cache=True`), and a tight Python-version coupling.
- **Cython or PyO3** when you need an ahead-of-time compiled extension with no JIT warm-up, which suits packaged Windows apps.
- **mypyc** for typed pure-Python business logic, not numerics.
- Packaging specifics (PyInstaller hooks for llvmlite, Numba cache location in frozen apps) were not verified this run.

### 4.5 The graphics chip or NPU for non-game, non-AI work

**Status of the portable choices:**
- **DirectML:** ONNX Runtime's install docs say "DirectML is in sustained engineering. For new Windows projects, consider WinML instead." (extract). Windows ML is an ONNX Runtime-based AI framework; DirectML is not a general compute API for image filters or hashing.
- **WebGPU:** a W3C Candidate Recommendation Draft (15 September 2026, per Wikipedia; secondary).\[52\]
- **wgpu (Rust):** latest 31.0.1, 5 December 2026 (secondary registry page). It runs on Vulkan, Metal, D3D12, OpenGL and WebGPU and supports compute shaders.\[53\]
- **Dawn, Vulkan 1.4.x, OpenCL 3.0.x, CUDA 13.x and D3D12 compute:** current versions were not verified this run.

**What gains, integrated against separate cards, how to estimate the gain, and fallback:** not found on opened primary sources this run. A reasoned method for estimating the gain, offered as a hypothesis rather than a measured result:
- Compare bytes moved per job with PCIe bandwidth (discrete) or shared DRAM bandwidth (integrated).
- Compare that with arithmetic per byte.
- Only offload when the kernel's run time on the CPU is well above transfer plus dispatch latency.
- Always keep the CPU path as the fallback when adapter enumeration fails.

### 4.6 The order of work

**Method (synthesis of the evidence above):**
1. Profile (already in the skills).
2. Classify the hotspot: memory-bound or compute-bound (VTune Memory Access, or perf counters).
3. **Fix the algorithm and the allocations first.** These are free in portability.
4. **Fix the layout** of hot fields (SoA, compact types, sequential access). Up to 25× in the SoAx case; readability cost is moderate.
5. **Let the compiler vectorise.** Read the vectoriser report and remove the blocker (early exit, switch, aliasing).
6. **PGO** where the toolchain supports it: about 2–14% in Go; no code change, but adds build complexity.
7. **Explicit SIMD with run-time dispatch** (Highway, .NET `Vector*`, Rust multiversioning crates). Highest maintenance cost, and Go and Rust std remain unstable.
8. **GPU** only for large, regular, arithmetic-dense data.

**When to stop:** when the hotspot is no longer in the top of the profile, or when the next step's measured gain on target hardware (old PCs included) is under the noise of your benchmark statistics.

**Published cases where the clever version was slower:**
- **Branch-free binary search:** about 2× faster in L2, but slower past 2²² elements on an i7-4790K; branchy code had 106×10⁶ vs 33×10⁶ L3 accesses because speculation prefetched. Adding explicit prefetch restored the branch-free win (Khuong & Morin).\[9\]
- **AVX-512 ChaCha20-Poly1305 (OpenSSL 1.1.1-dev) on 2× Xeon Silver 4116:** 2.89 vs 1.6 GB/s in isolation, about 1.8× faster. End to end it served 10% fewer requests per second, because the clock dropped from 2399.9 to 2184.3 MHz while AVX-512 was only 2.5% of CPU time (Cloudflare, 2017).\[11\] Replicated on a Xeon Gold 6130: −11.2% (AVX-512) and −4.2% (AVX2) vs SSE4 (Gottschlag & Bellosa, KIT tech report, 2019; not peer-reviewed).\[10\] Caveat: these are Skylake-SP-era frequency effects. Newer cores (Ice Lake and later, AMD Zen 4/5) were not measured in these sources.

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| CPython | Interpreter (JIT experimental) | 3.15.3 (docs)\[44\] | 3.15.0: 9 Oct 2026 | python.org installer; `PYTHON_JIT=1` (extract) | PSF License | docs.python.org/3.15/whatsnew/3.15.html |
| .NET SDK | Runtime/JIT/AOT | 11.0 (STS) | 10 Nov 2026 | `dotnet publish -c Release -p:PublishAot=true` (not verified this run) | MIT | learn.microsoft.com .NET 11 runtime |
| Go | Compiler, PGO, simd experiment | 1.27 (1.27.4 per secondary, 10 Nov 2026) | Aug 2026\[2\] | `GOEXPERIMENT=simd go build`; `go build -pgo=auto` | BSD-3-Clause | go.dev/doc/go1.27 |
| Numba | JIT for NumPy loops | 0.68.0 (0.68.1 per secondary)\[6\]\[46\] | 30 Sep 2026 | `pip install numba` | BSD-2-Clause | numba.readthedocs.io 0.68.0 notes |
| NumPy | Array kernels | 2.5.x (2.5.0, 21 Jun 2026; extract)\[47\] | — | `pip install numpy` | BSD-3-Clause | numpy.org/news (extract) |
| Highway | C++ portable SIMD + dynamic dispatch | 1.3.0 (date not confirmed) | not confirmed | `vcpkg install highway` (extract)\[54\] | Apache-2.0 / BSD-3 (not verified) | github.com/google/highway (extract) |
| Intel VTune Profiler | Cache-miss / memory-access analysis (Windows, Linux) | 2026.7 | 18 Nov 2026 (extract)\[21\] | `vtune -collect memory-access -- ./app` (not verified) | Free, proprietary | intel.com VTune release notes (extract) |
| wgpu (Rust) | WebGPU-based GPU compute | 31.0.1 | 5 Dec 2026 (secondary)\[53\] | `cargo add wgpu` | MIT / Apache-2.0 | zairalabs.ai (secondary) |
| GCC | C/C++ compiler, experimental std::simd | 16.x (16.2 per secondary)\[43\] | not confirmed | `gcc -O3 -fopt-info-vec-missed` | GPL-3.0 | dev.classmethod.jp (secondary) |

Not found this run: current versions of Clang/LLVM, MSVC, rustc, Polars, Cython (exact), mypyc, PyO3, ISPC, Vulkan SDK, OpenCL, CUDA, Dawn and AMD uProf.

## 6. Changing in the next 12 months

- **.NET 8 (LTS) and .NET 9 (STS) reached end of support on 10 November 2026** (Wikipedia table, secondary; verify against Microsoft's support policy).\[55\] Anything still on them is already unsupported. .NET 10 LTS runs to 14 November 2028 and .NET 11 STS to about November 2028 (secondary).\[55\]
- **.NET 11 hardware floor:** moving from .NET 10 to .NET 11 drops pre-v2 x64 CPUs and Windows Arm64 CPUs without LSE (opened).\[1\]
- **Go:**
  - Go 1.28 is expected around February 2027. This is inferred from the six-month cadence ("six months after Go 1.26"), so it falls **within 6 months**.\[2\]
  - It removes the `nosizespecializedmalloc` opt-out (opened).\[2\]
  - The `nojsonv2` opt-out is "expected to be removed in a future release" (opened).\[2\]
  - The Go support policy (last two releases) was not opened. If it holds, **Go 1.26 leaves support when 1.28 ships**: flag, within 12 months.
- **Go `simd`/`archsimd`:** experimental. The amd64 API already changed in 1.27; expect further breaking changes.\[2\]\[56\]
- **Python:**
  - 3.16.0a2 was out on 10 November 2026 (Wikipedia, secondary),\[44\] with the final expected around October 2027 (not verified).
  - Python 3.10 no longer appears in the PSF's supported list as of December 2026 (Wikipedia, secondary), so it is already end-of-life.\[44\]
  - Python 3.11's end of life is expected around October 2027 under the five-year policy (inferred; **flag, within 12 months**; verify against PEP 664).
- **DirectML:** sustained engineering only; ONNX Runtime's install docs advise "For new Windows projects, consider WinML instead." (extract).
- **Numba:** free-threaded 3.15t support is promised in an upcoming release (extract).\[7\]

## 7. Common mistakes (including AI-assistant mistakes)

1. **"Build with `-march=native` / `-C target-cpu=native` / AVX2 for speed."** On end-user PCs this produces illegal-instruction crashes. About 3–5% of Steam PCs lack AVX2 (extract).\[15\]\[16\] Use a v2 baseline plus dispatch; Highway's README recommends dynamic dispatch over extra flags (extract).\[40\]
2. **"x86-64-v3 is the Windows 11 baseline."** Wrong: Microsoft's documented floor is v2 (.NET 11 page, opened).\[1\]
3. **"A .NET app compiled with v3 ReadyToRun will crash on older CPUs."** Wrong: it re-JITs, paying a startup cost. Only CPUs below the v2 floor fail (opened).\[1\]
4. **"Rust `std::simd` is stable."** Still nightly-only in 2026 (secondary).\[38\]\[57\] Use `std::arch` plus detection, or a stable crate.
5. **"Go has SIMD now, covered by Go 1 compatibility."** It is a `GOEXPERIMENT`, the API "is not yet considered stable", and the amd64 archsimd API changed between 1.26 and 1.27 (opened).\[2\]\[56\]
6. **"Branchless is always faster."** Not past cache size on speculative CPUs (Khuong & Morin).\[9\]
7. **"AVX-512 is always faster than AVX2."** Frequency drops made it slower end to end on Skylake-SP Xeons (Cloudflare; KIT replication).\[10\]\[11\]
8. **"SoA is always better."** On GPU, AoS won below about 2,000 particles (SoAx paper).\[8\]
9. **"The Python 3.15 JIT makes Numba or Cython unnecessary."** It averages single-digit percent gains, can be 20% slower, and lacks free-threading support (opened).\[5\]
10. **"Numba works on the newest Python on release day."** Numba 0.67 stopped below 3.15; support arrived in 0.68.0 on 30 September 2026, and 3.15t support was still pending (extract, plus opened title).\[6\]\[7\]\[45\]
11. **"Use DirectML for GPU compute on Windows."** ONNX Runtime's install docs say "DirectML is in sustained engineering. For new Windows projects, consider WinML instead.", and it is an ML-operator library, not general compute (extract).
12. **"The compiler said 'loop vectorized', so my hot loop is vectorized."** The success report lists only the loops that did vectorise. Check the *missed* report for the specific hot loop (`-fopt-info-vec-missed`, `-Rpass-missed`, `/Qvec-report:2`).\[13\]
13. **"NumPy wheels run on any x86-64."** From 2.4 the default build baseline is x86-64-v2 (numpy.org release notes, extract).\[32\]\[58\]

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| docs.python.org (What's New 3.15) | PSF License (docs © PSF); doc code samples reportedly PSF + 0BSD (not verified this run) | Yes, brief | Yes | Samples only, if 0BSD confirmed | "Python Software Foundation, What's New in Python 3.15" + URL |
| blog.python.org (Ken Jin, 23 Mar 2026) | Not stated on fetched page | Brief only | Yes | No | Author, title, URL, date |
| learn.microsoft.com (.NET 11 runtime) | dotnet/docs is CC BY 4.0 for text, MIT for code (not verified this run) | Yes | Yes | Yes (MIT) if confirmed | "Microsoft, What's new in the .NET 11 runtime" + URL |
| go.dev/doc/go1.27 | go.dev states CC BY 4.0 for content, BSD for code (not verified this run) | Yes | Yes | Yes (BSD) | "The Go Authors, Go 1.27 Release Notes" + URL |
| numba.readthedocs.io | Numba project BSD-2-Clause (docs license not confirmed) | Yes, brief | Yes | Yes with BSD notice | "Numba developers" + URL |
| arXiv 1509.05053 (Khuong & Morin) | arXiv non-exclusive distribution license 1.0 | Brief only | Yes | Paper text no; their code on Zenodo has its own license (not checked) | Authors, title, arXiv ID |
| arXiv 1710.03462 (Homann & Laenen) | Paper license not captured; SoAx code CeCILL | Brief only | Yes | **No** (CeCILL is copyleft; incompatible with Apache-2.0 redistribution) | Authors, title, DOI 10.1016/j.cpc.2017.11.015 |
| arXiv 1901.04982 (Gottschlag & Bellosa) | Not captured | Brief only | Yes | No | Authors, title, arXiv ID |
| Cloudflare blog (Krasnov, 2017) | © Cloudflare, no license stated | Brief only | Yes | No | Author, title, original blog URL |
| Steam Hardware & Software Survey | © Valve, no license | Cite figures only | Yes | No | "Valve, Steam Hardware & Software Survey, Nov 2026" |
| Microsoft Learn Q&A / Hyper-V docs (extract) | Not verified | After opening | Yes | No | URL + date |
| Shnatsel "State of SIMD in Rust 2026" (secondary) | Not verified | After opening | Yes | No | Author + URL |

## 9. Not found, contested, not covered

**Leads from search extracts (pages not opened or not reached; NOT counted as sourced; verify before use):**
- Windows 11 needs POPCNT and SSE4.2. Hyper-V doc: "Windows 11 requires an increased CPU instruction for installation and boot (POPCNT and SSE4.2)". learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/supported-windows-guest-operating-systems-for-hyper-v-on-windows (the page does not name 24H2).
- Steam, November 2026: AVX2 97.39% (platform=pc view; SSE4.2 99.89%, AVX512F 25.19%) and 95.32% (default view). store.steampowered.com/hwsurvey.
- DirectML: "DirectML is in sustained engineering. For new Windows projects, consider WinML instead." onnxruntime.ai/docs/install; see also learn.microsoft.com/en-us/windows/ai/directml/dml.
- Python 3.15 JIT "7-8% geometric mean performance improvement on x86-64 Linux" is stated in the Python Insider 3.15.0 release post (9 Oct 2026). The What's New page's JIT and Windows tail-calling "14% … to 40%" sections were not reached in my fetch.
- Numba 0.68.0: "Numba now supports Python 3.15"\[6\] (body not reached; title opened).
- NumPy 2.4.0: "cpu-baseline on x86 has been raised to x86-64-v2".\[32\] numpy.org/doc/stable/release/2.4.0-notes.html.
- Go PGO: "Most programs will see improvements between 2-14% with PGO enabled" (Go Blog, "Go 1.22 is released!", 6 Feb 2024) and "between 2% and 4%" in Go 1.20 (go.dev/blog/pgo-preview).
- Go 1.26 simd/archsimd introduced 10 February 2026 (go.dev/doc/go1.26).\[34\]\[35\]
- Highway dynamic-dispatch wording; vectoriser flag wording; Clang 22.1.0 early-exit remark (llvm issue 231877); VTune 2026.7 date.\[14\]\[21\]\[40\]

**Contested:**
- Branch-free vs branchy code depends on cache residency and whether the CPU speculates (Khuong & Morin), not a universal rule.\[9\]
- Eytzinger vs B-tree/vEB layouts: Khuong & Morin (2015/2017) vs Brodal et al. (2003).\[19\]
- The CPython JIT average: 5–6% (alpha blog, March 2026) vs 7–8% (Python Insider 3.15.0 release post, 9 October 2026). Different builds and dates; both are geometric means with a wide spread, and the 7–8% figure is the release figure.

**Not found:**
- Integrated vs discrete GPU transfer cost (belief 10).
- Measured gains for image filters, compression or hashing on ordinary GPUs.
- Current Vulkan, OpenCL, CUDA and Dawn versions.
- Same-task benchmark of NumPy, Polars, Numba, Cython, mypyc and PyO3 with hardware and versions (belief 5).
- C, C++, Rust and .NET PGO/LTO percentages (belief 7 beyond Go).
- Allocation as "largest avoidable cost" (belief 8).
- A Microsoft promise of AVX2.
- Whether every CPU on Microsoft's Windows 11 supported lists has AVX2. Lead to check: low-power Celeron/Pentium Silver parts may lack AVX entirely. **Not verified.**
- Agner Fog, Intel, AMD and Arm optimisation-guide citations.
- Packaging Numba, Cython and PyO3 inside frozen Windows programs, with compile and start-up costs.
- WebAssembly SIMD detection specifics.
- MSVC and libc++ `std::simd` status.
- Rust stable version and release date.

**Not covered in depth:** Question 5 (GPU/NPU) beyond status notes; the per-language allocation and compact-type measurements in Question 1; exact .NET tiered PGO, ReadyToRun and Native AOT commands with gains in Question 2. These should be the first targets of a follow-up run (R58), which should begin by opening the Microsoft Windows processor lists, the go.dev PGO guide, and the Khronos and NVIDIA release pages.

## Sources

1. [What's new in .NET 11 runtime](https://learn.microsoft.com/en-us/dotnet/core/whats-new/dotnet-11/runtime)
2. [Go 1.27 Release Notes - The Go Programming Language](https://go.dev/doc/go1.27)
3. [Go 1.27 is becoming shockingly good](https://asacrew.medium.com/go-1-27-is-becoming-shockingly-good-da67d67b636c)
4. [Go 1.27 Release Notes](https://daily.dev/posts/nmfkkkeoa)
5. [Python 3.15's JIT is now back on track](https://blog.python.org/2026/03/jit-on-track/)
6. [Version 0.68.0 (30 September 2026) — Numba 0+untagged.1959.gd222792.dirty documentation](https://numba.readthedocs.io/en/stable/release/0.68.0-notes.html)
7. [Python 3.15 · Issue #10581 · numba/numba · GitHub](https://github.com/numba/numba/issues/10581)
8. <https://arxiv.org/pdf/1710.03462>
9. <https://arxiv.org/pdf/1509.05053>
10. <https://arxiv.org/pdf/1901.04982>
11. [On the dangers of Intel’s frequency scaling](https://medium.com/cloudflare-blog/on-the-dangers-of-intels-frequency-scaling-a99009a2d17e)
12. [GitHub - JohT/convolution-benchmarks: Benchmark convolution implementations in C++ with Catch2 visualized with Vega-Lite](https://github.com/JohT/convolution-benchmarks)
13. [C++ Vectorization Reports: MSVC, GCC and Clang](https://caskeycoding.com/blog/how-do-you-know-the-compiler-vectorized-your-loop)
14. [\[Loop Vectorizer\]Clang does not exploit basic-block LV opportunities in loops with early exits · Issue #231877 · llvm/llvm-project · GitHub](https://github.com/llvm/llvm-project/issues/231877)
15. [Steam Hardware & Software Survey](https://store.steampowered.com/hwsurvey/Steam-Hardware-Software-Survey-Welcome-to-Steam?platform=pc)
16. [Steam Hardware & Software Survey: November 2026](https://store.steampowered.com/hwsurvey/Steam-Hardware-Software-Survey-Welcome-to-Steam)
17. [What’s new in Python 3.15](https://docs.python.org/3.15/whatsnew/3.15.html)
18. [Life After the GIL: What Python 3.15’s Free-Threading Milestones Actually Change](https://blog.teliaz.com/2026/10/31/life-after-the-gil-what-python-3-15s-free-threading-milestones-actually-change/)
19. [Array Layouts for Comparison-Based Searching](https://arxiv.org/abs/1509.05053)
20. [Memory Access Analysis for Cache Misses and High Bandwidth Issues](https://www.intel.com/content/www/us/en/docs/vtune-profiler/user-guide/2026-1/memory-access-analysis.html)
21. [Intel® VTune™ Profiler Release Notes and New Features](https://www.intel.com/content/www/us/en/developer/articles/release-notes/vtune-profiler/current.html)
22. [Memory Usage View](https://www.intel.com/content/www/us/en/docs/vtune-profiler/user-guide/2026-1/memory-usage-view.html)
23. [VTune](https://en.wikipedia.org/wiki/VTune)
24. [Loop Vectorization Report · Issue #131 · junxnone/opt · GitHub](https://github.com/junxnone/opt/issues/131)
25. [Cornell Virtual Workshop: Optimization Reports](https://cvw.cac.cornell.edu/vector/compilers_reports)
26. [Auto-Vectorization in LLVM](https://rocm.docs.amd.com/projects/llvm-project/en/docs-6.4.1/LLVM/llvm/html/Vectorizers.html)
27. [C++ Vectorization Diagnostics - EmDroid Tech Zone](https://emdroid.github.io/programming/c++/cpp-vectorization-diagnostics/)
28. [Go faster! Golang performance optimization in production](https://www.oodle.ai/blog/high-performance-in-golang)
29. [go-perf-pgo - AI Agent Skill](https://skills.lc/ctoth/golang-skills-plugin/ctoth-golang-skills-plugin-plugins-performant-golang-skills-go-perf-pgo-skill-md)
30. [Save up to 14 percent CPU with continuous profile-guided optimization for Go](https://www.datadoghq.com/blog/datadog-pgo-go/)
31. [docs/docs/core/whats-new/dotnet-11/overview.md at main · dotnet/docs · GitHub](https://github.com/dotnet/docs/blob/main/docs/core/whats-new/dotnet-11/overview.md)
32. [NumPy 2.4.0 Release Notes — NumPy v2.7.dev0 Manual](https://numpy.org/devdocs/release/2.4.0-notes.html)
33. [Performance Improvements in .NET 11 - .NET Blog](https://devblogs.microsoft.com/dotnet/performance-improvements-in-net-11/)
34. [Go 1.26 Release Notes - The Go Programming Language](https://go.dev/doc/go1.26)
35. [Go 1.26 Features: Green Tea GC, SIMD, runtime/secret, and What Go 1.27 Changed](https://www.danilchenko.dev/posts/go-1-26-features/)
36. [Go 1.27 Release Notes: Generic Methods, UUIDs, and Better Diagnostics](https://www.bbarroso.page/blog/go/1-27-release/)
37. [The state of SIMD in Rust in 2025](https://news.ycombinator.com/item?id=45826348)
38. [The state of SIMD in Rust in 2026](https://shnatsel.github.io/state-of-simd-rust-2026/)
39. [Using portable SIMD in stable Rust](https://pythonspeed.com/articles/simd-stable-rust/)
40. [GitHub - google/highway: Performance-portable, length-agnostic SIMD with runtime dispatch · GitHub](https://github.com/google/highway)
41. [Release 1.3.0 · google/highway · GitHub](https://github.com/google/highway/releases/tag/1.3.0)
42. [Add a datapar backend for the C++26 std::simd by hkaiser · Pull Request #8443 · TheHPXProject/hpx · GitHub](https://github.com/TheHPXProject/hpx/pull/8443)
43. [I compared auto-vectorization with std::simd in C++26 using GCC 16 for audio DSP](https://dev.classmethod.jp/en/articles/gcc-16-cpp26-std-simd-audio-dsp/)
44. [Python (programming language)](<https://en.wikipedia.org/wiki/Python_(programming_language)>)
45. [Numba Documentation Release 0.68.0dev0+554.g9bbe0771.dirty Anaconda](https://numba.readthedocs.io/_/downloads/en/latest/pdf/)
46. [Numba](https://en.wikipedia.org/wiki/Numba)
47. [NumPy - News](https://numpy.org/news/)
48. [NumPy changelog — v2.5.3, Sep 6, 2026 · What's New](https://whatsnew.fyi/product/numpy)
49. [Releases · numpy/numpy · GitHub](https://github.com/numpy/numpy/releases?after=v1.15.3)
50. [cython changelog and release notes](https://packagetrack.dev/pypi/cython)
51. [Python 3.15: New Features & Updates](https://www.codetrade.io/blog/python-3-15/)
52. [WebGPU](https://en.wikipedia.org/wiki/WebGPU)
53. [wgpu: Rust Game Engine Library, Breaking Changes (2026) — Zaira Labs](https://zairalabs.ai/guide/libraries/wgpu/)
54. [jep google highway](https://github.com/johnplatts/jep_google_highway)
55. [.NET](https://en.wikipedia.org/wiki/.NET)
56. [Go simd Package in 1.27: Dot Product Benchmark](https://importstatic.com/go/go-simd-package-dot-product)
57. [SIMD on GPU: Rust's core::simd Runs on Warps Unchanged](https://elsolitario.org/en/2026/08/10/vectorware-portable-simd-gpu-rust/)
58. [numpy changes by version: breaking changes, deprecations, new APIs · unstale](https://unstale.sh/pypi/numpy/)
