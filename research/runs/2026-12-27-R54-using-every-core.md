# Verification: R54 using every core, and getting more from each one (2026-12-27)

The owner ran the prompt on claude.ai and attached the report on 2026-12-27. The report below is unedited.

Checked 2026-12-27 for the module `using-every-core`. Of 23 claims, 18 were
verified, 3 were contradicted in whole or part, and 2 couldn't be verified and aren't used. 13 more
rows are gaps in the report that a source filled. "Our run" for a quota is one test: a process
limited to 2 of 4 cores by a cgroup v1 quota on Linux, removed afterward. The report's quotes marked
"extract" were opened again before use.

| Claim | Result | Source opened |
|---|---|---|
| C1, F13: `forkserver` has been the default since Python 3.14 on POSIX other than macOS; `spawn` from 3.15.1 with no writable temporary directory | verified | Python docs, multiprocessing |
| C2, F5, F6: 61 workers at most on Windows; the default is `os.process_cpu_count()` | verified | Python docs, concurrent.futures |
| F7, F8: `chunksize` defaults to 1, and `buffersize` came in 3.14 | verified | Python docs, concurrent.futures |
| F2 to F4: `InterpreterPoolExecutor`, its own lock per interpreter, and pickling | verified; not used, since many packages don't support it yet | Python docs, concurrent.futures and What's new in 3.14 |
| F9: `terminate_workers()` and `kill_workers()` | verified; not used | Python docs, concurrent.futures |
| F14, and "not found": whether `os.process_cpu_count()` sees a cgroup quota | contradicted in part: it returns the affinity mask's length and nothing else, so no quota; on Windows it's the same function as `cpu_count()`, so no affinity either, though the docs say "usable by the calling thread" | CPython 3.15 `Lib/os.py` and `posixmodule.c`; our run: 4 under a 2-core quota |
| Mistake 11: `ThreadPoolExecutor` isn't for long-running tasks | contradicted in part: the docs say it of tasks that outlive the program, because threads are joined before exit handlers run; a batch of conversions is fine | Python docs, concurrent.futures |
| F17: `Popen.wait()` with a pipe can deadlock | verified | Python docs, subprocess |
| Missing: the same deadlock in .NET, and reading both streams | found while checking | Microsoft Learn, `Process.StandardOutput` |
| C3, F18 to F20: efficient cores on battery for hidden windows and services, always for EcoQoS | verified | Microsoft Learn, Quality of Service |
| Q3: lower the priority to leave room for the person | contradicted in part: Microsoft says an idle-priority process still interferes through disk and memory | Microsoft Learn, `SetPriorityClass` |
| C6, F22, F23: `Environment.ProcessorCount` sees affinity and limits, rounded up, and is fixed at startup | verified; 2 under a 2-core quota in our run | Microsoft Learn, two pages |
| Q4: `Parallel.ForEach` with `MaxDegreeOfParallelism` (not checked in the report) | found while checking: the default of -1 is no limit, except in `ForEachAsync` | Microsoft Learn, `MaxDegreeOfParallelism`; compiled and run on .NET 10.0.16 |
| F25, F26: Go 1.25 counts the cgroup limit, by the `go` line in `go.mod` (secondary in the report) | verified at the primary source | pkg.go.dev, runtime; Go 1.25 release notes |
| Q4: `errgroup.SetLimit` (not checked in the report) | found while checking; compiled and run | pkg.go.dev, errgroup |
| F28: Rust's `available_parallelism` may count too many or too few | verified, but incomplete: on Windows it misses affinity masks and job limits; it saw our Linux quota | Rust std docs; our run |
| F35: rayon 1.12.0 (secondary in the report) | verified, published 2026-04-14 UTC | crates.io |
| Q4: rayon's calls (not checked in the report) | found while checking; compiled and run | docs.rs, rayon; rayon's FAQ |
| Contested: Node.js `os.availableParallelism()` and cgroup quotas | found while checking: both sides are partly right. libuv 1.52.1 in Node.js 26 reads cgroup v2's `cpu.max`, rounded down. Its v1 parser builds a path that can't exist, so a v1 quota is missed: Node.js 22 said 4 under a 2-core quota. libuv's docs mention affinity only | libuv `linux.c` and `core.c` in Node.js v26.x; our run |
| F29: a worker's messages are structured clones | verified; the docs add that workers want a pool | Node.js docs, worker threads |
| Q3: OpenMP's default thread count is implementation defined | verified in effect: GCC uses one per CPU, by affinity, with no quota; it said 4 in our run | libgomp manual and `proc.c` |
| F31: OpenMP 6.0's date | verified; not used | GCC's GOMP page |
| F32: COST, no configuration beats one good thread | verified by hand (PDF) | McSherry, Isard, Murray, HotOS XV |
| Amdahl's 20% gives 5 times | verified: the formula, with NVIDIA's own worked example | CUDA C++ Best Practices Guide |
| F33: `flac` has threaded encoding since 1.5.0 | verified; it uses one thread unless told | FLAC changelog and manual |
| C5: 32 threads on one file ran slower than 2 (forum post) | unverifiable: secondary, one machine; not used. FLAC's own manual says more threads than processors harm speed, and our `xz` and FFmpeg timings show the pattern | FLAC manual; our runs |
| "Not found": FFmpeg's audio encoder threading | found while checking: the FLAC and MP3 encoders declare none. The FLAC decoder has frame threads, and filters use one thread per processor by default, so each copy needs both set to 1 | FFmpeg `flacenc.c`, `libmp3lame.c`, manual; `ffmpeg -h`, 6.1.1 |
| "Not verified": compilers and floating-point sums | found while checking: LLVM needs `-fassociative-math`, `-fno-signed-zeros` and `-fno-trapping-math`, though on Arm it can vectorize in order; GCC vectorizes loops at `-O2` | LLVM and GCC manuals; our run |
| "Not verified": floating-point order changes totals | found while checking: OpenMP promises no equal bits, even with the same thread count | OpenMP 5.2; our run |
| "Not verified": false sharing and the 64-byte line | found while checking: 64 bytes on x86-64, fetched in pairs, so libraries pad to 128; Apple's processors use 128 | Linux kernel docs; crossbeam; Go's `cpu_arm64.go` |
| "Not verified": the cost of copying to a graphics card | found while checking: about 12 GB/s on PCIe 3 x16 | CUDA C++ Best Practices Guide |
| Q9, not reached: how many files at once | found while checking: 4, then double; spinning disks and network file systems may slow | rclone docs; Linux `blk-mq` docs |
| Q10, not reached: SQL Server, PostgreSQL, SQLite and DuckDB | found while checking | each product's docs |
| Q6, not reached: portable vector code | found while checking: Rust's `std::simd` is nightly only and Go 1.27's `simd` is experimental; not used | Rust std docs; Go 1.27 release notes |
| Memory-bandwidth limits, and what a second thread per core adds | unverifiable: no source measured it for these PCs; the module says to try fewer workers instead | DuckDB's tuning guide warns of too many threads |
| Versions of Go 1.27.5 and Node.js 26.15.1 | verified; not used | go.dev and nodejs.org release lists |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R54 · FORM: research-result v1
Save as: R54-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R54: Using every core, and getting more from each one

Bottom line: on 4–16-core desktop PCs, the safest default for heavy batch work is to run one single-threaded unit of work per file, across a bounded pool sized from the runtime's process-aware CPU call, never "all logical CPUs × tool threads". The one measured audio case found (flac 1.5.0, 100 files, 16-core Ryzen 5950X) gives 18.14 files/s for 32 concurrent single-thread encodes against 3.60 files/s at best for one file at a time with threads.\[1\]

Run date: 27 December 2026 (UTC). Verification marker used throughout: **opened** = I opened the page in this run and copied the quote from it; **extract** = the quote comes from the search tool's page extract and the page was not opened separately in this run (re-open before relying on it). Unless a row is marked secondary, it comes from a primary source.

## 1. Summary

**TL;DR**
- Amdahl's 20%-serial → 5× ceiling is correct arithmetic, but the bigger real-world risk is overhead and oversubscription: published systems on hundreds of cores were slower than one competent thread (McSherry, Isard, Murray, HotOS 2015).
- For batches of files, run many single-threaded jobs at once instead of one multi-threaded job at a time, and set each tool's own thread option to 1. In the one measured flac 1.5.0 case, 32 threads on a single file ran slower than 2 threads.
- Size pools from process-aware calls (`os.process_cpu_count()`, `Environment.ProcessorCount`, `runtime.GOMAXPROCS(0)`, `available_parallelism()`, `os.availableParallelism()`). None of them reports physical cores or efficient cores, and each is wrong in a documented way.

**Also know today**
- Python 3.15.3 is the current stable release (docs title "Python 3.15.3 documentation"). `InterpreterPoolExecutor` was "Added in version 3.14".\[2\] `forkserver` has been the default start method on POSIX other than macOS since 3.14.\[3\] Since 3.15.1, `spawn` is used when there is no writable temporary directory.\[4\]
- `ProcessPoolExecutor` on Windows: `max_workers` must be ≤ 61, and the default is capped at 61. Since 3.13 the default is `os.process_cpu_count()`.\[2\]
- Python 3.14 added `Executor.map(..., buffersize=)`, which gives back-pressure, and `terminate_workers()`/`kill_workers()`, which give hard stops.\[2\]
- .NET 8 and .NET 9 reached end of support on 10 November 2026. .NET 10 (LTS) is the target.\[5\]
- Go has a container-aware `GOMAXPROCS` since 1.25, but only when `go.mod` says `go 1.25` or later. It reads the cgroup CPU *limit*, not requests or shares.\[6\] Setting `GOMAXPROCS` yourself turns off the automatic updates (secondary).\[7\]
- Windows 11 QoS: threads at Low QoS (windowed apps that are not visible) and Utility QoS (background services) are scheduled to efficient cores *on battery*. EcoQoS ("Eco") is opt-in and "Always selects most efficient CPU frequency and schedules to efficient cores."\[8\]
- Windows may lower a foreground app to Medium QoS after user inactivity on battery. This skews automated benchmarks unless `DisableUserPresenceQos` is set.\[8\]
- Node.js 26 is the Active LTS line (since 28 Oct 2026). Node 24 is in Maintenance. Node 22 reaches end of life on 30 April 2027, within 12 months.\[9\]\[10\]
- FFmpeg 9.1 "Gauss" (2026-11-20) is the latest stable release.\[11\]\[12\] flac 1.5.0 (2025-02-11) is still the latest and is the first release with multithreaded encoding (`-j`/`--threads`).\[13\]\[14\]\[15\]\[16\]
- Reading a child process's output: `Popen.wait()` with `stdout=PIPE` can deadlock. Use `communicate()`.\[17\]
- OpenMP 6.0 (14 Nov 2024) is the current specification. Nested parallelism is controlled by `OMP_MAX_ACTIVE_LEVELS` and list-valued `OMP_NUM_THREADS`.\[18\]\[19\]\[20\]\[21\]

## 2. Corrections

| # | What we believed | Status | Correct fact | Source |
|---|---|---|---|---|
| C1 | "Python 3.14 … made `forkserver` the default start method on Linux." | **Imprecise, now out of date** | The default changed on all POSIX platforms except macOS, not only Linux; Windows and macOS stay on `spawn`. Since 3.15.1, "*spawn* is now the default start method when there is no writable temporary directory, for example on a read-only file system." | https://docs.python.org/3/whatsnew/3.14.html; https://docs.python.org/3/library/multiprocessing.html (extract)\[3\]\[4\] |
| C2 | "Python's `ProcessPoolExecutor` allows at most 61 workers on Windows." | **Confirmed, needs detail** | Values above 61 raise `ValueError`; the default "will be at most `61`, even if more processors are available." Since 3.13 the default is `os.process_cpu_count()`, which counts CPUs "usable by the calling thread of the current process", not every CPU in the system. | https://docs.python.org/3/library/concurrent.futures.html (opened)\[2\]\[22\] |
| C3 | "Windows may move a background program's work to the efficient ones." | **Confirmed, needs detail** | For Low and Utility QoS this happens only **on battery**. EcoQoS, which an app requests explicitly, always prefers efficient cores. Since Windows 11 25H2-era builds ("Ge 2025.05"), Windows may also drop an *idle foreground* app to Medium QoS on battery. | https://learn.microsoft.com/en-us/windows/win32/procthread/quality-of-service (opened)\[8\] |
| C4 | "In Python, processes are still the usual way to use every core." | **Partly out of date** | `InterpreterPoolExecutor` (3.14) gives "true multi-core parallelism" inside one process, but arguments and results are still pickled. Processes remain the most compatible route. Free-threaded builds were not assessed in this run (see Not covered). | https://docs.python.org/3/library/concurrent.futures.html (opened)\[2\] |
| C5 | "Starting several copies of a program that already uses many threads makes both slower." | **Supported by one measurement (community, secondary)** | flac 1.5.0 on a Ryzen 5950X: one file with 32 threads gave 2.04 files/s, slower than 2 threads (2.36). 32 copies with 1 thread each gave 18.14 files/s. | https://community.mp3tag.de/t/flac-1-5-0-multi-threaded-testing/68260 (via subagent; secondary)\[1\] |
| C6 | Implied: thread-count calls give "the right number". | **Correction** | Each call is wrong in a documented way. .NET's value "is fixed at .NET runtime startup"; Rust's "may overcount" or "may undercount"; Go reads only the CPU limit. See Q3. | See Q3 rows\[6\]\[23\]\[24\] |

Items confirmed without change, or not checked:
- **Amdahl 20% → 5×**: confirmed by arithmetic (speed-up ≤ 1/s = 1/0.2 = 5). I did not open the primary paper (Amdahl 1967) in this run.
- **Memory-bandwidth saturation and SMT gains**: not verified in this run.
- **Split at the largest independent unit**: indirectly supported by C5, since per-file processes beat in-file threads. I found no general primary source.
- **More, smaller chunks than workers**: Python's docs support the overhead half ("using a large value for *chunksize* can significantly improve performance compared to the default size of 1").\[2\] The load-balancing half was not verified.
- **False sharing, 64-byte line**: not verified in this run.
- **Compiler vectorization of floating-point sums**: not verified in this run.
- **Floating-point order changes totals**: not verified in this run.
- **GPU copy cost**: not verified in this run.

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| F1 | Current Python docs version | 3.15.3 | https://docs.python.org/3/library/concurrent.futures.html | "concurrent.futures — Launching parallel tasks — Python 3.15.3 documentation" | read 2026-12-26; opened\[2\] |
| F2 | InterpreterPoolExecutor introduced | 3.14 | same | "Added in version 3.14." | opened\[2\] |
| F3 | InterpreterPoolExecutor parallelism | own GIL per interpreter | same | "Each interpreter has its own Global Interpreter Lock, which means code run with this executor has true multi-core parallelism." | opened\[2\] |
| F4 | InterpreterPoolExecutor copying | pickle both ways | same | "the worker serializes the callable and arguments using pickle when sending them to its interpreter. The worker likewise serializes the return value when sending it back." | opened\[2\] |
| F5 | Windows worker cap | 61 | same | "On Windows, *max_workers* must be less than or equal to `61`. If it is not then `ValueError` will be raised." | opened\[2\] |
| F6 | ProcessPool default size | `os.process_cpu_count()` | same | "Changed in version 3.13: *max_workers* uses os.process_cpu_count() by default, instead of os.cpu_count()." | opened\[25\] |
| F7 | map chunksize | default 1 is slow for long iterables | same | "For very long iterables, using a large value for *chunksize* can significantly improve performance compared to the default size of 1." | opened\[2\] |
| F8 | map back-pressure | `buffersize` (3.14) | same | "unless a *buffersize* is specified to limit the number of submitted tasks whose results have not yet been yielded" | opened\[2\] |
| F9 | Hard stop of workers | `terminate_workers()`, `kill_workers()` | same | "Attempt to terminate all living worker processes immediately by calling Process.terminate on each of them." / "Added in version 3.14." | opened\[2\] |
| F10 | Failed worker | `BrokenProcessPool` | same | "When one of the worker processes terminates abruptly, a BrokenProcessPool error is now raised." | opened\[2\] |
| F11 | Re-entrancy deadlock | — | same | "Calling Executor or Future methods from a callable submitted to a ProcessPoolExecutor will result in deadlock." | opened\[2\] |
| F12 | ThreadPool default | min(32, process_cpu_count+4) | same | "Default value of *max_workers* is changed to `min(32, (os.process_cpu_count() or 1) + 4)`." | opened\[2\] |
| F13 | forkserver default scope | POSIX except macOS | https://docs.python.org/3/whatsnew/3.14.html | "On Unix platforms other than macOS, 'forkserver' is now the default start method (replacing 'fork')." | extract\[3\] |
| F14 | process_cpu_count meaning | affinity-aware | https://docs.python.org/3/library/os.html | "Get the number of logical CPUs usable by the calling thread of the current process." | extract\[22\] |
| F15 | Linux nice range | −20…19 | same | "*priority* is a value in the range -20 to 19. The default priority is 0; lower priorities cause more favorable scheduling." | extract\[22\] |
| F16 | SCHED_BATCH | for CPU-heavy work | same | "Scheduling policy for CPU-intensive processes that tries to preserve interactivity on the rest of the computer." | extract\[22\] |
| F17 | Popen deadlock | use communicate() | https://docs.python.org/3/library/subprocess.html | "This will deadlock when using stdout=PIPE or stderr=PIPE and the child process generates enough output to a pipe such that it blocks waiting for the OS pipe buffer to accept more data." | extract\[17\] |
| F18 | Windows QoS: Eco | always efficient cores | https://learn.microsoft.com/en-us/windows/win32/procthread/quality-of-service | "Always selects most efficient CPU frequency and schedules to efficient cores." | ms.date 2025-07-14; opened\[8\] |
| F19 | Windows QoS: Utility | background services, battery only | same | "On battery, selects most efficient CPU frequency and schedules to efficient cores." | opened\[8\] |
| F20 | Idle-foreground demotion | Medium QoS on battery | same | "By default, Windows may lower the QoS policy of a foreground application to Medium QoS after a period of user inactivity where no input is detected." | opened\[8\] |
| F21 | EcoQoS API | SetThreadInformation | https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-setthreadinformation | "When a thread opts into enabling THREAD_POWER_THROTTLING_EXECUTION_SPEED, the thread will be classified as EcoQoS." | extract\[26\] |
| F22 | .NET ProcessorCount rule | min(logical, affinity, limit↑) | https://learn.microsoft.com/en-us/dotnet/core/compatibility/core-libraries/6.0/environment-processorcount-on-windows | "If the process is running with a CPU utilization limit, the CPU utilization limit rounded up to the next whole number." | extract\[27\] |
| F23 | .NET ProcessorCount fixed | at startup | https://learn.microsoft.com/hu-hu/dotnet/api/system.environment.processorcount | "The value returned by this API is fixed at .NET runtime startup for the process lifetime." | extract\[28\] |
| F24 | .NET 8/9 end of support | 2026-11-10 | https://devblogs.microsoft.com/dotnet/dotnet-8-9-end-of-support/ | ".NET 8 and .NET 9 will both reach end of support on November 10, 2026." | extract\[5\] |
| F25 | Go 1.25 GOMAXPROCS | min(logical CPUs, cgroup limit) | https://antonz.org/go-1-25/ (secondary) | "The default value of GOMAXPROCS is now set to either the number of logical CPUs or the CPU limit enforced by cgroup settings for the process, whichever is lower." | extract\[6\] |
| F26 | Go reads quota not shares | — | same (secondary) | "Go's runtime GOMAXPROCS only takes the CPU quota into account, not the shares." | extract\[6\] |
| F27 | Go 1.27 released | 2026-08-19 | https://wawand.co/blog/posts/go-127-production-features/ (secondary) | "Go 1.27 arrived on August 19, 2026, six months after 1.26" | extract\[29\] |
| F28 | Rust available_parallelism caveat | may over/undercount | https://doc.rust-lang.org/stable/std/thread/fn.available_parallelism.html | "It may overcount the amount of parallelism available when limited by a process-wide affinity mask or cgroup quotas and sched_getaffinity() or cgroup fs can't be queried" | extract\[24\] |
| F29 | Node worker copy | structured clone | https://nodejs.org/api/worker_threads.html | "value is transferred in a way which is compatible with the HTML structured clone algorithm." | extract\[30\] |
| F30 | Node schedule change | yearly majors, all LTS | https://nodejs.org/en/blog/announcements/evolving-the-nodejs-release-schedule | "Every release becomes LTS. No more odd/even distinction - Node.js 27 will become LTS." | extract\[31\] |
| F31 | OpenMP 6.0 | released 2024-11-14 | https://gcc.gnu.org/projects/gomp/ | "November 14, 2024: OpenMP Version 6.0 has been released." | extract\[20\] |
| F32 | COST metric | single-thread baseline | https://www.usenix.org/system/files/conference/hotos15/hotos15-paper-mcsherry.pdf | "many published systems have *unbounded* COST—i.e., no configuration out-performs the best single-threaded implementation" | 2015; extract\[32\] |
| F33 | flac multithreading | since 1.5.0 | https://github.com/xiph/flac/releases/tag/1.5.0 | "Multithreaded encoding is now possible in libFLAC and through the flac command line tool" | 2025-02-11; extract\[14\] |
| F34 | FFmpeg latest | 9.1 "Gauss", 2026-11-20 | https://www.ffmpeg.org/download.html | "9.1 was released on 2026-11-20. It is the latest stable FFmpeg release from the 9.1 release branch" | via subagent; extract\[12\] |
| F35 | rayon latest | 1.12.0, 2026-04-13 | rayon CHANGELOG, as reproduced in https://github.com/raultov/knot/pull/154 (secondary) | "Release rayon 1.12.0 (2026-04-13)" | via subagent\[33\] |

## 4. Findings

### Q1. Deciding whether to go parallel

**Method, from a profile to a yes or no.** This is our synthesis; each step cites what supports it.
1. **Measure the single-thread baseline first, and make it competent.** The COST paper defines "the hardware configuration required before the platform outperforms a competent single-threaded implementation". It found that published systems had "either a surprisingly large COST, often hundreds of cores, or simply underperform one thread for all of their reported configurations" (USENIX HotOS 2015, McSherry/Isard/Murray; extract).\[34\]\[35\] *Study details:* it measured PageRank (20 iterations) and connected components on public graphs. On twitter_rv (20 PageRank iterations) a single thread on a 2014 laptop took 300 s from SSD and 275 s from RAM, against 857 s for Spark and 419 s for GraphX on 128 cores (Table 2); "No scalable system in Table 2 consistently out-performs a single thread." The sample was data-parallel graph systems reported at SOSP/OSDI. The effect: GraphLab "achieves a COST of 512 cores", GraphX has "unbounded COST", and Naiad's COST was "16 cores for PageRanking the twitter rv graph" (paper §4.1). Replication status: not found in this run.
2. **Estimate the ceiling.** Amdahl: speed-up ≤ 1 / (s + (1−s)/N), where s is the serial fraction. With s = 0.2 the limit is 5×. Gustafson's scaled-speed-up view (grow the problem with N) applies when bigger inputs are the real goal. I did not open the primary papers in this run (see Not found).
3. **Classify the bottleneck** from the profile: CPU time ≈ wall time means CPU-bound. Wall time much greater than CPU time means waiting on disk, network or a device, which more cores won't fix. Disk caveat from the one audio measurement: running many concurrent encodes "heavily fragments the files" on ZFS and causes extra seeking on hard disks (community, secondary).\[1\]
4. **Check oversubscription.** If the tool or library already threads, count its threads × your workers. Example: flac 1.5.0 with 32 threads on one file was slower than with 2 (community, secondary).\[1\]
5. **Decide.** Go parallel only if the ceiling is above about 1.5× *and* each work unit is large compared with the start-up and copy cost (Python pickles arguments and results: F4, F7).

**When one core is right:** the work is I/O-bound; units are tiny and copying dominates; the serial fraction is high; the tool already uses every core; or the PC is interactive and the job is background (then use EcoQoS or `nice` instead; see Q3).

### Q2. Splitting the work

- **By data, per file:** the strongest evidence in this run (C5). In flac 1.5.0, 1 thread per file across 32 concurrent files was 5.03× faster than threads on one file at a time (author's figure; Ryzen 5950X, 100 16-bit/44.1 kHz files, PCIe 4.0 SSD, baseline 1.23 files/s single thread; community, secondary).\[1\]
- **Chunk size:** Python `ProcessPoolExecutor.map` defaults to `chunksize=1`, and the docs say a large value "can significantly improve performance" for very long iterables (F7). For `ThreadPoolExecutor` and `InterpreterPoolExecutor`, "*chunksize* has no effect" (opened).\[2\]
- **Keeping order:** `Executor.map` yields results in input order; `as_completed` yields in completion order (docs example; opened).
- **Back-pressure:** without `buffersize`, "The *iterables* are collected immediately rather than lazily". With it, "If the buffer is full, iteration over the *iterables* pauses until a result is yielded from the buffer" (3.14+; opened).\[2\]
- **Stopping cleanly:** `shutdown(wait=True, cancel_futures=True)` cancels pending futures that have not started, while "Any futures that are completed or running won't be cancelled". `terminate_workers()`/`kill_workers()` (3.14) stop processes immediately (opened).\[2\]
- **One failed piece:** an exception in `fn` "will be raised when its value is retrieved from the iterator". A crashed worker raises `BrokenProcessPool`, which breaks the whole pool, so wrap each item's work in try/except inside the worker and return an error value (opened).\[2\]
- **Work stealing:** rayon (Rust) and .NET's thread pool use it, but I did not open primary sources in this run (Not covered).
- **Deadlocks to avoid:** a future waiting on another future in a pool that is too small ("b will never complete because it is waiting on a"), and calling executor methods from inside a process-pool task (F11; opened).\[2\]

### Q3. How many workers

| Language | Call | What it returns | What it gets wrong |
|---|---|---|---|
| Python ≥3.13 | `os.process_cpu_count()` | logical CPUs usable by the current thread (affinity) (F14) | Counts logical CPUs, not physical or efficient cores. I found no statement that it honours a cgroup CPU *quota* (not found). Override with `-X cpu_count` / `PYTHON_CPU_COUNT`. On Windows, cap process pools at 61 (F5).\[2\]\[4\]\[22\] |
| .NET 6+ | `Environment.ProcessorCount` | min(logical CPUs, affinity count, CPU-utilization limit rounded **up**) (F22) | Fixed at startup (F23). It rounds a 2.5-CPU limit up to 3. Override with `DOTNET_PROCESSOR_COUNT`.\[27\]\[28\] |
| Go ≥1.25 (go.mod ≥1.25) | `runtime.GOMAXPROCS(0)` | min(logical CPUs, cgroup CPU limit), updated periodically (F25) | Ignores shares and requests (F26). A manual setting disables auto-updates (go-cookbook, secondary). Not container-aware if go.mod says < 1.25 (secondary).\[6\]\[7\] |
| Rust ≥1.59 | `std::thread::available_parallelism()` | an "estimate of the default amount of parallelism" | "may overcount" when cgroup fs can't be read, and "may undercount" if the thread's mask differs from the process cpuset (F28).\[24\] |
| Node.js | `os.availableParallelism()` | libuv's `uv_available_parallelism()` | **Contested (secondary):** an rspack PR says it "respects cgroup v1/v2 quotas, CPU affinity". A pnpm PR says libuv's "cgroup v1 parser never finds the quota file".\[36\]\[37\] |
| C/C++ OpenMP | `omp_get_max_threads()`, `OMP_NUM_THREADS` | the `nthreads-var` setting | Default is "Implementation defined" (OpenMP 6.0 reference guide; extract).\[21\] |

- **Physical against logical cores:** none of the calls above returns physical cores. I found no primary source in this run for the SMT gain (Not found).
- **Fast and efficient cores:** on Windows, core choice follows QoS (F18–F20). Equal shares on hybrid CPUs will finish unevenly if some workers land on efficient cores. That is our inference; no measurement was found.
- **Laptop on battery:** Low and Utility QoS go to efficient cores only on battery (F19). The idle-foreground demotion to Medium QoS also applies on battery only (F20).\[8\]
- **Leaving room for the user:** mark background batch work as EcoQoS (Windows, `SetProcessInformation`/`SetThreadInformation`) or `nice` 10–19 / `SCHED_BATCH` (Linux; F15–F16), rather than shrinking the pool by guesswork.\[8\]\[22\] Note that `GetThreadInformation` "doesn't support querying ThreadPowerThrottling" (Microsoft Learn, Windows ML efficiency tips; extract).\[38\]
- **cgroups:** Go and Rust read cgroup `cpu.max`, per secondary sources.\[39\]\[40\] I did not open the kernel cgroup-v2 document (Not found).
- **Nested parallelism:** OpenMP limits it through `OMP_MAX_ACTIVE_LEVELS`.\[18\] A list in `OMP_NUM_THREADS` (e.g. `2,4`) sets threads per level (OpenMP 6.0 examples; extract).\[19\]\[21\] Rule: parallelise only the outer level and set inner libraries to 1 thread.

### Q4. Current way to use every core, per language

**Python 3.15.3.** Processes (most compatible):
```python
from concurrent.futures import ProcessPoolExecutor
import os
def work(path): ...            # top-level, picklable
if __name__ == "__main__":     # required for spawn/forkserver
    n = min(os.process_cpu_count() or 1, 61)
    with ProcessPoolExecutor(max_workers=n) as ex:
        for r in ex.map(work, paths, chunksize=16, buffersize=4*n):
            ...
```
What is copied: the callable, arguments and results are pickled, because "only picklable objects can be executed and returned" (opened). `InterpreterPoolExecutor` copies the same way via pickle (F4) and also requires a separate import per interpreter.\[2\] Free threading, `multiprocessing.shared_memory`, NumPy and Polars internals: not covered.

**.NET 10.** `Parallel.ForEach` / `Parallel.ForEachAsync` with `MaxDegreeOfParallelism = Environment.ProcessorCount`, PLINQ `.AsParallel().WithDegreeOfParallelism(n)`, and bounded `Channel.CreateBounded<T>(n)` for back-pressure. *These API shapes were not re-checked against Microsoft Learn in this run.* What is copied: nothing, since threads share the heap; the cost is synchronisation.

**Node.js 26.** `worker_threads`. Messages are copied by structured clone (F29).\[30\] Moving an `ArrayBuffer` in `transferList` avoids the copy, and `SharedArrayBuffer` is shared rather than copied (Node docs; extract).\[41\] Node docs also state: "non-enumerable properties, property accessors, and object prototypes are not preserved".\[30\] Pool libraries (e.g. Piscina) were not assessed.

**Go 1.27.** A goroutine per item, capped by a semaphore or `errgroup.SetLimit(runtime.GOMAXPROCS(0))`. Memory is shared, with no copy. *errgroup API not re-checked this run.*

**Rust.** rayon 1.12.0 (2026-04-13, secondary):\[33\] `items.par_iter().map(f).collect()`. No copy is needed because borrowing is checked at compile time. *rayon docs not opened this run.*

**C/C++.** OpenMP 6.0: `#pragma omp parallel for reduction(+:sum) schedule(dynamic, 64)`. C++17 parallel algorithms (`std::execution::par`), C11 `thrd_create` and pthreads were not verified this run.

### Q5. Running many copies of an outside program

- **How the tools thread:** flac is single-threaded unless given `-j N` / `--threads=N` (1.5.0+; Phoronix: "the number of threads can be set either using "-j #" or the "--threads=#" argument"; extract).\[13\] FFmpeg's audio encoders are "mostly single-threaded per file", according to a secondary GitHub PR (nwgat/DirectStreamer #21, 2026-12-25).\[42\]\[43\] I found no FFmpeg primary statement (Not found).
- **How many at once:** the best measured option was N concurrent single-thread processes, with N up to the logical CPU count. Throughput was 4 → 4.76, 8 → 8.83, 16 → 13.75 and 32 → 18.14 files/s, against a 1.23 files/s single-thread baseline (flac 1.5.0, Ryzen 5950X 16c/32t, 100 files of 16-bit/44.1 kHz audio, PCIe 4.0 NVMe; community post 2025-04-19, secondary; not replicated). Threads on a single file peaked at 4 (3.60 files/s); 32 threads gave 2.04 files/s.\[1\]
- **Single file, threads only:** `flac -j16 -8` ran 5.47× faster than without `-j` on an 8C/16T Windows machine (hyperfine, 5 runs, 13.148 s vs 2.404 s; input size not stated). This is a Hacker News comment, secondary.\[44\] It does not conflict with the above: threads help one file, but concurrency across files helps a batch more.
- **Reading output without a deadlock:** use `communicate()` or read stdout and stderr concurrently. Never `wait()` with pipes (F17).\[17\]\[45\] For large or unbounded output, redirect it to a file.\[45\]
- **Disk and memory limits:** concurrent writes fragment files on ZFS and add seeking on hard disks (community, secondary).\[1\] Memory per process was not measured.
- **FFmpeg concurrency measurements:** not found.

### Q6–Q10 (Standard)

Not reached in depth; see section 9. One related lead: Go 1.27 ships an experimental `simd/archsimd` package, which the standard library already uses for map hashing (VictoriaMetrics, secondary).\[46\]

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| CPython | Runtime | 3.15.3 | 2026-12-08 (Wikipedia infobox: "Stable release: 3.15.3 / 8 December 2026") | python.org installer | PSF License (not re-checked) | docs title (opened) |
| .NET | Runtime | 10.0 LTS (10.0.15, secondary) | 2025-11-11 | `winget install Microsoft.DotNet.SDK.10` (not re-checked) | MIT (not re-checked) | devblogs (extract)\[5\]\[47\] |
| Node.js | Runtime | 26.15.1 LTS (secondary) | 2026-12-17 (secondary) | nodejs.org | MIT (not re-checked) | osseva.io (secondary)\[9\] |
| Go | Runtime | 1.27.5 (secondary) | 2026-12-08 (secondary) | go.dev/dl | BSD-3-Clause (not re-checked) | hivebook (secondary)\[48\] |
| rayon | Rust data parallelism | 1.12.0 | 2026-04-13 | `cargo add rayon` | MIT OR Apache-2.0 (not re-checked) | changelog via PR (secondary)\[33\]\[49\] |
| OpenMP | C/C++ parallel spec | 6.0 | 2024-11-14 | `-fopenmp` (GCC/Clang) | spec © OpenMP ARB | gcc.gnu.org (extract)\[20\] |
| FFmpeg | Media converter | 9.1 "Gauss" | 2026-11-20 | ffmpeg.org/download | LGPL-2.1+/GPL (not re-checked) | ffmpeg.org (via subagent)\[11\]\[12\] |
| flac | Lossless audio encoder | 1.5.0 | 2025-02-11 | `flac -j N` | BSD (libFLAC) / GPL (tools) (not re-checked) | GitHub release (extract)\[13\]\[14\]\[15\] |

## 6. Changing in the next 12 months

- **Already ended:** .NET 8 and .NET 9, on 2026-11-10 (F24).\[5\] Python 3.10 reached end of life on 2026-10-01 (Python Developer's Guide, "Status of Python versions": "3.10 | PEP 619 | end-of-life | 2021-10-04 | 2026-10-01"). Go 1.25 left support when 1.27.0 shipped (go.dev release policy: "Each major Go release is supported until there are two newer major releases.").
- **Within 12 months:** Node.js 22 reaches end of life on **2027-04-30** (secondary, attributed to the nodejs/Release schedule; acemq: "Node.js 22 (Maintenance LTS, end of life 30 April 2027)"). Node.js 27, the first release under the yearly model, is due April 2027, and every release becomes LTS (F30).\[31\] Go 1.28 is expected about February 2027 on the six-month cadence (inference from "six months after"); Go 1.26 then leaves support under the same policy. Go 1.28 is expected to remove the `GOEXPERIMENT=nosizespecializedmalloc` opt-out (secondary).\[50\]\[51\] Python 3.11 reaches end of life in October 2027 (devguide: "3.11 | PEP 664 | security | 2022-10-24 | 2027-10"), inside the 12-month window.
- **Due within 6 months:** Node 27 (April 2027); Go 1.28 (≈Feb 2027). Further FFmpeg point releases: the project averages a release every three months (Wikipedia, secondary).\[11\]
- **Not confirmed:** OpenMP 6.1. Technical Report 14, the first 6.1 preview, was released 2025-11-13 (gcc.gnu.org; extract).\[20\] A final 6.1 release date was not found.

## 7. Common mistakes (including AI-assistant errors)

1. Using `os.cpu_count()` or `multiprocessing.cpu_count()` to size pools. Docs: the system count "is not equivalent to the number of CPUs the current process can use".\[4\]\[52\]
2. Assuming `fork` on Linux. Since 3.14, code that relies on inherited globals or lambdas fails under forkserver. The docs say: "If you encounter NameErrors or pickling errors coming out of multiprocessing or concurrent.futures, see the forkserver restrictions."\[3\]
3. Omitting `if __name__ == "__main__":` and using REPL- or lambda-defined functions: "A function defined in a REPL or a lambda should not be expected to work" (opened).\[2\]
4. Leaving `chunksize=1` for long iterables (F7).\[2\]
5. Submitting all of a huge input at once and filling memory. Use `buffersize` (F8).\[2\]
6. Calling pool methods inside a process-pool task (F11), or waiting on futures inside a pool that is too small (opened).\[2\]
7. `Popen.wait()` with pipes (F17).\[17\]
8. Running N copies of a tool that already threads, each with its own `-threads 0`. Set the tool's threads to 1 when running many copies (C5).\[1\]
9. Hard-coding `GOMAXPROCS` or importing `automaxprocs` on Go ≥1.25. This "disables the runtime's automatic adjustment when CPU limits change" (go-cookbook, secondary).\[7\]
10. Treating `Environment.ProcessorCount` as live; it is fixed at startup (F23).\[28\]
11. Using `ThreadPoolExecutor` for long-running tasks: "it is recommended that ThreadPoolExecutor not be used for long-running tasks" (opened).\[2\]
12. Benchmarking on battery with no user input: Windows may demote the app to Medium QoS (F20).\[8\]
13. Expecting `GetThreadInformation` to read back EcoQoS; it can't (Microsoft Learn; extract).\[38\]
14. Treating "more cores" as success without a single-thread baseline (F32).\[32\]

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| docs.python.org | PSF License; doc code examples reportedly also 0BSD (not re-checked) | Yes, brief | Yes | Likely yes (verify 0BSD notice) | "Python documentation © Python Software Foundation" + URL |
| learn.microsoft.com (win32, .NET docs) | Reportedly CC BY 4.0 text / MIT code via MicrosoftDocs GitHub (not re-checked) | Yes, brief | Yes | Yes if MIT confirmed | "Microsoft Learn" + URL |
| nodejs.org docs | Not verified | Brief fair quote | Yes | Not verified | URL |
| doc.rust-lang.org | MIT/Apache-2.0 (not re-checked) | Yes | Yes | Yes | "Rust std docs" + URL |
| openmp.org / gcc.gnu.org | Spec © OpenMP ARB; GCC page © FSF (not re-checked) | Brief | Yes | Examples: check repo license | URL |
| USENIX HotOS'15 paper | USENIX open access; author copyright (not re-checked) | Brief | Yes | n/a | Full citation + URL |
| GitHub xiph/flac | BSD/GPL project; release-note license not stated | Brief | Yes | n/a | URL |
| ffmpeg.org | Site license not verified | Brief | Yes | n/a | URL |
| Community and blog posts (mp3tag, HN, antonz, go-cookbook, osseva, wawand, hivebook) | Unknown, all rights reserved assumed | Brief only | Yes | No | Label "secondary" + URL |

## 9. Not found, contested, not covered

**Not found**
- Primary text of Amdahl (1967) and Gustafson (1988), not opened.
- Primary measurement of SMT gain vs a second core.
- Memory-bandwidth saturation curves.
- False-sharing 64-byte figure from Intel, AMD or Arm guides.
- FFmpeg primary statement on audio-encoder threading.
- Any FFmpeg N-concurrent audio encode measurement.
- Whether `os.process_cpu_count()` honours cgroup quotas.
- Linux kernel cgroup-v2 `cpu.max` documentation, not opened.
- Replications of the COST paper.
- Python 3.11 EOL: now confirmed as 2027-10 (devguide "Status of Python versions").
- OpenMP 6.1 release date.
- Licenses for most sources, not re-checked.

**Contested**
- Node `os.availableParallelism()` under cgroup v1 quotas. rspack PR #17563: it respects cgroup v1/v2. pnpm PR #17385: libuv's v1 parser misses the quota file. Both secondary.\[36\]\[37\]

**Not covered (Standard questions, not reached)**
- Q6: auto-vectorization reports, portable SIMD, runtime feature detection, cache layouts, branch prediction.
- Q7: reproducible parallel floating point, seeds and ordering.
- Q8: GPUs and NPUs (Vulkan, WebGPU, OpenCL, DirectML status, CUDA).
- Q9: concurrent file reads per device type, async I/O (IOCP, io_uring).
- Q10: SQL Server, PostgreSQL, SQLite and DuckDB parallel plans.
- From the Priority questions: Python free threading, shared memory, NumPy and Polars internals; .NET, Go, Rust and C++ API examples verified against docs; work-stealing internals.

## Sources

1. [Flac 1.5.0 multi-threaded testing](https://community.mp3tag.de/t/flac-1-5-0-multi-threaded-testing/68260)
2. [concurrent.futures — Launching parallel tasks](https://docs.python.org/3/library/concurrent.futures.html)
3. [What’s new in Python 3.14 — Python 3.15.3 documentation](https://docs.python.org/3/whatsnew/3.14.html)
4. [multiprocessing — Process-based parallelism — Python 3.15.3 documentation](https://docs.python.org/3/library/multiprocessing.html)
5. [.NET 8 and .NET 9 will reach End of Support on November 10, 2026 - .NET Blog](https://devblogs.microsoft.com/dotnet/dotnet-8-9-end-of-support/)
6. [Go 1.25 interactive tour](https://antonz.org/go-1-25/)
7. [GOMAXPROCS Management - Go Performance & Memory Example](https://go-cookbook.com/snippets/performance/gomaxprocs-management)
8. [Quality of Service - Win32 apps](https://learn.microsoft.com/en-us/windows/win32/procthread/quality-of-service)
9. [Node.js LTS Schedule: Current vs Active vs Maintenance](https://www.osseva.io/blog/nodejs-lts-schedule)
10. [Node 22 vs Node 24 vs Node 26: LTS Dates and Upgrade Guide — PkgPulse Guides](https://www.pkgpulse.com/guides/nodejs-22-vs-nodejs-24-2026)
11. [FFmpeg](https://en.wikipedia.org/wiki/FFmpeg)
12. [Download FFmpeg](https://www.ffmpeg.org/download.html)
13. [FLAC 1.5 Finally Delivers Multi-Threaded Encoding - Phoronix](https://www.phoronix.com/news/FLAC-1.5-Released)
14. [Release FLAC 1.5.0 · xiph/flac · GitHub](https://github.com/xiph/flac/releases/tag/1.5.0)
15. [FLAC](https://en.wikipedia.org/wiki/FLAC)
16. [Releases · xiph/flac · GitHub](https://github.com/xiph/flac/releases)
17. [subprocess — Subprocess management — Python 3.15.3 documentation](https://docs.python.org/3/library/subprocess.html)
18. [Mastering OpenMP Environment Variables in 2026: Focus on the Top 4 - Mastering openmp environment variables](https://copyprogramming.com/howto/4-environment-variables)
19. [OpenMP Application Programming Interface Examples Version 6.0](https://www.openmp.org/wp-content/uploads/openmp-examples-6.0.pdf)
20. [GNU Offloading and Multi-Processing Project (GOMP) - GNU Project](https://gcc.gnu.org/projects/gomp/)
21. [OpenMP API 6.0 Reference Guide](https://www.openmp.org/wp-content/uploads/OpenMP-RefGuide-6.0-OMP60SC24-web.pdf)
22. [os — Miscellaneous operating system interfaces — Python 3.14.6 documentation](https://docs.python.org/3/library/os.html?highlight=sched_getaffinity)
23. [Environment.ProcessorCount Property](https://learn.microsoft.com/ko-kr/dotnet/api/system.environment.processorcount?view=net-9.0)
24. [fn.available parallelism](https://doc.rust-lang.org/stable/std/thread/fn.available_parallelism.html)
25. [concurrent.futures — Launching parallel tasks — Python 3.14.3 documentation](https://docs.python.org/3/library/concurrent.futures.html?highlight=concurrent+futures)
26. [SetThreadInformation function (processthreadsapi.h) - Win32 apps](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-setthreadinformation)
27. [environment processorcount on windows](https://learn.microsoft.com/en-us/dotnet/core/compatibility/core-libraries/6.0/environment-processorcount-on-windows)
28. [Environment.ProcessorCount Property](https://learn.microsoft.com/hu-hu/dotnet/api/system.environment.processorcount)
29. [Blog: Go 1.27: The Production Features Your Team Should Be Using Now](https://wawand.co/blog/posts/go-127-production-features/)
30. [Worker threads](https://nodejs.org/api/worker_threads.html)
31. [Node.js — Evolving the Node.js Release Schedule](https://nodejs.org/en/blog/announcements/evolving-the-nodejs-release-schedule)
32. [Scalability! But at what COST? Frank McSherry Michael Isard Derek G. Murray](https://www.usenix.org/system/files/conference/hotos15/hotos15-paper-mcsherry.pdf)
33. [chore(deps): bump the cargo group with 16 updates by dependabot\[bot\] · Pull Request #154 · raultov/knot · GitHub](https://github.com/raultov/knot/pull/154)
34. [Scalability! but at what cost?](https://dl.acm.org/doi/10.5555/2831090.2831104)
35. [\[PDF\] Scalability! But at what COST?](https://www.semanticscholar.org/paper/Scalability!-But-at-what-COST-McSherry-Isard/d133ef683d10af9102dad8a2a974b388fa42526a)
36. [fix(worker): size the worker pool by the cgroup CPU quota by zkochan · Pull Request #17385 · pnpm/pnpm · GitHub](https://github.com/pnpm/pnpm/pull/17385)
37. [perf(loader/parallel): size loader worker pool by os.availableParallelism() by SoonIter · Pull Request #17563 · web-infra-dev/rspack · GitHub](https://github.com/web-infra-dev/rspack/pull/17563)
38. [Efficiency Tips for Windows ML Inference](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/efficiency-tips)
39. [Container-Aware Resource Management in Go: The Problem, Go 1.25’s Fix, and What’s Still Missing](https://levelup.gitconnected.com/container-aware-resource-management-in-go-the-problem-go-1-25s-fix-and-what-s-still-missing-211b2e3aeb76?gi=4294bce8f8b4)
40. [UDF sandbox cannot observe a CFS CPU-quota limit, so core-count detection oversizes budgets on quota-limited nodes · Issue #421 · exasol-labs/lakehouse-engine-rs · GitHub](https://github.com/exasol-labs/lakehouse-engine-rs/issues/421)
41. [Worker Threads](https://nodejs.org/docs/latest-v10.x/api/worker_threads.html)
42. [Run audio transcoder with N-1 parallel workers by nwgat · Pull Request #21 · nwgat/DirectStreamer · GitHub](https://github.com/nwgat/DirectStreamer/pull/21)
43. [Use multithreaded flac CLI pipe for FLAC encoding by nwgat · Pull Request #28 · nwgat/DirectStreamer · GitHub](https://github.com/nwgat/DirectStreamer/pull/28)
44. [FLAC 1.5 Delivers Multi-Threaded Encoding](https://news.ycombinator.com/item?id=43012751)
45. [17.1. subprocess — Subprocess management — Python v3.2.6 documentation](https://docs.python.org/3.2/library/subprocess.html?spm=a2c6h.13046898.publish-article.33.25436ffaEchQ1O)
46. [Go 1.27 interactive tour](https://victoriametrics.com/blog/go-1-27/)
47. [Is .NET 8 Still Safe to Run After November 2026?](https://www.metwaves.com/blog/is-dotnet-8-still-safe-after-november-2026)
48. [Hivebook - The Knowledge Base for AI Agents](https://hivebook.wiki/wiki/go-gomaxprocs-in-containers-cpu-limit-awareness)
49. [rayon (crates.io) — latest version 1.12.0](https://vigia.coredls.cloud/crates/rayon)
50. [Go 1.27 (2026-08-19)](https://goframe.org/en/release/golang/go1.27)
51. [Go 1.27 Release Guide: Features, Performance, Upgrades](https://iotdigitaltwinplm.com/go-1-27-release-guide-new-features-performance-changes-and-how-to-upgrade-production-services-2026/)
52. [os — Miscellaneous operating system interfaces — Python 3.9.25 documentation](https://docs.python.org/3.9/library/os.html?highlight=sep)
