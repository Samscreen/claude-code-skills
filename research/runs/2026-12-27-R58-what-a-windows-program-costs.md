# Verification: R58 what a Windows program costs (2026-12-27)

The owner ran the prompt on claude.ai and attached the report on 2026-12-27. The report below is unedited.

Checked 2026-12-27 for the module `windows-program-cost`. **Nothing ran on Windows:** the PowerShell in
the module was parsed with PowerShell on Linux, with no errors, and each option was read at Microsoft.
Of 24 claims and gaps, 11 were verified, 6 were contradicted in whole or part, 5 were gaps a source filled at
least in part, and 2 couldn't be verified and aren't used.

| Claim | Result | Source opened |
|---|---|---|
| C1: a first start is slower, and why | verified: Microsoft blames disk when warm starts are much faster; no cold-to-warm ratio found | Microsoft Learn, WPF start-up time |
| C1 and "not found": whether Defender remembers scanned files | filled in part: it has a cache with an idle maintenance task, and hashes a program once; what it holds and for how long isn't documented | Microsoft Learn, `Set-MpPreference` and Defender scan best practices |
| C2: many small files start slower than a few large ones | couldn't be verified: no measurement found; the module doesn't say it | None |
| C3, F3: don't exclude an installed program's folder | verified | Microsoft Learn, common exclusion mistakes |
| C4: a signed program isn't scanned less ("not found") | contradicted: Microsoft says an unsigned program or DLL is scanned at each launch, and its remedy is to sign | Microsoft Learn, Defender performance troubleshooting |
| F1: performance mode scans after the open, on a trusted Dev Drive only | verified | Microsoft Learn, performance mode |
| F4: the Defender recorder needs an administrator and isn't advice on exclusions | verified | Microsoft Learn, `New-MpPerformanceRecording` |
| 4.1, step 5: run the Defender recorder alongside `wpr` | contradicted: it refuses to start while `wpr` is recording | Microsoft Learn, tuning Defender performance |
| 4.1, step 2: `GeneralProfile`, `CPU`, `DiskIO` and `FileIO` together (names not confirmed) | contradicted in part: the names hold, but `GeneralProfile` already records processor samples, waits, disk and hard faults, so only `FileIO` adds anything | Microsoft Learn, three WPR pages; Defrag Tools 45 |
| 4.1: graph names in Windows Performance Analyzer (not confirmed) | filled for "CPU Usage (Sampled)" and "CPU Usage (Precise)"; the exact names of the disk and file graphs weren't, and the module describes them instead | Microsoft Learn, CPU analysis; the MSO-Scripts wiki |
| C6: PySide6 can lose more than half its size | contradicted: our PyInstaller 6.22.3 build of a table window on Linux went from 193 MB to 165 MB, 15%, and leaving out modules alone gave 4% | Our run |
| C7, F20: the toolkit comparison | verified against the page; it's one agency's test on one laptop, warm starts only | Dawloom |
| 4.3: the benchmark's processor "wasn't captured", and its list of toolkits | contradicted in part: the page names a Core i7-1185G7; the report also left out Wails and Rune | Dawloom |
| Mistake 4: Avalonia with Native AOT is larger | contradicted in part: 35 MB needs nothing else, and the 27 MB build needs .NET installed | Dawloom |
| C8: Windows compresses memory, and touching everything slows the PC | filled: in one 2016 test, touching 2 GB after emptying took 4,538 ms, against 366 ms the first time. Microsoft's own post refused our connection | A. Kraus's blog; Microsoft Learn's short page on the feature |
| C9, F8: job objects | verified, nesting and the processor cap included. `CREATE_SUSPENDED` is required only for one security limit; otherwise it's our practice, and the module says so | Microsoft Learn, six pages |
| `EmptyWorkingSet` is "primarily for testing and tuning" (page truncated) | verified at its page | Microsoft Learn, Working Set Information |
| C10: under one wake-up a second | couldn't be verified as a rule; not used | None |
| F5, F9: EcoQoS, memory priority and the low-memory notice | verified; Microsoft gives no figure for "low" | Microsoft Learn, three pages |
| F10, F11: trimming WPF, and WebView2's processes | verified | Microsoft Learn, two pages |
| "Not found": timers in Qt, .NET and Chromium | filled: Qt's default allows 5%; Windows Forms and WPF call plain `SetTimer`; `System.Threading.Timer` asks for no slack; Chromium slows hidden pages | Qt docs and source; .NET source; Chrome's blog |
| F7: Efficiency mode makes the screen in use 14% to 76% faster | verified as Microsoft's claim; not used, since the hardware isn't named | Microsoft's performance blog |
| F21: the mobile study's 0.5 s and 5.5 s | verified in the paper, for a simulated phone app with 50 people; not used for desktops | Yu and others, 2020, accepted version |
| Missing: peer-reviewed work on desktop programs | filled: 99 students and 12 developers using Eclipse (2024), and 33 people sharing a PC with background work (2004). Neither measured start-up | Both papers, read in full text |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R58 · FORM: research-result v1
Save as: R58-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R58: What a Windows program costs: start-up, memory, idle use and size

Read on 27 December 2026. Modules this touches: start-up measurement, Defender and packaging, desktop toolkits, size reduction, memory limits, idle behaviour.

## 1. Summary

**TL;DR**
- Measure, don't guess. Defender's own recorder (`New-MpPerformanceRecording`, which wraps WPR) and WPR/WPA show where start-up time goes for any language. Microsoft explicitly tells you not to exclude installed program folders, so asking users to add exclusions is the wrong fix.
- The only rerunnable comparison found (vendor-run, Windows 11, Dec 2026) contradicts the usual story. Tauri's idle private memory (141.6 MB over 7 processes) was about the same as Electron's (143.3 MB), and WPF used 61.5 MB. Tauri wins on size (3.03 MB on disk against 356.94 MB) but not on memory or first frame.
- Upgrade now: .NET 8 and 9 went out of support on 10 Nov 2026. Electron 43 reaches end of life on 5 Jan 2027 (tentative), Windows App SDK 1.8 servicing ended 24 Sep 2026, and the current 2.0 line's servicing ends 29 Apr 2027.

**Other points**
- Dev Drive with Defender performance mode is the honest build-machine fix. It defers scans until after a file opens, but only on a trusted Dev Drive, and it does nothing for end users' installed copies.\[1\]
- The Defender performance recorder is documented as "not intended to provide suggestions on exclusions". Use it to find which of your files are scanned most, then ship fewer or larger files.\[2\]
- Trimming, and so Native AOT, is disabled in the .NET SDK for both WPF and Windows Forms.\[3\] Only WinUI 3 and Avalonia among the .NET toolkits here can use Native AOT.
- Native AOT can make a program larger but start faster. In the same benchmark, Avalonia Native AOT was 35.37 MB on disk against 27.17 MB framework-dependent, and its first frame came at 552 ms against 3,645 ms (on battery).\[4\]
- Shared against bundled runtime is the largest size lever measured. WPF framework-dependent was 0.16 MB on disk, against 139.55 MB self-contained (folder) and 61.82 MB single-file.\[4\]
- Job objects cap committed memory (not working set), cap CPU rate, and kill the whole tree when the last handle closes, but only if `JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE` is set. Children started through `Win32_Process.Create` escape the job.\[5\]
- EcoQoS (`SetProcessInformation` with `ProcessPowerThrottling`) is for background work only. Microsoft says it "should not be used for performance critical or foreground user experiences."\[6\]
- Microsoft measured Efficiency mode on a CPU-saturated PC: foreground app launch and Start-menu open were 14% to 76% faster when the background hog was throttled. The hardware was not stated.\[7\]
- WebView2 starts several browser processes per control. Use one shared environment, don't use WebView2 for splash screens, and set `MemoryUsageTargetLevel` to Low when the view is hidden.\[8\]
- PySide6 is at 6.12.1 (1 Dec 2026).\[9\] The claim that dropping unused Qt modules cuts size by "more than half" is not supported by any opened source.
- No peer-reviewed desktop study on start-up delay tolerance was opened. The mobile evidence (Yu et al. 2020, 50 participants) supports "faster is better" but gives no Windows-desktop threshold.\[10\]

## 2. Corrections

| # | What we believed | Verdict | Right fact | Source |
|---|---|---|---|---|
| C1 | First start after reboot is "several times" slower; Defender scans what it hasn't seen | **Partly unconfirmed** | WebView2 docs confirm that a cold launch must "spin up its processes and disk caches", with a delay that varies by hardware.\[8\] No opened source gives a cold-to-warm ratio for desktop apps, and none documents Defender's scan cache. In the vendor benchmark, power state alone moved Electron's first frame from 993 ms (battery) to 298 ms (AC).\[4\] So "several times" may be power state rather than cache. | WebView2 performance page; Dawloom benchmark (secondary) |
| C2 | Many small files start slower than a few large ones because each is opened and scanned | **Not confirmed by a measurement** | It is plausible, and the Defender recorder reports top files, extensions and processes so you can test it.\[11\] No opened primary source measures it. Treat it as a hypothesis to test with `Get-MpPerformanceReport -TopFiles`. | New-MpPerformanceRecording page |
| C3 | Asking people to exclude the program's folder is the wrong fix | **Confirmed, with a nuance** | Microsoft lists "Program folders for installed apps" among folders not to exclude.\[12\] But the Dev Drive page tells admins troubleshooting high `MsMpEng.exe` CPU to use the analyzer and "add them to the exclusions".\[1\] That is admin tuning, not something to ask of end users. | Exclusions-to-avoid page; Dev Drive performance mode page |
| C4 | A signed program isn't scanned less, but gets fewer warnings | **Not found** | No opened Microsoft page states either half. Keep it out of the skill until sourced. | — |
| C5 | WPR/WPA show where start-up time goes, for any language | **Confirmed in principle** | WPR records kernel-level events such as CPU, disk I/O and file I/O whatever the language.\[13\] Python and JavaScript frames show up as interpreter or engine frames unless a runtime provider is added. The Defender recorder itself runs on WPR (it has a `-WPRPath` parameter).\[2\] | WPR built-in profiles page; New-MpPerformanceRecording page |
| C6 | PySide6 can lose more than half its size by dropping unused Qt modules | **Not supported; likely overstated** | The Qt docs say excluding heavy modules (QtQuick, QtQuick3D, QtCharts, QtWebEngine, QtTest, QtSensors) can "drastically" reduce size, but the page body could not be captured and gives no percentage.\[14\]\[15\] The only before/after seen was 131 MB to 82 MB (−37%), from an unopened secondary source.\[16\] | See section 9 |
| C7 | WPF/WinForms use less memory than Electron; Tauri's WebView2 processes are easy to forget | **WPF part confirmed (one test); Tauri part confirmed and sharpened** | WPF framework-dependent used 61.5 MB idle private memory against Electron's 143.3 MB. Tauri used 141.6 MB across 7 processes once `msedgewebview2` helpers were counted, about the same as Electron.\[4\] WinForms was not tested. | Dawloom benchmark (vendor-run, secondary) |
| C8 | Windows compresses memory and pages out idle programs, so touching everything slows the PC | **Partly unconfirmed** | Confirmed: the memory manager trims lower-priority pages first, and programs can lower their memory priority with `ProcessMemoryPriority`.\[6\] Not opened: the memory-compression documentation. The causal claim that "touches everything slows the whole PC" has no measurement. | SetProcessInformation page |
| C9 | A job object can cap memory and CPU, and closes its child processes with it | **Confirmed, with corrections** | (a) The memory cap is on committed virtual memory (`JobMemoryLimit`), not on RAM in use. (b) Children are killed only if `JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE` is set and the *last* handle closes. (c) Children are included by default, but not those made with `Win32_Process.Create`, and breakaway flags can exempt them.\[5\]\[17\] | Job Objects page |
| C10 | An idle program should wake the processor less than once a second | **Not found as a documented rule** | No opened Microsoft page sets a wake-up budget. Related documented fact: Windows 11 may ignore a hidden, silent window's timer-resolution request.\[6\] | SetProcessInformation page (Remarks) |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| F1 | Defender performance mode defers scans on trusted Dev Drives | Asynchronous ("open now, scan later") | https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-endpoint-antivirus-performance-mode | "deferring security scans until after the open file operation has completed" | ms.date 2026-09-15\[1\] |
| F2 | Performance-mode minimum Defender versions | Platform 4.18.2303.8; intelligence 1.385.1455.0 | same as F1 (section "Microsoft Defender Antivirus requirements") | (paraphrase; one quote per page) | 2026-09-15\[1\] |
| F3 | Microsoft says don't exclude installed program folders | Listed under "Folders you shouldn't exclude" | https://learn.microsoft.com/en-us/defender-endpoint/common-exclusion-mistakes-microsoft-defender-antivirus | "Program folders for installed apps." | ms.date 2026-06-30\[12\] |
| F4 | Defender recorder is not an exclusion advisor; needs admin; records Antimalware-Engine + kernel process events | — | https://learn.microsoft.com/en-us/powershell/module/defenderperformance/new-mpperformancerecording?view=windowsserver2025-ps | "is not intended to provide suggestions on exclusions" | 2024-02-21\[2\] |
| F5 | EcoQoS is for background work only | — | https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-setprocessinformation | "EcoQoS should not be used for performance critical or foreground user experiences." | ms.date 2024-10-31\[6\] |
| F6 | Windows 11 may ignore timer-resolution requests of occluded/minimised, silent windows | Default behaviour | same as F5 (Remarks) | (paraphrase) | 2024-10-31\[6\] |
| F7 | Efficiency mode measured effect (vendor) | 14%–76% faster foreground scenarios under synthetic 100% CPU load; hardware not stated | https://devblogs.microsoft.com/performance-diagnostics/reduce-process-interference-with-task-manager-efficiency-mode/ | "vastly improves the responsiveness of the system by 14% ~ 76%" | 2022-02-16\[7\] |
| F8 | Kill-on-close terminates the job's processes when the last handle closes | Requires `JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE` | https://learn.microsoft.com/en-us/windows/win32/procthread/job-objects | "closing the last job object handle terminates all associated processes" | ms.date 2025-07-14\[5\] |
| F9 | Memory resource notification levels | Low and High only; a middle band signals neither | https://learn.microsoft.com/en-us/windows/win32/api/memoryapi/nf-memoryapi-creatememoryresourcenotification | "Available physical memory is running low." | updated 2025-07-01\[18\] |
| F10 | WPF and WinForms trimming disabled in SDK | Both disabled | https://learn.microsoft.com/en-us/dotnet/core/deploying/trimming/incompatibilities | "trimming support for WPF is currently disabled in the .NET SDK" | last updated 2023-11-10\[3\] |
| F11 | WebView2 multi-process cost | Several processes per control | https://learn.microsoft.com/en-us/microsoft-edge/webview2/concepts/performance | "each control launches multiple browser engine processes that add memory and startup overhead" | ms.date 2026-01-12\[8\] |
| F12 | WPR has per-resource profiles (CPU, Disk I/O, File I/O, Registry, Heap, VirtualAlloc, Power…) | — | https://learn.microsoft.com/en-us/windows-hardware/test/wpt/built-in-recording-profiles | "All file I/O activity" | ms.date 2017-05-05\[13\] |
| F13 | .NET 8 and 9 end of support | 10 Nov 2026 (passed) | https://devblogs.microsoft.com/dotnet/dotnet-8-9-end-of-support/ | "will both reach end of support on November 10, 2026" | 2026-06-29\[19\] |
| F14 | Electron 45 stable; 46 and 47 due | 45: 20 Oct 2026, EOL 27 Apr 2027†; 46: 5 Jan 2027†; 47: 2 Mar 2027† | https://releases.electronjs.org/schedule | "45.0.0 \| Aug 27, 2026 \| Oct 8, 2026 \| Oct 20, 2026" | read 2026-12-27\[20\] |
| F15 | Electron 43 and 44 end of life | 5 Jan 2027†, 2 Mar 2027† | same as F14 | (paraphrase) | read 2026-12-27\[20\] |
| F16 | PySide6 current release | 6.12.1, 1 Dec 2026 (6.12.0: 8 Oct 2026; 6.11.3: 26 Oct 2026) | https://download.qt.io/official_releases/QtForPython/pyside6/ | "PySide6-6.12.1-src/ 01-Dec-2026 10:47" | 2026-12-01\[9\] |
| F17 | Windows App SDK current stable | 2.7.2, 8 Dec 2026; 2.0 servicing ends 29 Apr 2027; 1.8 ended 24 Sep 2026 | https://learn.microsoft.com/en-us/windows/apps/windows-app-sdk/release-channels | "2.7.2 Released: 12/08/2026" (opened by sub-agent) | 2026-12-08\[21\] |
| F18 | Avalonia current | 12.2.2 (date 15 Dec 2026 per secondary aggregator) | https://www.nuget.org/packages/avalonia | "NuGet Gallery \| Avalonia 12.2.2" (sub-agent) | read 2026-12-27\[22\]\[23\] |
| F19 | Nuitka current | 4.4.4 (after 12 Dec 2026; exact date not captured) | https://pypi.org/project/Nuitka/ | "Nuitka 4.4.4" (sub-agent) | read 2026-12-27\[24\] |
| F20 | Idle private memory, one small app, Windows 11 laptop (secondary, vendor-run) | Tauri 2.12.7 141.6 MB; Electron 45.4.1 143.3 MB; WPF .NET 10 FD 61.5 MB | https://dawloom.com/blog/tauri-vs-electron-vs-wpf-benchmark/ | "Tauri used 141.6 MB and Electron 143.3 MB" (sub-agent) | updated 2026-12-10\[4\] |
| F21 | Mobile response-time study sample | 50 young adults | https://research-api.cbs.dk/ws/portalfiles/portal/66651668/chee_wee_tan_et_al_unravelling_the_relationship_between_response_time_and_user_experience_in_mobile_applications_acceptedversion.pdf | "An experiment was conducted with 50 young adults" | 2020\[10\] |

† = tentative date on Electron's schedule.

## 4. Findings

### 4.1 Where start-up time goes (WPR/WPA)

**Method (first start and later start).** WPR records ETW (Event Tracing for Windows) events. The built-in profiles cover CPU usage, disk I/O, file I/O, registry, heap, VirtualAlloc and power (F12).\[13\]\[25\] A repeatable procedure for any language:

1. Run `wpr -profiles` on the test PC and use the exact profile names it prints. The names `GeneralProfile`, `CPU`, `DiskIO` and `FileIO` below are the usual ones but were not confirmed against an opened page in this run.
2. Start recording to file: `wpr -start GeneralProfile -start CPU -start DiskIO -start FileIO -filemode`
3. Launch the program and wait for its first usable window. Note the wall-clock time, or emit your own ETW or TraceLogging event at "first frame" so the end point appears in the trace.
4. Stop recording: `wpr -stop first-start.etl "first start"`. Repeat for the later start (`later-start.etl`).
5. In a second elevated window, run `New-MpPerformanceRecording -RecordTo defender-first.etl` alongside the launch. Then run `Get-MpPerformanceReport -Path defender-first.etl -TopFiles 20 -TopProcesses 10 -TopExtensions 10`. This recording holds Microsoft-Antimalware-Engine and kernel process events (F4).\[2\]

**Telling processor, disk and Defender time apart in WPA.** These graph names come from general WPA knowledge and were not confirmed on an opened page in this run, so verify them in your WPA version:
- Your process's own CPU appears in the sampled CPU graph.
- Waits appear in context-switch (precise CPU) data.
- Disk time appears in the disk I/O graph and hard faults.
- Defender time appears as `MsMpEng.exe` CPU and as scan events in the Defender report, overlapping your file opens.

**By runtime:**
- *Python (PyInstaller/Nuitka).* Watch for file I/O on many `.pyd`/`.dll` files, and for one-file extraction to `%TEMP%` (PyInstaller one-file; already covered in the skills).
- *.NET.* JIT (just-in-time compilation) time shows as CPU in `clrjit.dll`, which ReadyToRun and Native AOT remove.
- *Web shells.* For WebView2, Microsoft names creating the control and the first navigation as the common cold-start bottleneck. It advises against using WebView2 for splash screens or simple dialogs (F11).\[8\]

**Repeating a first start without rebooting** is not documented in any page opened this run. The usual technique is clearing the standby list (for example with Sysinternals RAMMap) or using a fresh VM snapshot, but neither was sourced. Clearing the standby list would *not* reset Defender's state, the prefetch state, disk or controller caches, or service start-up after boot. A true first start therefore still needs a reboot or a VM snapshot.

### 4.2 Defender and start-up

- **What is scanned and when:**
  - With performance mode off, opening a file triggers a synchronous real-time scan ("open now, scan now").\[1\]
  - On a trusted Dev Drive with performance mode on, the scan is deferred until after the open completes (F1).\[1\]
  - Performance mode needs Windows 11, Defender as the primary antivirus, real-time protection on, platform 4.18.2303.8 or later, and intelligence 1.385.1455.0 or later (F2).\[1\]
  - It doesn't change scanning on NTFS volumes, so it helps builds, not users' installed copies.\[1\]
- **What is remembered:** not found. No opened page documents Defender's scan cache or how long it lasts.
- **The analyzer:** `New-MpPerformanceRecording -RecordTo <file.etl>` (interactive) or `-Seconds <n>` (timed). It requires elevation, with optional `-Session` and `-WPRPath` (F4). Read the result with `Get-MpPerformanceReport`.\[2\]
- **What a developer can honestly do:**
  - Measure first.
  - Ship fewer files (an untested hypothesis, see C2).
  - Prefer a folder over a self-extracting single file for Python apps. This avoids re-extracting and re-scanning on each start; it is a mechanism inferred from the skills' existing PyInstaller one-file note, not newly measured.
  - Use Dev Drive for build trees.
  - Do not ask users to exclude program folders (F3).\[12\]
- **Measured costs:** the one primary figure is Microsoft's own (vendor). The Windows Developer Blog post "Dev Drive: Performance, Security and Control for Developers" (1 Jun 2023, blogs.windows.com) says Dev Drive with Defender performance mode "provides up to 30% better performance for overall build times compared to current, in-market Windows 11 (22H2)". That compares builds against normal real-time scanning on Windows 11 22H2; it is not a start-up figure, and no opened source measures Defender's cost on app start-up.

### 4.3 Desktop toolkits compared

**Only one rerunnable comparison was found.** It is the Dawloom benchmark, opened by the sub-agent: a vendor-run blog with code reportedly published, not peer-reviewed.

- One small single-window app, built 11 ways, on one Windows 11 laptop.\[4\] The CPU model was not captured.
- No empty-window baseline and no 10,000-row table.
- Median of 5 runs after one warm-up.\[4\]
- Memory is total private memory across the process tree, 15 s after start.\[4\]

| Build (version) | On disk | Idle private memory | First frame, battery | First frame, AC |
|---|---|---|---|---|
| Tauri 2.12.7 | 3.03 MB | 141.6 MB (7 processes) | 1,203 ms | 561 ms\[4\] |
| Electron 45.4.1 | 356.94 MB | 143.3 MB (4 processes) | 993 ms | 298 ms\[4\] |
| WPF, .NET 10.0.12, framework-dependent | 0.16 MB (+ runtime) | 61.5 MB | 1,908 ms | 461 ms\[4\] |
| WPF, self-contained folder | 139.55 MB | 61.3 MB | 1,948 ms | 422 ms\[4\] |
| WPF, single file | 61.82 MB | 115.9 MB | 2,482 ms | 557 ms\[4\] |
| Avalonia 12.2, framework-dependent | 27.17 MB | 105.7 MB | 3,645 ms | 797 ms\[4\] |
| Avalonia 12.2, Native AOT | 35.37 MB | 86.2 MB | 552 ms | 155 ms (1 run)\[4\] |
| MAUI 10 (WinUI 3, Windows App SDK 1.8), self-contained | 273.15 MB | 120.9 MB | 2,222 ms | not measured\[4\] |

Caveats:
- On battery the CPU ran at about a third of its speed, so compare only within a column.\[4\]
- The power went out partway through the run.\[4\]
- Not tested: PySide6, Windows Forms, WinUI 3 on its own, or a small native choice.
- One machine and one author, never repeated.

**Verdict.** No trustworthy published numbers exist for PySide6, Windows Forms or bare WinUI 3. For the others, treat these as one data point.

**A fair test we can run:**
- **Machines:** one old 4-core PC with 4–8 GB of RAM and an HDD or SATA SSD, and one 8–16-core PC. Windows 11 with current updates, on AC power, Best performance power mode, Defender on.
- **Apps:** build the same two apps in each toolkit: (a) an empty window; (b) a window with a 10,000-row × 5-column virtualised table filled from memory.
- **Record:** installed bytes (installer and on disk). First start after reboot (n=5 reboots) and later start (n=10), measured from `CreateProcess` to the first frame, marked by an ETW event the app emits. Private bytes and working set across the whole process tree (including `msedgewebview2.exe` and `QtWebEngineProcess.exe`) at 15 s and 60 s idle. CPU wake-ups per minute from a WPR power trace.
- **Report:** medians and ranges with all versions pinned, and publish the scripts.

### 4.4 Cutting size safely

- **Shared against bundled runtime (.NET).**
  - WPF framework-dependent needs about 0.16 MB on disk but requires the .NET 10 Desktop Runtime.\[4\]
  - Self-contained needs 139.55 MB as a folder or 61.82 MB as a single file (Dawloom).\[4\]
  - It breaks nothing, but users must have the runtime installed, and .NET 8 and 9 runtimes are now unsupported (F13).\[19\]\[26\]
- **Trimming and Native AOT by toolkit.**
  - WPF and Windows Forms: trimming is disabled in the SDK (F10), and Native AOT requires trimming.\[3\]\[27\]
  - Avalonia and WinUI 3: Native AOT is possible.\[28\]
  - In the one measurement, Avalonia AOT was *larger* on disk (35.37 MB against 27.17 MB) but much faster to first frame.\[4\]
  - What it breaks: reflection, runtime code generation, dynamic assembly loading, built-in COM, and reflection-based serializers such as Newtonsoft.Json and BinaryFormatter (F10 page).\[3\]
- **Electron against Tauri.** On disk, 356.94 MB against 3.03 MB; installers 115.60 MB against 1.07 MB. Tauri relies on the system WebView2 runtime rather than bundling Chromium.\[4\]
- **Unused Qt modules and plugins.**
  - `pyside6-deploy` (Nuitka-based) checks for and excludes six heavy modules if unused: QtQuick, QtQuick3D, QtCharts, QtWebEngine, QtTest and QtSensors.\[29\]
  - `excluded_qml_plugins` and Nuitka's `--noinclude-qt-plugins` / `--noinclude-qt-translations` go further.\[14\]\[30\]
  - No opened before/after figure exists (see C6).
  - What it breaks: modules loaded only at run time, such as image-format plugins or QML imports. Run every screen after excluding, don't just launch the app.\[16\]
- **Python standard library and wheels; Electron locales:** not found within budget.
- **UPX.** No opened primary source. PyInstaller's issue tracker and several secondary guides recommend `--noupx` to reduce antivirus false positives, but those pages were not opened (section 9).\[31\]\[32\]\[33\] Decompressing at every start also adds start-up work, and that cost was not measured.\[34\]

### 4.5 Memory limits and pressure

- **Job objects (F8).**
  - Limits: `JOBOBJECT_EXTENDED_LIMIT_INFORMATION.JobMemoryLimit` with `JOB_OBJECT_LIMIT_JOB_MEMORY` sets a job-wide commit limit, and `ProcessMemoryLimit` a per-process one. CPU uses `JOBOBJECT_CPU_RATE_CONTROL_INFORMATION`, either a hard cap where `CpuRate` is a percentage × 100 or weight-based.\[35\]\[36\] Lifetime uses `JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE`, plus an end-of-job time limit.\[5\]
  - Behaviour: a process that tries to raise its working set or priority above the job's limit gets a call that succeeds but is silently ignored.\[5\]
  - Calls by language:
    - C#: CsWin32 `PInvoke.CreateJobObject` / `SetInformationJobObject` / `AssignProcessToJobObject`.
    - Rust: `windows` crate, `Win32::System::JobObjects`.
    - Python: `pywin32` `win32job`. Package versions were not checked this run.
  - Assign the child while it is suspended (`CREATE_SUSPENDED`), then resume it, so it cannot spawn children before it is in the job.\[37\]
- **Memory resource notifications (F9).**
  - There are only two levels, Low and High, and they are system-wide. A middle band signals neither.\[18\]
  - The often-quoted threshold of "about 32 MB per 4 GB, at most 64 MB" was **not** on the current Learn page. It comes from old .NET reference-source comments (secondary).\[38\]\[39\]
  - On a 4 GB PC the Low signal therefore fires late. Use it as a last-chance signal, not for admission control.\[39\]
- **Memory priority.** `SetProcessInformation(ProcessMemoryPriority)` lowers the priority of a background process's pages so they are trimmed first.\[6\] This is the documented alternative to forcing trims.
- **`EmptyWorkingSet`.** It removes as many pages as possible from the working set. The pages go to the standby or modified lists and fault back in when touched, so it usually just moves cost to the next use.\[40\]\[41\] Microsoft Learn's "Working Set Information" page (ms.date 2018-05-31) says the call "is useful primarily for testing and tuning". The fetched body was truncated, so that wording comes from the indexed text of the same official page; the Danish mirror matches it word for word.
- **Memory compression and page files on 4 GB and 8 GB PCs:** not found within budget.
- **WebView2 memory settings.**
  - Share one `CoreWebView2Environment`.\[8\]
  - Use app-level process sharing.
  - Set `MemoryUsageTargetLevel = Low` on inactive views and back to Normal when shown, or use `TrySuspend`/`Resume` instead. Don't mix the two.\[8\]\[42\]
  - Periodically refresh long-running pages.\[8\]
  - The headings and guidance are on the F11 page.\[8\] The enum detail comes from WebView2 API reference pages seen only as search excerpts.

### 4.6 Idle use and what people notice

- **Finding wake-ups and redraws with Windows tools.**
  - Use WPR's power and CPU profiles (F12),\[13\] then look at your process's context switches and timer expirations in WPA.\[13\]
  - Task Manager's Efficiency-mode column shows which processes already run as EcoQoS (F7 page).\[7\]
  - `powercfg /energy` was not sourced.
- **Efficiency mode and EcoQoS.**
  - Efficiency mode sets the base priority to low and the QoS to EcoQoS (F7).\[7\]
  - Microsoft's own test ran a synthetic 100% CPU load and measured app launch and Start-menu open: 14%–76% faster (vendor).\[7\] The hardware was not stated, so treat it as direction, not size.
  - For your own background threads, call `SetThreadInformation(ThreadPowerThrottling)` or `SetProcessInformation(ProcessPowerThrottling)` with `PROCESS_POWER_THROTTLING_EXECUTION_SPEED` set in both masks (F5).\[43\]
  - `PROCESS_POWER_THROTTLING_IGNORE_TIMER_RESOLUTION` drops your timer-resolution requests. Windows 11 already does this for hidden, silent windows (F6).\[6\]
- **Timers in Qt, .NET and Chromium:** not found within budget.
- **What people notice or leave over.**
  - Yu et al. (2020, *Internet Research* 30(5)) measured tolerance, acceptance and satisfaction against response time in a simulated mobile app, with n=50 young adults (F21).\[10\] The specific thresholds (best near 0.5 s, below average by 5.5 s) were seen only in a search excerpt (section 9).\[10\] No replication was found.
  - An IEEE study of mobile app-launch difference thresholds (62 participants; relative difference threshold 12.29% and 17.57%) could not be opened, so it is under "Not found".\[44\]
  - No peer-reviewed *desktop* start-up study was opened. The common "0.1 s / 1 s / 10 s" limits (Miller 1968; Nielsen) are not peer-reviewed measurements of start-up and were not opened.\[45\]

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| WPR / WPA | ETW recording and analysis | not found (ships in Windows ADK; `wpr.exe` in Windows) | not found | `wpr -profiles`; `wpr -start … -filemode`; `wpr -stop x.etl` | Microsoft proprietary | F12 page |
| DefenderPerformance module | Defender scan recording/report | in Defender platform | not found | `New-MpPerformanceRecording -RecordTo x.etl`; `Get-MpPerformanceReport -Path x.etl -TopFiles 20` | Microsoft proprietary | F4 page |
| PySide6 / pyside6-deploy | Qt for Python; Nuitka-based deploy | 6.12.1 | 2026-12-01 | `pip install pyside6==6.12.1`; `pyside6-deploy main.py` | LGPLv3 / GPL / commercial | F16\[9\]\[46\]\[47\] |
| Nuitka | Python compiler | 4.4.4 | after 2026-12-12 (exact not captured) | `pip install nuitka` | Apache-2.0 (per project; not re-checked) | F19\[24\] |
| PyInstaller | Python freezer | 6.22.3 (**unverified**, snippet) | 2026-09-12 (unverified) | `pip install pyinstaller` | GPLv2 with bootloader exception (not re-checked) | section 9\[48\] |
| .NET SDK | `dotnet publish` (R2R, trim, AOT) | 10.0.16 LTS (8 Dec 2026, support policy page); 11 STS (Microsoft Learn, "Releases and support for .NET": "released in November 2026", supported "until November 2028") | 10: 2025-11-11; 11: November 2026 | `dotnet publish -c Release -r win-x64 -p:PublishAot=true` (non-WPF/WinForms) | MIT | F13 |
| Electron | Chromium + Node shell | 45.x | 2026-10-20 | `npm i -D electron@45` | MIT | F14\[20\] |
| Tauri CLI | Rust + WebView2 shell | 2.13.1 (**unverified**, snippet) | 2026-12-12 (unverified) | `cargo install tauri-cli` | MIT/Apache-2.0 | section 9\[49\] |
| Avalonia | .NET cross-platform UI | 12.2.2 | 2026-12-15 (secondary) | `dotnet add package Avalonia` | MIT | F18\[22\] |
| Windows App SDK (WinUI 3) | WinUI 3 runtime | 2.7.2 | 2026-12-08 | NuGet `Microsoft.WindowsAppSDK` | MIT (not re-checked) | F17\[21\] |
| UPX | Executable packer | not found | not found | — | GPL-2.0+ w/ exception (not re-checked) | — |
| WebView2 Runtime | Evergreen web runtime | not found | not found | Evergreen bootstrapper | Microsoft proprietary | — |

## 6. Changing in the next 12 months

- **Already out of support:**
  - .NET 8 and .NET 9 (10 Nov 2026) (F13).\[19\]\[50\]\[51\]
  - Windows App SDK 1.8 (servicing ended 24 Sep 2026; still labelled "Maintenance" on the page) (F17).\[21\]\[28\]
  - Electron 42 (20 Oct 2026) (F14).\[20\]
- **Within 12 months:**
  - Electron 43 end of life 5 Jan 2027†; Electron 44 end of life 2 Mar 2027†; Electron 45 end of life 27 Apr 2027†.\[20\]
  - Electron 46 stable 5 Jan 2027†; Electron 47 stable 2 Mar 2027† (F14, F15).\[20\]
  - Windows App SDK 2.0 servicing ends 29 Apr 2027 (F17).\[21\]
- **.NET 10** is supported until 14 November 2028. The .NET and .NET Core Support Policy (dotnet.microsoft.com) lists ".NET 10 | November 11, 2025 | 10.0.16 | December 8, 2026 | LTS | Active | November 14, 2028". It is the target for any .NET app.
- **PySide6:** end of support for 6.12 was not found, and the date of the next minor release was not found.
- **Defender:** the Group Policy for performance mode requires the Windows 11 24H2 administrative templates (F1 page).\[1\]

## 7. Common mistakes (including AI assistants')

1. **"Add the app folder to Defender exclusions."** Microsoft lists installed program folders as exclusions to avoid (F3). The analyzer "is not intended to provide suggestions on exclusions" (F4).\[2\]\[12\]
2. **"Dev Drive makes my users' installs faster."** Performance mode runs only on a trusted Dev Drive, and NTFS volumes keep synchronous scanning (F1).\[1\]
3. **"Just enable trimming / Native AOT for the WPF or WinForms app."** The SDK disables trimming for both (F10).\[3\]
4. **"Native AOT always makes it smaller."** Avalonia AOT measured larger on disk but faster to start (Dawloom).\[4\]
5. **"Tauri uses a fraction of Electron's memory."** That holds only if you count one process. Across the tree it was 141.6 MB against 143.3 MB in the one test (F20),\[4\] and WebView2 adds processes by design (F11).\[8\]
6. **Reading Task Manager's single "Memory" column for a web-shell app.** It misses helper processes. Sum private bytes across the process tree.\[4\]
7. **Treating Efficiency mode as a foreground speed-up for your own app.** EcoQoS is for background work only (F5).\[6\]
8. **Using a job-object memory limit as a RAM limit.** It limits commit, and allocations past it simply fail.\[52\]
9. **Expecting children to die when the parent exits.** That needs `KILL_ON_JOB_CLOSE`, all job handles closed, and no breakaway (F8).\[5\]
10. **Calling `EmptyWorkingSet` on a timer to "free RAM".** The pages fault back in.\[41\]\[53\] Lower memory priority instead (F5 page).\[6\]
11. **Measuring start-up on battery or in Balanced mode and comparing across runs.** Power state changed first frame about 3× in the benchmark.\[4\]
12. **Measuring only a warm start.** WebView2's cold launch is documented as the common bottleneck (F11).\[8\]

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| Microsoft Learn (Defender, Win32, .NET, WebView2, WPT pages) | Docs text generally CC BY 4.0, code samples MIT, per MicrosoftDocs repos (confirm each repo's LICENSE) | Yes, brief | Yes | Yes for MIT samples | "Microsoft Learn, <title>, <URL>, CC BY 4.0" |
| Microsoft DevBlogs (.NET, Performance & Diagnostics) | Microsoft Terms of Use (all rights reserved) | Brief quote only | Yes | No | Author, title, URL, date |
| releases.electronjs.org | Electron project (MIT code); page data factual | Yes, brief | Yes | n/a | "Electron Releases schedule" + URL |
| download.qt.io listing | Factual listing (Qt Company) | Yes | Yes | n/a | URL + date read |
| Qt for Python docs | Qt docs GFDL 1.3; examples BSD (not re-checked) | Brief | Yes | BSD examples yes | "Qt for Python docs" + URL |
| NuGet / PyPI pages | Factual metadata; package licenses vary | Yes | Yes | n/a | URL + date read |
| Dawloom benchmark blog | Copyright Dawloom (no open license seen) | Brief only | Yes | No (check repo license first) | Author Rahib Khan, URL, 2026-12-10\[4\] |
| Yu et al. 2020 (accepted manuscript) | Copyright retained; license "Unspecified" | Brief only | Yes | n/a | Full citation + DOI 10.1108/INTR-05-2019-0223\[10\] |

## 9. Not found, contested, not covered

**Not found (searched at least two ways, or the page could not be opened):**
- A cold-to-warm start ratio for desktop apps.
- Defender's scan cache or "remembered" behaviour.
- Whether signing reduces scanning.
- A measured small-files cost.
- Microsoft's memory-compression page.
- A Microsoft idle wake-up budget.
- Timer behaviour in Qt, .NET and Chromium.
- Electron locale trimming sizes.
- UPX's current version.
- The WebView2 Runtime version.
- WPR/WPA versions.
- PySide6 end-of-support date.
- An exact `CreateMemoryResourceNotification` threshold on any current Microsoft page.\[39\]

**Seen only in search excerpts or not opened; verify before use:**
- PyInstaller 6.22.3 (12 Sep 2026).\[48\]
- Tauri CLI 2.13.1 (12 Dec 2026).\[49\]
- `JOBOBJECT_EXTENDED_LIMIT_INFORMATION` wording ("limit for the virtual memory that can be committed").\[17\]
- `EmptyWorkingSet` "useful primarily for testing and tuning": the wording comes from the indexed text of Microsoft Learn's "Working Set Information" page, and the Danish mirror matches it, but the fetched body was truncated.
- Yu et al.'s 0.5 s and 5.5 s thresholds.\[10\]
- The IEEE 8440174 app-launch threshold study (62 participants; 12.29% and 17.57%).\[44\]
- The PySide6 131 → 82 MB before/after (dev.to).\[16\]
- Qt's "drastically reduce" wording (the page body didn't render).\[14\]
- Microsoft's "up to 30%" Dev Drive build claim. Its primary source is the Windows Developer Blog post of 1 Jun 2023 ("up to 30% better performance for overall build times compared to current, in-market Windows 11 (22H2)"). It is vendor-measured and covers build times, not start-up.
- PyInstaller's `--noupx` false-positive advice.\[31\]
- WPA graph names and WPR profile IDs.

**Contested:**
- Exclusions. Microsoft says not to exclude program folders (F3), yet the Dev Drive page tells admins troubleshooting high Defender CPU to "add them to the exclusions" (F1 page).\[1\]\[12\] The positions reconcile as admin tuning against end-user advice.
- Tauri against Electron memory. Many secondary posts claim large savings, but the only rerunnable Windows test found near-parity (F20).\[4\]\[54\] A macOS secondary test, not opened, reported 109 MB against 128 MB idle.\[55\]

**Not covered:** MSIX packaging cost, Linux equivalents (perf, cgroups), Go and Rust native toolkits as the "small native choice", 10,000-row table measurements, and page-file sizing on 4 and 8 GB PCs.

## Sources

1. [Protect Dev Drive using performance mode - Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-endpoint-antivirus-performance-mode)
2. [New-MpPerformanceRecording (DefenderPerformance)](https://learn.microsoft.com/en-us/powershell/module/defenderperformance/new-mpperformancerecording?view=windowsserver2025-ps)
3. [Known trimming incompatibilities - .NET](https://learn.microsoft.com/en-us/dotnet/core/deploying/trimming/incompatibilities)
4. <https://dawloom.com/blog/tauri-vs-electron-vs-wpf-benchmark/>
5. [Job Objects - Win32 apps](https://learn.microsoft.com/en-us/windows/win32/procthread/job-objects)
6. [SetProcessInformation function (processthreadsapi.h) - Win32 apps](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-setprocessinformation)
7. [Reduce Process Interference with Task Manager Efficiency Mode - Performance and Diagnostics](https://devblogs.microsoft.com/performance-diagnostics/reduce-process-interference-with-task-manager-efficiency-mode/)
8. [Performance best practices for WebView2 apps - Microsoft Edge Developer documentation](https://learn.microsoft.com/en-us/microsoft-edge/webview2/concepts/performance)
9. [Index of /official\_releases/QtForPython/pyside6](https://download.qt.io/official_releases/QtForPython/pyside6/)
10. <https://research-api.cbs.dk/ws/portalfiles/portal/66651668/chee_wee_tan_et_al_unravelling_the_relationship_between_response_time_and_user_experience_in_mobile_applications_acceptedversion.pdf>
11. [performance analyzer reference](https://learn.microsoft.com/en-us/defender-endpoint/performance-analyzer-reference)
12. [Exclusions to avoid in Microsoft Defender Antivirus and Defender for Endpoint - Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/common-exclusion-mistakes-microsoft-defender-antivirus)
13. [Built-in Recording Profiles](https://learn.microsoft.com/en-us/windows-hardware/test/wpt/built-in-recording-profiles)
14. [pyside6-deploy: the deployment tool for Qt for Python - Qt for Python](https://pages-test.qt.io/qtforpython-6.5/deployment/deployment-pyside6-deploy.html)
15. [pyside6-deploy: the deployment tool for Qt for Python - Qt for Python](https://doc.qt.io/qtforpython-6/deployment/deployment-pyside6-deploy.html)
16. [What Makes a PySide6 App Heavy? 36 MB of Qt Modules We Excluded and 6 MB We Didn't - DEV Community](https://dev.to/wgeorgeassistantia/what-makes-a-pyside6-app-heavy-36-mb-of-qt-modules-we-excluded-and-6-mb-we-didnt-581c)
17. [JOBOBJECT\_EXTENDED\_LIMIT\_INFORMATION structure (winnt.h)](https://learn.microsoft.com/en-us/windows/desktop/api/winnt/ns-winnt-jobobject_extended_limit_information)
18. [CreateMemoryResourceNotification function (memoryapi.h)](https://learn.microsoft.com/en-us/windows/desktop/api/memoryapi/nf-memoryapi-creatememoryresourcenotification)
19. [.NET 8 and .NET 9 will reach End of Support on November 10, 2026 - .NET Blog](https://devblogs.microsoft.com/dotnet/dotnet-8-9-end-of-support/)
20. [Schedule | Electron Releases](https://releases.electronjs.org/schedule)
21. Microsoft Learn
22. [Avalonia release notes & changelog: latest 12.2.2 · DepDelta](https://depdelta.com/nuget/Avalonia)
23. [Avalonia 12.2.2](https://www.nuget.org/packages/avalonia)
24. [Nuitka](https://pypi.org/project/Nuitka/)
25. [Windows Performance Recorder](https://learn.microsoft.com/en-us/windows-hardware/test/wpt/windows-performance-recorder)
26. [.NET support dates in November 2026: .NET 8 and 9 have ended, .NET Framework 4.6.2 goes in January](https://www.aspneto.com/dotnet-support-end-dates.html)
27. [Native AOT deployment overview - .NET](https://learn.microsoft.com/en-us/dotnet/core/deploying/native-aot/)
28. [WinUI vs WPF in 2026: A Practical Comparison for .NET Desktop Developers](https://www.ctco.blog/posts/winui-vs-wpf-2026-practical-comparison/)
29. [pyside/pyside-setup.git - Git super project for PySide](https://code.qt.io/cgit/pyside/pyside-setup.git/diff/sources/pyside6/doc/deployment/deployment-pyside6-deploy.rst?id2=f251f658c135e87ab82f58ba162867935caed21a)
30. [Nuitka/nuitka/plugins/standard/PySidePyQtPlugin.py at develop · Nuitka/Nuitka · GitHub](https://github.com/Nuitka/Nuitka/blob/develop/nuitka/plugins/standard/PySidePyQtPlugin.py)
31. [AV detecting it as malicious file · Issue #4694 · pyinstaller/pyinstaller · GitHub](https://github.com/pyinstaller/pyinstaller/issues/4694)
32. [Python To EXE: Your Ultimate Conversion Guide](https://web.learnmodernpython.com/python-to-exe-your-ultimate-conversion-guide/)
33. [How to Build a Single EXE File for Your Python Application with PyInstaller (Eliminate DLLs) — pythontutorials.net](https://www.pythontutorials.net/blog/how-can-i-make-a-application-with-single-exe-file-using-python/)
34. [Using PyInstaller — PyInstaller 3.3 documentation](https://pyinstaller.org/en/v3.3/usage.html)
35. [» Jobs and Silos: Process Grouping and Resource Limits](https://genxcyber.com/windows-job-objects-silos-process-grouping-resource-limits/)
36. [ns winnt jobobject cpu rate control information](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_cpu_rate_control_information)
37. [Windows Job Objects: enforcing a 300-second wall-clock deadline and a 512 MiB aggregate commit limit - Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/6099112/windows-job-objects-enforcing-a-300-second-wall-cl)
38. [referencesource/System.Web/Hosting/LowMemoryMonitor.cs at main · microsoft/referencesource · GitHub](https://github.com/microsoft/referencesource/blob/main/System.Web/Hosting/LowMemoryMonitor.cs)
39. [feat(scheduler): read memory pressure on Windows by marcoabreu · Pull Request #2203 · kunobi-ninja/kache · GitHub](https://github.com/kunobi-ninja/kache/pull/2203)
40. [Working Set - Win32 apps](https://learn.microsoft.com/en-us/windows/win32/memory/working-set)
41. [Working Set Trimming: How Windows MM Ages & Evicts Pages](https://genxcyber.com/windows-working-set-trimming-policy-detection/)
42. [WebView2 Win32 C++ ICoreWebView2\_19](https://learn.microsoft.com/en-us/microsoft-edge/webview2/reference/win32/icorewebview2_19?view=webview2-1.0.4370.26)
43. [Efficiency Tips for Windows ML Inference](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/efficiency-tips)
44. [Research on the user time difference threshold during the mobile terminal app launch process](https://ieeexplore.ieee.org/abstract/document/8440174)
45. [A family of experiments about how developers perceive delayed system response time](https://oulurepo.oulu.fi/server/api/core/bitstreams/825352e8-a871-4d70-a190-5303994766d2/content)
46. [Getting Started - Qt for Python](https://doc.qt.io/qtforpython-6/gettingstarted.html)
47. [PySide — Grokipedia](https://grokipedia.com/page/PySide)
48. [pyinstaller 6.22.3 on PyPI - Libraries.io - security & maintenance data for open source software](https://libraries.io/pypi/pyinstaller)
49. [tauri-cli](https://v2.tauri.app/release/tauri-cli/)
50. [.NET End of Support: .NET 8 and 9 Ended, .NET 10 LTS](https://nhimg.org/dotnet-end-of-support-versions-tracker)
51. [.NET 8 End of Life (10 Nov 2026): CVEs and Patches After EOL](https://www.osseva.io/eol/dotnet-8)
52. [Win32 Job Objects — what does JobMemoryLimit guarantee when VirtualAlloc fails? - Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/6111330/win32-job-objects-what-does-jobmemorylimit-guarant)
53. [The function of EmptyWorkingSet - Windows API - Delphi-PRAXiS \[en\]](https://en.delphipraxis.net/topic/11525-the-function-of-emptyworkingset/)
54. [Tauri vs Electron 2026: Benchmarks, RAM, and When Electron Wins](https://rustify.rs/articles/rust-tauri-vs-electron-2026)
55. [Tauri vs. Electron vs. Deno Desktop vs. Electrobun: A Practical Comparison](https://betterstack.com/community/guides/scaling-nodejs/tauri-vs-electron-vs-deno-vs-electrobun/)
