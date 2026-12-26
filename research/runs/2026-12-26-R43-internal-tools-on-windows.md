# Verification: R43 internal tools on Windows (2026-12-26)

The owner ran the prompt on claude.ai and attached the report on 2026-12-26. The claims that reached
`internal-tools-on-windows`
were checked at their sources the same day, and each has a fact row in its module. The report below is unedited.

| Claim | Status | Checked against (2026-12-26) |
|---|---|---|
| NSSM's last stable release is 2.24 of 2014, and Windows 10 1703 and later need its 2017 pre-release | Verified | nssm.cc's download page |
| NSSM works on Windows 11 and Server 2025 | Not verified: its page names Windows 7, 8 and 10 only | nssm.cc's download page |
| WinSW 2.15.0 came out on 2026-12-12 and 2.14.2 on 2026-11-29, under MIT | Verified; NuGet shows nothing between 2.11.0 of March 2021 and November 2026 | NuGet's registry; WinSW's license file at v2.15.0 |
| WinSW version 3 is still an alpha | Not verified: its releases page couldn't be opened from here | None |
| Servy is at 11.1, under MIT | Imprecise: 11.2.0 of 2026-12-16 is on Chocolatey. The license is right | Chocolatey; Servy's license file |
| Shawl 1.9.0 came out on 2026-05-03, under MIT | Verified | crates.io |
| The service wrappers have no open security problems | Not verified: no advisory page was opened | None |
| A wrapper sends Ctrl+C, waits, then kills | Verified: WinSW waits 15 seconds, Shawl 3 | WinSW's documentation at 2.15.0; Shawl's documentation |
| A scheduled task stops after 72 hours unless its limit is `PT0S` | Verified | Microsoft Learn, ExecutionTimeLimit |
| A scheduled task restarts by its restart count and interval | Verified as settings; the behavior wasn't tried | Microsoft Learn, New-ScheduledTaskSettingsSet |
| The service manager keeps an app to one copy | Imprecise: it keeps the service to one, but a second copy started by hand can share the port | Microsoft Learn, SO_REUSEADDR; Waitress's code |
| Microsoft recommends HttpPlatformHandler for Python, and wfastcgi is dead | Verified; the page we read is dated 2025-07-31, not 2026-10-20 | Microsoft Learn, Python web apps on IIS |
| Microsoft supports HttpPlatformHandler | Imprecise: it's listed under Microsoft Supported Downloads, with no end date found | iis.net's download page |
| Microsoft's sample runs 16 copies of the Python app | Verified; the handler's own default is 1 | Microsoft Learn, both pages |
| `forwardWindowsAuthToken` sends a header the app must resolve | Verified: `X-IIS-WindowsAuthToken`, a handle the app must close | Microsoft Learn, HttpPlatformHandler reference |
| A visitor can forge an identity header by reaching the app's port | Verified as possible: Waitress listens on every address by default. Whether IIS removes a visitor's own token header isn't documented | Waitress's documentation; HttpPlatformHandler reference |
| Windows sign-in isn't supported over HTTP/2 | Imprecise as "it fails": the browser drops to HTTP/1.1 to sign in | Microsoft Learn, Windows Authentication in ASP.NET Core |
| For Kestrel the Kerberos name goes on the service's account, for HTTP.sys on the computer | Verified | Microsoft Learn, the same page; Kerberos troubleshooting |
| Negotiate on Kestrel breaks behind a proxy without 1:1 connections | Verified | Microsoft Learn, the same page |
| Edge and Chrome sign in silently only to intranet or listed sites | Verified for Edge: the policy is `AuthServerAllowlist`. Chrome's own page didn't load | Microsoft Learn, Edge policies |
| NTLM will be off by default in the next major Windows release | Verified earlier in another module, and cited from there | Fact `ads-ntlm-off` |
| .NET 8 and 9 ended on 2026-11-10, and .NET 10 runs to 2028-11-14 | Verified | Microsoft's .NET support policy |
| Public certificates last 200 days at most, 100 from 2027-03-15 and 47 from 2029-03-15 | Verified | CA/Browser Forum, Baseline Requirements 2.2.7 |
| What Chrome does with plain HTTP inside a building (left open) | Settled: the default warning covers public sites only | Google's security blog, October 2025 |
| Teams connectors stopped by 2026-05-22 | Verified | Microsoft 365 Developer Blog |
| SMTP passwords go off by default at the end of January 2027 | Verified | Exchange Team Blog, revised 2026-12-22 |
| Admins can turn SMTP passwords back on | Contradicted: the mailbox setting doesn't exempt you. A self-service exemption covers up to 50 mailboxes, until 2027-03-31 | Exchange Team Blog, 2026-12-16 |
| A live SQLite file needs the backup API or `VACUUM INTO` | Verified, and tested: a plain copy of a busy database lost rows and still passed the integrity check | SQLite's documentation; our own run |
| WAL mode doesn't work on a network share | Verified | SQLite's WAL page |
| A PyInstaller one-file program unpacks at each start and runs as two processes | Verified | PyInstaller's documentation |
| `app_offline.htm` takes any IIS app offline | Imprecise: it belongs to the ASP.NET Core Module | Microsoft Learn, app_offline |

Not used from the report: Caddy, Litestream and win-acme; Hypercorn; the `current` junction, as changing the
service's folder does the same job; separate live and ready addresses, as one is enough at this size; channel
binding; and Windows Server 2016's end date, which another module has.

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R43 · FORM: research-result v1
Save as: R43-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R43: Keeping a small internal web tool alive on a Windows machine

For a 5–50 user internal Python or ASP.NET Core app on one domain-joined Windows box, run it as a real Windows service under a group managed service account (ASP.NET Core natively, or Python behind a maintained wrapper such as WinSW 2.x), put IIS with Windows Authentication in front only when you need domain sign-in, and treat four dated changes as urgent: .NET 8 and .NET 9 went out of support on 10 November 2026, Exchange Online turns SMTP basic auth off by default at the end of January 2027, Teams Office 365 connectors stopped working in May 2026, and NTLM will be off by default in the next major Windows release.

## TL;DR

- **Hosting:** a Windows service beats a scheduled task (tasks are killed after 72 hours by default) and beats a console window; WinSW 2.15.0 (12 Dec 2026) is actively maintained, NSSM's last stable release is still 2.24 from 2014 and needs the 2017 pre-release build on Windows 10 1703 and later.
- **Sign-in:** IIS Windows Authentication (Negotiate) works for intranet apps, but Kerberos needs the SPN on the right account (user account for Kestrel, machine account for HTTP.sys), it does not work over HTTP/2, and any header-based identity hand-off to a Python app is forgeable if the app's own port is reachable.
- **Alerts and data:** old Teams connectors are gone (use Workflows webhooks), SMTP basic auth is going (use OAuth or a relay connector), and SQLite in WAL mode must stay on a local disk.

## 1. Summary

1. .NET 8 and .NET 9 both reached end of support on 10 November 2026; .NET 10 (LTS) is supported to 14 November 2028 and .NET 11 (STS) shipped 10 November 2026.\[1\] Any ASP.NET Core tool still on 8 or 9 is unpatched today.
2. A scheduled task is stopped 72 hours after it starts unless ExecutionTimeLimit is set to PT0S; it is not a drop-in service substitute.\[1\]\[2\]
3. WinSW 2.x is not just "maintained enough": 2.14.2 (29 Nov 2026) and 2.15.0 (12 Dec 2026) shipped this quarter, and 2.15.0 adds requiredPrivileges to restrict service privileges.\[3\] WinSW 3 is still alpha only.\[3\]
4. NSSM: latest stable 2.24 (2014-08-31); the project itself tells Windows 10 Creators Update (1703) and newer users to run pre-release 2.24-101 (2017-04-26). Its download page names Windows 7, 8 and 10 as supported, and says nothing about Windows 11 or Server 2025.\[4\]
5. Microsoft Learn (updated 20 Oct 2026) recommends HttpPlatformHandler for Python on IIS and says wfastcgi is no longer maintained.\[5\]
6. For ASP.NET Core behind IIS, the ASP.NET Core Module forwards the Windows Authentication token to the app by default; for Kestrel alone, the Negotiate package handles it, with the SPN on the service's user account.\[6\]
7. Windows Authentication does not complete over HTTP/2; the client must drop to HTTP/1.1.\[6\]
8. Negotiate on Kestrel must not sit behind a proxy unless the proxy keeps 1:1 connection affinity.\[6\]
9. NTLM: Microsoft's stated target is to disable network NTLM by default in the next major Windows Server and client release; no date has been published (see section 9 for sourcing caveat).\[7\]\[8\]
10. Exchange Online: as of Microsoft's 22 Dec 2026 revision, SMTP AUTH basic authentication is disabled by default for existing tenants at the end of January 2027 (moved from end of December 2026); a final removal date will be announced in the second half of 2027.\[9\]\[10\]\[11\]
11. Teams Office 365 connectors (including the classic Incoming Webhook) were disabled between 18 and 22 May 2026; Workflows (Power Automate) webhooks are the replacement.\[12\]\[13\]\[14\]
12. SQLite: WAL mode does not work over a network filesystem; keep the database on the server's local disk.\[15\]
13. PyInstaller one-file programs extract to a temporary _MEIxxxxxx folder on every start and delete it on exit, running as two processes; prefer one-folder builds for services.\[16\]
14. A gMSA can run services on multiple servers without anyone managing its password; Microsoft documents it for Windows Server 2016 to 2025.\[17\]
15. Public TLS certificate lifetimes are capped at 200 days since 15 March 2026 and fall to 100 days on 15 March 2027 (CA/Browser Forum Ballot SC-081v3, adopted 11 April 2025; secondary sourcing in this run), so any public-CA certificate on an internal tool must renew automatically.

## 2. Corrections

| # | What we believed | Status | Correct fact | Source |
|---|---|---|---|---|
| C1 | NSSM 2.24 (2014) still works on Windows 11 and Server 2025, unmaintained | Partly wrong | 2.24 (2014-08-31) is the last stable release, but NSSM's own page tells Windows 10 1703+ users to use pre-release 2.24-101 (2017-04-26) to avoid services failing to start. Its page lists Windows 7, 8 and 10 only; support on Windows 11 / Server 2025 is not found on any primary page.\[4\] | https://nssm.cc/download |
| C2 | WinSW 2.x maintained enough; v3 never left pre-release | Confirmed, understated | 2.15.0 released 12 Dec 2026 and 2.14.2 on 29 Nov 2026; v3 remains alpha (latest official v3 tag on the releases list: v3.0.0-alpha.11).\[3\] | https://github.com/winsw/winsw/releases |
| C3 | Scheduled task stops after three days unless the limit is turned off | Confirmed, sharpened | Default ExecutionTimeLimit is 72 hours; PT0S means no limit.\[1\]\[2\] Restart behaviour follows RestartCount/RestartInterval settings (parameter names confirmed on New-ScheduledTaskSettingsSet; behaviour detail not verified on an opened page). | https://learn.microsoft.com/en-us/windows/win32/taskschd/tasksettings-executiontimelimit |
| C4 | HttpPlatformHandler runs Python on IIS and Microsoft still supports it | Half-confirmed | Microsoft Learn recommends it (page updated 2026-10-20), but no Microsoft lifecycle or support statement for HttpPlatformHandler was found; the configuration reference describes it only as an IIS 8+ module, v1.2.\[1\]\[5\] Treat "supported" as not found. | https://learn.microsoft.com/en-us/visualstudio/python/configure-web-apps-for-iis-windows?view=visualstudio |
| C5 | IIS Windows Auth: no password box, Kerberos where SPN registered, NTLM fallback | Confirmed with caveats | Correct for intranet same-domain clients, but (a) the fallback is going away as Microsoft disables NTLM by default in the next major release, (b) it fails over HTTP/2 unless the client downgrades, (c) for Kestrel the SPN goes on the service's user account; for HTTP.sys it goes on the host.\[6\]\[8\] | https://learn.microsoft.com/en-us/aspnet/core/security/authentication/windowsauth?view=aspnetcore-10.0 |
| C6 | Service should run as a gMSA, not a person or LocalSystem | Confirmed (gMSA part) | gMSA runs services without anyone managing the password; the "not LocalSystem" half is sound practice but no Microsoft sentence saying so was opened in this run.\[17\] | Microsoft Learn gMSA page |
| C7 | Copying a live SQLite file isn't a backup; use backup API or VACUUM INTO; WAL must not sit on a share | WAL part confirmed; backup part not re-verified | SQLite's WAL page: WAL does not work over a network filesystem.\[15\] The backup-API / VACUUM INTO page was not opened this run. | https://www.sqlite.org/wal.html |
| C8 | PyInstaller one-file unpacks to a temp folder each start | Confirmed, extended | It extracts to temppath/_MEIxxxxxx, runs as two processes, and deletes the folder when the child exits; a hard kill can leave the folder behind (inference).\[16\] | https://pyinstaller.org/en/stable/advanced-topics.html |
| C9 | (Implied) ASP.NET Core 8 LTS is a safe base | Wrong as of today | .NET 8 support ended 10 Nov 2026.\[1\] | https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| F1 | NSSM latest stable | 2.24, 2014-08-31\[4\] | https://nssm.cc/download | "nssm 2.24 (2014-08-31)" | read 2026-12-26 |
| F2 | NSSM pre-release for Win10 1703+ | 2.24-101-g897c7ad, 2017-04-26\[4\] | https://nssm.cc/download | "should use prelease build 2.24-101 or any newer build" | read 2026-12-26 |
| F3 | NSSM supported OS list | Windows 7, 8, 10\[4\] | https://nssm.cc/download | "Specifically, Windows 7, Windows 8 and Windows 10 are supported." | read 2026-12-26 |
| F4 | NSSM license | Public domain | https://nssm.cc/download | "nssm is public domain." | read 2026-12-26 |
| F5 | WinSW latest stable | v2.15.0, 12 Dec 2026\[3\] | https://github.com/winsw/winsw/releases | "oleg-nenashev released this 12 Dec 21:39" | 2026-12-12 |
| F6 | WinSW 2.15.0 new feature | requiredPrivileges\[3\] | https://github.com/winsw/winsw/releases | "Add requiredPrivileges to limit the privileges of the service" | 2026-12-12 |
| F7 | WinSW previous release | v2.14.2, 29 Nov 2026\[3\] | https://github.com/winsw/winsw/releases | "released this 29 Nov 18:34" | 2026-11-29 |
| F8 | Python on IIS recommended handler | HttpPlatformHandler\[5\] | https://learn.microsoft.com/en-us/visualstudio/python/configure-web-apps-for-iis-windows?view=visualstudio | "through HttpPlatformHandler (recommended) or FastCGI" | updated 2026-10-20 |
| F9 | wfastcgi status | Unmaintained\[5\] | same | "the WFastCGI project is no longer maintained and might result in bugs" | updated 2026-10-20 |
| F10 | Port handed to Python by HttpPlatformHandler | HTTP_PLATFORM_PORT env var\[5\] | same | "the `HTTP_PLATFORM_PORT` environment variable contains the port" | updated 2026-10-20 |
| F11 | Windows Auth and HTTP/2 | Not supported; downgrade to 1.1\[6\] | https://learn.microsoft.com/en-us/aspnet/core/security/authentication/windowsauth?view=aspnetcore-10.0 | "Windows Authentication isn't supported with HTTP/2." | updated 2026-11-13 |
| F12 | ANCM forwards Windows token | Default on\[6\] | same | "configured to forward the Windows Authentication token to the app by default" | updated 2026-11-13 |
| F13 | Kestrel SPN location | Service's user account\[6\] | same | "must be added to the user account running the service" | updated 2026-11-13 |
| F14 | HTTP.sys SPN location | Host (machine)\[6\] | same | "Register the Service Principal Name (SPN) for the host" | updated 2026-11-13 |
| F15 | Negotiate behind proxies | Only with 1:1 affinity\[6\] | same | "Negotiate authentication must not be used with proxies unless" | updated 2026-11-13 |
| F16 | Proxy identity hand-off | Via request header\[6\] | same | "Passes the user authentication information to the app" | updated 2026-11-13 |
| F17 | IIS Manager edits can be lost | Overwritten on redeploy\[6\] | same | "A subsequent deployment of the app may overwrite the settings" | updated 2026-11-13 |
| F18 | Task Scheduler default limit | 72 hours | https://learn.microsoft.com/en-us/windows/win32/taskschd/tasksettings-executiontimelimit | "By default, a task will be stopped 72 hours after it starts to run." | read 2026-12-26\[2\] |
| F19 | Unlimited task duration | PT0S | same | "A value of PT0S will enable the task to run indefinitely." | read 2026-12-26\[2\] |
| F20 | gMSA purpose | Services without password management | https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-managed-service-accounts/group-managed-service-accounts/manage-group-managed-service-accounts | "run services on multiple servers without having to manage the password" | updated 2026-04-16\[17\] |
| F21 | SQLite WAL on network share | Does not work | https://www.sqlite.org/wal.html | "WAL does not work over a network filesystem." | read 2026-12-26\[15\] |
| F22 | PyInstaller one-file extraction | temppath/_MEIxxxxxx each run | https://pyinstaller.org/en/stable/advanced-topics.html | "If one-file mode, extract bundled files to temppath/_MEIxxxxxx." | v6.22.3 docs, read 2026-12-26\[16\] |
| F23 | PyInstaller one-file cleanup | Deleted when child exits | same | "If one-file mode, delete temppath/_MEIxxxxxx." | same\[16\] |
| F24 | PyInstaller process model | Two processes | same | "see your bundled app as two processes in your system task manager" | same\[16\] |
| F25 | .NET 8 end of support | 10 Nov 2026 | https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core | ".NET 8 \| November 14, 2023 \| 8.0.34 \| November 10, 2026" | page updated 2026-12-08 |
| F26 | .NET 9 end of support | 10 Nov 2026 | same | listed as out of support, ending November 10, 2026 (quote not captured) | page updated 2026-12-08 |
| F27 | .NET 10 end of support | 14 Nov 2028 (LTS)\[1\] | same | listed Active, ending November 14, 2028 (quote not captured) | page updated 2026-12-08 |
| F28 | Exchange SMTP AUTH basic | Off by default end Jan 2027\[11\] | https://techcommunity.microsoft.com/blog/exchange/exchange-online-smtp-auth-basic-authentication-deprecation-timeline/4489835 | "Update 12/22/2026: The deprecation timeline is revised." | updated 2026-12-24\[9\] |
| F29 | Exchange SMTP AUTH final removal | Date announced H2 2027\[10\] | same | "Microsoft will announce the final removal date" | updated 2026-12-24\[9\] |
| F30 | Teams O365 connectors | Disabled 18–22 May 2026\[14\] | https://devblogs.microsoft.com/microsoft365dev/retirement-of-office-365-connectors-within-microsoft-teams/ | "After these dates, Office 365 Connectors will no longer function."\[12\] | updated 2026-04-14\[12\] |
| F31 | Workflows webhook identity | Fixed Flow bot | same | "Bot icon and name customization is not available when posting via webhook"\[14\] | updated 2026-04-14\[12\] |
| F32 | Public TLS max validity (CA/Browser Forum Ballot SC-081v3, proposed by Apple, adopted 11 Apr 2025) | 200 days from 15 Mar 2026; 100 days from 15 Mar 2027; 47 days from 15 Mar 2029; domain-validation reuse 10 days from 15 Mar 2029 | https://ssl.sh/ballots/sc-081 (secondary; cabforum.org not opened) | "SC-081v3: TLS certificate lifetimes drop to 47 days by 2029" | adopted 2025-04-11; read via search, not opened |

## 4. Findings

### 4.1 Keeping it running

**Verdict.** Use a Windows service. For ASP.NET Core, host it as a native service (Microsoft's Windows-service hosting support for .NET; that Learn page was not opened this run) on .NET 10. For Python, run Waitress/Uvicorn/Hypercorn under WinSW 2.15.0 or Servy, or behind IIS via HttpPlatformHandler if IIS is already needed for Windows Authentication. Use a scheduled task only as a fallback, and IIS only when you want its authentication and TLS front end.

| Need | Windows service (wrapper or native) | Scheduled task (at startup, run whether signed in or not) | IIS (HttpPlatformHandler for Python; ASP.NET Core Module for .NET) |
|---|---|---|---|
| Start before sign-in | Yes, Automatic or Automatic (Delayed) start | Yes, with "at startup" trigger | Yes, IIS starts at boot; the app process starts on first request unless app-pool start mode is set (not sourced this run) |
| Restart after crash | SCM recovery actions plus wrapper restart (NSSM: "will restart the service if it fails", per its README; WinSW `onfailure`)\[18\] | Only per RestartCount/RestartInterval; killed after 72 h unless PT0S (F18, F19)\[1\] | IIS restarts the managed process; HttpPlatformHandler has startupTimeLimit and process count settings (F10 page example)\[1\]\[5\] |
| Clean stop | Wrapper sends Ctrl-C/close then kills after a timeout (Shawl `--stop-timeout`; WinSW stop timeout) — app must handle SIGINT/SIGTERM-equivalent and finish in-flight requests\[19\] | Stop-ScheduledTask ends the task; no graceful signal documented in sources opened | IIS recycles app pools on config change and schedule; design for recycle |
| One instance only | SCM guarantees one instance per service name | Default MultipleInstances is IgnoreNew (secondary)\[20\] | HttpPlatformHandler can start several processes (`processesPerApplication="16"` in Microsoft's example) — set to 1 for SQLite apps\[5\] |
| Account | gMSA (F20), virtual account, or LocalService; never a person | Any account incl. gMSA | App pool identity or gMSA |
| Output | Wrapper log files (WinSW roll-by-size/time; Servy per-service logs under %ProgramData%\Servy\logs)\[3\]\[21\] | Nothing unless the script redirects | `stdoutLogFile` (Microsoft example)\[5\] |

**Python specifics.** Microsoft's own example sets `processesPerApplication="16"`; copying it unchanged multiplies SQLite writers and in-memory state, so set it to 1.\[5\] A PyInstaller one-file build adds a second process and a temp extraction folder on every start (F22–F24), which complicates stop signals and antivirus scanning; build one-folder for services (inference from F22–F24).\[16\]

**ASP.NET Core specifics.** Target .NET 10 LTS (F27). .NET 8 and 9 are out of support (F25, F26).\[1\]

**Maintained service wrappers (state on 26 Dec 2026).**

| Wrapper | Last release | Maintained? | Open security problems | License |
|---|---|---|---|---|
| WinSW | v2.15.0, 12 Dec 2026 (stable); v3.0.0-alpha.11 latest official v3 pre-release\[3\] | Yes (two releases Nov–Dec 2026)\[3\] | None checked: GitHub security advisories page not opened — not found | MIT (repo says "permissive license"; LICENSE file not opened)\[22\] |
| NSSM | 2.24, 2014-08-31; pre-release 2.24-101, 2017-04-26\[4\] | No releases since 2017 | Not found | Public domain (F4)\[4\] |
| Servy | 11.1, released 1 December 2026 (GitHub release snippet "aelassas released this 01 Dec 05:04"; winget-pkgs PR #493723 dated 1 Dec 2026) | Yes, frequent releases with "security patches" in notes | v11.1 notes say it "hardens the key-vault lock against name squatting by local users"; v10.2 added per-service security isolation; no CVE list found | MIT (README: "Servy is MIT licensed") |
| Shawl | 1.9.0, 2026-05-03 (releases page listing; page not opened)\[23\] | Yes | Not found | MIT (Cargo.toml in search result; not opened)\[24\] |

Beware look-alike NSSM repositories on GitHub (several third-party forks repackage "2.24" with 2024 dates).\[25\]\[26\] Download only from nssm.cc.

### 4.2 Sign-in

**How the name reaches the app.**
- **ASP.NET Core behind IIS (in-process or out-of-process):** enable Windows Authentication and disable Anonymous in web.config; the ASP.NET Core Module forwards the Windows token by default (F12), and `HttpContext.User` carries the domain identity. Put the authentication settings in the project's web.config, because IIS Manager edits can be overwritten by the next deployment (F17).\[6\]
- **ASP.NET Core on Kestrel alone:** add `Microsoft.AspNetCore.Authentication.Negotiate`; register `HTTP/host.domain` SPNs on the user account the service runs as, e.g. the gMSA (F13). Kestrel sends only `WWW-Authenticate: Negotiate`. HTTP.sys instead uses kernel-mode auth and needs the SPN on the host (F14).\[6\]
- **Python behind IIS (HttpPlatformHandler or ARR reverse proxy):** IIS authenticates the user, then must pass the identity to Python in a request header — the pattern Microsoft describes for proxies (F16).\[6\] HttpPlatformHandler has a `forwardWindowsAuthToken` option that sends a token header the app must resolve; that attribute's exact header name was not verified on an opened page this run.

**How the header gets forged.** If Python listens on 0.0.0.0:8000 and IIS forwards `X-Remote-User`, anyone who can reach port 8000 directly can send `X-Remote-User: DOMAIN\ceo`. Controls (inference, no primary source opened): bind Python to 127.0.0.1 only (HttpPlatformHandler's example already uses localhost via HTTP_PLATFORM_PORT, F10); block the port in Windows Firewall; have IIS overwrite (not append) the header; and reject requests that carry the header from any address other than loopback.

**Kerberos service names.** Register exactly one `HTTP/fqdn` SPN per name users type, on the account that decrypts the ticket (F13/F14); use the FQDN in the URL users bookmark.\[6\] A CNAME or IP-address URL commonly forces NTLM (secondary; not verified this run).

**Browser settings.** Edge/Chrome send Windows credentials silently only to sites in the Local Intranet zone or on an allow-list policy; the exact policy names were not verified on an opened page this run — not found.

**NTLM retirement.** Microsoft's Windows IT Pro Blog FAQ "Retiring NTLM: Frequently asked questions" (modified 2026-10-19; the body did not render on fetch, so the search snippet is the only text) states: "Our current target for default disablement is the next major release of Server and Client (subject to change)", with IAKerb and LocalKDC milestones earlier, and says in-market versions of Windows client and Windows Server (Server 2019/2022/2025, Windows 10/11) will continue to support NTLM. Practical effect: an internal app reached by IP address, by a name with no SPN, or from non-domain devices that today "just works" via NTLM will start prompting or failing after that release. Fix SPNs now and test with NTLM blocked.

**When Entra ID sign-in is simpler.** Choose OpenID Connect with Entra ID when users are on non-domain or mobile devices, when the app must sit behind a proxy (Negotiate breaks without 1:1 affinity, F15), or when MFA and Conditional Access are required. Microsoft's own page lists Azure AD single sign-on for corporate environments using modern authentication.\[6\]

### 4.3 HTTPS inside the building

- **Company CA versus public CA.** A company AD CS certificate is trusted by domain-joined machines only and is untouched by the CA/Browser Forum lifetime cuts (secondary sources say private PKI is not affected). A public certificate validated through DNS-01 works on every device but must renew automatically: 200 days maximum since 15 March 2026, 100 days from 15 March 2027, 47 days from 15 March 2029 (F32: CA/Browser Forum Ballot SC-081v3, proposed by Apple and adopted 11 April 2025, which also cuts domain-validation reuse to 10 days from 15 March 2029; secondary source ssl.sh, cabforum.org not opened this run). DNS-01 requires a public DNS zone and reveals internal host names in Certificate Transparency logs (inference).
- **Renewing without a person.** Caddy obtains and renews certificates automatically as a reverse proxy (Caddy docs not opened this run; latest stable tag seen v2.11.9, date not found).\[27\] For IIS, an ACME client such as win-acme does this (not researched this run).
- **Plain HTTP.** What Chrome/Edge now do with intranet HTTP sites: not found in this run. Note that Windows Authentication over plain HTTP exposes the Negotiate exchange to relay; Microsoft's Kestrel text says channel binding applies only to HTTPS connections.\[6\]

### 4.4 Knowing it's down, stale or wrong

- **Health address.** Expose `/healthz` (process up) and `/readyz` (database reachable, last feed time within threshold). Make the readiness check compute data age from a timestamp written by the feed itself (`max(source_updated_at)`), not from file modification time or "last job run", so a stopped feed cannot fake freshness (design guidance, no source).
- **What checks it with no monitoring product.** A second machine's scheduled task (with ExecutionTimeLimit set short, F18) calling the health URL every 5 minutes, alerting on two consecutive failures; plus the service wrapper's restart. Servy ships built-in health checks and email notifications (release notes; not opened).\[28\]
- **Teams alerts.** Classic Office 365 connectors and Incoming Webhook URLs stopped working by 22 May 2026 (F30). Create a Workflows webhook ("When a Teams webhook request is received") and POST an Adaptive Card; posts appear as the Flow bot (F31).\[12\]\[14\]\[29\]
- **Email alerts.** SMTP AUTH with a username and password to Exchange Online is disabled by default for existing tenants at the end of January 2027 (F28), with a final removal date to come in the second half of 2027 (F29).\[9\]\[10\]\[11\] Use OAuth for SMTP AUTH, Microsoft Graph sendMail, or an Exchange Online connector relay from the server's fixed IP.\[30\]\[31\]

### 4.5 Updating and going back

- **Replacing the program while people use it.** Keep versions side by side: `C:\Apps\Tool\releases\2026-12-26_1.4.0\` and a `current` junction or a service config pointing at it. Update = stop service, switch pointer, start, check `/readyz`; rollback = switch back. For IIS, `app_offline.htm` takes the app offline during a file swap (not verified on an opened page this run).
- **Database changes the old version can read.** Expand-then-contract: add columns and tables (nullable or with defaults) in release N, write to both shapes, remove old ones only in N+2. Never rename or drop in the same release that starts using the new shape (practice; no source).
- **SQLite and settings backup.** Back up with `sqlite3 app.db ".backup 'D:\Backup\app-%DATE%.db'"` or `VACUUM INTO` from a scheduled task, keep the database on local disk (F21), copy backups off the machine, and run `PRAGMA integrity_check` on each copy.\[32\]\[33\] SQLite's backup page was not opened in this run.
- **Restore test.** Monthly: restore the latest backup to a scratch folder, start a second instance on another port against it, run a known query, record the result in the handover log.

**One-page handover (contents).**
1. What it is: name, purpose, owner, users, URL, server name, IP.
2. Where it lives: install path, `current` pointer, data path, log path, config path (secrets location, not secrets).
3. How it runs: service name, wrapper and version, account (gMSA name), start type, recovery settings, port, IIS site/app-pool if any.
4. Check health: health URL and expected response; where to read logs; data-age threshold.
5. Restart: exact commands (`Restart-Service <name>`; `iisreset` only if IIS-hosted), and what to check afterwards.
6. Restore: backup location and schedule, restore command, last successful restore test date.
7. Update and roll back: steps, the previous version's folder, migration notes for the current version.
8. Dependencies and dates: .NET/Python version and end-of-support date, certificate expiry and renewal method, SMTP/Teams alert method, SPNs registered.
9. Contacts and escalation.

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| WinSW | Service wrapper | 2.15.0 | 2026-12-12 | Download WinSW-x64.exe from releases; `WinSW-x64.exe install app.xml` | MIT (not opened) | https://github.com/winsw/winsw/releases |
| NSSM | Service wrapper (legacy) | 2.24 (stable); 2.24-101 pre-release\[4\] | 2014-08-31; 2017-04-26\[4\] | `nssm install <name> <exe>`\[18\] | Public domain | https://nssm.cc/download |
| Servy | Service wrapper with GUI, health checks | 11.1 | 2026-12-01 (release snippet; winget-pkgs PR #493723) | from releases | MIT (README snippet) | https://github.com/aelassas/servy/releases |
| Shawl | Minimal service wrapper | 1.9.0 | 2026-05-03 (listing)\[23\] | `winget install -e --id mtkennerly.shawl`\[34\] | MIT (not opened) | https://github.com/mtkennerly/shawl/releases |
| HttpPlatformHandler | IIS module to run Python | v1.2 (per Learn reference)\[35\] | not found | MSI from Microsoft | Microsoft software license (not verified) | Microsoft Learn |
| .NET | ASP.NET Core runtime | 10.0.16 (LTS)\[1\] | 2026-12-08 | `winget install Microsoft.DotNet.HostingBundle.10` (ID not verified) | MIT | dotnet support policy page |
| PyInstaller | Freeze Python app | 6.22.3 (docs version) | not found | `pip install pyinstaller` | GPL-2.0 with bootloader exception (not opened) | https://pyinstaller.org/en/stable/advanced-topics.html \[16\] |
| Caddy | Reverse proxy, auto-HTTPS | v2.11.9 (highest stable tag seen)\[27\] | not found | from releases | Apache-2.0 (not opened) | caddyserver/caddy releases |
| Uvicorn | ASGI server | 0.54.0 (unconfirmed)\[36\] | not found | `pip install uvicorn`\[37\] | BSD-3-Clause (not opened)\[38\] | PyPI |
| Waitress | WSGI server (Windows-friendly) | 3.0.2 (unconfirmed as current)\[39\] | 2024-11-16\[39\] | `pip install waitress` | ZPL 2.1 (not opened)\[40\] | PyPI |
| Hypercorn | ASGI server | 0.18.0\[41\] | 2025-11-08 (PyPI listing, not opened)\[41\] | `pip install hypercorn`\[42\] | MIT (not opened)\[43\] | PyPI |
| Litestream | SQLite replication | not found | not found | — | Apache-2.0 (not opened) | — |

## 6. Changing in the next 12 months

| Date | Change | Impact | Source |
|---|---|---|---|
| Already passed: 10 Nov 2026\[1\] | .NET 8 and .NET 9 end of support\[1\] | Move ASP.NET Core tools to .NET 10 now | F25, F26 |
| Already passed: 18–22 May 2026\[14\] | Teams Office 365 connectors disabled\[14\] | Old webhook alerts silently stopped | F30\[12\] |
| End of January 2027\[11\] | SMTP AUTH basic auth off by default (existing tenants); admins can re-enable\[11\]\[31\] | Alert emails with username/password fail | F28\[9\] |
| 15 March 2027 | Public TLS max validity 100 days\[44\] | Manual renewal no longer practical | F32 (secondary)\[45\] |
| Second half of 2027\[10\] | Microsoft announces final SMTP AUTH basic removal date\[10\] | Re-enable switch disappears later | F29\[9\] |
| Next major Windows Server/client release (no date)\[7\]\[8\] | Network NTLM disabled by default\[7\] | IP/alias URLs and missing SPNs break | Windows IT Pro Blog FAQ (see caveat) |
| 12 January 2027 | Windows Server 2016 extended support ends (paid ESU years run to 8 January 2030) | Within 12 months: do not host the tool on Server 2016 | Microsoft Learn Lifecycle FAQ – Extended Security Updates (updated 2026-12-16): "Windows Server 2016 \| January 12, 2027" |

## 7. Common mistakes (including AI-assistant mistakes)

No primary source documents errors specific to AI assistants; the list below records errors that match outdated guidance AI assistants commonly reproduce, each tied to the source that contradicts it.

1. Registering an "at startup" scheduled task for a server process without setting ExecutionTimeLimit to PT0S — the task is killed after 72 hours (F18, F19).\[1\]\[2\]
2. Installing NSSM 2.24 on Windows 10 1703+ or Server 2016+ instead of 2.24-101 (F2), or downloading "NSSM" from third-party GitHub forks.\[4\]
3. Recommending wfastcgi for Python on IIS — Microsoft says it is no longer maintained (F9).\[5\]
4. Copying Microsoft's HttpPlatformHandler sample with `processesPerApplication="16"` for an app that holds state or writes SQLite.\[5\]
5. Putting the Kestrel SPN on the computer account (it belongs on the service's user account, F13), or the HTTP.sys SPN on the user account (F14).\[6\]
6. Enabling HTTP/2 and then debugging failed Windows sign-ins (F11).\[6\]
7. Placing Negotiate-on-Kestrel behind a load balancer or proxy without connection affinity (F15).\[6\]
8. Configuring Windows Authentication in IIS Manager only, then losing it on the next publish (F17).\[6\]
9. Trusting an identity header while the app port listens on all interfaces (F16 plus inference).
10. Sending alerts to a Teams Incoming Webhook URL created before May 2026 (F30), or SMTP AUTH with a mailbox password (F28).\[9\]\[12\]\[13\]\[46\]
11. Putting a WAL-mode SQLite file on a file share "so it gets backed up" (F21).\[15\]
12. Running a PyInstaller one-file build as a service and debugging leftover `_MEI` folders and double processes (F22–F24).\[16\]
13. Running the service as the developer's own domain account, so it breaks when the password changes or the person leaves (F20 for the alternative).\[17\]
14. Targeting .NET 8 "because it's LTS" (F25).\[1\]

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| Microsoft Learn (learn.microsoft.com) | Docs commonly CC BY 4.0, code samples MIT in MicrosoftDocs repos (not verified this run) | Yes, brief | Yes | Samples yes if MIT confirmed | "Source: Microsoft Learn, <title>, <URL>" |
| dotnet.microsoft.com support policy | Microsoft Terms of Use (not verified) | Brief facts only | Yes | n/a | Name and URL |
| Microsoft Tech Community / Dev Blogs | Microsoft Terms of Use (not verified) | Brief only | Yes | No | Name, date, URL |
| nssm.cc | Software public domain; site text license not stated\[4\] | Brief | Yes | Yes (public domain code) | Courtesy credit |
| WinSW GitHub | MIT (repo, not opened) | Brief | Yes | Yes, keep MIT notice | Copyright line + MIT text |
| Servy GitHub | MIT (README snippet) | Brief | Yes | Yes, keep MIT notice | MIT notice |
| Shawl GitHub | MIT (not opened)\[24\] | Brief | Yes | Yes, keep notice | MIT notice |
| sqlite.org | SQLite docs and code public domain (copyright page not opened) | Yes | Yes | Yes | Courtesy credit |
| PyInstaller docs | not verified (code GPL-2.0 with exception) | Brief | Yes | No code adaptation without license check | Name and URL |
| Sectigo blog (secondary) | Proprietary | Brief | Yes | No | "Secondary: Sectigo" + URL |
| CA/Browser Forum Baseline Requirements | Not an ISO/ASTM standard; license not checked | Brief | Yes | n/a | Ballot number and URL |

## 9. Not found, contested, not covered

**Not found (or not verified on an opened primary page in this run):**
- HttpPlatformHandler support/lifecycle statement and current download version date.
- NSSM support on Windows 11 / Windows Server 2025.
- Security advisories for WinSW, NSSM, Servy, Shawl.
- Servy 11.1 date (1 Dec 2026) and MIT license seen only in search snippets of its GitHub pages; Shawl 1.9.0 date (seen only in releases listing via search); WinSW and Shawl license files.
- NTLM FAQ text: the Microsoft page "Retiring NTLM: Frequently asked questions" (modified 2026-10-19) was opened but its body did not render; the quoted target ("Our current target for default disablement is the next major release of Server and Client (subject to change)") comes from the search snippet only — recheck in a browser.
- CA/B Forum ballot SC-081v3 primary page (schedule taken from secondary ssl.sh/Sectigo summaries of the ballot adopted 11 April 2025).
- Chrome/Edge behaviour for intranet plain-HTTP sites; browser policy names for silent Windows sign-in.
- SQLite backup API / VACUUM INTO page; Litestream current version; Caddy, Uvicorn and Waitress release dates.
- Windows Server 2019 end-of-support date (Windows Server 2016 extended support ends 12 January 2027 per Microsoft Learn's Lifecycle FAQ); Python 3.10/3.11/3.14 end-of-life dates.

**Contested:**
- Exchange SMTP AUTH basic auth date. Microsoft's January 2026 post said end of December 2026; its 22 Dec 2026 revision on the same page moves this to end of January 2027.\[10\]\[11\] Many secondary sites still state December 2026 or April 2026.\[31\]\[47\] Use the revised Microsoft page (F28).\[9\]\[48\]\[49\]

**Not covered (Standard questions):** 6 (local reporting copy of a cloud business system), 7 (one PC versus server, VM, container or App Service, with costs), 8 (Defender, firewall, SmartScreen, Smart App Control and app control policies).

## Sources

1. Microsoft Learn
2. [TaskSettings.ExecutionTimeLimit property - Win32 apps](https://learn.microsoft.com/en-us/windows/win32/taskschd/tasksettings-executiontimelimit)
3. [Releases · winsw/winsw](https://github.com/winsw/winsw/releases)
4. <https://nssm.cc/download>
5. [Configure Python Web Apps for IIS - Visual Studio (Windows)](https://learn.microsoft.com/en-us/visualstudio/python/configure-web-apps-for-iis-windows?view=visualstudio)
6. [Configure Windows Authentication in ASP.NET Core](https://learn.microsoft.com/en-us/aspnet/core/security/authentication/windowsauth?view=aspnetcore-10.0)
7. [Microsoft NTLM Phase-Out: Kerberos First, NTLM Off Default](https://windowsforum.com/news/microsofts-ntlm-phase-out-roadmap-kerberos-first-network-ntlm-off-by-default.400232/)
8. [Retiring NTLM: Frequently asked questions - Windows IT Pro Blog](https://techcommunity.microsoft.com/blog/windows-itpro-blog/retiring-ntlm-frequently-asked-questions/4550522)
9. [Exchange Online SMTP AUTH Basic Authentication Deprecation Timeline | Microsoft Community Hub](https://techcommunity.microsoft.com/blog/exchange/exchange-online-smtp-auth-basic-authentication-deprecation-timeline/4489835)
10. [Microsoft 365 SMTP AUTH: end of basic authentication](https://cyber-vigilance.ca/en/blog/microsoft-365-smtp-auth-basic-authentication/)
11. [SMTP AUTH Basic Auth Retirement: What Breaks and How to Fix It](https://www.iconnectitbs.com/smtp-auth-basic-auth-retirement-exchange-online/)
12. [Retirement of Office 365 connectors within Microsoft Teams - Microsoft 365 Developer Blog](https://devblogs.microsoft.com/microsoft365dev/retirement-of-office-365-connectors-within-microsoft-teams/)
13. [Office 365 Connectors: What They Are & Alternatives 2026](https://www.virtosoftware.com/microsoft-365-guides/office-365-connectors/)
14. [MC1181996](https://msmessagecenter.com/MC1181996)
15. [Write-Ahead Logging](https://www.sqlite.org/wal.html)
16. [Advanced Topics — PyInstaller 6.22.3 documentation](https://pyinstaller.org/en/stable/advanced-topics.html)
17. [Manage Group Managed Service Accounts](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-managed-service-accounts/group-managed-service-accounts/manage-group-managed-service-accounts)
18. [GitHub - imvickykumar999/Non-Sucking-Service-Manager: https://nssm.cc/download · GitHub](https://github.com/imvickykumar999/Non-Sucking-Service-Manager)
19. [shawl 0.2.0 - Docs.rs](https://docs.rs/crate/shawl/0.2.0)
20. [Windows Task Scheduler: why your scheduled task doesn't run (and what 0x41303 means) - DEV Community](https://dev.to/_8729c5bde46be2/windows-task-scheduler-why-your-scheduled-task-doesnt-run-and-what-0x41303-means-2iep)
21. [Releases · aelassas/servy · GitHub](https://github.com/aelassas/servy/releases)
22. [GitHub - winsw/winsw: A wrapper executable that can run any executable as a Windows service, in a permissive license. · GitHub](https://github.com/winsw/winsw)
23. [Releases · mtkennerly/shawl · GitHub](https://github.com/mtkennerly/shawl/releases)
24. [shawl/Cargo.toml at master · mtkennerly/shawl · GitHub](https://github.com/mtkennerly/shawl/blob/master/Cargo.toml)
25. [GitHub - HandSonic/nssm: The Non-Sucking Service Manager https://nssm.cc/ · GitHub](https://github.com/HandSonic/nssm)
26. [Releases · fawno/nssm.cc · GitHub](https://github.com/fawno/nssm.cc/releases)
27. [Release v2.11.9 · caddyserver/caddy · GitHub](https://github.com/caddyserver/caddy/releases/tag/v2.11.9)
28. [Release Servy 1.0 · aelassas/servy · GitHub](https://github.com/aelassas/servy/releases/tag/v1.0)
29. [Teams incoming webhook retired: switch to a Workflows URL](https://www.sume.com/guides/teams-incoming-webhook-retired-workflows)
30. [SMTP AUTH with Basic auth in Exchange Online: new timeline](https://soulbit.nl/en/2026/01/28/smtp-auth-basic-authentication-new-timeline-exchange-online/)
31. [SMTP AUTH Basic Auth Off by Default Dec 2026](https://o365hq.com/blog/smtp-auth-basic-authentication-off-by-default-december-2026-scanners-printers-and-apps)
32. [SQLite WAL Mode: How Write-Ahead Logging Works and When to Use It - SQL Docs](https://sqldocs.org/sqlite-write-ahead-logging/)
33. [Run SQLite in production with WAL mode and live backups](https://botmonster.com/coding/run-sqlite-in-production-with-wal-mode-and-live-backups/)
34. [GitHub - DevinKWu/shawl: Windows service wrapper for arbitrary commands · GitHub](https://github.com/DevinKWu/shawl)
35. [django on iis b33574dbd510](https://adrianjnkns.medium.com/django-on-iis-b33574dbd510)
36. [uvicorn · PyPI](https://pypi.org/project/uvicorn/0.29.0/)
37. [Welcome - Uvicorn](https://uvicorn.dev/)
38. [uvicorn · PyPI](https://pypi.org/project/uvicorn/0.33.0/)
39. [waitress 3.0.2 on PyPI - Libraries.io - security & maintenance data for open source software](https://libraries.io/pypi/waitress)
40. [waitress](https://deps.dev/pypi/waitress)
41. [Hypercorn (PyPI) — latest version 0.18.0](https://vigia.coredls.cloud/pypi/hypercorn)
42. [Hypercorn · PyPI](https://pypi.org/project/Hypercorn/)
43. [Hypercorn 0.18.0 on PyPI - Libraries.io - security & maintenance data for open source software](https://libraries.io/pypi/Hypercorn)
44. [What Is the CA/Browser Forum? SC-081v3 Explained](https://www.encryptionconsulting.com/education-center/what-is-ca-b-forum/)
45. [SC-081v3: TLS certificate lifetimes drop to 47 days by 2029](https://ssl.sh/ballots/sc-081)
46. [SMTP AUTH Retirement: What Will Break](https://microsoftmadeeasy.com/smtp-auth-retirement)
47. [Microsoft's Modern Authentication Enforcement in 2026: What Email Users Need to Know About IMAP, POP, and SMTP Changes](https://www.getmailbird.com/microsoft-modern-authentication-enforcement-email-guide/)
48. [Updated Exchange Online SMTP AUTH Basic Authentication Deprecation Timeline](https://techcommunity.microsoft.com/blog/Exchange/updated-exchange-online-smtp-auth-basic-authentication-deprecation-timeline/4489835)
49. [Exchange Online to retire Basic auth for Client Submission (SMTP AUTH)](https://techcommunity.microsoft.com/blog/exchange/exchange-online-to-retire-basic-auth-for-client-submission-smtp-auth/4114750)
