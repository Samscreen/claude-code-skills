# Resource budgets

Read this for limiting what a program uses: memory, installed size, start-up time, idle work,
network traffic and disk writes; measuring them on Windows and Linux; a memory cache that earns its
RAM, a program that keeps growing, a slow start or a busy idle; and a check in CI that stops growth.

Finding slow code is `performance-and-concurrency`'s, proving a speedup `benchmarking`'s, and a
cache's expiry `caching`'s. Installers and publishing are `windows-app-shipping`'s, native AOT
`csharp-coding`'s, and `lazy import` `python-versions`'.

## Rules

1. **Write the budgets down before the first release,** each with its number and command.
2. **Take the numbers from the weakest PC that must run it,** with what people keep open on it.
3. **Budget commit on Windows and PSS on Linux,** and record the peak.
4. **Spend RAM only where it buys a measured speedup.** Each large use has a byte limit, shrinks
   when the PC runs short, and goes when nobody is using it.
5. **Let the system's file cache work first.** Cache slow results, not copies of files.
6. **Read in pieces** anything whose size you don't choose.
7. **Do no work when idle.** Wait for an event; a hidden window needs no refresh.
8. **Send nothing twice:** compress text, and answer an unchanged request with a 304.
9. **Hold the budgets in CI,** in a file that only a reviewed change can raise.

### Which figures to limit

| Figure | Desktop | Command line | Small web tool | Background service |
|---|---|---|---|---|
| Peak memory, on the largest real input | Yes | Yes | Yes | Yes |
| Memory after 10 idle minutes | **First** | | Yes | **First** |
| Time to usable window or first output | Yes | **First** | | Yes |
| Installed size | Yes | Yes | | |
| CPU and wake-ups when idle | Yes | | Yes | Yes |
| Bytes per page view or sync | If it syncs | | **First** | If it syncs |

The choice is ours. For the numbers:

- **Memory:** on the weakest PC, open what people keep open and note what's still available. Your
  peak takes a quarter of that at most. With no old PC, use a virtual machine at Windows 11's
  minimum, 4 GB and two processors (fact `rb-win11`).
- **Start-up:** Microsoft puts an app's launch at 1 to 3 seconds (fact `rb-launch`). Give a
  command-line tool people run in loops 0.2 seconds, our figure.
- **Size:** today's build plus 10%.

### Measure memory honestly

| Figure | What it tells you | Windows | Linux |
|---|---|---|---|
| Commit | All private memory promised to it, in RAM or not. It's what runs out (fact `rb-commit-limit`) | Task Manager, Details, "Commit size" | No equal |
| Private working set | Only what's in RAM now. Windows trims a quiet program's (fact `rb-release`), so small isn't light | Task Manager's Memory column (fact `rb-taskman`) | `Private_Dirty`, below |
| Working set, RSS | Shared pages in full for each process: never add it up | `WS` in `Get-Process` | `ps -o rss= -p 1234` |
| PSS | Shared pages split between their users: add this up | None | `Pss`, below |
| Peak | The most it held | Below | `/usr/bin/time -v ./tool`; `VmHWM` in `/proc/1234/status` |

```sh
grep -E '^(Pss|Private_Dirty):' /proc/1234/smaps_rollup
```

```powershell
Get-Process -Id 1234 | Format-List PagedMemorySize64, PeakPagedMemorySize64
```

Despite their names, those two are commit and its peak (fact `rb-win-peak`). Read them before the
program ends. Measure a process pool or an Electron app with all its processes.

### Use RAM on purpose

Free RAM is worth spending. For each large use, write beside the code what it holds, what it saves,
its limit, and when it shrinks.

1. **Time the work again without your cache.** Both systems already keep read files in spare RAM and
   give it up on demand (fact `rb-filecache`). If the second run is fast enough, add nothing.
2. **Measure at 32, 64, 128 and 256 MB.** Stop where doubling the cache saves under 5%.
3. **Make the limit depend on what's free,** so the cache shrinks by itself.
4. **Empty it after 10 to 30 minutes unused.** Microsoft calls this a better strategy than waiting
   for Windows' low-memory signal, unless it's expensive to rebuild (fact `rb-release`).

```python
import time
from collections import OrderedDict

import psutil


class ResultCache:
    """Keeps results up to max_bytes, fewer when RAM is short, none when unused."""

    def __init__(self, max_bytes: int) -> None:
        self._max = max_bytes
        self._items: OrderedDict[str, bytes] = OrderedDict()
        self._size, self._used = 0, time.monotonic()

    def get(self, key: str) -> bytes | None:
        self._used = time.monotonic()
        if key in self._items:
            self._items.move_to_end(key)
        return self._items.get(key)

    def put(self, key: str, value: bytes) -> None:
        self._size -= len(self._items.pop(key, b""))
        if len(value) > self._max // 4:
            return  # one huge result mustn't push out the rest
        self._size += len(value)
        self._items[key] = value
        self._used = time.monotonic()
        self.shrink()

    def shrink(self) -> None:
        """Call each minute too, from a timer that stops when this is empty."""
        limit = min(self._max, psutil.virtual_memory().available // 4)
        if time.monotonic() - self._used > 600:
            limit = 0
        while self._size > limit:
            self._size -= len(self._items.popitem(last=False)[1])
```

It's for one thread; add a lock for more.

- **A large file read at random:** map it. With 200 MB mapped and every page touched,
  `Private_Dirty` stayed at 3 MB here, against 203 MB once loaded.
- **A large file read once:** pieces of about 1 MB. Hashing 600 MB in Python peaked at 14 MB here,
  against 611 MB read whole, and was no slower.
- **One huge job in a long-lived program:** run it in a child process. Its exit gives it all back.

### Find what holds the memory

| Language | What holds it | A limit |
|---|---|---|
| Python | `tracemalloc.start()`, then `take_snapshot().statistics("lineno")`; compare two for growth | None; bound the data |
| .NET | `dnx dotnet-gcdump collect -p 1234`, then `report` on the file; it pauses the program | `System.GC.ConserveMemory`, 0 to 9; `GCHeapHardLimit`, the GC's heap only (fact `rb-net-gc`) |
| Node.js | `node --heapsnapshot-signal=SIGUSR2 app.js`, then `kill -USR2`; on Windows, `v8.writeHeapSnapshot()`. Chrome's DevTools opens it | `--max-old-space-size=512`, in MiB |
| Go | `pprof.WriteHeapProfile`, then `go tool pprof -top heap.pb.gz` | `GOMEMLIMIT=512MiB`, a soft one (fact `rb-go`) |
| Java | `jcmd 1234 GC.class_histogram` | `-Xmx512m` |
| C, C++, Rust | `valgrind --tool=massif ./app`, then `ms_print` | None |

- **Go's own guide says not to build that limit into a desktop or command-line program** (fact
  `rb-go`). Set it for a service on a machine you control.
- **In systemd, set `MemoryHigh=`, with `MemoryMax=` above it.** The first slows the service and
  takes memory back; the second kills (fact `rb-systemd`).

### Size and start-up

- **Python:** ship a folder, not one file, which unpacks at every start (fact `ship-pyi-onefile`). A
  small program took 85 ms to start as a folder and 239 ms as one file here.
  `python -X importtime app.py` shows which import is slow.
- **.NET:** Windows Forms and WPF can't be trimmed (fact `cs-trim-ui`). `PublishReadyToRun` cuts
  start-up work, and makes each assembly two to three times larger (fact `rb-r2r`).
- **A browser inside:** most Electron apps pass 100 MB; Tauri borrows Windows' web view, saving
  disk, not memory (facts `rb-electron`, `wpc-bench`).
- **Show the window first, then load.** Move update checks and network calls after it. Time the
  first start after a reboot too: it's the slow one.

### Idle, network and disk

- **Idle:** use a file watcher or a push from the server, not a timer that looks. Timers firing
  every few seconds keep the processor awake (fact `rb-idle`). Stop them when the window is hidden.
- **Measure it on Windows,** minimized, as administrator: `wpr -start power -filemode`, five
  minutes, `wpr -stop idle.etl`. In Windows Performance Analyzer the program's `Cswitch` count
  should be near zero (fact `rb-idle`). `powercfg /energy` reports on the whole PC. On Linux, run
  this twice, a minute apart; the number should barely move:

```sh
awk '/^voluntary/ {n += $2} END {print n}' /proc/1234/task/*/status
```

- **Compression:** 1,000 orders as JSON went from 125 KB to 15 KB with gzip. nginx leaves it off,
  and then compresses only HTML until `gzip_types` names the rest (fact `rb-nginx`). `web-speed` has
  each server's settings, and what to leave out.
- **Unchanged data:** send an `ETag`, compare it with `If-None-Match`, and answer 304 with no body.
  A list that polls asks only for rows changed since the last answer.
- **Disk:** put a batch of writes in one transaction, since each commit waits for the drive. Write
  settings when they change, not on a timer.

### Stop slow growth in CI

`budgets.json` holds each limit, such as `{"dist/ExampleApp": 40000000}`. Run this after the build:

```python
import json
import sys
from pathlib import Path

failed = False
for name, limit in json.loads(Path("budgets.json").read_text(encoding="utf-8")).items():
    path = Path(name)
    files = path.rglob("*") if path.is_dir() else [path]
    size = sum(f.stat().st_size for f in files if f.is_file())
    state = "MISSING" if size == 0 else "OVER" if size > limit else "ok"
    failed |= state != "ok"
    print(f"{name}: {size:,} of {limit:,} bytes, {state}")
sys.exit(failed)
```

- **To raise a limit on purpose,** change `budgets.json` in the same pull request and say what the
  growth buys. Lower it when the program shrinks.
- **For JavaScript,** the size-limit package checks the compressed size.
- **Peak memory** can fail a build too, with 10% to spare. Time on a shared runner can't.

## Mistakes

- **"It uses 40 MB," from Task Manager** with the window minimized. Read Commit size.
- **Calling Go's or .NET's setting a cap on the process.** Both leave out native memory.
- **Raising the budget to turn CI green,** with no reason given.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| No budgets | No file naming figures and limits | `GAP` | Rules 1 and 2 |
| A cache with no byte limit, or no measured gain | A dict that only grows; no numbers beside it | `GAP` | Rule 4 |
| Whole-file reads | `read()` or `ReadAllBytes` on a file someone else chose | `GAP` | Pieces, or a map |
| Work when idle | A short timer that never stops; voluntary switches climbing | `DRIFT` | Events; stop when hidden |
| Growth nobody approved | No size check | `GAP` | The CI check |

## Why

### RAM on purpose

- **The reason:** empty RAM helps nobody, and the system fills it with files it can drop. What a
  program holds privately can only be paged out, which slows every program on the PC.
- **What it costs:** a measurement per cache, and a slower first use after it empties.
- **When to choose differently:** keep a cache that takes many seconds to rebuild, and count it in
  the idle budget. A service alone on its machine can take a fixed share.

### The weakest PC, and the right figure

- **The reason:** a developer's PC hides every problem here. Commit and PSS compare between
  versions; the working set moves with whatever else is running.

### Budgets in CI

- **The reason:** no single change looks big, and a limit makes the one that crosses it explain
  itself. This is our practice: we found no study of it.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `rb-taskman` | Task Manager's Memory column is the private working set | [Edge blog](https://blogs.windows.com/msedgedev/2021/01/13/investigate-microsoft-edge-memory-usage/) | "column in the Processes or Details tab shows the private working set for the process" | 2026-12-27 | 2027-12-27 |
| `rb-commit-limit` | Commit is limited to RAM plus page files | [Page files](https://learn.microsoft.com/troubleshoot/windows-client/performance/introduction-to-the-page-file) | "the system and processes might not get committed memory" | 2026-12-27 | 2027-12-27 |
| `rb-win-peak` | .NET's paged sizes are commit | [.NET source](https://raw.githubusercontent.com/dotnet/runtime/main/src/libraries/System.Diagnostics.Process/src/System/Diagnostics/ProcessManager.Windows.cs) | "PageFileBytesPeak = (long)pi.PeakPagefileUsage" | 2026-12-27 | 2027-12-27 |
| `rb-filecache` | Cached files give way on demand | [Linux](https://docs.kernel.org/admin-guide/mm/concepts.html), [Windows](https://learn.microsoft.com/windows-hardware/test/assessments/results-for-the-memory-footprint-assessment) | "The pages that can be freed at any time" and "Standby memory becomes available as an application needs it." | 2026-12-27 | 2027-12-27 |
| `rb-release` | Free unused memory; idle programs are trimmed | [Memory and disk](https://learn.microsoft.com/windows/apps/develop/performance/disk-memory) | "a better strategy may be to free memory after a period of not being used" and "policies to age out pages from the process working sets" | 2026-12-27 | 2027-12-27 |
| `rb-win11` | Windows 11's minimum, and a VM's | [Requirements](https://learn.microsoft.com/windows/whats-new/windows-11-requirements) | "Memory: 4 GB or greater. Processor: Two or more virtual processors." | 2026-12-27 | 2027-06-27 |
| `rb-launch` | Microsoft's range for a launch | [Responsiveness](https://learn.microsoft.com/windows/apps/develop/performance/responsive) | "1 - 3 sec Launching the app" | 2026-12-27 | 2027-12-27 |
| `rb-net-gc` | The hard limit covers the GC's heap | [GC settings](https://learn.microsoft.com/dotnet/core/runtime-config/garbage-collector) | "for the GC heap and GC bookkeeping" | 2026-12-27 | 2027-06-27 |
| `rb-go` | Soft, and not for a CLI or desktop program | [GC guide](https://go.dev/doc/gc-guide) | "the memory limit is defined to be soft" and "Don't use the memory limit when deploying to an execution environment you don't control" | 2026-12-27 | 2027-06-27 |
| `rb-systemd` | Slowed first, killed last | [systemd](https://www.freedesktop.org/software/systemd/man/latest/systemd.resource-control.html) | "use MemoryMax= as the last line of defense" | 2026-12-27 | 2027-12-27 |
| `rb-r2r` | ReadyToRun: quicker start, larger files | [ReadyToRun](https://learn.microsoft.com/dotnet/core/deploying/ready-to-run) | "two to three times larger" | 2026-12-27 | 2027-06-27 |
| `rb-electron` | What each carries | [Electron](https://www.electronjs.org/docs/latest/why-electron), [Tauri](https://v2.tauri.app/start/) | "most apps are >100MB" and "doesn't need to bundle a browser engine" | 2026-12-27 | 2027-06-27 |
| `rb-idle` | Timers, and how to see them | [Power](https://learn.microsoft.com/windows/win32/power/about-power-management), [tracing](https://learn.microsoft.com/windows/apps/develop/performance/power) | "Timers that fire every few seconds keep the CPU active." and "Ideally these are as close to 0 as possible" | 2026-12-27 | 2027-12-27 |
| `rb-nginx` | Off, and HTML only | [gzip](https://nginx.org/en/docs/http/ngx_http_gzip_module.html) | "Default: gzip off;" and "Default: gzip_types text/html;" | 2026-12-27 | 2027-12-27 |

## Sources

| Source | Used for | License |
|---|---|---|
| Microsoft Learn; Edge blog | Windows, .NET, compression | CC BY 4.0; all rights reserved: short quotes |
| [Kernel's /proc page](https://www.kernel.org/doc/Documentation/filesystems/proc.rst), systemd | PSS, limits | GPL-2.0; LGPL-2.1: short quotes |
| Node.js, Go, .NET source, Electron, Tauri, nginx | Each one's facts | MIT, BSD or Apache-2.0: short quotes |
| [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), [SQLite](https://www.sqlite.org/faq.html) | 304, commits | IETF Trust; public domain: short quotes |
| This repository's own runs, 2026-12-27, on Linux | What was timed or sized here | Our own words |
