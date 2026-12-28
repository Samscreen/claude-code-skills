# How a Windows desktop program behaves

Read this for building a desktop program for Windows, in C# or Python, that behaves like one:
picking the toolkit, sharp text on every monitor, light and dark, where settings and logs live, one
copy at a time, starting with Windows, notifications, long paths, crashes and shutdown.

Packaging and signing are `windows-app-shipping`, and C# itself is `csharp-coding`. Layout, dialogs
and wording are the `user-experience` skill's `interface-patterns` and `windows-and-dialogs`.

## Rules

1. **Keep the toolkit you have.** Microsoft says so for WPF and Windows Forms (fact `wapp-keep`).
2. **Declare per-monitor DPI awareness, version 2,** in the manifest or project file, never late in
   code (fact `wapp-dpi-manifest`).
3. **Follow the system's light or dark setting,** and turn to the system's own colors in a contrast
   theme.
4. **Write only to the user's own folders.** Program Files is read-only to a standard user, and a
   program shouldn't need an administrator to save its settings (fact `wapp-uac`).
5. **One copy per signed-in user,** if two would fight over the same files. The second start brings
   the first one's window forward and exits.
6. **Ask before starting with Windows,** and put the switch in the program's settings.
7. **Never run the whole program as administrator.** Its notifications then vanish without an error
   (fact `wapp-toast-admin`). Put the one step that needs it in a helper.
8. **Log to a file, and log every crash,** with the version, before the process ends.
9. **Save as you go.** Windows gives a program about five seconds at shutdown (fact
   `wapp-shutdown`), and none in a power cut.

### The toolkit

| Toolkit | Choose it for | Support |
|---|---|---|
| Windows Forms | Internal tools and data entry, quickly | With .NET: 10 and 11 both to 2028-11-14 |
| WPF | Rich data-bound windows, existing WPF | The same |
| WinUI 3 | A new Windows-only program; Microsoft's pick (fact `wapp-winui`) | Windows App SDK (fact `ip-wasdk`) |
| Avalonia 12.2.2 | C# on Windows, macOS and Linux | No end date found |
| PySide6 6.12.1 | Python, or the same on three systems | Qt 6.12 to 2031-09-30, for paying customers |

.NET's dates are facts `cs-dotnet10-lts` and `cs-dotnet11-sts`. Qt's later long-term patches go to
commercial customers first, and 6.12 is the last to run on Windows 10 (facts `wapp-qt-lts` and
`wapp-qt-win10`): with the free edition, plan to move up with each new version. PySide6 is LGPL,
which `security`'s `software-licenses` covers.

### Sharp on every monitor

| Toolkit | What to do |
|---|---|
| Windows Forms | `<ApplicationHighDpiMode>PerMonitorV2</ApplicationHighDpiMode>` in the project; the default is `SystemAware` (fact `wapp-dpi-winforms`) |
| WPF, tkinter, plain Win32 | An application manifest with `<dpiAwareness>PerMonitorV2</dpiAwareness>` |
| Qt 6, PySide6 | Nothing: it's the default (fact `wapp-dpi-qt`) |

PyInstaller 6.22.3's own manifest turns on long paths and says nothing about DPI, so a frozen
tkinter program needs `--manifest`. Windows Forms scales only some controls by itself, so drag the
window between a 100% and a 150% monitor before calling it done.

### Light and dark

- **Windows Forms:** `Application.SetColorMode(SystemColorMode.System)` before the first window. It
  was final in .NET 10 (fact `wapp-dark-winforms`) and needs Windows 11. Controls you draw yourself
  take `SystemColors`, never fixed ones.
- **WPF:** `ThemeMode="System"` in `App.xaml` works, and compiled without a warning on SDK 11.0.101.
  Setting it in code stops with error `WPF0001`, because it's still experimental in .NET 11 (fact
  `wapp-dark-wpf`). Look over every window after a .NET update.
- **Qt and Avalonia** follow the system with their stock styles.

### Where things go

| What | Folder | In .NET, `Environment.SpecialFolder` |
|---|---|---|
| Settings, data, logs, caches | `%LocalAppData%\ExampleCo\ExampleApp` | `LocalApplicationData` |
| Small settings that follow a domain user | `%AppData%\ExampleCo\ExampleApp` | `ApplicationData` |
| Shared by everyone on the PC | `%ProgramData%\ExampleCo\ExampleApp` | `CommonApplicationData` |
| What the person made | Documents, or where they choose | `MyDocuments` |

- **Choose Local** when unsure: a roaming profile copies its files over the network at sign-in.
- **ProgramData:** the installer creates the folder and sets who may write to it.
- **Python:** `platformdirs` gives the Local folder by default (fact `wapp-platformdirs`). In Qt,
  `AppDataLocation` is Roaming and `AppLocalDataLocation` is Local (fact `wapp-qt-paths`).
- **Frozen Python:** the folder of `__file__` holds what was bundled, and can vanish at exit.
- **MSIX:** what's written under AppData goes to a private copy that other programs don't see and
  uninstalling deletes (fact `wapp-msix-appdata`). Save anything worth keeping in Documents.

### One copy, and a crash log

This compiled with warnings as errors for .NET 10 and 11:

```csharp
internal static class Program
{
    private const string Name = @"Local\ExampleCo.ExampleApp";

    [STAThread]
    private static void Main()
    {
        using Mutex onlyOne = new(initiallyOwned: false, Name);
        using EventWaitHandle showWindow = new(false, EventResetMode.AutoReset, Name + ".Show");
        if (!TryOwn(onlyOne))
        {
            showWindow.Set(); // Ask the running copy to come forward.
            return;
        }

        AppDomain.CurrentDomain.UnhandledException += (_, e) => Log(e.ExceptionObject);
        Application.SetUnhandledExceptionMode(UnhandledExceptionMode.ThrowException);

        ApplicationConfiguration.Initialize();
        Application.SetColorMode(SystemColorMode.System);
        using MainForm form = new();
        RegisteredWaitHandle? wait = null;
        form.Shown += (_, _) => wait = ThreadPool.RegisterWaitForSingleObject(
            showWindow, (_, _) => form.BeginInvoke(form.Activate), null, -1, false);
        form.FormClosed += (_, _) => wait?.Unregister(null);
        Application.Run(form);
        onlyOne.ReleaseMutex();
    }

    private static bool TryOwn(Mutex mutex)
    {
        try
        {
            return mutex.WaitOne(0);
        }
        catch (AbandonedMutexException)
        {
            return true; // The last copy crashed, and this one owns it now.
        }
    }
}
```

- `Log` appends the time, version and exception to a file under `%LocalAppData%`. Restore a
  minimized window before `Activate`, and expect Windows to flash its taskbar button at times.
- **`Local\` means one per session,** and is the default; `Global\` spans every session (fact
  `wapp-mutex`). Another program can take the name first and keep yours from starting, so where that
  matters Microsoft says to lock a file in the user's profile (fact `wapp-mutex-squat`).
- **Qt:** `QLockFile` with `setStaleLockTime(0)`, then `tryLock(100)`. With PySide6 6.12.1 a second
  copy was refused, and a new one got in after the first was killed.
- **WinUI 3** programs open many copies unless told not to: `AppInstance.FindOrRegisterForKey` (fact
  `wapp-winui-instance`).

### Starting with Windows

Write a quoted path to `HKCU\Software\Microsoft\Windows\CurrentVersion\Run`, 260 characters at most
(fact `wapp-run`), and delete it when the switch goes off and at uninstall. Windows doesn't promise
when it runs, so wait for the network. An MSIX program declares a startup task instead.

### Notifications

An unpackaged .NET program can send them with the Windows App SDK: attach `NotificationInvoked`,
then call `AppNotificationManager.Default.Register()`, which does the COM setup for you (fact
`wapp-toast-unpackaged`). The handler runs on a background thread, so go back to the window's. Push
from a server needs package identity.

### Long paths, crashes and restarts

- **Paths past 260 characters** need two switches: `longPathAware` in your manifest and
  `LongPathsEnabled` on the PC (fact `wapp-longpaths`). You own the first, so show a clear error.
- **Crash dumps:** Windows keeps them only once `LocalDumps` is set in the registry, by an
  administrator (fact `wapp-dumps`). Ask for it on one PC with a crash nobody can repeat.
- **Updates:** Restart Manager closes programs that hold files an installer needs. Close when asked,
  and call `RegisterApplicationRestart` to come back; it won't restart a program that ran under 60
  seconds (fact `wapp-restart`).
- **Shutdown:** save and answer at once. To hold it for a disc being written, say why with
  `ShutdownBlockReasonCreate`.

## Mistakes

- **Catching every exception and carrying on.** The window stays up over broken data. Log, tell the
  person, and close.
- **Testing on one monitor at 100%.** Blur and clipped text show at 125% and up.
- **Checking the process list for another copy.** It meets other people's sessions, and two quick
  starts both win.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Writes under the install folder | Paths from the `.exe`, `__file__` or the current folder | `BLOCKER` | `%LocalAppData%` |
| Manifest asks for an administrator | `requireAdministrator` on the whole program | `DRIFT` | `asInvoker`, and a helper |
| Blurry on a second monitor | No `PerMonitorV2` in project or manifest | `GAP` | Declare it |
| Crashes leave nothing | No unhandled-exception handler, no log file | `GAP` | Log, then close |
| Two copies fight over a file | No lock; settings overwritten | `GAP` | One copy per user |
| Unsupported runtime or toolkit | An ended .NET or Windows App SDK | `GAP`; `BLOCKER` where it opens outside files | Move up |
| Starts with Windows unasked | A `Run` entry written at install | `OVER` | A setting, off by default |
| Dark, contrast and mixed DPI | Code can't show it | `UNVERIFIABLE-HERE` | Look, on a real PC |

## Why

### Keeping the toolkit

- **The reason:** Windows Forms and WPF ship with each .NET and still gain features, dark mode among
  them, while a rewrite spends months to arrive where you were.
- **What others do:** Microsoft recommends WinUI 3 for new programs, and adding Windows App SDK
  features to old ones.
- **What it costs:** Windows only, and WPF's new theme isn't finished.
- **When to choose differently:** it must run on macOS or Linux, or is being redesigned anyway.

### Settings in the user's local folder

- **The reason:** it's writable without an administrator, separate for each person, and stays put
  when the program is replaced.
- **What it costs:** settings don't follow anyone to another PC, so offer an export.
- **When to choose differently:** a program carried on a USB stick.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `wapp-winui` | WinUI 3 for new programs | [Choose](https://learn.microsoft.com/windows/apps/desktop/choose-your-platform) | "Recommended for new apps." | 2026-12-26 | 2027-06-26 |
| `wapp-keep` | Existing ones keep theirs | [Plan your app](https://learn.microsoft.com/windows/apps/get-started/plan-your-app) | "Keep your framework, and add Windows features with the Windows App SDK." | 2026-12-26 | 2027-06-26 |
| `wapp-qt-lts` | 6.12 to 2031; long-term patches are commercial first | [Qt releases](https://doc.qt.io/qt-6/qt-releases.html) | "Qt 6.12.1 2031-09-30" and "limited to commercial customers" | 2026-12-26 | 2027-06-26 |
| `wapp-qt-win10` | Windows 10's last Qt | [Qt platforms](https://doc.qt.io/qt-6/supported-platforms.html) | "Qt 6.12 will be the last version to support Windows 10" | 2026-12-26 | 2027-06-26 |
| `wapp-dpi-manifest` | In the manifest | [Learn](https://learn.microsoft.com/windows/win32/hidpi/setting-the-default-dpi-awareness-for-a-process) | "supported, it is not recommended" and "PerMonitorV2" | 2026-12-26 | 2027-12-26 |
| `wapp-dpi-winforms` | The property and its default | [Learn](https://learn.microsoft.com/dotnet/core/project-sdk/msbuild-props-desktop) | "ApplicationHighDpiMode" and "SystemAware" | 2026-12-26 | 2027-12-26 |
| `wapp-dpi-qt` | Qt 6 does it | [Qt](https://doc.qt.io/qt-6/highdpi.html) | "Per-Monitor DPI Aware V2 by default" | 2026-12-26 | 2027-12-26 |
| `wapp-dark-winforms` | Final in .NET 10 | [Learn](https://learn.microsoft.com/dotnet/desktop/winforms/whats-new/net100) | "no longer considered experimental" | 2026-12-26 | 2027-12-26 |
| `wapp-dark-wpf` | Still experimental in .NET 11 | [API](https://learn.microsoft.com/dotnet/api/system.windows.application.thememode?view=windowsdesktop-11.0) | "This property is experimental and may be removed" | 2026-12-26 | 2027-06-26 |
| `wapp-uac` | A needless elevation | [Learn](https://learn.microsoft.com/windows/win32/uxguide/winenv-uac) | "requires administrator privileges unnecessarily by writing to" | 2026-12-26 | 2027-12-26 |
| `wapp-platformdirs` | Local by default | [Docs](https://platformdirs.readthedocs.io/en/latest/platforms.html) | "AppData\Local\Acme\SuperApp" | 2026-12-26 | 2027-12-26 |
| `wapp-qt-paths` | Qt's two folders | [Qt](https://doc.qt.io/qt-6/qstandardpaths.html) | "AppData/Roaming" and "AppData/Local" | 2026-12-26 | 2027-12-26 |
| `wapp-msix-appdata` | A private copy, removed with the program | [Learn](https://learn.microsoft.com/windows/msix/desktop/desktop-to-uwp-behind-the-scenes) | "private per-user, per-app location" and "deleted only when the app is removed" | 2026-12-26 | 2027-12-26 |
| `wapp-mutex` | `Local\` is the default | [Learn](https://learn.microsoft.com/dotnet/api/system.threading.mutex) | "visible in all terminal server sessions" | 2026-12-26 | 2027-12-26 |
| `wapp-mutex-squat` | The name can be taken | [Learn](https://learn.microsoft.com/windows/win32/api/synchapi/nf-synchapi-createmutexw) | "create a locked file in the user's profile directory" | 2026-12-26 | 2027-12-26 |
| `wapp-winui-instance` | Many copies by default | [Learn](https://learn.microsoft.com/windows/apps/windows-app-sdk/applifecycle/applifecycle-instancing) | "multi-instanced by default" | 2026-12-26 | 2027-06-26 |
| `wapp-run` | The limits of `Run` | [Learn](https://learn.microsoft.com/windows/win32/setupapi/run-and-runonce-registry-keys) | "no longer than 260 characters" and "does not provide guarantees" | 2026-12-26 | 2027-12-26 |
| `wapp-toast-unpackaged` | `Register` does the setup | [Learn](https://learn.microsoft.com/windows/apps/develop/notifications/app-notifications/app-notifications-dotnet) | "automatically sets up the COM server registration" | 2026-12-26 | 2027-06-26 |
| `wapp-toast-admin` | Nothing shows when elevated | [Learn](https://learn.microsoft.com/windows/apps/develop/notifications/app-notifications/app-notifications-quickstart) | "will fail silently" | 2026-12-26 | 2027-06-26 |
| `wapp-longpaths` | Two switches | [Learn](https://learn.microsoft.com/windows/win32/fileio/maximum-file-path-limitation) | "longPathAware" and "LongPathsEnabled" | 2026-12-26 | 2027-12-26 |
| `wapp-dumps` | Off by default | [Learn](https://learn.microsoft.com/windows/win32/wer/collecting-user-mode-dumps) | "This feature is not enabled by default." | 2026-12-26 | 2027-12-26 |
| `wapp-restart` | 60 seconds first | [Learn](https://learn.microsoft.com/windows/win32/api/winbase/nf-winbase-registerapplicationrestart) | "running for a minimum of 60 seconds" | 2026-12-26 | 2027-12-26 |
| `wapp-shutdown` | Five seconds, and don't block it | [Learn](https://learn.microsoft.com/windows/win32/shutdown/shutdown-changes-for-windows-vista) | "for 5 seconds" and "Applications should not block shutdown." | 2026-12-26 | 2027-12-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| Microsoft Learn | Everything about Windows and .NET | CC BY 4.0: short quotes, attributed |
| [Qt documentation](https://doc.qt.io/qt-6/) | DPI, folders, lock files, support | GFDL 1.3: facts, short quotes |
| [Avalonia](https://docs.avaloniaui.net/) and [platformdirs](https://platformdirs.readthedocs.io/) docs | Theme, folders | MIT for the projects: facts |
