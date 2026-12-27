# Using every core

Read this for heavy work that keeps one core busy while the rest sit idle: whether to split it, how,
how many workers, running many copies of a tool such as FFmpeg, vector code and graphics cards.

Finding what's slow, task groups, races and free threading are `performance-and-concurrency`'s;
proving a gain, `benchmarking`'s; memory per worker, `resource-budgets`'; testing that two versions
agree, `optimizing-with-agents`'. A query's indexes are `sql-craftsman`'s.

## Rules

1. **Make one core fast first, and time it.** Published parallel systems have lost to one good
   thread (fact `uec-cost`).
2. **Work out the ceiling.** If a share `s` of the time can't be split, `n` cores give at most
   `1 / (s + (1 - s) / n)` times the speed: with 20%, 3.3 times on 8. Under about 1.5, stay on one.
3. **Find the limit by trying** 1, 2, half the cores, then all. Keep the smallest count that gets
   nearly all the gain.
4. **Split at the largest independent unit:** a whole file, page or order, not the loop inside it.
5. **Give each chunk far more work than handing it over costs,** and make several chunks per worker,
   handed out as workers come free. Equal shares wait for the slowest core.
6. **Ask for the cores this process may use, take one fewer, and let a setting override it.**
7. **Thread at one level only:** many workers with one thread each, or one with many.
8. **Never let the worker count into the answer:** fixed chunks, combined in input order.
9. **Return each item's result or error,** so one bad file doesn't lose the rest, and cap the queue:
   Python 3.14's `map` takes `buffersize`.
10. **Keep the PC usable:** a free core, a lower priority, a way to cancel, and never on the thread
    that draws the window.

### What limits it

| What you see | Limit | Do |
|---|---|---|
| Time falls with each worker | The processor | Split it |
| Cores busy, but time stops falling early | Memory, or parts two threads share | Fewer workers, smaller data |
| Cores idle, disk or network busy | The device | See *Files at once* |
| All idle | A lock or a service | More cores won't help |

### How many workers

| Language | Call | What it misses |
|---|---|---|
| Python 3.13 | `os.process_cpu_count()` | A container's quota; on Windows, affinity too (fact `uec-py-count`) |
| .NET | `Environment.ProcessorCount` | Changes after startup (fact `uec-net`) |
| Node.js | `os.availableParallelism()` | A quota under cgroup v1 (fact `uec-node`) |
| Go | `runtime.GOMAXPROCS(0)` | A quota, if `go.mod` says `go 1.24` or below (fact `uec-go`) |
| Rust | `available_parallelism()` | Windows affinity and job limits (fact `uec-rust`) |
| OpenMP | `omp_get_max_threads()` | A container's quota |

We gave a process 2 of 4 cores by a cgroup v1 quota, as `docker --cpus=2` does there. Python,
Node.js 22 and GCC's OpenMP said 4; .NET 10 and Rust said 2. In a container, set the count.

These calls count logical processors, two per core on many PCs, and don't tell fast cores from
efficient ones. For heavy arithmetic, try the physical count too.

### Each language

- **Python:** `ProcessPoolExecutor`. Send a path or a range, not the data: arguments and results are
  pickled. `chunksize` defaults to 1, and Windows allows at most 61 workers (fact `uec-py-pool`).
  Free threading is an optional build (fact `pc-py-free-threading`).
- **NumPy's linear algebra, Polars and DuckDB** use threads themselves (fact `uec-numpy`).
  Run one process, or set `OMP_NUM_THREADS=1` before the workers import NumPy.
- **.NET:** `Parallel.For` or `Parallel.ForEach`, always with `MaxDegreeOfParallelism`: they have no
  limit by default (fact `uec-net`). From a window, call them inside `Task.Run`.
- **Node.js:** a pool of `worker_threads`, kept alive. Transfer an `ArrayBuffer` or share a
  `SharedArrayBuffer`; anything else is copied (fact `uec-node`).
- **Go:** `errgroup` with `g.SetLimit(max(1, runtime.GOMAXPROCS(0)-1))`.
- **Rust:** rayon's `par_iter().map(f).collect()`, which keeps the order.
- **C and C++:** `#pragma omp parallel for schedule(dynamic, 16)`, with `-fopenmp` or `/openmp`.

### Many copies of a program

Threads do here, since each only waits for its copy. `run` reads both outputs, so a chatty child
can't fill a pipe and hang, as `Popen.wait()` allows (fact `uec-pipe`).

```python
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

LOW = 0
if sys.platform == "win32":
    LOW = subprocess.BELOW_NORMAL_PRIORITY_CLASS | subprocess.CREATE_NO_WINDOW


def encode(source: Path) -> str | None:
    """Encode one file. Return None, or why it failed."""
    part = source.with_name(f"{source.name}.part.flac")
    command = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-filter_threads", "1"]
    command += ["-threads", "1", "-i", str(source), "-threads", "1", str(part)]
    done = subprocess.run(
        command, capture_output=True, encoding="utf-8", errors="replace", creationflags=LOW
    )
    if done.returncode:
        part.unlink(missing_ok=True)
        return done.stderr.strip() or f"exit code {done.returncode}"
    part.replace(source.with_name(f"{source.name}.flac"))
    return None


def encode_all(sources: list[Path], workers: int | None = None) -> dict[Path, str | None]:
    cores = getattr(os, "process_cpu_count", os.cpu_count)() or 1  # 3.13 added the first
    with ThreadPoolExecutor(workers or max(1, cores - 1)) as pool:
        return dict(zip(sources, pool.map(encode, sources), strict=True))
```

- **Set the program's own thread option to 1.** FFmpeg's filters, video encoders and FLAC
  decoder use many by default; its FLAC and MP3 encoders, and `flac`, use one (fact `uec-tools`).
- **We timed it** on a quiet 4-core cloud machine: 12 tracks filtered and encoded took 10.3 s one at
  a time and 2.7 s four at once. Four copies of `xz -2` took 4.8 s with one thread each and
  5.1 s with four.
- **Priority:** on Linux, put `nice -n 10` first. On Windows, low CPU priority doesn't stop disk and
  memory use from slowing the PC (fact `uec-win`).
- **Efficient cores:** Windows moves hidden windows' and services' work to them on battery. EcoQoS,
  which a program asks for, always does (fact `uec-win`): use it for work nobody awaits.

### The same answer every time

Floating-point addition depends on its order, and OpenMP promises no equal bits between two runs
(fact `uec-float-order`). Fix the chunk size, never `len(items) / workers`, and add in order. Seed
random numbers from the item, not the worker. Sort directory listings.

```python
from concurrent.futures import ProcessPoolExecutor

ITEMS, CHUNK = 8_000_000, 250_000


def part(start: int) -> float:
    return sum(1 / (i + 1) for i in range(start, min(start + CHUNK, ITEMS)))


if __name__ == "__main__":  # each worker imports this file
    with ProcessPoolExecutor() as pool:
        print(sum(pool.map(part, range(0, ITEMS, CHUNK))))  # map keeps the order
```

With 1, 2 and 4 workers this gave one value to the last bit; split by worker count, it changed.

### More from one core

- **Walk memory in order.** A 4096 by 4096 array took us 30 times as long to sum by column.
- **Let the compiler use vector instructions.** GCC does from `-O2`; `-fopt-info-vec-missed` says
  which loops it couldn't. It leaves floating-point sums alone unless told the order may change:
  ours ran 8 times faster (GCC 13, `-O3 -march=native`), with other last digits (fact `uec-vector`).
- **Don't ship `-march=native`:** the program may not run on another PC (fact `uec-vector`).
  `one-core-speed` has the fixes for both.
- **Total in a local variable, and store it once.** Two workers writing neighbors on one 64-byte
  cache line slow each other: false sharing (fact `uec-false-sharing`). Ours took 2 to 9 times
  as long as with 128 bytes between them.

### Graphics cards

One pays when each byte sent gets a lot of the same arithmetic (fact `uec-gpu`). First divide the
bytes, both ways, by about 12 GB/s on PCIe 3: if that alone nears the time on all cores, stop. Keep
a version for PCs without one.

### Files at once

Start with 4 at a time and double it until the rate stops rising. SSDs and small files over the
internet gain most. A spinning disk or a network share may get slower (fact `uec-disk`): try one.

### Let the database do it

- **SQL Server** splits a query by itself once its estimated cost passes a threshold; **PostgreSQL**
  does too, but not for a query that writes (fact `uec-db-server`).
- **DuckDB** uses every core, about 122,880 rows per thread at least; **SQLite** runs a query on one
  unless `PRAGMA threads` is set (fact `uec-db-embedded`).

## Mistakes

- **Threads for heavy Python code.** The global lock, on by default, runs one at a time.
- **`chunksize=1` over tiny calls.** 100,000 took us 17.6 s on 4 processes, 0.006 s in a plain loop.
- **`os.cpu_count()` copies of a tool that threads itself,** or a pool inside a pool.
- **Adding `-ffast-math` for one loop.** It changes results across the program.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| No timing | No one-core baseline | `GAP` | Rules 1 to 3 |
| Fixed worker count | `max_workers=8`, or no setting | `DRIFT` | Rule 6 |
| No limit | `Parallel.ForEach` with no options; a `go` or process per item | `GAP` | A limit |
| Threads times threads | A pool over FFmpeg, NumPy or `make -j` | `DRIFT` | Rule 7 |
| Undrained pipe | `PIPE` with `wait()`; .NET's `WaitForExit` before reading | `GAP` | Read both, then wait |
| Answer varies with workers | Two counts, outputs compared | `GAP` | Rule 8 |

## Why

- **Large units:** nothing is shared, so no locks and little copying. **Cost:** one huge file takes
  its full time. **Choose differently:** there, use the tool's own threads.
- **One core fewer:** our practice: a person feels the last core's loss more than the job gains.
  **Choose differently:** on a server or overnight, use all.
- **One level of threads:** extra threads take turns on the same cores.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `uec-cost` | 2015: many published systems never beat one good thread | [McSherry et al., HotOS XV](https://www.usenix.org/system/files/conference/hotos15/hotos15-paper-mcsherry.pdf) | "no configuration outperforms the best single-threaded implementation" | 2026-12-27 | 2027-12-27 |
| `uec-py-count` | It counts the affinity mask; without one, as on Windows, it's `cpu_count` | [os.py, 3.15](https://raw.githubusercontent.com/python/cpython/3.15/Lib/os.py) | "return len(sched_getaffinity(0))" and "Just an alias to cpu_count()" | 2026-12-27 | 2027-06-27 |
| `uec-py-pool` | Large chunks help; 61 workers at most on Windows | [concurrent.futures](https://docs.python.org/3/library/concurrent.futures.html) | "a large value for chunksize can significantly improve" and "max_workers must be less than or equal to 61" | 2026-12-27 | 2027-06-27 |
| `uec-numpy` | NumPy's linear algebra may use many threads | [NumPy](https://numpy.org/doc/stable/reference/global_state.html) | "which may use multiple threads" | 2026-12-27 | 2027-06-27 |
| `uec-net` | The count sees limits, once; `Parallel` has no default limit | [ProcessorCount](https://learn.microsoft.com/en-us/dotnet/api/system.environment.processorcount), [options](https://learn.microsoft.com/en-us/dotnet/api/system.threading.tasks.paralleloptions.maxdegreeofparallelism) | "is fixed at .NET runtime startup" and "there is no limit on the number of concurrently running operations" | 2026-12-27 | 2027-06-27 |
| `uec-node` | Node.js 26 reads cgroup v2's quota, rounded down; workers want a pool | [libuv in Node.js](https://raw.githubusercontent.com/nodejs/node/v26.x/deps/uv/src/unix/linux.c), [workers](https://nodejs.org/api/worker_threads.html) | "quota = limit / period;" and "use a pool of Workers for these kinds of tasks" | 2026-12-27 | 2027-06-27 |
| `uec-go` | From Go 1.25 it counts the quota | [runtime](https://pkg.go.dev/runtime) | "GODEBUG=containermaxprocs=0 is default for language version 1.24 and below" | 2026-12-27 | 2027-06-27 |
| `uec-rust` | It misses Windows' limits | [std::thread](https://doc.rust-lang.org/std/thread/fn.available_parallelism.html) | "process-wide affinity masks, or job object limitations" | 2026-12-27 | 2027-06-27 |
| `uec-pipe` | `wait()` with a pipe can hang | [subprocess](https://docs.python.org/3/library/subprocess.html) | "This will deadlock when using stdout=PIPE" | 2026-12-27 | 2027-12-27 |
| `uec-tools` | Defaults; FFmpeg's codecs by `ffmpeg -h decoder=flac`, 6.1.1 | [FFmpeg](https://ffmpeg.org/ffmpeg.html), [flac](https://xiph.org/flac/documentation_tools_flac.html) | "The default is the number of available CPUs." and "one CPU thread" | 2026-12-27 | 2027-06-27 |
| `uec-win` | When Windows picks efficient cores; low CPU priority isn't enough | [QoS](https://learn.microsoft.com/en-us/windows/win32/procthread/quality-of-service), [SetPriorityClass](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-setpriorityclass) | "Always selects most efficient CPU frequency" and "even an idle CPU priority process can easily interfere" | 2026-12-27 | 2027-06-27 |
| `uec-float-order` | OpenMP reductions can differ between runs | [OpenMP 5.2](https://www.openmp.org/spec-html/5.2/openmpsu50.html) | "bitwise-identical results are not guaranteed" | 2026-12-27 | 2027-12-27 |
| `uec-vector` | GCC vectorizes at `-O2`; LLVM's float sums need flags; `native` is for one machine | [GCC](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html), [LLVM](https://llvm.org/docs/Vectorizers.html), [x86](https://gcc.gnu.org/onlinedocs/gcc/x86-Options.html) | "This flag is enabled by default at -O2" and "only when at least the -fassociative-math" and "the result might not run on different machines" | 2026-12-27 | 2027-06-27 |
| `uec-false-sharing` | Lines are 64 bytes on x86-64, fetched in pairs | [Linux](https://docs.kernel.org/kernel-hacking/false-sharing.html), [crossbeam](https://docs.rs/crossbeam-utils/latest/crossbeam_utils/struct.CachePadded.html) | "performance regressions caused by false sharing" and "pulling pairs of 64-byte cache lines" | 2026-12-27 | 2027-12-27 |
| `uec-gpu` | NVIDIA: copying must be earned; PCIe 3 x16 | [CUDA guide](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/) | "will see little or no performance benefit" and "roughly 12 GB/s transfer rates" | 2026-12-27 | 2027-12-27 |
| `uec-disk` | rclone: 4 at once, then double | [rclone](https://rclone.org/docs/) | "Double this until the transfer rate stops increasing" and "Local disks, especially spinning ones" | 2026-12-27 | 2027-12-27 |
| `uec-db-server` | When each goes parallel | [SQL Server](https://learn.microsoft.com/en-us/sql/database-engine/configure-windows/configure-the-cost-threshold-for-parallelism-server-configuration-option), [PostgreSQL](https://www.postgresql.org/docs/current/when-can-parallel-query-be-used.html) | "only when the best serial plan's estimated cost exceeds" and "The query writes any data" | 2026-12-27 | 2027-06-27 |
| `uec-db-embedded` | DuckDB splits by row group; SQLite adds no threads by default | [DuckDB](https://duckdb.org/docs/2.0/guides/performance/how_to_tune_workloads.html), [SQLite](https://www.sqlite.org/pragma.html) | "it needs to scan at least k * 122,880 rows" and "no auxiliary threads will be launched" | 2026-12-27 | 2027-06-27 |

## Sources

| Source | Used for | License |
|---|---|---|
| Python, NumPy, Go, Rust, Node.js, crossbeam, rclone | Counts, pools, files | PSF; BSD; MIT or Apache-2.0: short quotes |
| Microsoft Learn | .NET, Windows, SQL Server | CC BY 4.0: quoted with attribution |
| The other projects, NVIDIA and the paper, linked in Facts | The rest | Not all checked: short quotes |
| Our own runs, 2026-12-27 | Every "we" and "ours" | Our own words |
