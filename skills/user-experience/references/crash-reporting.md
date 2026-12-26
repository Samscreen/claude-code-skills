# Crash reporting

Read this for finding out why a desktop program crashed on someone else's machine, in Python, Qt
(PySide6) or .NET: which hook sees what, dumps, symbols for packaged builds, a collector a small
team can host, and the file a person sends by hand.

A report button, issue forms and consent are `feedback-loop`'s; packaging, the `coding` skill's
`windows-app-shipping`; opening a dump in WinDbg, the `operations` skill's `log-analysis`.

"Tested here" means run on Linux on 2026-12-26, with Python 3.13.18 and 3.15.0b4, PySide6 6.12.1
and .NET 10.0.16. Nothing here was run on Windows.

## Rules

1. **Install the crash log first, before the toolkit is imported,** and write to a file. A
   windowed build has no `sys.stderr` (fact `crash-pyi-none`), and `faulthandler.enable()` with
   no file then raises `RuntimeError` (tested here).
2. **Keep the faulthandler file open for the whole run** (fact `crash-fh-open`). Closed, its
   number goes to the next file opened: in our test the trace landed in the user's document.
3. **Set every hook,** since each sees one kind of failure (the table below), and test each by
   crashing the packaged program on purpose.
4. **Send nothing by itself.** On the next start, offer the last file, shown in full.
5. **Treat a dump as the user's data,** whatever its type (fact `crash-minidump-pii`). Never
   ask for one in a public issue.
6. **Before an SDK sends anything, turn its collection down** and read one captured event.
   Sentry's Python SDK sends local variables unscrubbed (fact `crash-sentry-locals`).
7. **Upload native debug files before the release ships,** to the project that gets its crashes
   (fact `fl-sentry-symbols`), and keep every Xcode archive (fact `fl-apple-archive`).

### Which hook sees what

| Failure | Python and PySide6, tested here | .NET, tested here |
|---|---|---|
| Uncaught on the main thread | `sys.excepthook` | `AppDomain.UnhandledException` |
| Uncaught in a thread | `threading.excepthook`; the program runs on | The same event; the program ends |
| In a Qt slot, `QThread.run` or an override | `sys.excepthook`; the program runs on | |
| In `__del__` | `sys.unraisablehook` | |
| In a task nobody awaits | | `UnobservedTaskException`, only after garbage collection |
| Bad memory access in native code | `faulthandler` | No event: only a dump |
| Stack overflow, `FailFast` | | No event: only a dump |
| Qt's own fatal message | The message handler, then `faulthandler` | |
| Killed, or `os._exit` | Nothing: the file has no `end` line | Nothing |

An empty cell wasn't tested or doesn't apply. Windows Forms sends main-thread exceptions to
`Application.ThreadException` instead (fact `crash-net-event`): set that too.

### The Python crash log

```python
"""Write what crashes this program to one local file. Sends nothing."""

from __future__ import annotations

import atexit
import faulthandler
import platform
import sys
import threading
import traceback
from datetime import UTC, datetime
from pathlib import Path
from types import TracebackType
from typing import TextIO

_file: TextIO | None = None  # stays open: faulthandler writes to it in a crash


def note(kind: str, text: str) -> None:
    if _file is not None:
        _file.write(f"--- {kind} {datetime.now(UTC):%Y-%m-%dT%H:%M:%SZ}\n{text}\n")
        _file.flush()


def failed(kind: str, exc: BaseException | None) -> None:
    if exc is not None and not isinstance(exc, (KeyboardInterrupt, SystemExit)):
        note(kind, "".join(traceback.format_exception(exc)))


def install(path: Path, version: str) -> None:
    """Call once, first thing in the program, with a path that is new for each run."""
    global _file
    path.parent.mkdir(parents=True, exist_ok=True)
    _file = path.open("w", encoding="utf-8")
    note("start", f"{version} | {platform.platform()} | Python {platform.python_version()}")
    faulthandler.enable(file=_file)
    atexit.register(note, "end", "exited")

    def uncaught(
        kind: type[BaseException], exc: BaseException, trace: TracebackType | None
    ) -> None:
        failed("uncaught", exc)
        sys.__excepthook__(kind, exc, trace)

    sys.excepthook = uncaught
    threading.excepthook = lambda args: failed("thread", args.exc_value)
    sys.unraisablehook = lambda args: failed("unraisable", args.exc_value)
```

Give each run its own file and keep the last ten. Qt allows one message handler, which must be
reentrant (fact `crash-qt-handler`), so only write in it:

```python
from PySide6.QtCore import QMessageLogContext, QtMsgType, qInstallMessageHandler

import crashlog


def on_qt(kind: QtMsgType, context: QMessageLogContext, message: str) -> None:
    crashlog.note(f"qt {kind.name}", message)


qInstallMessageHandler(on_qt)
```

A hook can run on a worker thread, so never open a dialog from it: signal the main thread. For a
freeze, `faulthandler.dump_traceback_later()` writes every thread's stack after a delay.

### .NET

Set both events first in `Main`, and log `e.ExceptionObject` and `e.Exception`. Neither comes for a
stack overflow or an access violation (fact `crash-net-event`), so those need a dump:

- **`DOTNET_DbgEnableMiniDump=1`** turns dumps on; type 2, heap, is the default (fact
  `crash-net-dump`). The runtime reads it at start, so a launcher or an administrator sets it.
- **Type 3, triage, should leave out paths and passwords** (fact `crash-net-triage`). Ours didn't.
- **`dotnet-dump collect` takes a full dump** unless told otherwise (fact `crash-net-collect`).
- **A single-file or Native AOT program writes only full dumps** (fact `crash-net-single`): asked
  for type 3, our self-contained single-file build wrote none.
- **Windows' own LocalDumps** are off by default, need an administrator, and skip a program with
  its own reporter (fact `fl-wer-localdumps`): for your machines, not users'.

### What a dump gives away

Tested here, with .NET 10.0.0: one secret typed in, one in an environment variable, one on the
command line, then a crash and a search of the file.

| Dump | Size | Typed in | Environment | Command line |
|---|---|---|---|---|
| .NET full; heap | 159 MB; 74 MB | Yes | Yes | Yes |
| .NET mini; triage | 8 MB | Yes | Yes | Yes |
| Linux core, as set by default | 0.5 MB | Yes | Yes | Yes |
| Linux core, `coredump_filter` at 0 | 0.05 MB | No | No | Yes |
| Linux, after `prctl(PR_SET_DUMPABLE, 0)` | None written | | | |

- **Smaller isn't cleaner.** Microsoft promises nothing even for Windows' smallest type (fact
  `crash-win32-type`). Wiping our own copies left one in the input buffer.
- **A filter helps, and proves nothing.** Breakpad can take strings out of stacks (fact
  `crash-breakpad-clean`). Search a dump of your own for a planted secret before trusting one.

### What a packaged build's traceback shows

Tested here with 3.13. Pure Python needs no symbol files, only the tagged source.

- **PyInstaller 6.22.3, one file:** relative file name, function and line, with no source text.
- **Nuitka 4.4.4, accelerated:** the same for exceptions, but with the build machine's full path,
  so build in a neutral folder. In a native crash, the line of the compiled frame was wrong.
- **Compiled extensions, C++ and Qt itself** need debug files: a PDB, a dSYM or ELF debug info.
  Sentry and Bugsink don't process earlier crashes again (facts `fl-sentry-symbols`,
  `crash-bugsink-late`).

### Native crashes, and a server to receive them

In C++, sentry-native uses Crashpad by default (fact `crash-native-backend`): ship its handler
program beside yours. What you'd host:

| Collector | Memory | License | Native dumps |
|---|---|---|---|
| A file sent by hand | None | None | Too private to post |
| GlitchTip 7.0.3 | 512 MB, plus PostgreSQL 15 (facts `crash-glitchtip-ram`, `crash-glitchtip-7`) | MIT | Yes; Windows PDBs match since 7.0 (fact `crash-glitchtip-7`) |
| Bugsink 2.7.3 | No official figure found | PolyForm Shield: source available, no competing use | Yes; only Linux x86-64 tested end to end (fact `crash-bugsink-late`) |
| Sentry self-hosted | 16 GB plus 16 GB swap (fact `crash-sentry-host`) | FSL | Yes |

All three take Sentry's SDKs, so moving changes one address. In Python, start from:

```python
import sentry_sdk

sentry_sdk.init(
    dsn="https://CHANGEME@errors.example.com/1",
    server_name="unset",
    data_collection={"stack_frame_variables": False, "user_info": False},
)
```

By default our captured event held the host name, full paths, the installed packages and a local
variable named `password`, value included. These settings removed the host name and variables;
strip the paths and packages in `before_send`.

### The file a person sends

- **Holds:** version and build, OS, the crash log, the last 200 log lines, and their own words.
- **Leaves out:** dumps, screenshots they didn't add, their files' names and contents, environment
  variables, command lines, and home-folder, host and user names. Strip the home path as you
  build the file: `faulthandler` writes it past any hook (tested here).

## Mistakes

- **`with open(...) as f: faulthandler.enable(f)`:** the file closes while the handler lives on.
- **Trusting `UnobservedTaskException`:** our program exited first, and nothing was logged.
- **Reading a missing trace as no crash.** A file with no `end` line is the evidence.
- **Hosting a collector and never patching it.**

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Crash data sent with no consent or preview | SDK `init` at start; no prompt | `BLOCKER` | Ask first; show it |
| Variables or host names in events | One captured event | `BLOCKER` | Turn collection down |
| Dumps posted publicly | Issue form, old issues | `BLOCKER` | A private channel |
| `faulthandler` with no file, or a closed one | Its `enable` call | `DRIFT` | An open file |
| A hook missing | The table above | `GAP` | Set and test it |
| Debug files uploaded after release | The release job | `GAP` | Upload first |

## Why

### A local file before a server

- **The reason:** a file needs no server and no patches, and its sender sees what goes. **Others**
  upload to a collector. **The cost:** you hear only from people who send it.
- **Choose differently** past a few hundred users, or with native code of your own: host
  GlitchTip, for its open-source license and small memory.

### Symbols before release

- **The reason:** a native crash without symbols shows addresses, and isn't processed again (fact
  `fl-sentry-symbols`). **The cost:** a release step and storage. **Choose differently** for pure
  Python, or managed .NET on the desktop.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `crash-fh-open` | The file must stay open | [faulthandler](https://docs.python.org/3/library/faulthandler.html) | "The file must be kept open until the fault handler is disabled" | 2026-12-26 | 2027-12-26 |
| `crash-pyi-none` | No standard streams when windowed | [PyInstaller](https://pyinstaller.org/en/stable/common-issues-and-pitfalls.html) | "are unavailable, and are set to" | 2026-12-26 | 2027-06-26 |
| `crash-qt-handler` | One handler, reentrant | [Qt](https://doc.qt.io/qt-6/qtlogging.html) | "A message handler needs to be reentrant." and "Only one message handler can be installed at a time" | 2026-12-26 | 2027-12-26 |
| `crash-net-event` | Not for corrupted state, or Windows Forms' main thread | [.NET](https://learn.microsoft.com/dotnet/api/system.appdomain.unhandledexception) | "This event is not raised for exceptions that corrupt the state of the process" and "event is not raised" | 2026-12-26 | 2027-12-26 |
| `crash-net-dump` | Off until set; heap by default | [Dumps](https://learn.microsoft.com/dotnet/core/diagnostics/collect-dumps-crash) | "If set to 1, enable core dump generation." | 2026-12-26 | 2027-06-26 |
| `crash-net-triage` | Triage's claim | [Dumps](https://learn.microsoft.com/dotnet/core/diagnostics/collect-dumps-crash) | "removes personal user information, such as paths and passwords" | 2026-12-26 | 2027-06-26 |
| `crash-net-collect` | Full unless told | [dotnet-dump](https://learn.microsoft.com/en-us/dotnet/core/diagnostics/dotnet-dump) | "is the default" | 2026-12-26 | 2027-06-26 |
| `crash-win32-type` | No promise | [MINIDUMP_TYPE](https://learn.microsoft.com/en-us/windows/win32/api/minidumpapiset/ne-minidumpapiset-minidump_type) | "it is not a guarantee that no private information will be present" | 2026-12-26 | 2027-12-26 |
| `crash-breakpad-clean` | A setting, off by default | [Breakpad](https://raw.githubusercontent.com/google/breakpad/main/src/client/linux/handler/minidump_descriptor.h) | "If set, stacks are sanitized to remove PII." | 2026-12-26 | 2027-06-26 |
| `crash-net-single` | Full dumps only | [Dumps](https://learn.microsoft.com/dotnet/core/diagnostics/collect-dumps-crash) | "Only full dumps are supported by the single-file and Native AOT app models." | 2026-12-26 | 2027-06-26 |
| `crash-minidump-pii` | Even a minidump | [Sentry](https://docs.sentry.io/platforms/native/guides/minidumps/) | "such as environment variables, local pathnames" | 2026-12-26 | 2027-06-26 |
| `crash-sentry-locals` | Local variables sent as they are | [Sentry](https://docs.sentry.io/platforms/python/data-management/sensitive-data/) | "without scrubbing them" | 2026-12-26 | 2027-03-26 |
| `crash-native-backend` | Crashpad by default | [Sentry](https://docs.sentry.io/platforms/native/configuration/backends/) | "used as the default on Windows, macOS, and Linux" | 2026-12-26 | 2027-06-26 |
| `crash-glitchtip-ram` | 512 MB; its page still says PostgreSQL 14 | [Install](https://glitchtip.com/documentation/install/) | "Recommended system requirements: 512 MB RAM" | 2026-12-26 | 2027-06-26 |
| `crash-glitchtip-7` | PDBs matched; PostgreSQL 15 | [7.0](https://glitchtip.com/blog/2026-11-09-glitchtip-7-0-release) | "Windows crashes now match their uploaded PDBs" and "PostgreSQL 15 or newer is required" | 2026-12-26 | 2027-06-26 |
| `crash-bugsink-late` | Tested on one platform; no second pass | [Minidumps](https://www.bugsink.com/docs/minidumps/) | "Only sentry-native with Crashpad on Linux x86-64 has been tested end to end." and "does not improve existing events" | 2026-12-26 | 2027-03-26 |
| `crash-sentry-host` | Self-hosted Sentry's minimum | [Self-hosted](https://develop.sentry.dev/self-hosted/) | "16 GB RAM + 16 GB swap" | 2026-12-26 | 2027-06-26 |
| `fl-sentry-symbols` | Upload before release; no reprocessing; per project | [Uploading](https://docs.sentry.io/platforms/native/data-management/debug-files/upload/) | "should be uploaded before deploying or releasing" and "Existing events and issues are not processed again." and "does not access debug files stored in other projects" | 2026-11-16 | 2027-02-16 |
| `fl-apple-archive` | Keep each shipped archive | [Debug info](https://developer.apple.com/documentation/xcode/building-your-app-to-include-debugging-information.md) | "You must retain the Xcode archive for each build" | 2026-12-24 | 2027-06-24 |
| `fl-wer-localdumps` | Off by default; admin; not with a custom reporter | [Dumps](https://learn.microsoft.com/windows/win32/wer/collecting-user-mode-dumps) | "This feature is not enabled by default." and "custom crash reporting are not supported" | 2026-11-16 | 2027-05-16 |

## Sources

| Source | Used for | License |
|---|---|---|
| Python; PyInstaller; Qt docs | Hooks; windowed builds; handler | PSF-2.0; GPL-2.0; GFDL 1.3: short quotes |
| Microsoft Learn | .NET events, dumps, WER | CC BY 4.0: quoted with attribution |
| Breakpad | Clean stacks | BSD-3-Clause: a short quote |
| Sentry docs, installer | SDK defaults, symbols, sizes | FSL: short quotes, nothing adapted |
| GlitchTip; Apple docs | Memory, dumps; archives | Not stated: short quotes only |
| Bugsink | Dumps, fixes | PolyForm Shield 1.0.0: short quotes, nothing adapted |
