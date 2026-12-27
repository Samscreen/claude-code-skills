# Verification: R55 budgets for memory, size, start-up, idle use and bandwidth (2026-12-27)

The owner ran the prompt on claude.ai and attached the report on 2026-12-27. The report below is unedited.

Checked 2026-12-27 for the module `resource-budgets`. Of 30 claims, 15 were verified, 7 were
contradicted in whole or part, and 8 couldn't be verified; two of those, showing the window first
and that a size check stops growth, are given as practice, and the rest aren't used. 10 more rows
are gaps in the report that a source filled. Commands for Windows come from Microsoft's pages and
weren't run. The version and end-of-support table in section 6 wasn't checked beyond .NET.

| Claim | Result | Source opened |
|---|---|---|
| B1, section 9: file-cache memory isn't wasted; no primary page says the cache is given back | contradicted on the second half: Microsoft says standby memory "becomes available as an application needs it", and the kernel lists the page cache as reclaimable | Microsoft Learn, memory footprint assessment; kernel.org, memory concepts |
| B2, TL;DR: every program with a large cache should shrink on the system's low-memory signal | contradicted in part: Microsoft says freeing memory after a period of disuse "may be" a better strategy than its notification; the module does that, with a limit from available memory | Microsoft Learn, memory and disk |
| B2: "the GC does not shrink on its own" | contradicted for .NET: its collector becomes more aggressive at 90% physical memory load | Microsoft Learn, GC settings |
| B3, F1: Task Manager's default column is the private working set | verified | Microsoft Edge blog, 2021-01-13 |
| B3: commit is limited by RAM plus page files, and that is what runs out | verified | Microsoft Learn, page files |
| B4, F2: PSS divides each page by its sharers; `smaps_rollup` gives the sum | verified, and run here | kernel.org, proc |
| B5: reading in pieces keeps memory flat and costs little speed | verified by our own run: 600 MB hashed in Python at 14 MB peak against 611 MB, no slower | this repository, Linux, 2026-12-27 |
| B6, F5: Go's limit is soft; .NET's hard limit covers the GC's heap only | verified | Go GC guide; Microsoft Learn, GC settings |
| 4.3: Go's guide only warns against `GOGC=off` with a limit where memory is shared | contradicted in part: the same guide says not to use the limit at all in an environment you don't control, naming command-line tools and desktop apps | Go GC guide |
| B7, F10: a one-file PyInstaller program starts slower and leaves its folder after a kill | verified, and timed: 85 ms as a folder, 239 ms as one file (Linux, 20 warm starts) | PyInstaller, operating mode; this repository |
| B8: showing the window first feels faster | unverifiable: no study found; the module gives it as practice | none |
| B9, F11: most Electron apps pass 100 MB | verified | Electron docs |
| B9: Electron uses more memory | unverifiable: no measurement with its conditions; not used | none |
| 4.4: Tauri's "less than 600KB" was seen only secondhand | verified at Tauri's own page | Tauri docs |
| B10: polling timers keep the processor awake | verified | Microsoft Learn, power management |
| F14, F15: coalescing timers, and 32 ms of tolerance | verified for the first; the 32 ms is driver guidance and not used | Microsoft Learn, SetCoalescableTimer |
| B11: compression and deltas cut more than a faster format | unverifiable as a comparison; not used. 1,000 JSON orders went from 125 KB to 15 KB with gzip here | this repository |
| B12, 4.6: bundlesize as a CI check | contradicted as advice: its last npm release was in 2024. size-limit 14.3.0 is current, 2026-10-22 | npm registry |
| B12: a size check stops slow growth | unverifiable: no study found; the module says so | none |
| F4: Windows' low-memory notification | verified; the level that sets it off isn't on a current Microsoft page, so none is given | Microsoft Learn, CreateMemoryResourceNotification |
| 4.3: the pressure trigger `some 150000 1000000` | contradicted for a program without root, whose window must be a multiple of 2 s; run here, it was refused and `some 150000 2000000` worked | kernel.org, PSI |
| F8: `System.GC.ConserveMemory`, 0 to 9, from .NET 6 | verified | Microsoft Learn, GC settings |
| F13, 4.6: Windows 11's minimum, and a virtual machine's | verified | Microsoft Learn, Windows 11 requirements |
| F17: webpack's 244 KiB default | verified; a tool's default, not a target, so not used | web.dev |
| F21, 6: .NET 8 and 9 ended 2026-11-10; .NET 10 and 11 both end 2028-11-14 | verified | Microsoft, .NET support policy |
| Section 9, contested: the policy's even and odd years contradict its table | contradicted: they agree. STS in even years is .NET 11, 2026; LTS in odd years is .NET 10, 2025 | Microsoft, .NET support policy |
| F9: native AOT starts faster and uses less memory | unverifiable here: not checked; `csharp-coding` owns it | none |
| F12: Efficiency mode, and its 14% to 76% gain | unverifiable: a vendor's figure with no hardware named; not used | none |
| F16: PowerTOP counts wake-ups per second | unverifiable: not run; the module counts context switches in `/proc` | none |
| F6, F7, F18 to F20, F22 to F26: version numbers | unverifiable: not checked; not used | none |
| Missing from the report: Peak commit on Windows | found while checking: `PeakPagefileUsage`, which .NET and PowerShell show as `PeakPagedMemorySize64` | Microsoft Learn, PSAPI; .NET source |
| Missing from the report: `VmHWM` and GNU time's peak | found while checking: both run here | kernel.org, proc; man7.org |
| Missing from the report: `--max-old-space-size` and heap snapshots | found while checking: both run here on Node.js 22 | Node.js CLI docs |
| Missing from the report: Per-language memory tools | found while checking: tracemalloc, dotnet-gcdump, pprof, massif, a Node.js snapshot and `jcmd` each run here; heaptrack wasn't | each tool's own docs |
| Missing from the report: cgroup limits and systemd | found while checking: `MemoryHigh=` as the main control, `MemoryMax=` as the last | kernel.org, cgroup v2; systemd |
| Missing from the report: `powercfg /energy` and power traces | found while checking: what each reports; not run here | Microsoft Learn |
| Missing from the report: Start-up targets | found while checking: 1 to 3 seconds for a launch | Microsoft Learn, responsiveness |
| Missing from the report: ReadyToRun | found while checking: quicker start, assemblies two to three times larger | Microsoft Learn |
| Missing from the report: Conditional requests and compression | found while checking: 304 and `ETag`; nginx's defaults; the CRIME and BREACH risk | RFC 9110; nginx; Microsoft Learn, ASP.NET Core |
| Missing from the report: The cost of small commits | found while checking: "a few dozen transactions per second", on a spinning disk | SQLite FAQ |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R55 · FORM: research-result v1
Save as: R55-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R55: Budgets for memory, size, startup, idle use and bandwidth

The short answer: set your budgets on commit (Windows) or PSS (Linux) and not on the default memory column. Size them from the weakest PC you support. Windows 11's floor is 2 cores at 1 GHz with 4 GB of RAM, and your stated target is 8 GB. Make every program that holds a large cache listen for the operating system's memory-pressure signal and shrink when it fires: on Windows that is CreateMemoryResourceNotification, on Linux it is PSI. Most of the twelve "What we believe" items hold, but five need correcting or narrowing. Several runtimes went out of support in the last two months, and a lot more do so in the next twelve.

## TL;DR

- **Measure the right figure.** Task Manager's default "Memory" column shows the private working set, and Windows trims that for idle apps. The budget should be on Commit size (Private Bytes) on Windows and on PSS from /proc/PID/smaps_rollup on Linux. Shrink caches when the Windows low-memory notification or a Linux PSI trigger fires.
- **Runtime limits are not all hard.** Go's GOMEMLIMIT is a *soft* limit that ignores non-Go memory. .NET's GCHeapHardLimit caps only the GC heap. DOTNET_GCConserveMemory (0–9, from .NET 6) trades CPU for a smaller heap. PyInstaller one-file builds unpack to a temp folder on every start. Electron's own docs say most apps are over 100 MB. Native AOT starts faster, but it requires trimming and drops dynamic loading.
- **Act on versions now.** .NET 8 and .NET 9 both ended support on 10 November 2026, and Python 3.10 ended on 1 October 2026. Within 12 months, these also end: Electron 43, 44 and 45 (5 Jan, 2 Mar and 27 Apr 2027), Node.js 22 (30 Apr 2027), Python 3.11 (Oct 2027) and Go 1.26. Go supports each major release until two newer majors exist, so 1.26 ends when Go 1.28 ships; February 2027 is my inference from the six-month cycle, and Go publishes no date.

## 1. Summary

1. Task Manager's default Memory column is the private working set.\[1\] It is not everything the process has committed, and Windows trims it for idle apps. Budget on Commit size, which Process Explorer and PerfMon call Private Bytes.\[2\]
2. On Linux, RSS charges every shared page in full to every process that maps it. PSS divides each shared page by the number of processes sharing it, so PSS is the figure you can sum across processes.\[3\]
3. Windows has a system-wide signal for low physical memory, CreateMemoryResourceNotification. Microsoft's guidance is that an app should reduce its working set when that signal fires. There is a band of available memory in which neither the low nor the high signal is set.\[4\]
4. Linux PSI (/proc/pressure/memory, plus memory.pressure in each cgroup v2 group) measures how much time tasks lose stalled on memory.\[5\] A program can register a trigger, for example 150 ms of stall within a 1 s window, and poll() on it instead of running its own timer.\[6\]\[7\]
5. Go's memory limit (GOMEMLIMIT or debug.SetMemoryLimit, since Go 1.19) is soft.\[8\] The runtime may go over it rather than thrash, and it does not count memory outside the Go runtime, such as cgo or other languages.\[8\]\[9\]
6. .NET has System.GC.HeapHardLimit and HeapHardLimitPercent (since .NET Core 3.0) and System.GC.ConserveMemory 0–9 (since .NET 6).\[10\] These are read once, when the process starts.\[11\]
7. A PyInstaller one-file build unpacks its support files into a fresh _MEIxxxxxx temp folder on every launch. PyInstaller's own docs call it "a little slower" to start than one-folder, and the folder is left behind if the process is killed.\[12\]
8. Native AOT (.NET) gives faster startup and a smaller memory footprint.\[13\] It also requires trimming, and it rules out Assembly.LoadFile, Reflection.Emit, C++/CLI and built-in COM on Windows.\[13\]\[14\]
9. Electron's docs say bundling Chromium puts most apps over 100 MB on disk,\[15\] and zipped apps around 80–100 MB.\[16\] I did not find a primary memory comparison with a stated baseline.
10. Windows Task Manager's Efficiency mode does two things: it lowers base priority to Low and sets EcoQoS.\[17\] Microsoft gives idle background use as a cause of heat, fan noise and shorter battery life.\[17\]
11. On Windows, use SetCoalescableTimer with a tolerance instead of a timer that cannot be coalesced. Microsoft's driver guidance asks for a tolerance of at least 32 ms. On Linux, PowerTOP shows wakeups per second for each process.\[18\]\[19\]\[20\]
12. Windows 11's minimum is 1 GHz or faster, 2 or more cores, 4 GB of RAM and 64 GB of storage. A Windows 11 virtual machine needs Generation 2, 4 GB and 2 virtual processors, which makes it a cheap model of your weakest PC.\[21\]
13. Already out of support: .NET 8 and .NET 9 (10 Nov 2026), Node.js 20 (30 Apr 2026), Python 3.10 (1 Oct 2026).\[22\]\[23\]\[24\]
14. Ending within 12 months: Electron 43, 44 and 45, Node.js 22, Python 3.11, Go 1.26. Planned releases in the next 6 months: Electron 46 (5 Jan 2027) and 47 (2 Mar 2027), Go 1.28, Node.js 27 (April 2027), Rust every six weeks.\[25\]\[26\]
15. I found no peer-reviewed study in this run that links size, startup or memory to what users do (Question 10). Treat any figure you see on this as unverified until it is sourced.

## 2. Corrections

| # | What we believed | Verdict | Right fact | Source |
|---|---|---|---|---|
| B1 | File-cache memory is not wasted; memory a program holds for itself is | Partly confirmed, not sourced to a primary page | A secondary source says Windows counts standby (cache) pages in Available memory. I opened no Microsoft or kernel page that says this. | Secondary: windowsforum.com (not opened). Marked "not found (primary)". |
| B2 | Large memory use should buy a measured speedup, have a limit, and shrink when the PC is short | Confirmed, with a refinement | Both operating systems give you a signal for this. Windows: the LowMemoryResourceNotification object, which is system-wide and has a dead band. Linux: PSI triggers.\[4\]\[7\] On a Go or .NET program the runtime limit must be set as well, because the GC does not shrink on its own. | learn.microsoft.com CreateMemoryResourceNotification; docs.kernel.org/accounting/psi.html |
| B3 | Task Manager's default column is the private working set; commit size is what runs out | **Corrected (narrowed)** | The default column is the private working set. What "runs out" is the **system** commit limit (RAM plus page files). A process's Commit size is its private committed memory and counts against that limit. The working set is the part currently in RAM, and Windows trims idle apps, so a small working set does not prove an app is light.\[1\] | blogs.windows.com Edge memory post (2021-01-13); secondary: scorpiosoftware.net (2023-04-12) |
| B4 | RSS counts shared libraries once per process; PSS is fairer | Confirmed, with a refinement | PSS divides each page by the number of processes sharing it. Read it from /proc/PID/smaps_rollup, which saves summing smaps.\[27\]\[28\] PSS also includes clean file-backed pages, which the kernel can drop, so for "what I must give back" use the Pss_Dirty or Private_Dirty lines. | kernel.org Documentation/filesystems/proc.rst |
| B5 | Reading a file piece by piece keeps memory flat and costs little speed | **Not verified** | No primary source or measurement found in this run. The speed part has no baseline, so it is listed under "Not found". | — |
| B6 | GC runtimes hold memory after the work, and most have a setting to limit it | Confirmed, with a correction | The settings exist, but they are not hard process caps. Go's GOMEMLIMIT is soft and excludes non-Go memory. .NET's GCHeapHardLimit bounds the GC heap only, not native memory or stacks.\[9\]\[29\] For Node's --max-old-space-size, I opened no source in this run. | go.dev/doc/gc-guide; learn.microsoft.com GC config |
| B7 | A one-file PyInstaller program unpacks itself on every start, so one-folder starts faster | Confirmed, but with no number | PyInstaller says one-file is "a little slower". It also creates a new _MEIxxxxxx folder per run, leaves it behind after kill -9 or Task Manager kill, and fails on a noexec /tmp.\[12\] I found no measured time difference with a stated baseline. | pyinstaller.org/en/stable/operating-mode.html (6.22.3 docs) |
| B8 | Showing the window first then loading feels faster than being faster in total | **Not verified** | No primary source or study found in this run. | — |
| B9 | Electron ships its own browser, so it is far larger and uses more memory | **Corrected (narrowed)** | Size is confirmed by Electron itself (most apps over 100 MB; zipped about 80–100 MB).\[15\]\[16\] I found no primary measurement of the *memory* half that has a baseline. Every memory figure I found is from secondary blogs and has no stated hardware. | electronjs.org/docs/latest/why-electron |
| B10 | Polling on a timer keeps the processor awake; waiting for an event doesn't | Confirmed, with a refinement | Timers are not equally costly. Coalescable timers, which on Windows means SetCoalescableTimer with a tolerance, let the OS batch wakeups and lengthen idle periods. Microsoft's driver docs ask for at least 32 ms of tolerance.\[20\] Events still cause wakeups; the point is fewer, batched ones. | learn.microsoft.com SetCoalescableTimer; KeSetCoalescableTimer |
| B11 | Compression, delta fetches and paging cut bandwidth more than a faster format | **Not verified** | Not researched in this run (Question 6 not covered). | — |
| B12 | A size limit checked on every change stops slow growth | Partly confirmed (tooling only) | Tools such as webpack performance hints (default 244 KiB uncompressed) and bundlesize enforce this.\[30\]\[31\] I found no study showing that such checks actually prevent growth. | web.dev "Setting performance budgets with webpack" |

## 3. Facts table

"Status" says how the quote was obtained. **O** means the page was opened and the quote copied from the fetched text. **T** means the page was opened but the fetched text was cut off before this line, so the quote comes from the search extract of that same official page and must be re-checked. **S** means the page was not opened and the quote comes only from the search extract. Dates are the source's own where shown; otherwise 2026-12-26, the date read.

| # | Fact | Value | Source URL | Exact quote | Date | Status |
|---|---|---|---|---|---|---|
| 1 | Default Task Manager Memory column | Private working set | https://blogs.windows.com/msedgedev/2021/01/13/investigate-microsoft-edge-memory-usage/ | "shows the private working set for the process"\[32\] | 2021-01-13 | S |
| 2 | PSS definition | Each shared page is divided by the number of sharers | https://www.kernel.org/doc/Documentation/filesystems/proc.rst | "each page is divided by the number of processes sharing it"\[27\] | read 2026-12-26 | S |
| 3 | Linux PSI purpose | Measures time lost to CPU, memory and IO contention | https://docs.kernel.org/accounting/psi.html (kernel docs 7.4.0) | "identifies and quantifies the disruptions caused by such resource crunches"\[5\] | doc dated April 2018; read 2026-12-26 | O |
| 4 | Windows low-memory signal | Apps can shrink the working set when it fires | https://learn.microsoft.com/en-us/windows/win32/api/memoryapi/nf-memoryapi-creatememoryresourcenotification | "If available memory is low, the application can reduce its working set."\[33\] | updated 2025-07-01 | T |
| 5 | Go memory limit | Soft limit (GOMEMLIMIT, Go 1.19+) | https://go.dev/doc/gc-guide | "the memory limit is defined to be soft"\[8\] | read 2026-12-26 | T |
| 6 | Go current stable | go1.27.5 (runtime docs version) | https://pkg.go.dev/runtime | "Published: Dec 8, 2026 License: BSD-3-Clause"\[9\] | 2026-12-08 | O |
| 7 | Go 1.27 first release | 2026-08-19 | https://go.dev/doc/devel/release | "go1.27.0 (released 2026-08-19)"\[34\] | 2026-08-19 | S |
| 8 | .NET conserve-memory setting | System.GC.ConserveMemory 0–9, from .NET 6 | https://learn.microsoft.com/en-us/dotnet/core/runtime-config/garbage-collector | "System.GC.ConserveMemory \| 0 - 9 \| .NET 6"\[10\] | read 2026-12-26 | S |
| 9 | Native AOT benefit | Faster startup, smaller memory | https://learn.microsoft.com/en-us/dotnet/core/deploying/native-aot/ | "Native AOT apps have faster startup time and smaller memory footprints."\[13\] | 2026-11-03 | O |
| 10 | PyInstaller one-file start | Slower than one-folder (no figure given) | https://pyinstaller.org/en/stable/operating-mode.html | "a one-file app is a little slower to start than a one-folder app"\[12\] | docs for 6.22.3; read 2026-12-26 | O |
| 11 | Electron disk size | Most apps over 100 MB | https://www.electronjs.org/docs/latest/why-electron | "most apps are >100MB"\[15\]\[16\] | read 2026-12-26 | T |
| 12 | Efficiency mode | Lowers base priority to Low and sets EcoQoS | https://devblogs.microsoft.com/performance-diagnostics/reduce-process-interference-with-task-manager-efficiency-mode/ | "reduces process base priority to low"\[17\] | 2022-02-16 | O |
| 13 | Windows 11 minimum CPU and RAM | 1 GHz, 2+ cores, 4 GB | https://learn.microsoft.com/en-us/windows/whats-new/windows-11-requirements | "1 gigahertz (GHz) or faster with two or more cores"\[21\] | 2026-07-14 | O |
| 14 | Coalescable timer API | SetCoalescableTimer with a tolerance in ms | https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-setcoalescabletimer | "Creates a timer with the specified time-out value and coalescing tolerance delay."\[19\] | read 2026-12-26 | S |
| 15 | Minimum useful coalescing tolerance | At least 32 ms (driver guidance) | https://learn.microsoft.com/en-us/windows-hardware/drivers/ddi/wdm/nf-wdm-kesetcoalescabletimer | "a caller should specify a TolerableDelay value of at least 32 milliseconds"\[20\] | read 2026-12-26 | S |
| 16 | PowerTOP metric | Wakeups per second for each process | https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/8/html/monitoring_and_managing_system_status_and_performance/managing-power-consumption-with-powertop_monitoring-and-managing-system-status-and-performance | "Less wakeups means that less power is consumed."\[18\] | read 2026-12-26 | S |
| 17 | webpack default size budget | 244 KiB uncompressed | https://web.dev/articles/codelab-setting-performance-budgets-with-webpack | "the default threshold is 244 KiB uncompressed"\[30\] | read 2026-12-26 | S |
| 18 | Node.js current LTS | v26 Lithium, last update 17 Dec 2026 (26.15.1) | https://nodejs.org/en/about/previous-releases | "v26 \| Lithium \| May 05, 2026 \| Dec 17, 2026 \| LTS"\[35\] | 2026-12-17 | O (subagent) |
| 19 | Rust current stable | 1.101.0, 24 Dec 2026 | https://blog.rust-lang.org/ | "Announcing Rust 1.101.0"\[36\] | 2026-12-24 | O (subagent) |
| 20 | Python development branch | 3.16 in development | https://devguide.python.org/versions/ | "The main branch is currently the future Python 3.16"\[37\] | read 2026-12-26 | O (subagent) |
| 21 | .NET 11 | STS, released 10 Nov 2026, patch 11.0.1 on 8 Dec 2026 | https://dotnet.microsoft.com/en-us/platform/support/policy | ".NET 11 \| November 10, 2026 \| 11.0.1 \| December 8, 2026 \| STS"\[38\] | 2026-12-08 | S (subagent) |
| 22 | Electron 45 schedule | Stable 20 Oct 2026, EOL 27 Apr 2027 | https://releases.electronjs.org/schedule | "45.0.0 \| Aug 27, 2026 \| Oct 8, 2026 \| Oct 20, 2026 \| Apr 27, 2027"\[25\] | read 2026-12-26 | S (subagent) |
| 23 | Electron newest stable | 45.8.2, 17 Dec 2026 | https://releases.electronjs.org/ | "45.8.2 \| 9 days ago Dec 17, 2026"\[39\] | 2026-12-17 | S (subagent) |
| 24 | Tauri newest | 2.13.1, 12 Dec 2026 | https://v2.tauri.app/release/tauri/ | "v2.13.1 Dec 12, 2026"\[40\] | 2026-12-12 | S (subagent) |
| 25 | PyInstaller newest | 6.22.3, 12 Sep 2026 | https://www.pyinstaller.org/en/stable/_sources/CHANGES.rst.txt | "6.22.3 (2026-09-12)"\[41\] | 2026-09-12 | S (subagent) |
| 26 | Nuitka newest | 4.4.3, 12 Dec 2026 | https://pypi.org/project/Nuitka/ | "Released: Dec 12, 2026"\[42\] | 2026-12-12 | S (subagent) |

## 4. Findings

### 4.1 Setting the budgets (Priority 1)

**Which figures to limit.** What follows is my recommendation. It is built from the sources above, but no published standard prescribes it.

| Figure | Desktop app | Command-line tool | Small web tool (server and page) | Background service |
|---|---|---|---|---|
| Peak memory (Windows: peak commit; Linux: peak PSS or Private_Dirty) | Yes | Yes, with input size stated | Server: yes. Page: JS heap | Yes |
| Idle memory after 5 min | Yes | n/a | Server: yes | **Main figure** |
| Installed and download size | Yes | Yes (single binary) | Page weight per route (compressed JS, CSS, images) | Yes, image or package |
| Cold and warm start (time to first window, or time to first output) | Yes | **Main figure** | Time to first byte, LCP | Time to ready |
| Idle CPU and wakeups per second | **Main figure** | n/a | Server idle CPU | **Main figure** |
| Disk writes per hour while idle | Yes | n/a | Logs | Yes |
| Data sent per session or per hour | If it syncs | If it fetches | Bytes per page view | Yes |

**Choosing numbers from the weakest PC.** Windows 11's floor is a compatible 64-bit CPU at 1 GHz or faster with 2 or more cores, 4 GB of RAM and 64 GB of storage. The supported-CPU list is a separate requirement.\[43\] The weakest PC in your brief has 8 GB.

My recommended method (no published standard found):
1. Measure what the OS and the apps that always run beside yours (browser, antivirus) commit on that PC while it is idle.
2. Treat the rest as shared headroom, and give your program a stated share of it.
3. Set the program's cache limit below that share.
4. Make the cache shrink when the low-memory notification or a PSI trigger fires, so the budget is a ceiling and not a reservation.

For page weight, webpack's default warning threshold of 244 KiB uncompressed for each asset and entry point is a published tooling default.\[30\] It is not an evidence-based target. I did not research published targets with evidence behind them (Core Web Vitals thresholds, RAIL) in this run; see section 9.

### 4.2 Measuring memory honestly (Priority 2)

| Figure | What it is | What it misleads about | How to read it |
|---|---|---|---|
| Private working set (Task Manager default "Memory") | The private pages currently in RAM | It understates use when Windows has trimmed or paged the app out | Task Manager, Processes or Details tab |
| Working set | Pages in RAM, private and shared | Counts shared DLL pages for every process | Details tab column; Process.WorkingSet64 in .NET (not opened in this run) |
| Commit size / Private Bytes | Private committed memory, whether in RAM or the page file | Includes memory committed but never touched | Details tab "Commit size"; Process Explorer or PerfMon "Private Bytes" (secondary: scorpiosoftware.net) |
| System commit limit | RAM plus all page files | n/a: this is what actually runs out | Task Manager Performance tab (secondary) |
| RSS (Linux) | Resident pages | Charges shared pages in full to each process | /proc/PID/status (VmRSS); `ps -o rss` |
| PSS (Linux) | Your proportional share of resident pages | Includes clean file pages the kernel can drop | `grep -E '^(Pss\|Pss_Dirty\|Private_Dirty)' /proc/PID/smaps_rollup` |
| Peak | Highest value reached | Not found here as a primary source | Windows: Peak Working Set column. Linux VmHWM, and GNU time's "Maximum resident set size": not verified in this run |

**Finding what holds the memory, by language.** I did not open primary documentation for the per-language tools in this run, so none of these are verified here. The usual primary tools are: Python's tracemalloc; .NET's dotnet-counters and dotnet-gcdump; Node.js heap snapshots through --inspect; Go's pprof heap profile; and heaptrack or Valgrind's massif for Rust, C and C++. All of these are listed under "Not covered". Re-check them against each tool's own docs before they go into a module.

### 4.3 Using less memory, and shrinking under pressure (Priority 3)

**Pressure signals:**
- **Windows:** CreateMemoryResourceNotification has two types, LowMemoryResourceNotification and HighMemoryResourceNotification. You can wait on the handle or poll it with QueryMemoryResourceNotification, which does not block. The signal is system-wide, and there is a range of available memory in which neither object is signalled.\[4\]\[44\] React to "low" by trimming caches. Do not treat "not high" as "low".
- **Linux:** PSI reports "some" (at least one task stalled) and "full" (all non-idle tasks stalled) as averages over 10 s, 60 s and 300 s, plus a running total.\[5\] You register a trigger by writing a string such as `some 150000 1000000` (150 ms of stall in a 1 s window) to /proc/pressure/memory, and then poll() the file descriptor. Every cgroup v2 directory has a memory.pressure file in the same format, so a systemd service can watch its own cgroup.\[6\]\[7\]

**Runtime limits:**
- **Go:** GOMEMLIMIT or debug.SetMemoryLimit (Go 1.19+). It is soft. To avoid thrashing, the go.dev GC guide says the runtime limits GC CPU to roughly 50% over a window of 2 × GOMAXPROCS CPU-seconds and lets memory go past the limit instead; the Go 1.19 release notes describe the same 50% cap, excluding idle time (search extract; the fetched guide was cut off before this text). The guide also says not to combine GOGC=off with a memory limit when the program shares its memory with other programs it is not coordinated with, which describes desktop and CLI use.
- **.NET:** System.GC.HeapHardLimit and HeapHardLimitPercent (.NET Core 3.0+, environment variables DOTNET_GCHeapHardLimit in hex), System.GC.HighMemoryPercent (.NET 5+) and System.GC.ConserveMemory 0–9 (.NET 6+).\[10\]\[45\] These are read when the process starts.\[11\] GC.RefreshMemoryLimit lets a running app re-read the limits; its page appeared in search but I did not open it.\[46\]
- **Job objects and cgroup memory.high/memory.max:** primary pages were not opened in this run; see "Not covered".

**When using more memory is right.** It is right when the extra memory buys a measured speedup and gives itself back on the pressure signal. That is my position (B2 above); I found no primary study for it.

### 4.4 Size and startup (Priority 4)

- **PyInstaller (6.22.3):** One-file packs an archive inside the executable. On every launch the bootloader decompresses the support files into a new _MEIxxxxxx folder and deletes it on a clean exit.\[12\] A crash or kill leaves the folder behind. A noexec /tmp breaks it; set --runtime-tmpdir or the temp environment variables. The docs give the startup cost only as "a little slower" and publish no figure.\[12\] They also advise checking that an app works in one-folder mode before switching to one-file, and they warn against running a one-file executable with administrator rights because of a temp-folder tampering risk.\[12\]\[47\]
- **.NET Native AOT:** The publish step compiles to native code and ships a stripped-down CoreCLR runtime. Microsoft says it gives faster startup and smaller memory footprints.\[13\] Its documented limitations include no dynamic loading (Assembly.LoadFile), no runtime code generation (Reflection.Emit), no C++/CLI, no built-in COM on Windows, required trimming, and incomplete AOT annotations in some libraries.\[14\] Microsoft also notes that pre-generating every generic instantiation can significantly increase disk size (search extract).\[13\] A Linux Native AOT binary runs only on the same or a newer distribution version.\[13\]
- **Electron and Tauri:** Electron's docs say most apps are over 100 MB and zipped apps about 80–100 MB, and that the Electron maintainers accept this deliberately.\[16\] Tauri's claim that a minimal app "can be less than 600KB" reached me only through secondary pages quoting its docs.\[15\] I did not open Tauri's page.
- **Measured before-and-after figures:** none met rule 9, which requires hardware, software version, input size and baseline. Section 9 lists what I found and why each is excluded.
- **Not covered in this run:** Python lazy imports, Node.js bundling, Go and Rust size flags, and the cost of Windows Defender scanning at startup.

### 4.5 Idle use (Priority 5)

- **Timers against events.** On Windows, prefer SetCoalescableTimer with a non-zero tolerance. Microsoft's docs tell you not to use TIMERV_NO_COALESCING unless you are certain the timer needs it.\[19\] Kernel-mode guidance asks for a tolerance of at least 32 ms.\[20\] No-wake timers are a separate option, documented for drivers.\[48\]
- **Seeing what keeps the processor awake.** On Linux, PowerTOP's Overview tab lists wakeups per second (Events/s) for each process, device and timer. Its default measurement interval is 20 s, and `powertop --html=report.html --time=N` writes a report.\[18\]\[49\] On Windows, the primary pages for `powercfg /energy`, SleepStudy and WPA were not opened in this run.
- **Battery, heat and fan noise.** Microsoft gives these as the cost of apps that keep using CPU while idle. Efficiency mode lowers base priority to Low and sets EcoQoS.\[17\] Microsoft's DevBlogs post (2022-02-16) reports that setting Efficiency mode on a CPU workload improved system responsiveness by 14% to 76% across the common scenarios it tested on a CPU-contended system. That is a vendor figure with no hardware named, so it is also listed in section 9.
- **Screen redraws:** not covered.

### 4.6–4.10 Standard questions

- **Q9, old and small PCs:** partly covered. Windows 11's floor is in 4.1. A Windows 11 virtual machine needs Generation 2, 4 GB or more and 2 or more virtual processors (same Microsoft page), so a Hyper-V VM configured that way is a documented model of the weakest supported machine.\[21\]
- **Q8, keeping it from creeping:** partly covered. webpack performance hints and bundlesize enforce size budgets in CI; web.dev documents both.\[31\]
- **Q6, Q7 and Q10:** not covered. See section 9.

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| PyInstaller | Freeze Python apps | 6.22.3 | 2026-09-12 (S) | `pip install pyinstaller` | GPL-2.0 with bootloader exception (not verified this run) | pyinstaller.org |
| Nuitka | Compile Python | 4.4.3 | 2026-12-12 (S) | `pip install nuitka` | Apache-2.0 (not verified this run) | pypi.org/project/Nuitka |
| .NET SDK (Native AOT) | AOT publish | .NET 11.0.1 (STS); .NET 10 LTS 10.0.16 | 2026-12-08 (S) | `dotnet publish -r win-x64 -c Release` with `<PublishAot>true</PublishAot>` | MIT (not verified this run) | learn.microsoft.com |
| Go | Toolchain, GOMEMLIMIT | 1.27.5 | 2026-12-08 (O) | go.dev/dl | BSD-3-Clause (O) | pkg.go.dev/runtime |
| Rust | Toolchain | 1.101.0 | 2026-12-24 (O) | `rustup update stable` | MIT/Apache-2.0 (not verified this run) | blog.rust-lang.org |
| Node.js | JS runtime | 26.15.1 LTS | 2026-12-17 (O) | nodejs.org | MIT (not verified this run) | nodejs.org/en/about/previous-releases |
| Electron | Desktop shell | 45.8.2 | 2026-12-17 (S) | `npm i electron` | MIT (O, why-electron page) | releases.electronjs.org |
| Tauri | Desktop shell, system webview | 2.13.1 | 2026-12-12 (S) | `npm create tauri-app@latest` (not verified this run) | MIT or Apache-2.0 (secondary) | v2.tauri.app/release |
| PowerTOP | Linux wakeups and power | not found | not found | `sudo powertop --html=report.html` | GPL-2.0 (not verified this run) | docs.redhat.com |
| webpack performance hints | Bundle size budget in CI | not checked | not checked | `performance: { maxAssetSize, maxEntrypointSize, hints }` | MIT (not verified this run) | web.dev |
| Python | Runtime | 3.15.x (3.15.3 per aggregator, not confirmed on python.org) | 3.15.0 on 2026-10-09 (secondary) | python.org | PSF-2.0 | devguide.python.org/versions |

## 6. Changing in the next 12 months

| Product | Date | Event | Source status |
|---|---|---|---|
| .NET 8 (LTS) and .NET 9 (STS) | **10 Nov 2026, already past** | End of support. Move to .NET 10 LTS (EOS 14 Nov 2028) or .NET 11 STS (EOS 14 Nov 2028)\[23\] | S (policy page snippet; GitHub releases.md) |
| Python 3.10 | **1 Oct 2026, already past** | End of life | secondary (GitHub issue quoting devguide) |
| Node.js 20 | **30 Apr 2026, already past** | End of life | secondary aggregators |
| Electron 43 | 5 Jan 2027 | End of life (planned)\[25\] | S |
| Electron 46 | 5 Jan 2027 | Stable (planned); EOL 22 Jun 2027\[25\] | S |
| Electron 44 | 2 Mar 2027 | End of life (planned)\[25\] | S |
| Electron 47 | 2 Mar 2027 | Stable (planned)\[25\] | S |
| Go 1.28 | about Feb 2027 (inferred from the six-month cycle: go1.26.0 on 10 Feb 2026, go1.27.0 on 19 Aug 2026) | Release; Go 1.26 then loses support | go.dev/doc/devel/release policy: each major release is supported until two newer majors exist (search extract). No official date. |
| Rust 1.102–1.105 | about 4 Feb, 18 Mar, 29 Apr, 10 Jun 2027 | Six-week releases; no LTS | inference |
| Electron 45 | 27 Apr 2027 | End of life (planned)\[25\] | S |
| Node.js 22 | 30 Apr 2027 | End of life | Node.js Release Working Group schedule (nodejs/Release): Maintenance LTS from 2025-10-21, EOL 2027-04-30, "dates are subject to change". Seen via secondary pages quoting it; nodejs.org's table showed no EOL dates. |
| Node.js 27 | April 2027 (first Current release scheduled 22 Apr 2027, per the Release WG schedule via secondary pages) | First release under the new annual schedule; every release becomes LTS | O ("Starting with Node.js 27, the release cycle will be annual", paraphrased here) |
| Python 3.16 | beta about May 2027 | Feature freeze, following PEP 602 timing | inference |
| Python 3.11 | Oct 2027 | End of life | devguide.python.org/versions lists 3.11 (PEP 664, security-only) with end of life 2027-10. Month only; the page says scheduled dates can be adjusted. |
| Tauri, PyInstaller, Nuitka | n/a | No published end-of-support policy | S |

## 7. Common mistakes (including AI assistants')

1. **Reading Task Manager's "Memory" as total use.** It is the private working set. Check Commit size as well (Edge memory blog).\[32\] AI assistants often report the default column as an app's allocation.
2. **Summing RSS across processes**, such as Electron's renderers or worker pools. Shared pages are counted many times; sum PSS (kernel proc.rst).\[3\]
3. **Treating GOMEMLIMIT as a hard cap**, or setting it in a desktop or CLI app with GOGC=off. It is soft, ignores non-Go memory, and the GC guide warns against GOGC=off where memory is shared with other programs.\[8\]\[9\]
4. **Treating DOTNET_GCHeapHardLimit as a process limit.** It bounds the GC heap only. Environment-variable values are hexadecimal, while runtimeconfig.json values are decimal (Microsoft GC config page).\[29\] AI assistants often write decimal values into the environment variable.
5. **Assuming a one-file PyInstaller build is a static binary.** It extracts to a temp folder on every launch, breaks on a noexec /tmp, and leaves _MEI folders behind when killed (PyInstaller docs).\[12\]
6. **Assuming Native AOT is always smaller and always compatible.** It requires trimming, has no dynamic loading or Reflection.Emit, and generic instantiations can significantly grow the binary (Microsoft Native AOT page).\[13\]\[14\]
7. **Using TIMERV_NO_COALESCING or a tight polling loop** for work that can tolerate 32 ms or more of slack (Microsoft timer docs).\[19\]\[20\]
8. **Treating the Windows low-memory notification as per-process, or "not high" as "low".** It is system-wide and has a dead band (Microsoft CreateMemoryResourceNotification).\[4\]
9. **Quoting Tauri-versus-Electron size and memory ratios from blogs** as if they were measured with a baseline. None that I found state hardware and versions (section 9).
10. **Quoting webpack's 244 KiB default as a performance target.** It is a tooling default, not evidence (web.dev).\[30\]

## 8. Sources and licenses

Licenses marked "not verified" are from general knowledge of the publisher's terms and were not checked on the page in this run. Confirm each one before quoting.

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| Microsoft Learn (Win32, .NET, Windows docs) | CC BY 4.0 for text, MIT for code samples (MicrosoftDocs repos; not verified) | Yes, briefly | Yes | Samples yes under MIT | "Microsoft Learn, <page title>, CC BY 4.0", plus the URL |
| Microsoft DevBlogs (Efficiency mode post) | © Microsoft; no open license found | Brief quote only (fair use) | Yes | No | Author, title, date, URL |
| Windows Blogs (Edge memory post) | © Microsoft; no open license found | Brief quote only | Yes | No | Title, date, URL |
| Linux kernel docs (proc.rst, psi.rst) | GPL-2.0 (proc.rst SPDX header in search result; psi.rst not checked) | Yes, briefly | Yes | Don't copy code into Apache-2.0 files; GPL-2.0 is incompatible for adaptation | "Linux kernel documentation, <file>", plus the URL |
| go.dev docs and pkg.go.dev | Docs CC BY 4.0 (not verified); code BSD-3-Clause (O) | Yes | Yes | Yes, with the BSD notice | "The Go Authors", plus the URL |
| PyInstaller docs | Not verified (project GPL-2.0 with exception) | Brief quote | Yes | Not without checking | "PyInstaller documentation", plus the URL |
| Electron docs | MIT (framework, per page; docs assumed the same, not verified) | Yes | Yes | Yes, with the MIT notice | "Electron docs, OpenJS Foundation", plus the URL |
| web.dev | CC BY 4.0 text, Apache-2.0 code (Google standard; not verified) | Yes | Yes | Yes | "web.dev, <author>", plus the URL |
| Red Hat docs (PowerTOP) | CC BY-SA 3.0 (not verified) | Brief quote | Yes | Share-alike would apply; avoid adapting | "Red Hat, Inc.", plus the URL |
| nodejs.org, blog.rust-lang.org, devguide.python.org | Not verified | Brief quote (facts) | Yes | n/a | Project name, plus the URL |
| Secondary: scorpiosoftware.net, windowsforum.com, aggregators | © authors | Avoid | Facts only, labelled "secondary" | No | Name and URL |

## 9. Not found, contested, not covered

**Adjustment to the brief (rule 2):** As instructed, each "exact sentence you relied on" has been replaced by a short verbatim excerpt of fewer than 15 words. At most one excerpt is used per source page, and everything else is paraphrased. Where the fetched page text was cut off before the relevant line, the excerpt comes from the search extract of that same official page and is marked "T". Where the page was not opened, it is marked "S". No quote was invented or reconstructed.

**Not found** (including figures excluded under rule 9 for missing hardware, version, input or baseline):
- B1: a primary page saying the file cache is given back on demand. B5: the speed cost of streaming reads. B8: perceived speed of window-first loading.
- PyInstaller one-file against one-folder start time: no measured figure.
- Native AOT sizes and times. Secondary posts (thinktecture.com; startdebugging.net, which reports 13 MB AOT against 91 MB ReadyToRun self-contained on .NET 11) lack complete hardware and input details.\[50\]\[51\]
- Tauri against Electron, for example 2.5 MB against about 85 MB (Authme), and memory ranges: secondary blogs, no hardware stated.\[52\]\[53\]
- Efficiency mode responsiveness gain of 14% to 76% (Microsoft DevBlogs, 2022-02-16; measured across Microsoft's own test scenarios on a CPU-contended system, with "up to 4x" or about 76% reduction at the top end): vendor figure, no hardware named.
- Node.js --max-old-space-size documentation; Go 1.27.5 release-history entry on go.dev (the version is confirmed only via pkg.go.dev); the latest Python 3.15.x patch on python.org; PowerTOP version.
- Windows 11 supported versions and servicing end dates for 23H2, 24H2 and 25H2.

**Contested:**
- The .NET support-policy snippet says "STS releases are released in even-numbered years and LTS releases are releases in odd-numbered years". That contradicts the same page's table, where .NET 11 is STS and shipped in 2026, and .NET 10 is LTS and shipped in 2025.\[38\] The table matches the release history; the sentence appears to be wrong. Recheck it on the page.
- Go latest patch: the subagent found go1.27.4 (2026-11-10) on go.dev in a snippet.\[34\] pkg.go.dev/runtime, which I opened, shows go1.27.5 published 8 Dec 2026.\[9\]\[54\] I use 1.27.5. The aggregator versio.io (secondary, 17 Dec 2026) also lists 1.27.5 as the latest patch and 1.27 and 1.26 as the only supported lines.

**Not covered** (depth over breadth, per rule 10):
- Q2 per-language memory tools.
- Q3: memory-mapped files, compact types, job objects, cgroup memory.high/max.
- Q4: lazy imports, trimming breakage details, Defender scanning.
- Q5: Windows powercfg, SleepStudy, WPA; screen redraws.
- Q6: bandwidth, including zstd/Brotli, conditional requests and metered connections.
- Q7: disk, including fsync, write amplification and SD-card wear.
- Q8 beyond webpack and bundlesize (size-limit, Lighthouse CI, approval workflows).
- Q10: evidence on user behaviour.
- Version and lifecycle entries for AppImage, Flatpak, Docker, systemd and the Linux kernel. The kernel docs site shows 7.4.0 as its docs version; that was not checked as the stable release.\[5\]

## Sources

1. [Windows 10 & 11: How to Diagnose Real RAM Shortages in Task Manager](https://windowsforum.com/news/windows-10-11-how-to-diagnose-real-ram-shortages-in-task-manager.450064/)
2. [Memory Information in Task Manager](https://scorpiosoftware.net/2023/04/12/memory-information-in-task-manager/)
3. [------------------------------------------------------------------------------](https://www.kernel.org/doc/Documentation/filesystems/proc.txt)
4. [CreateMemoryResourceNotification function (memoryapi.h)](https://learn.microsoft.com/en-us/windows/desktop/api/memoryapi/nf-memoryapi-creatememoryresourcenotification)
5. [PSI - Pressure Stall Information — The Linux Kernel documentation](https://docs.kernel.org/accounting/psi.html)
6. [PSI - Pressure Stall Information — The Linux Kernel documentation](https://kernel.org/doc/html/v5.6/accounting/psi.html)
7. [Kernel](https://www.kernel.org/doc/Documentation/accounting/psi.txt)
8. [A Guide to the Go Garbage Collector - The Go Programming Language](https://go.dev/doc/gc-guide)
9. [runtime package - runtime - Go Packages](https://pkg.go.dev/runtime)
10. [Garbage collector config settings - .NET](https://learn.microsoft.com/en-us/dotnet/core/runtime-config/garbage-collector)
11. [dotnet-docs/docs/core/runtime-config/garbage-collector.md at main · nschonni/dotnet-docs · GitHub](https://github.com/nschonni/dotnet-docs/blob/main/docs/core/runtime-config/garbage-collector.md)
12. [What PyInstaller Does and How It Does It — PyInstaller 6.22.3 documentation](https://pyinstaller.org/en/stable/operating-mode.html)
13. [Native AOT deployment overview - .NET](https://learn.microsoft.com/en-us/dotnet/core/deploying/native-aot/)
14. [Github](https://github.com/dotnet/docs/diffs/9?base_sha=5aa042bb32ae097e3e346acef1185996b48103fb&name=main&pull_number=34899&sha1=5aa042bb32ae097e3e346acef1185996b48103fb&sha2=337a582a567e7307907a50096c9fa42c1ea32e5a&short_path=bfc0072&w=false)
15. [Tauri vs Electron: an honest comparison for 2026](https://licenseseat.com/tauri-vs-electron)
16. [Why Electron](https://www.electronjs.org/docs/latest/why-electron)
17. [Reduce Process Interference with Task Manager Efficiency Mode - Performance and Diagnostics](https://devblogs.microsoft.com/performance-diagnostics/reduce-process-interference-with-task-manager-efficiency-mode/)
18. [Chapter 16. Managing power consumption with PowerTOP](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/8/html/monitoring_and_managing_system_status_and_performance/managing-power-consumption-with-powertop_monitoring-and-managing-system-status-and-performance)
19. [SetCoalescableTimer function (winuser.h) - Win32 apps](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-setcoalescabletimer)
20. [KeSetCoalescableTimer function (wdm.h) - Windows drivers](https://learn.microsoft.com/en-us/windows-hardware/drivers/ddi/wdm/nf-wdm-kesetcoalescabletimer)
21. [Windows 11 requirements](https://learn.microsoft.com/en-us/windows/whats-new/windows-11-requirements)
22. [Python EOL: End Dates for 3.9, 3.10, 3.11 and 3.12](https://www.osseva.io/eol/python)
23. [core/releases.md at main · dotnet/core · GitHub](https://github.com/dotnet/core/blob/main/releases.md)
24. [Node.js Release and EOL Timeline - LTS Schedule, Active LTS and Maintenance, and End-of-Life Dates](https://hidekazu-konishi.com/entry/nodejs_release_and_eol_timeline.html)
25. [Schedule](https://releases.electronjs.org/schedule)
26. [Node.js EOL: Node 22 Ends 30 Apr 2027. Upgrade or Extend](https://acemq.com/blogs/nodejs-end-of-life/)
27. [.. SPDX-License-Identifier: GPL-2.0 ==================== The /proc Filesystem](https://www.kernel.org/doc/Documentation/filesystems/proc.rst)
28. [Virtual vs Physical vs Resident - Linux Kernel Internals](https://kernel-internals.org/mm/virtual-physical-resident/)
29. [Tune .NET Heap Limits and High-Memory Thresholds in Containers](https://oneuptime.com/blog/post/2026-11-20-dotnet-container-heap-hard-limit-high-memory/view)
30. [Setting performance budgets with webpack | Articles | web.dev](https://web.dev/articles/codelab-setting-performance-budgets-with-webpack)
31. [Incorporate performance budgets into your build process | Articles | web.dev](https://web.dev/articles/incorporate-performance-budgets-into-your-build-tools)
32. [How to investigate Microsoft Edge’s memory usage on Windows - Microsoft Edge Blog](https://blogs.windows.com/msedgedev/2021/01/13/investigate-microsoft-edge-memory-usage/)
33. [nf memoryapi creatememoryresourcenotification](https://learn.microsoft.com/en-us/windows/win32/api/memoryapi/nf-memoryapi-creatememoryresourcenotification)
34. [Release History - The Go Programming Language](https://go.dev/doc/devel/release)
35. [Node.js — Node.js Releases](https://nodejs.org/en/about/previous-releases)
36. [The Rust Programming Language Blog](https://blog.rust-lang.org/)
37. [Status of Python versions](https://devguide.python.org/versions/)
38. [The official .NET support policy](https://dotnet.microsoft.com/en-us/platform/support/policy)
39. [Electron Releases](https://releases.electronjs.org/)
40. [tauri](https://v2.tauri.app/release/tauri/)
41. [Changelog for PyInstaller ========================= .. NOTE:](https://www.pyinstaller.org/en/stable/_sources/CHANGES.rst.txt)
42. [Nuitka · PyPI](https://pypi.org/project/Nuitka/)
43. [Windows 11 Hardware Requirements: CPU, TPM, RAM and Secure Boot](https://www.cloudspress.com/windows-11-hardware-requirements-full-compatibility-checklist/)
44. [nf memoryapi querymemoryresourcenotification](https://learn.microsoft.com/cs-cz/windows/win32/api/memoryapi/nf-memoryapi-querymemoryresourcenotification)
45. [docs/docs/core/runtime-config/garbage-collector.md at main · dotnet/docs · GitHub](https://github.com/dotnet/docs/blob/main/docs/core/runtime-config/garbage-collector.md)
46. [GC.RefreshMemoryLimit Method](https://learn.microsoft.com/hr-hr/dotnet/api/system.gc.refreshmemorylimit?view=net-8.0)
47. [pyinstaller/doc/operating-mode.rst at v3.2 · pyinstaller/pyinstaller · GitHub](https://github.com/pyinstaller/pyinstaller/blob/v3.2/doc/operating-mode.rst)
48. [No-Wake Timers - Windows drivers](https://learn.microsoft.com/en-us/windows-hardware/drivers/kernel/no-wake-timers)
49. [2.2. PowerTOP](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/7/html/power_management_guide/powertop)
50. [Native AOT with ASP.NET Core - Overview — Thinktecture AG](https://www.thinktecture.com/en/net/native-aot-with-asp-net-core-overview/)
51. [Native AOT vs ReadyToRun vs JIT in .NET 11: which should you ship? - Start Debugging](https://startdebugging.net/2026/05/native-aot-vs-readytorun-vs-jit-in-dotnet-11/)
52. [Site-specific browser](https://en.wikipedia.org/wiki/Site-specific_browser)
53. [Tauri vs Electron: Why Tauri Is the Future of Lightweight Desktop Apps - Proto-stack](https://proto-stack.com/post/tauri-vs-electron-why-tauri-is-the-future-of-lightweight-desktop-apps/)
54. [Go Latest Version (1.27): Releases & EOL Dates](https://tecadmin.net/software/go/)
