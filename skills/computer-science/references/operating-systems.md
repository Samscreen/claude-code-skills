# Operating systems

Read this for how Windows and Linux behave where programs go wrong: a file that's empty after a
power cut, a lock that vanished, memory refused with plenty free, a program killed for no stated
reason, a container that stalls, a slow timer, a process that won't die, and what to look at first
in a hang or a crash.

`performance-and-concurrency` holds profilers and task lifetimes, `resource-budgets` measuring
memory, `windows-program-cost` job objects, `windows-and-linux` paths and names, `docker-containers`
images, and `linux` and `windows-admin` running a host. It builds on programming in any language,
`error-handling`, and `computer-hardware` for what a drive promises.

## Rules

1. **Name the state before the cause.** A stuck thread is running, ready to run, or waiting, and you
   can read what it's waiting for. A dead one left an exit code. Guess after that.
2. **A successful call promises one thing.** Look it up below, and what it doesn't promise.
3. **After a failed `fsync`, never call it again and believe the 0.** Linux file systems mark the
   lost pages clean (fact `opr-fsync-clean`), and a later open sees no error. Write the data
   again from memory to a new file, or stop and recover from a log.
4. **Test durability by cutting a virtual machine's power.** Killing the program proves little, and
   a VM can't test the drive.
5. **Decide what happens when memory is refused, and when it isn't.** Windows refuses early; Linux
   says yes and kills later.
6. **Bound every wait, and know what a timeout leaves.**
7. **Pick the clock by the question:** what time it is, how long since, or how long including sleep.

### What each success means, and where it stops

| Step | Promises | Doesn't |
|---|---|---|
| `write`, `WriteFile`, then close | Other programs see it | Survive a power cut |
| `fsync`; `FlushFileBuffers` on Windows | This file's data is on the device, if the device is honest | The file's name in its folder on Linux (fact `opr-dir`) |
| Rename over the old file | Old or new, never half. Windows may refuse: in use | That the new one isn't empty after a power cut |
| Then `fsync` on the folder; on Windows, `MOVEFILE_WRITE_THROUGH` in the move | The rename itself lasts | The contents, if you didn't flush them |
| `ReplaceFileW` | Keeps the old file's permissions and streams | Any flush: its write-through flag is "not supported" (fact `opr-replace-flag`) |

- **Save a file:** write a temporary one **in the same folder**, flush, replace, then flush the
  folder. Skip the first flush and ext4 covers for you, by default and only when replacing a file
  (fact `opr-ext4-replace`).
- **`ReplaceFileW` errors 1176 and 1177 can leave no file under the real name.** Give a backup name,
  and never delete the temporary (fact `opr-replace-1177`). Check at start-up too: "no settings" may
  not mean a first run.
- **Give each record in a log its length and a checksum.** A cut leaves a torn last one: drop it.
- **On a network share,** renames and locks are the server's promise, and SQLite's write-ahead mode
  doesn't work at all (fact `opr-wal-net`).

```python
import os
import shutil
import tempfile
from pathlib import Path


def save(path: Path, data: bytes) -> None:
    """Leave the old file or the new, whole. On Windows a power cut may undo it."""
    path = path.resolve()  # through a symbolic link, not over it
    fd, name = tempfile.mkstemp(dir=path.parent, prefix=path.name, suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())  # FlushFileBuffers, on Windows
        if path.exists():
            shutil.copymode(path, name)  # a new one stays private
        os.replace(name, path)
    except BaseException:
        Path(name).unlink(missing_ok=True)
        raise
    if os.name == "posix":
        folder = os.open(path.parent, os.O_RDONLY)
        try:
            os.fsync(folder)
        finally:
            os.close(folder)


with tempfile.TemporaryDirectory() as d:
    p = Path(d, "settings.json")
    save(p, b"old")
    save(p, b"new")
    assert p.read_bytes() == b"new" and os.listdir(d) == ["settings.json"]
```

### The two systems side by side

| Subject | Windows | Linux |
|---|---|---|
| Memory promised | Counted when committed, up to RAM plus page files | By default only an absurd single request fails |
| When it runs out | Allocations fail, in whichever program asks next | The out-of-memory (OOM) killer picks a process, and says so in the kernel log |
| Priority inversion | AutoBoost raises the holder, critical sections included (fact `opr-autoboost`) | Nothing, for a default mutex. Set `PTHREAD_PRIO_INHERIT` on real-time threads |
| File locks | Belong to the handle and are enforced, but not on a mapped view | Advisory. A `fcntl` lock belongs to the process, and closing **any** handle to the file drops it (fact `opr-close-lock`) |
| Elapsed time, asleep | `QueryPerformanceCounter` counts sleep (fact `opr-qpc`) | `CLOCK_MONOTONIC` doesn't (fact `opr-mono`); `CLOCK_BOOTTIME` does |
| A 1 ms sleep | About 15.6 ms, unless asked for finer. Python's asks. Windows 11 may ignore that when its window is hidden (fact `opr-timer`) | About 1.1 ms (measured here) |
| Closing the terminal | `CTRL_CLOSE_EVENT`, then 5 seconds. Returning `TRUE` doesn't extend it | SIGHUP, which a program may catch |
| Killing a tree | Children live on. Use a job object | Children live on. Start a new session and kill the group, or its cgroup |

- **The lock trap is silent.** A library that opens and closes the locked file frees it: we watched
  a second process take it. Lock a separate file nothing else opens, or use `F_OFD_SETLK`.
- **A token timed with Python's `time.monotonic()`** looks fresh on a Linux laptop that slept for
  eight hours. Compare with the server's time, or use `CLOCK_BOOTTIME`.
- **A timeout on a pipeline kills the shell only.** Python's `run(..., shell=True, timeout=1)`
  raised after 1 s here and left `sleep` running. On Windows, if output is captured, it reads the
  pipe again, so it waits for the orphan to end.
- **A full pipe stops the writer,** at 64 KiB on Linux. Read both outputs, then wait for the exit.

### Containers are processes

- **A CPU limit is a budget per 100 ms, not fewer cores.** Threads spend it early, then all stop.
  Read `nr_throttled` in `cpu.stat`.
- **PID 1 ignores a signal it has no handler for** (fact `opr-pid1`), so a stop waits out the grace
  period, then kills. Handle SIGTERM, or run a small init.
- **The OOM killer takes one process, not the container,** unless `memory.oom.group` is set:
  Kubernetes sets it. A lone dead worker looks hung.

### Hang or crash: look here first

| You see | Windows | Linux | Usual meaning |
|---|---|---|---|
| Frozen, no processor use | Resource Monitor, "Analyze wait chain"; a dump | `cat /proc/PID/wchan`, `gdb -p`, `strace -f -p PID` | A lock, a full pipe, a server |
| Slow, high load, idle processor | Resource Monitor, disk queue | `/proc/pressure/io`; state `D` in `ps` | Storage. `D` can ignore `kill -9` until the read ends |
| Everything slow | `\Memory\% Committed Bytes In Use`, hard faults | `/proc/pressure/memory` | Memory. `full` is time when every busy task was stalled |
| "Can't find" or "denied" | Process Monitor, filter by name | `strace -f -e trace=%file` | The path it really tried |
| It vanished | Event Viewer, Application; `LocalDumps`, off until you set it | `coredumpctl`; `journalctl` for OOM | An exit code or signal |
| Fails after days | Handles, GDI objects in Task Manager | `fd` against `limits` in `/proc/PID/` | A leak |

**Take two dumps, 10 seconds apart, before the restart:** a stack that moved isn't stuck. A dump
holds passwords and customers' data. `strace`, `gdb` and dumps can stall a program: never use them
on one controlling a machine.

### Worked examples

Each was solved by formula and by stepping through time. The numbers are made up.

- **A container limited to 2 processors, on 16 cores.** One request runs 8 threads, 50 ms each.
  That's 400 ms of work, and the budget is 200 per 100 ms. They spend it in 25 ms, stop for 75, then
  finish in 25: **125 ms, against 50 with no limit.** At one request a second the graph says 20%
  busy. The cure is a higher limit.
- **A PC with 32 GB and a 256 GB drive, page file managed by Windows.** It grows to three times the
  RAM, but no more than an eighth of the volume (fact `opr-pagefile`): 30 GB, not 96. So commit
  stops near **62 GB**. One 40 GB request can fail sooner, before the file grows.

**Second checks:** Is the temporary file on the same volume? Who else opens the locked file? Is the
limit the process's, its group's or the machine's? Which user runs it?

## Mistakes

- **"The file system has a journal, so my data is safe."** By default it protects itself.
- **Reading back to check a write.** The answer comes from memory.
- **Turning the page file off for speed.** It lowers the commit limit.
- **`fork` in a program with threads,** then more than `exec`: another thread's lock stays shut.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Saves | A file truncated and rewritten in place, or renamed with no flush | `BLOCKER` | The save steps |
| Flush errors | `fsync` or `FlushFileBuffers` unchecked, or retried | `BLOCKER` | Rule 3 |
| Locks | A `fcntl` lock on a file the program opens elsewhere | `BLOCKER` | A separate lock file |
| Shared drive | A SQLite file opened over the network | `BLOCKER` | A database server |
| Stop signal | A container or service that never handles its stop | `GAP` | Handler, and a tested stop |
| Child processes | A timeout that kills one process | `GAP` | Job object, or process group |
| Clocks | Wall time subtracted to get a duration | `DRIFT` | Rule 7 |

## Why

### Treat a failed flush as lost data

- **The advice:** rewrite from your own copy or stop. Don't retry the call.
- **The reason:** ext4, XFS and Btrfs all marked the pages clean, so the next call has nothing to
  write, and succeeds.
- **What others do, and why:** most code retries, as for a network call. PostgreSQL did, and now
  stops and recovers from its log.
- **What it costs:** a crash you chose, and a log to recover from.
- **When to choose differently:** data you can fetch again needs no flush at all.

### Read the state before changing anything

- **The advice:** a dump, a wait reason and the pressure figures, then a restart.
- **The reason:** a restart destroys the only evidence of a fault that comes once a month.
- **What others do, and why:** they restart, because people are waiting.
- **What it costs:** two minutes.
- **When to choose differently:** if a stuck program controls something that can hurt people, those
  people make the machine safe first, by its own procedure.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `opr-fsync-clean` | Retrying a failed flush does nothing | [USENIX ATC 2020](https://www.usenix.org/system/files/atc20-rebello.pdf) | "all three file systems mark pages clean after fsync fails, rendering techniques such as application-level retry ineffective" | 2026-12-29 | 2028-12-29 |
| `opr-dir` | A new name needs its own flush | [fsync(2)](https://man7.org/linux/man-pages/man2/fsync.2.html) | "does not necessarily ensure that the entry in the directory containing the file has also reached disk" | 2026-12-29 | 2028-12-29 |
| `opr-replace-flag` | A flag that does nothing | [ReplaceFileW](https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-replacefilew) | "REPLACEFILE_WRITE_THROUGH 0x00000001 This value is not supported." | 2026-12-29 | 2027-12-29 |
| `opr-replace-1177` | A half-done replace | [ReplaceFileW](https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-replacefilew) | "The file to be replaced still exists with a different name." | 2026-12-29 | 2028-12-29 |
| `opr-ext4-replace` | ext4 forgives a missing flush | [Kernel, ext4](https://docs.kernel.org/admin-guide/ext4.html) | "the data blocks of the new file are forced to disk before the rename() operation is committed" | 2026-12-29 | 2027-12-29 |
| `opr-wal-net` | No write-ahead log on a share | [SQLite](https://www.sqlite.org/wal.html) | "WAL does not work over a network filesystem." | 2026-12-29 | 2028-12-29 |
| `opr-pagefile` | How far it grows | [Microsoft](https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/introduction-to-the-page-file) | "three times the physical memory or 4 GB (whichever is larger, but no more than one-eighth of the volume size)" | 2026-12-29 | 2027-12-29 |
| `opr-autoboost` | Windows lifts a lock's owner | [Priority inversion](https://learn.microsoft.com/en-us/windows/win32/procthread/priority-inversion) | "the priority of the owner is raised to the maximum priority of the waiter until it releases the resource" | 2026-12-29 | 2027-12-29 |
| `opr-close-lock` | Any close drops the lock | [SQLite](https://www.sqlite.org/howtocorrupt.html) | "will cancel all POSIX advisory locks on the same file for all threads and all file descriptors in the process" | 2026-12-29 | 2028-12-29 |
| `opr-mono` | Linux's clock stops asleep | [clock_gettime(2)](https://man7.org/linux/man-pages/man2/clock_gettime.2.html) | "This clock does not count time that the system is suspended." | 2026-12-29 | 2028-12-29 |
| `opr-qpc` | Windows' doesn't | [Time stamps](https://learn.microsoft.com/en-us/windows/win32/sysinfo/acquiring-high-resolution-time-stamps) | "including the time when the machine was in a sleep state such as standby, hibernate, or connected standby" | 2026-12-29 | 2028-12-29 |
| `opr-timer` | Hidden windows lose fine timers | [timeBeginPeriod](https://learn.microsoft.com/en-us/windows/win32/api/timeapi/nf-timeapi-timebeginperiod) | "Windows does not guarantee a higher resolution than the default system resolution" | 2026-12-29 | 2027-12-29 |
| `opr-pid1` | A container's first process | [pid_namespaces(7)](https://man7.org/linux/man-pages/man7/pid_namespaces.7.html) | "Only signals for which the \"init\" process has established a signal handler can be sent" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| [Microsoft Learn](https://learn.microsoft.com/en-us/windows/win32/) | Windows calls and limits | CC BY 4.0: quoted |
| [Kernel documentation](https://docs.kernel.org/), 7.4; [man-pages](https://man7.org/linux/man-pages/) | Linux | GPL-2.0 and others: short quotes |
| [SQLite](https://www.sqlite.org/) | Locks and shares | Public domain |
| [Rebello and others, 2020](https://www.usenix.org/system/files/atc20-rebello.pdf) | Failed flushes | Authors': short quote |

"Measured here" is Linux 6.18 with Python 3.13, in a virtual machine. Nothing ran on Windows. A
claim with no fact beside it is general knowledge, unchecked. No operating-systems specialist has
reviewed this.
