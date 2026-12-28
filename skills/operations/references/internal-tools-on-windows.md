# Internal web tools on a Windows machine

Read this for keeping a small Python or C# web app running for 5 to 50 people on one Windows
machine: service, task or IIS, clean stops, Windows sign-in, HTTPS, health checks and alerts,
updates, SQLite backups, and the handover page. Writing it is `coding`'s `python-web-apps`.

gMSA setup and NTLM are `active-directory-security`; support dates and AD CS, `windows-admin`; mail
routes, `email-authentication`; other backups, `backup-and-recovery`; IIS and event logs,
`log-analysis`. In other skills: rollout and shared databases, `careful-rollout`; programs with a
window, `windows-desktop-apps`; numbers on a wall, `wall-displays`.

## Rules

1. **Run it as a Windows service or under IIS, never in a console window or under a person's
   account.** It must be up after a restart with nobody signed in.
2. **Move off .NET 8 and 9.** Support for both ended 2026-11-10 (fact `cs-dotnet8-9-end`).
3. **Crash with a nonzero exit code, and set the service to restart on failure.** A tidy exit after
   an error leaves it stopped (fact `iwt-exit`).
4. **Prove the clean stop.** Restart the service during a slow save and see what the user gets.
5. **Never trust a name in a header** unless only IIS can reach the app's port.
6. **Check it from another machine,** and show the data's age, not only that the page opens.
7. **Copy SQLite with its own backup call,** and restore a copy every quarter.

### Which way to run it

| Way | Choose it for | Trap |
|---|---|---|
| Windows service | The default. C#: `AddWindowsService`; Python: a wrapper | It starts in `system32`, with no mapped drives: use full and UNC paths |
| IIS | Windows sign-in for a Python app | On Windows 10 or 11 Pro it runs 10 requests at once (fact `iwt-iis-client`): use Windows Server |
| Scheduled task | Jobs that end: backups, checks | Stopped after 72 hours by default (fact `iwt-task`) |

Under IIS, Python goes through HttpPlatformHandler, not the dead wfastcgi (fact `iwt-hph`), and
needs no wrapper. For an app with SQLite or timers, keep `processesPerApplication` at 1 (Microsoft's
sample says 16); set `idleTimeout` to 0, or it stops after 20 quiet minutes (fact `iwt-idle`); and
set `disallowOverlappingRotation` to true, or a recycle runs two copies.

### Service wrappers for Python

| Wrapper | State on 2026-12-26 |
|---|---|
| WinSW 2.x | 2.15.0 of 2026-12-12, MIT (fact `iwt-winsw`). First choice, though quiet from 2021 to November 2026 |
| Servy | 11.2.0 of 2026-12-16, MIT (fact `iwt-servy`). Has a window to set it up |
| NSSM | Last stable 2014; Windows 10 and later need its 2017 preview (fact `iwt-nssm`). Not for new work |

<!-- example: unchecked, needs Windows and WinSW; elements read in its 2.15.0 documentation -->
```xml
<service>
  <id>orders</id>
  <name>Orders tool</name>
  <executable>D:\apps\orders\1.4.0\.venv\Scripts\python.exe</executable>
  <arguments>-m uvicorn app:app --host 0.0.0.0 --port 8001 --timeout-graceful-shutdown 10</arguments>
  <workingdirectory>D:\apps\orders\1.4.0</workingdirectory>
  <serviceaccount>
    <domain>CORP</domain>
    <user>svc-orders$</user>
    <allowservicelogon>true</allowservicelogon>
  </serviceaccount>
  <stoptimeout>20 sec</stoptimeout>
  <onfailure action="restart" delay="10 sec"/>
  <logpath>D:\logs\orders</logpath>
  <log mode="roll-by-size"/>
</service>
```

- **This one answers the whole network,** so it must not read a name from a header.
- **Name the account.** WinSW's default is LocalSystem (fact `iwt-winsw-doc`). The gMSA reads the
  program folder, and writes only to data and logs.
- **WinSW sends Ctrl+C, waits 15 seconds, then kills** (fact `iwt-winsw-doc`). Tested here on Linux:
  Uvicorn 0.58 waits for a long request without limit unless given one; Waitress 3.0.2 drops one
  still running after 5 seconds. Keep the app's limit under the wrapper's.
- **A taken port doesn't stop a second copy on Windows.** Waitress sets `SO_REUSEADDR`, so both can
  listen and either may answer (fact `iwt-reuse`). Hold a lock file in the data folder.
- **PyInstaller: one folder.** One file runs as two processes and unpacks at each start.

### Sign-in with the Windows account

- **C# under IIS:** turn Anonymous off and Windows Authentication on in the project's `web.config`,
  as a publish may undo IIS Manager's change. **On Kestrel:** the Negotiate package.
- **Python:** IIS signs the person in. With `forwardWindowsAuthToken="true"`, each request carries
  `X-IIS-WindowsAuthToken`: a handle, not a name, and yours to close (fact `iwt-token`).

<!-- example: unchecked, needs Windows, IIS and pywin32; calls read in pywin32's documentation -->
```python
import win32api
import win32security


def windows_user(header: str) -> str:
    handle = int(header, 16)
    try:
        sid = win32security.GetTokenInformation(handle, win32security.TokenUser)[0]
        name, domain, _ = win32security.LookupAccountSid(None, sid)
    finally:
        win32api.CloseHandle(handle)
    return f"{domain}\\{name}"
```

Microsoft's Flask sample impersonates the visitor and never reverts, so the thread goes on as them.

**Forging it.** Waitress listens on every address by default (fact `iwt-waitress`), and anyone who
reaches the port can write `X-Remote-User: CORP\boss`. Listen on `127.0.0.1`, and refuse a request
with no token. Then send a made-up header from another PC, to the port and through IIS: Microsoft
doesn't say IIS removes a visitor's own copy, so this test decides.

**Kerberos** needs the tool's name registered, or the browser falls back to NTLM, which is going
away (fact `ads-ntlm-off`):

- **Kestrel:** on the service's account (fact `iwt-spn`):
  `setspn -S HTTP/orders.corp.example.com CORP\svc-orders$`
- **IIS:** by default on the computer, whose own name already works. Add only another name.
- **Check** on a PC: `klist get HTTP/orders.corp.example.com` returns a ticket.

**A password box** usually means the browser takes a name with dots for the internet. List the tool
in the `AuthServerAllowlist` policy (fact `iwt-allowlist`). A name isn't permission: check a group.
Silent sign-in also needs CSRF tokens on every change. For phones, use Entra ID instead.

### HTTPS

- **Your own AD CS certificate** suits domain PCs, and renews by autoenrollment. IIS keeps serving
  the old one until *Enable Automatic Rebind of Renewed Certificate* is on. Uvicorn reads its file
  at start, so restart it after each renewal.
- **A public certificate** suits phones too. It needs a DNS challenge, makes the name public, and
  lasts at most 200 days, 100 from 2027-03-15 (fact `iwt-cert`), so automate it.

### Knowing it's down or stale

- **`/health` reads the database** and returns the version and the time of the newest source record.
  "Last run" looks fresh when the feed is dead.
- **A task on another machine calls it every 5 minutes,** alerts on the second failure and on
  recovery, and warns 21 days before the certificate ends. With Anonymous off, it needs an account.
- **Teams:** old connector addresses stopped by 2026-05-22 (fact `iwt-teams`). Use a Workflows
  webhook, keep its address secret, and give the flow a second owner. One unused for 90 days may be
  turned off (fact `iwt-flow`), so send a weekly "all is well", which tests the alarm too.
- **Email:** passwords for SMTP go off by default from the end of January 2027 (fact
  `eml-smtp-jan`). Use a relay connector or OAuth.

### Updating and going back

1. Put the new version in its own folder, with its own `.venv`. Run it on another port, against a
   copy of the data.
2. Stop the service, back up the database, change the folder in the service's settings, start it,
   and read the version in `/health`.
3. To go back, change the folder back. If the update changed or removed data, restore step 2's copy
   too, and lose what was entered since.

### Copying and restoring SQLite

Keep the file on the machine's own disk: WAL mode fails on a share, and recent changes sit in the
`-wal` file (fact `iwt-wal`). Tested here on a busy database: this script copied 1,500 rows, and a
plain copy taken straight after held 817 and passed `integrity_check`.

```python
import sqlite3
import sys
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path


def back_up(source: Path, folder: Path) -> Path:
    target = folder / f"{source.stem}-{datetime.now(UTC):%Y%m%dT%H%M%SZ}.db"
    # mode=rw: a wrong path must fail, not create an empty database
    uri = f"{source.resolve().as_uri()}?mode=rw"
    with (
        closing(sqlite3.connect(uri, uri=True, timeout=30)) as live,
        closing(sqlite3.connect(target)) as copy,
    ):
        live.backup(copy)
        result = copy.execute("PRAGMA integrity_check").fetchone()[0]
    if result != "ok":
        raise RuntimeError(f"{target}: {result}")
    return target


print(back_up(Path(sys.argv[1]), Path(sys.argv[2])))
```

Then copy the result off the machine. **To restore,** stop the service and move the old `.db`,
`-wal` and `-shm` files aside together. **To test,** start the tool on another PC against last
night's copy, and compare its newest record and one known total. Write the date down.

### The handover page

One page, kept off that machine: what it's for, its owner and users; address, server, service name
and account; folders for program, data, logs and settings; where secrets are kept, never the
secrets; what `/health` should say; commands to restart, update and go back; where backups go and
the last restore test; end dates for the runtime and certificate; who gets alerts.

## Mistakes

- **"It restarts by itself", untried.** End it in Task Manager and watch.
- **A backup of a mistyped path:** SQLite makes an empty file, and it checks out "ok".
- **The developer's own account:** the service stops when the password changes or they leave.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Runs in someone's session | No service or IIS site; a window left open | `BLOCKER` | A service |
| Identity from a header, port open | Listens beyond `127.0.0.1` | `BLOCKER` | Loopback, firewall, the token |
| LocalSystem or a person | The service's *Log On As* | `GAP` | A gMSA |
| Alerts to a dead address | Connector address; SMTP password | `BLOCKER` | Workflows; relay |
| Farm for ten people | Load balancer, containers | `OVER` | One service |

## Why

### A service, not a window

- **The reason:** a window ends when its owner signs out, and an update restarts the PC at night.
- **What others do:** a scheduled task at startup, which works until its third day.
- **What it costs:** an account to manage, and logs instead of a window to watch.
- **When to choose differently:** a Python app needs sign-in: IIS.

### What isn't settled

Nothing here ran on Windows: the service file, token code and commands come from documentation. No
page says HttpPlatformHandler asks the app to stop before ending it, so do rule 4's test under IIS.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `iwt-exit` | Recovery needs a nonzero exit | [Learn](https://learn.microsoft.com/en-us/dotnet/core/extensions/windows-service) | "To correctly allow the service to be restarted, you can call Environment.Exit with a non-zero exit code" | 2026-12-26 | 2027-12-26 |
| `iwt-iis-client` | IIS on Windows Pro: 10 at once | [Learn](https://learn.microsoft.com/en-us/iis/troubleshoot/request-restrictions) | "Windows Server OS doesn't have these request restrictions." | 2026-12-26 | 2027-12-26 |
| `iwt-task` | Tasks stop after 72 hours | [Learn](https://learn.microsoft.com/en-us/windows/win32/taskschd/tasksettings-executiontimelimit) | "a task will be stopped 72 hours after it starts to run" | 2026-12-26 | 2027-12-26 |
| `iwt-hph` | HttpPlatformHandler, not wfastcgi | [Learn](https://learn.microsoft.com/en-us/visualstudio/python/configure-web-apps-for-iis-windows) | "the WFastCGI project is no longer maintained" | 2026-12-26 | 2027-06-26 |
| `iwt-idle` | Idle apps stop, by default at 20 minutes | [Learn](https://learn.microsoft.com/en-us/iis/configuration/system.applicationhost/applicationpools/add/processmodel) | "how long (in minutes) a worker process should run idle" | 2026-12-26 | 2027-12-26 |
| `iwt-winsw` | WinSW 2.15.0 | [NuGet](https://www.nuget.org/packages/WinSW/2.15.0) | Checked by hand, 2026-12-26: “2026-12-12T21:43:46”, “MIT”; 2.11.0 “2021-03-17”, in the registry | 2026-12-26 | 2027-03-26 |
| `iwt-servy` | Servy 11.2.0 | [Chocolatey](https://community.chocolatey.org/packages/servy) | "Updated: 16 Dec 2026" | 2026-12-26 | 2027-03-26 |
| `iwt-nssm` | NSSM 2.24, 2014 | [NSSM](https://nssm.cc/download) | "should use prelease build 2.24-101 or any newer build" | 2026-12-26 | 2027-12-26 |
| `iwt-winsw-doc` | LocalSystem; Ctrl+C, 15 seconds, kill | [WinSW](https://raw.githubusercontent.com/winsw/winsw/v2.15.0/doc/xmlConfigFile.md) | "If your service does not need a high privilege level", "then wait for up to 15 seconds" | 2026-12-26 | 2027-06-26 |
| `iwt-reuse` | Two programs can share a port | [Learn](https://learn.microsoft.com/en-us/windows/win32/winsock/using-so-reuseaddr-and-so-exclusiveaddruse) | "cannot be guaranteed to be handled by the correct socket" | 2026-12-26 | 2027-12-26 |
| `iwt-token` | The token header | [Learn](https://learn.microsoft.com/en-us/iis/extensions/httpplatformhandler/httpplatformhandler-configuration-reference) | "It is the responsibility of that process to call CloseHandle on this token per request." | 2026-12-26 | 2027-12-26 |
| `iwt-waitress` | Waitress listens everywhere | [Waitress](https://docs.pylonsproject.org/projects/waitress/en/stable/arguments.html) | "which means "all IP addresses on this host"" | 2026-12-26 | 2027-12-26 |
| `iwt-spn` | Kestrel: on the service's account | [Learn](https://learn.microsoft.com/en-us/aspnet/core/security/authentication/windowsauth) | "must be added to the user account running the service, not the machine account" | 2026-12-26 | 2027-12-26 |
| `iwt-allowlist` | Which servers get silent sign-in | [Learn](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-browser-policies/authserverallowlist) | "Specifies which servers to enable for integrated authentication." | 2026-12-26 | 2027-12-26 |
| `iwt-cert` | 200 days, then 100 | [CA/Browser Forum](https://cabforum.org/working-groups/server/baseline-requirements/requirements/) | "issued on or after 2027-03-15 and before 2029-03-15 SHOULD NOT have a Validity Period greater than 99 days" | 2026-12-26 | 2027-06-26 |
| `iwt-teams` | Connectors are off | [Microsoft](https://devblogs.microsoft.com/microsoft365dev/retirement-of-office-365-connectors-within-microsoft-teams/) | "After these dates, Office 365 Connectors will no longer function" | 2026-12-26 | 2027-06-26 |
| `iwt-flow` | Unused flows go off | [Learn](https://learn.microsoft.com/en-us/power-automate/limits-and-config) | "A cloud flow that isn't triggered within a 90 day period might be turned off." | 2026-12-26 | 2027-06-26 |
| `iwt-wal` | WAL needs a local disk | [SQLite](https://www.sqlite.org/wal.html) | "WAL does not work over a network filesystem", "transactions that were previously committed to the database might be lost" | 2026-12-26 | 2027-12-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| [Microsoft Learn](https://learn.microsoft.com/) | Services, IIS, sign-in | CC BY 4.0 |
| [Microsoft's Flask sample](https://techcommunity.microsoft.com/blog/iis-support-blog/fetching-windows-auth-user-id-issue-in-python-flask-application-on-iis-with-http/4232183); blogs | Its fault; Teams | Microsoft: short quotes |
| WinSW, Servy; NSSM, [SQLite](https://www.sqlite.org/) | Wrappers; copies | MIT; public domain |
| Waitress, Uvicorn, PyInstaller, pywin32 | Stops, ports, tokens | ZPL 2.1; BSD-3-Clause; GPL-2.0 with exception; PSF |
| [CA/Browser Forum](https://cabforum.org/) | Certificate lifetimes | CC BY 4.0 |
