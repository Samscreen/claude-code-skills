# What a Windows program costs

Read this for a Windows desktop program that's slow to start, large to install, heavy on memory or
busy when nobody uses it; for what Defender adds; and for choosing a toolkit by what it costs.

`resource-budgets` owns which figures to limit and checks in CI. `windows-app-shipping` owns signing,
installers and freezing, `windows-desktop-apps` choosing a toolkit by need, `using-every-core`
threads, and `benchmarking` how many runs to take. None of this ran on Windows here.

## Rules

1. **Record a slow start before changing anything.**
2. **Record Defender by itself, and sign what you ship.** Never ask people to exclude your program.
3. **Choose a toolkit by need, then by your own test.** The one published comparison is a vendor's.
4. **Cut size by looking in the folder.** Remove what's big and unused, then open every screen.
5. **Put helper programs in a job object,** so they end with yours and can't take all the memory.
6. **Free memory; don't hide it.** Emptying the working set shrinks a number and slows the program.
7. **Mark background work as background, and give timers slack.**
8. **Don't quote a delay "people notice" at start-up.** We found no peer-reviewed one for a desktop.

### Find where the start goes

A cold start is the first after a restart; later ones are warm. If warm is much faster, the disk is
the likely cause (fact `wpc-cold`). Each restart gives one cold sample, so restart three times. `wpr` comes
with Windows; `GeneralProfile` records processor samples, waits, disk, hard faults and DLL loading
(fact `wpc-wpr`), and `FileIO` adds file opens. As an administrator:

```powershell
wpr -start GeneralProfile -start FileIO -filemode
Start-Process .\App.exe
Start-Sleep -Seconds 10
wpr -stop "$env:TEMP\start.etl" "First start after a restart"
```

If a name is refused, `wpr -profiles` lists them. Open the file in Windows Performance Analyzer, a
separate install, and keep only your process and the launch:

| Graph | Shows | If it's most of the time |
|---|---|---|
| CPU Usage (Sampled) | Code running | Move work after the first window; compile .NET ahead of time (fact `rb-r2r`) |
| CPU Usage (Precise) | Waits (fact `wpc-wpa`) | Find what the main thread waits for: a server, a lock, a helper |
| Disk and file I/O | Reads, by file | Load each feature's libraries on first use |

A splash screen covers a wait; it doesn't shorten one.

### What to do about Defender

- **Record it in a separate launch:** it can't record while `wpr` does. The report isn't advice on
  what to exclude (fact `wpc-mp-record`). As an administrator, run this, and open the program while it
  records:

  ```powershell
  New-MpPerformanceRecording -RecordTo "$env:TEMP\scan.etl" -Seconds 60
  Get-MpPerformanceReport -Path "$env:TEMP\scan.etl" -TopFiles 10 -TopScansPerFile 3
  ```

- **Sign every `.exe` and `.dll`.** Defender scans an unsigned one whenever it starts, and Microsoft's
  remedy is to sign it (fact `wpc-mp-scan`).
- **Don't unpack at each start.** Files are scanned before they're opened, and a one-file build
  writes new ones each time (fact `ship-pyi-onefile`). Ship a folder.
- **Don't ask for an exclusion:** installed programs' folders are on Microsoft's list of what not to
  exclude (fact `wpc-mp-exclude`). Report a false alarm to the scanner's maker.
- **Your own builds** can use a trusted Dev Drive, which scans after the open, not before (fact
  `wpc-devdrive`). It does nothing for your users.

Defender keeps a cache, but Microsoft doesn't say what's in it or for how long. Don't promise that a
second start is scan-free.

### Choose a toolkit by cost

An agency that sells Tauri and .NET work timed one small window on one 4-core, 32 GB laptop:
warm starts, plugged in, the middle of five (fact `wpc-bench`):

| Toolkit | Private memory, idle | First frame | On disk |
|---|---|---|---|
| WPF | 62 MB | 461 ms | 0.2 MB, and .NET |
| WPF, self-contained | 61 MB | 422 ms | 140 MB |
| Avalonia | 106 MB | 797 ms | 27 MB, and .NET |
| Avalonia, Native AOT | 86 MB | 155 ms, one run | 35 MB |
| Tauri | 142 MB, 7 processes | 561 ms | 3 MB, and WebView2 |
| Electron | 143 MB, 4 processes | 298 ms | 357 MB |

So Tauri saves disk, not memory. On battery, starts took 2.1 to 4.6 times as long. It says nothing of
cold starts, real screens, Windows Forms, WinUI 3 or PySide6; we found no fair figure for those.

- **WebView2,** in Tauri or inside WPF, starts several browser processes. Share one environment, and
  don't use it for a splash screen or simple dialog (fact `wpc-webview2`).
- **WPF can't be trimmed** (fact `cs-trim-ui`), so its self-contained size stays.
- **A rewrite to save memory rarely pays.** Your images, tables and caches often outweigh the
  toolkit: measure them first, and keep the toolkit you have (fact `wapp-keep`).

**A fair test:** build your heaviest real screen in each, as a release build, installed as users get
it. On the slowest PC you support, on battery and plugged in, time five warm starts and three after a
restart. Let old helper processes end between runs. Fifteen seconds after each start, add up private
memory (`PrivateMemorySize64` in PowerShell's `Get-Process`) over your program and every child process.

### Make it smaller

- **PySide6 with PyInstaller:** `--exclude-module` alone does little. In our Linux build of one table
  window, excluding five Qt modules took 193 MB to 186 MB, because plugins pull the libraries back.
  Deleting translations, the virtual keyboard, the PDF plugin and the Qml, Quick and Pdf libraries
  reached 165 MB; memory and start-up stayed the same. Don't promise half.
- **.NET:** `<SatelliteResourceLanguages>en</SatelliteResourceLanguages>` keeps only the languages you
  name. Don't compress a single file: it unpacks into private memory at each start, which can add
  hundreds of megabytes (fact `wpc-dotnet-size`). Compress the installer.
- **Electron:** `electronLanguages`, in electron-builder, keeps only the languages you name.

### Hold helper programs in a job object

| Want | Setting |
|---|---|
| Helpers end when yours does, even in a crash | `JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE`, with the only handle in your program |
| A cap on their memory together | `JOB_OBJECT_LIMIT_JOB_MEMORY`; past it, requests for memory fail |
| A cap on processor use | `JOB_OBJECT_CPU_RATE_CONTROL_HARD_CAP`; 2,000 is 20% of the whole PC |

Create the job, set its limits, start the helper with `CREATE_SUSPENDED`, assign it, then call
`ResumeThread`: a helper already running could start children outside the job. Children join by
default, but not those started through WMI. Jobs nest since Windows 8, and an inner limit can only
be stricter (fact `wpc-job`). Test at the cap: most programs crash when memory is refused.

### Behave when memory is short

- **Lower a background process's memory priority** with `SetProcessInformation`, and Windows trims
  its pages first. It's a hint, so measure (fact `wpc-background`).
- **Drop caches on Windows' low-memory notice,** from `CreateMemoryResourceNotification`. Between low
  and high, keep use steady (fact `wpc-mem-notice`).
- **Don't call `EmptyWorkingSet` to look small:** Microsoft calls it a tool for testing and tuning. The
  memory stays committed, and Windows compresses the pages. In one 2016 test, touching 2 GB took 0.4 s
  the first time and 4.5 s after emptying (fact `wpc-empty-ws`). Judge by commit (fact
  `rb-commit-limit`).

### Stay quiet when idle

EcoQoS is for work nobody waits for, such as indexing or backups, never for the screen in use (fact
`wpc-background`). Slack lets Windows serve several timers in one wake-up:

| Timer | By itself | Do |
|---|---|---|
| Qt `QTimer` | 5% slack; precise at 20 ms or less (fact `wpc-qt-timer`) | `Qt.TimerType.VeryCoarseTimer` where a second either way is fine |
| WPF, Windows Forms | Windows' default | One shared timer, stopped when hidden |
| `System.Threading.Timer` | Asks for no slack | Events, not polling |
| Electron, WebView2 | Hidden pages' repeating timers: each second, then each minute (fact `wpc-chromium-timer`) | Leave `backgroundThrottling` on |
| Win32 | Windows' default | `SetCoalescableTimer`, with a tolerance |

Don't call `timeBeginPeriod` outside sound and video: it can keep the processor out of its
power-saving states (fact `wpc-timeperiod`).

### What people notice

Two peer-reviewed studies used desktop programs; neither measured start-up.

- **2024, 99 students and 12 developers, Eclipse:** they hardly noticed operations taking up to 80%
  longer. A long one stretched past 10 seconds annoyed some (fact `wpc-notice-2024`).
- **2004, 33 people, a 2 GHz Pentium 4:** background work could take 35% of the processor before 5% of
  them objected, and disk and memory more freely (fact `wpc-notice-2004`). Trust the order, not the
  figures.

Take the target from `resource-budgets`, and ask the program's users what they wait for.

## Mistakes

- Calling a start "cold" because the program was closed, with no restart.
- Reporting one of Electron's four processes as the program.
- Quoting a vendor's figures without the PC, the power source and who sells what.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Exclusions | An installer or guide that adds a Defender exclusion | `BLOCKER` | Remove it; sign |
| Unsigned files | A shipped `.exe` or `.dll` with no signature | `GAP` | Sign it |
| Helpers left behind | End your program in Task Manager: helpers still run | `GAP` | Job object |
| Working set | `EmptyWorkingSet` on a timer or when minimized | `DRIFT` | Free the memory |
| Toolkit claims | "Lighter", with no PC, method or seller named | `DRIFT` | Run the fair test |
| Cold start | No recording after a restart | `UNVERIFIABLE-HERE` without Windows | Record three |

## Why

- **Record first:** disk, processor and waiting need different fixes. It costs an hour.
- **Label the vendor's figures:** its owner sells one of the options. Your own fair test beats it.
- **Jobs:** a crash can't run your clean-up code, but Windows still closes the handle. Choose
  differently for a helper meant to outlive your program.

## Facts

Named elsewhere in this module by ID.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `wpc-cold` | Cold means disk | [WPF start-up](https://learn.microsoft.com/dotnet/desktop/wpf/advanced/application-startup-time) | "your cold startup issue is most likely caused by I/O" | 2026-12-27 | 2027-12-27 |
| `wpc-wpr` | The General profile | [Learn](https://learn.microsoft.com/windows-hardware/test/wpt/recording-for-basic-system-diagnosis) | "HardFaults" and "SampledProfile" | 2026-12-27 | 2027-12-27 |
| `wpc-wpa` | Precise: context switches | [Learn](https://learn.microsoft.com/windows-hardware/test/wpt/cpu-analysis) | "associated with context switching events" | 2026-12-27 | 2027-12-27 |
| `wpc-mp-record` | One recorder at a time; not advice | [Tuning](https://learn.microsoft.com/defender-endpoint/tune-performance-defender-antivirus), [cmdlet](https://learn.microsoft.com/powershell/module/defenderperformance/new-mpperformancerecording) | "Windows Performance Recorder is already recording" and "is not intended to provide suggestions on exclusions" | 2026-12-27 | 2027-06-27 |
| `wpc-mp-scan` | What's scanned, and when | [Causes](https://learn.microsoft.com/defender-endpoint/troubleshoot-performance-issues), [scans](https://learn.microsoft.com/defender-endpoint/mdav-scan-best-practices) | "if it's not digitally signed, Microsoft Defender Antivirus starts a real-time protection scan" and "files are scanned before they are accessed" | 2026-12-27 | 2027-06-27 |
| `wpc-mp-exclude` | Don't exclude programs | [Learn](https://learn.microsoft.com/defender-endpoint/common-exclusion-mistakes-microsoft-defender-antivirus) | "Program folders for installed apps." | 2026-12-27 | 2027-06-27 |
| `wpc-devdrive` | Scans later | [Learn](https://learn.microsoft.com/defender-endpoint/microsoft-defender-endpoint-antivirus-performance-mode) | "Open now, scan later." | 2026-12-27 | 2027-06-27 |
| `wpc-bench` | A vendor's test, updated 2026-12-10 | [Dawloom](https://dawloom.com/blog/tauri-vs-electron-vs-wpf-benchmark/) | "Tauri used 141.6 MB and Electron 143.3 MB" and "on one Windows 11 laptop" | 2026-12-27 | 2027-03-27 |
| `wpc-webview2` | Many processes | [Learn](https://learn.microsoft.com/microsoft-edge/webview2/concepts/performance) | "each control launches multiple browser engine processes" and "Avoid rendering splash screens or simple dialogs with WebView2" | 2026-12-27 | 2027-06-27 |
| `wpc-dotnet-size` | Compression costs memory | [Learn](https://learn.microsoft.com/dotnet/core/deploying/single-file/overview) | "can add hundreds of megabytes" | 2026-12-27 | 2027-06-27 |
| `wpc-job` | End on close; WMI; nesting | [Jobs](https://learn.microsoft.com/windows/win32/procthread/job-objects), [nested](https://learn.microsoft.com/windows/win32/procthread/nested-jobs) | "closing the last job object handle terminates all associated processes" and "are not associated with the job" and "it cannot be less restrictive" | 2026-12-27 | 2027-12-27 |
| `wpc-background` | Memory priority; EcoQoS | [Learn](https://learn.microsoft.com/windows/win32/api/processthreadsapi/nf-processthreadsapi-setprocessinformation) | "it trims lower priority pages before higher priority pages" and "should not be used for performance critical or foreground user experiences" | 2026-12-27 | 2027-12-27 |
| `wpc-mem-notice` | Between low and high | [Learn](https://learn.microsoft.com/windows/win32/api/memoryapi/nf-memoryapi-creatememoryresourcenotification) | "attempt to keep the memory use constant" | 2026-12-27 | 2027-12-27 |
| `wpc-empty-ws` | For testing; the cost | [Learn](https://learn.microsoft.com/windows/win32/psapi/working-set-information), [A. Kraus](https://aloiskraus.wordpress.com/2016/10/03/windows-10-memory-compression-and-more/) | "useful primarily for testing and tuning" and "we are 12 times slower" | 2026-12-27 | 2027-12-27 |
| `wpc-qt-timer` | The default is coarse | [Qt](https://doc.qt.io/qt-6/qt.html) | "Coarse timers try to keep accuracy within 5% of the desired interval" | 2026-12-27 | 2027-06-27 |
| `wpc-chromium-timer` | Hidden pages | [Chrome](https://developer.chrome.com/blog/timer-throttling-in-chrome-88) | "once per minute" | 2026-12-27 | 2027-06-27 |
| `wpc-timeperiod` | Costs power | [Learn](https://learn.microsoft.com/windows/win32/api/timeapi/nf-timeapi-timebeginperiod) | "prevent the CPU power management system from entering power-saving modes" | 2026-12-27 | 2027-12-27 |
| `wpc-notice-2024` | Cornejo and others | [Paper](https://boa.unimib.it/bitstream/10281/462999/1/Cornejo-2024-SQJ-VoR.pdf) | "the participants can hardly perceive overhead levels below 80%" | 2026-12-27 | 2027-12-27 |
| `wpc-notice-2004` | Gupta, Lin, Dinda | [Paper](https://hpdc.sci.utah.edu/2004/papers/39.pdf) | "consuming 35% of the processor when there are no competing threads" | 2026-12-27 | 2027-12-27 |

## Sources

| Source | Used for | License |
|---|---|---|
| Microsoft Learn | Windows, Defender, .NET | CC BY 4.0: short quotes |
| Cornejo and others, 2024 | What people notice | CC BY 4.0 |
| Dawloom, A. Kraus, Qt, Chrome, HPDC 2004 | Measurements, timers | Short quotes |
| Our Linux build of 2026-12-27; .NET and Qt source | PySide6 size; timer slack | Our own words |
