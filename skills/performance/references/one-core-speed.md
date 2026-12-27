# Speed from one core

Read this once a profile names a hot loop: laying out its data, allocating less, why a compiler
didn't vectorize it, builds guided by a profile, newer instructions without crashing older PCs,
choosing and freezing NumPy, Polars, Numba, Cython or Rust, and whether a graphics chip is worth
it.

Finding the loop is `performance-and-concurrency`'s, proving a gain `benchmarking`'s, equal answers
`optimizing-with-agents`'. Threads, false sharing, and when copying to a graphics card rules it out
are `using-every-core`'s; ReadyToRun and size, `resource-budgets`'.

## Rules

1. **Work in this order, timing each step, and stop at your goal:** less work, no allocation in the
   loop, data packed and read in order, a library that's already fast, compiler reports and flags,
   a profile, every core, instructions chosen on the PC, a graphics chip. Each costs more upkeep.
2. **Ask whether memory or arithmetic is the limit.** Time the loop per item on data that fits the
   cache, then on 100 times as much. If the time per item jumps, shrink and pack the data; newer
   instructions won't help much.
3. **Give each hot field its own array of plain numbers,** read in order.
4. **Allocate before the loop, not in it.**
5. **Read the compiler's report on the hot loop** before writing vector code.
6. **Ship for x86-64-v2 at most,** and choose anything newer, such as AVX2, on the PC at run time.
7. **Run the build on an emulated old processor** before shipping it.
8. **Keep the plain loop** as the test's reference and the fallback.

### Layout and allocation

A record of 16 fields brings all 16 through the cache to use 3. Our C loop over 3 ran 4 to 5 times
as fast from separate arrays, at 1,000 to 1,000,000 records (GCC 13, `-O3`, v2).

| Language | Layout | Allocation | See it |
|---|---|---|---|
| C# | An array of small `struct`s, not a `class` each: 0.3 ms against 0.9 to fill 100,000 | A reused buffer, `Span<T>`, no LINQ in the loop | Visual Studio's allocation tool |
| Go | A slice per field: 0.05 ms against 0.26 as `[]P` and 0.30 as `[]*P` | `make([]T, 0, n)`: 0.4 ms, 1.9 without | `go build -gcflags=-m=3`, `-benchmem` |
| Rust | A `Vec` per hot field | `Vec::with_capacity`, `clear()` and reuse | DHAT |
| TypeScript | `Float64Array` per field: 0.12 ms against 0.9 for objects | One loop: 1.1 ms, 12 as `map`, `filter`, `reduce` | `--cpu-prof` |
| Python | NumPy arrays: 8 bytes a number, 32 in a list | `out=` | `tracemalloc` |

Those are our runs on 100,000 to 200,000 records; allocating less is the makers' advice (fact
`ocs-alloc`). Take the smallest type that holds the values: 32-bit floats halve the memory, but a
long total needs 64 bits, and money whole cents.

### Python

Sum of squared rises between two arrays of 2,000,000 numbers, on one 4-core Linux PC:

| How | Time | Frozen folder |
|---|---|---|
| Python loop over lists | 108 ms | 34 MB |
| The same loop over NumPy arrays, never do this | 239 ms | 76 MB |
| NumPy, whole arrays | 7 ms | 76 MB |
| NumPy in blocks, below | 3 ms | 76 MB |
| Polars, on several threads | 5 ms | 241 MB |
| Numba | 3 ms, after 1 s to import and compile | 261 MB |
| Cython, GCC `-O3` | 9 to 13 ms | 35 MB |
| Cython, `-fno-trapping-math` added | 2 ms | 35 MB |

```python
import numpy as np

BLOCK = 16_384  # 128 KB of doubles: each step finds the last one's numbers in the cache


def gain(old: np.ndarray, new: np.ndarray) -> float:
    if old.shape != new.shape or old.ndim != 1:
        raise ValueError("two one-dimensional arrays of one length are needed")
    room = np.empty(BLOCK)
    total = 0.0
    for start in range(0, len(old), BLOCK):
        a, b = old[start : start + BLOCK], new[start : start + BLOCK]
        rise = np.subtract(b, a, out=room[: len(a)])
        np.maximum(rise, 0.0, out=rise)
        total += float(rise @ rise)
    return total
```

- **Start with NumPy,** then blocks; **Polars** for tables; **Numba** for a loop that can't be
  written as arrays, in a program that runs long; **Cython or PyO3** where start-up or size counts.
  Python's own compiler gains 7 to 8% (fact `ocs-py-jit`).
- **Freezing Cython or PyO3:** PyInstaller can't see imports made inside a compiled module (fact
  `ocs-pyi`). Ours built cleanly, then died with `ModuleNotFoundError`. Name each with
  `--hidden-import`, and run the frozen program in CI.
- **Freezing Numba:** PyInstaller 6.22.3 took it unaided. The user's first run compiles;
  `cache=True` keeps the result for that processor model only (fact `ocs-numba`), so don't ship a
  cache. Frozen, it ignored `NUMBA_CACHE_DIR`, and compiled again when started from another folder.
- **Freezing Polars:** the usual package needs AVX2 (fact `ocs-polars`). `polars[rtcompat]` adds a
  second engine, 163 MB, which it then uses on every PC, a little slower.

### Why a loop stayed one item at a time

- **GCC:** `-O3 -fopt-info-vec-missed`. **Clang:** `-O3 -Rpass-missed=loop-vectorize
  -Rpass-analysis=loop-vectorize`. **MSVC:** `/O2 /Qvec-report:2`.
- **.NET and Go don't do it for you.** .NET 10 and Go 1.27 compiled our plain additions one by one.
  In .NET call `TensorPrimitives` (fact `ocs-net-simd`). Go's vector package and Rust's portable
  one are experiments (fact `ocs-simd-wait`).

| Reason given | Do |
|---|---|
| Control flow, on `if (x > 0) total += x * x` in GCC | `-fno-trapping-math`: 7 to 15 times as fast here, same answer. Safe unless you read or trap floating-point errors (fact `ocs-gcc-fp`) |
| An early exit | Test a block of 64 at a time, then search the block |
| A call | Inline it, or take it out |
| Reordering a floating-point total | Several totals, as below, not `-ffast-math` |

### Newer instructions, safely

A processor can be on Microsoft's Windows 11 list and lack AVX2: the Celeron N5105 of 2021 (facts
`ocs-win11`, `ocs-n5105`). A program built for AVX2 (v3) dies there with an illegal instruction.
Windows 11 requires v2 (fact `ocs-net11`).

| Toolchain | Floor | Choose on the PC |
|---|---|---|
| GCC, Clang | `-march=x86-64-v2` | `target_clones`, below; GCC's needs Linux |
| MSVC | `/arch:SSE4.2` | A C file built with `/arch:AVX2`, called if `IsProcessorFeaturePresent(PF_AVX2_INSTRUCTIONS_AVAILABLE)` |
| Rust | `-C target-cpu=x86-64-v2` | `is_x86_feature_detected!("avx2")`, then a `#[target_feature(enable = "avx2")]` function |
| Go | `GOAMD64=v2`; a higher level refuses to start | The standard library already does |
| .NET | 11 requires v2 (fact `ocs-net11`) | Nothing: the JIT uses what the PC has |

```c
#include <stddef.h>

__attribute__((target_clones("avx2", "default"))) /* x86-64 only */
double gain(const double *old, const double *now, size_t n)
{
    double lane[8] = {0}, total = 0;
    size_t i = 0;
    for (; i + 8 <= n; i += 8)
        for (size_t j = 0; j < 8; j++) {
            double rise = now[i + j] - old[i + j];
            lane[j] += rise > 0 ? rise * rise : 0;
        }
    for (; i < n; i++) {
        double rise = now[i] - old[i];
        total += rise > 0 ? rise * rise : 0;
    }
    for (size_t j = 0; j < 8; j++)
        total += lane[j];
    return total;
}
```

- **What it bought:** eight totals ran twice as fast as one. AVX2 added 1.8 times on 1,000 numbers,
  15% on 100,000: often the floor is enough.
- **A fixed count of totals keeps the last digits alike on every PC; fused multiply-add doesn't.**
  Our `arch=x86-64-v3` code and the v2 code gave two answers. `avx2` alone, or `-ffp-contract=off`,
  gives one (fact `ocs-gcc-fp`).
- **Prove it:** `qemu-x86_64 -cpu Nehalem ./program` on Linux; Intel's SDE on Windows. Under it our
  v3 build and plain Polars died, and this one gave the same total.

### Profiles and whole-program builds

| Toolchain | Do | Reported (fact `ocs-pgo`) |
|---|---|---|
| .NET 8 on | Nothing: it's on | 15% on average |
| Go | A CPU profile from real use, saved as `default.pgo` beside `main` | 2 to 14% |
| Rust | `lto = "fat"`, `codegen-units = 1`; then `cargo-pgo` | 10 to 20% or more; 10% or more |
| MSVC | `/GL`; link with `/LTCG /GENPROFILE`, run it, link with `/LTCG /USEPROFILE` | Up to 15%, for Chrome |
| GCC, Clang | `-flto`; `-fprofile-generate`, run it, `-fprofile-use` | |

These are for whole programs with many branches; a tight loop may gain nothing.

### A graphics chip, for work that isn't AI

Consider one for images, video and simulations: the same arithmetic on millions of items, still
slow on all cores, where 32-bit floats will do: WebGPU has no 64-bit ones (fact `ocs-gpu`).

1. **Use a program that already has it,** such as FFmpeg's hardware encoders.
2. **Built-in chips share the PC's memory,** so a buffer made for sharing needs no copy (fact
   `ocs-igpu`); an ordinary one is still copied. In one study a built-in chip took 37.5 ns against a
   separate card's 59.0, copying included, though the card computed 9 times as fast (fact
   `ocs-study`).
3. **Write it once for both:** wgpu from Python or Rust, ComputeSharp from C# (fact `ocs-gpu`).
4. **Keep each step well under 2 seconds,** or Windows resets the driver (fact `ocs-tdr`).
5. **Keep the processor's version,** for when no chip is found, or wgpu offers type `Cpu`:
   software.

## Mistakes

- **`-march=native`, or AVX2 "since everyone has it":** 1 Windows PC in 38 on Steam lacks it (fact
  `ocs-steam`).
- **`/arch:AVX2` on a C++ file with shared inline functions.** The linker may keep the AVX copy for
  all, and old PCs crash (fact `ocs-arch-unsafe`). Use plain C there.
- **New work on DirectML,** which gets no new features (fact `ocs-gpu`).

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Instructions above the floor | `native`, `x86-64-v3`, `/arch:AVX2`, `GOAMD64=v3`, Polars without `rtcompat`, in a shipped build | `BLOCKER` | Rule 6 |
| Never run on an old processor | No emulated run in CI | `GAP` | Rule 7 |
| Vector code with no reference | No plain version in the tests | `GAP` | Rule 8 |

## Why

- **Layout before instructions:** a core that waits for memory gains nothing from faster
  arithmetic. **Cost:** clumsier code. **Choose differently:** keep records that are few, or used
  whole.
- **A v2 floor:** one crash costs more than a few percent. **Choose differently** for PCs you
  control.
- **Graphics last:** drivers vary, answers differ in the last digits, and you keep two versions.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `ocs-alloc` | Fewer allocations: Go's and .NET's advice | [Go](https://go.dev/doc/gc-guide), [C#](https://learn.microsoft.com/dotnet/csharp/advanced-topics/performance/) | "some of the largest improvements in performance" and "from class types to struct types" | 2026-12-27 | 2027-12-27 |
| `ocs-py-jit` | 3.15's JIT is experimental, and can be slower | [3.15](https://docs.python.org/3.15/whatsnew/3.15.html) | "7-8% geometric mean performance improvement" and "roughly 15% slowdown to over 100% speedup" | 2026-12-27 | 2027-03-27 |
| `ocs-pyi` | Hidden imports in compiled modules | [PyInstaller](https://pyinstaller.org/en/stable/when-things-go-wrong.html) | "When this occurs, Analysis can detect nothing." | 2026-12-27 | 2027-06-27 |
| `ocs-numba` | The cache is per processor model | [Numba](https://numba.readthedocs.io/en/stable/developer/caching.html) | "do not match exactly, the cache contents will not be considered" | 2026-12-27 | 2027-06-27 |
| `ocs-polars` | Polars 2.2.0 is built with AVX2; `rtcompat` isn't | [CPU check](https://raw.githubusercontent.com/pola-rs/polars/main/py-polars/src/polars/_cpu_check.py) | "on this processor will likely result in a crash" | 2026-12-27 | 2027-03-27 |
| `ocs-net-simd` | Ready-made vector math, a NuGet package | [SIMD in .NET](https://learn.microsoft.com/dotnet/standard/simd) | "It does the vectorization for you." | 2026-12-27 | 2027-12-27 |
| `ocs-simd-wait` | Not stable yet | [Go 1.27](https://go.dev/doc/go1.27), [Rust](https://doc.rust-lang.org/std/simd/index.html) | "new experimental simd package" and "nightly-only experimental API" | 2026-12-27 | 2027-03-27 |
| `ocs-gcc-fp` | GCC assumes traps matter, and fuses unless `-std=c17` or similar | [GCC](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html) | "The default is -ftrapping-math" and "The default is -ffp-contract=off for C in a standards compliant mode" | 2026-12-27 | 2027-06-27 |
| `ocs-win11` | Windows 11 25H2's Intel list | [Microsoft](https://learn.microsoft.com/windows-hardware/design/minimum/supported/windows-11-25h2-supported-intel-processors) | "Celeron N5000 Series" | 2026-12-27 | 2027-12-27 |
| `ocs-n5105` | N5105, 2021: its page lists SSE4.2, no AVX; so do the N4020's and Pentium Gold G6400's | [Intel](https://www.intel.com/content/www/us/en/products/sku/212328/intel-celeron-processor-n5105-4m-cache-up-to-2-90-ghz/specifications.html) | By hand: it refuses programs | 2026-12-27 | 2027-12-27 |
| `ocs-net11` | .NET 11 stops below v2, which Windows 11 requires | [.NET 11](https://learn.microsoft.com/dotnet/core/whats-new/dotnet-11/runtime) | "This guarantee is required by Windows 11" and "missing one or more of the baseline instruction sets" | 2026-12-27 | 2027-12-27 |
| `ocs-steam` | November 2026, Windows: AVX2 97.39%, SSE4.2 99.89% | [Steam](https://store.steampowered.com/hwsurvey/Steam-Hardware-Software-Survey-Welcome-to-Steam?platform=pc) | "97.39%" | 2026-12-27 | 2027-03-27 |
| `ocs-arch-unsafe` | Two copies of an inline function | [Bruce Dawson](https://randomascii.wordpress.com/2016/12/05/vc-archavx-option-unsafe-at-any-speed/) | "your code will crash on machines that don" | 2026-12-27 | 2027-12-27 |
| `ocs-pgo` | Makers' own figures | [.NET 8](https://learn.microsoft.com/dotnet/core/whats-new/dotnet-8/runtime), [Go](https://go.dev/doc/pgo), [Rust](https://nnethercote.github.io/perf-book/build-configuration.html), [Chrome](https://blog.chromium.org/2016/10/making-chrome-on-windows-faster-with-pgo.html) | "increases performance by about 15%" and "improves performance by around 2-14%" and "can improve runtime speed by 10-20% or more" and "up to 15% faster on Windows" | 2026-12-27 | 2027-12-27 |
| `ocs-gpu` | wgpu's `Cpu` type; 32-bit floats; ComputeSharp; DirectML | [wgpu](https://docs.rs/wgpu/latest/wgpu/enum.DeviceType.html), [WGSL](https://www.w3.org/TR/WGSL/), [ComputeSharp](https://raw.githubusercontent.com/Sergio0694/ComputeSharp/main/README.md), [DirectML](https://learn.microsoft.com/windows/ai/directml/dml) | "Cpu / Software Rendering." and "set of 32-bit floating point values" and "run C# code in parallel on the GPU through DX12" and "new feature development has moved to Windows ML" | 2026-12-27 | 2027-06-27 |
| `ocs-igpu` | Sharing is up to the program | [Direct3D 12](https://learn.microsoft.com/windows/win32/api/d3d12/ns-d3d12-d3d12_feature_data_architecture) | "Simple D3D12 applications are forced into copying data between heaps" | 2026-12-27 | 2027-12-27 |
| `ocs-study` | Intel Iris Xe and RTX 3060, one small job, OpenCL 1.2 | [Krużel and Nytko, 2023](https://www.scs-europe.net/dlib/2023/ecms2023acceptedpapers/0117_fdem_ecms2023_0012.pdf) | "is higher for the external GPU" | 2026-12-27 | 2027-12-27 |
| `ocs-tdr` | Work that runs too long is reset | [Microsoft](https://learn.microsoft.com/windows-hardware/drivers/display/timeout-detection-and-recovery) | "The default timeout period in Windows is two seconds." | 2026-12-27 | 2027-12-27 |

## Sources

| Source | Used for | License |
|---|---|---|
| The open-source projects | Defaults and limits | Each one's own: short quotes |
| Microsoft Learn | .NET, C++, Windows, Direct3D | CC BY 4.0: quoted with attribution |
| The rest, linked in Facts | Their figures | None read: short quotes |
| Our own runs, 2026-12-27, Linux | Every "we" and "ours", and the times | Our own words |
