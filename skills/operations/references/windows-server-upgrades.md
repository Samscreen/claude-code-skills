# Windows Server upgrades

Read this for getting off Windows Server 2016 or any version near its end: choosing an in-place
upgrade, a new server or a migration, which jumps are allowed, what each role supports, replacing
domain controllers, paying for Extended Security Updates, and the way back.

Which versions are supported, and running them day to day, is `windows-admin`'s. Signing and
certificate settings to check after a new domain controller are `active-directory-security`'s.
Backups and restores of Linux hosts are `linux`'s.

## Rules

1. **Windows Server 2016 gets its last free update on 2027-01-12** (fact `wsu-2016-end`). Have every
   2016 server replaced, upgraded, or paid for by then.
2. **Go to Windows Server 2025.** It's the current release, and 2012 R2 and later can upgrade to it
   in one step (fact `wsu-direct-2025`).
3. **Never upgrade a domain controller in place.** Promote a new one and demote the old (facts
   `wsu-dc-inplace`, `wsu-dc-clean`).
4. **Prefer a new server; upgrade in place where moving costs more than it's worth.** In place keeps
   every old setting, agent and mistake.
5. **Restore the backup before you start.** One you haven't restored isn't a way back.
6. **Try it first on a copy** of the virtual machine, on a network that can't reach the real one.
7. **Check the license.** Each Windows Server version needs its own, unlike Windows on a PC (fact
   `wsu-license`), and client access licenses go with it.
8. **Buy Extended Security Updates only with an end date,** to finish the move, not to avoid it.

### Which jumps are allowed

| From | To, in one step |
|---|---|
| 2012 R2, 2016, 2019, 2022 | 2025 |
| 2016 | 2019 or 2022 too |
| Any, in a failover cluster | The next version only (fact `wsu-cluster-one`) |

- To 2025 it's up to four versions at once. To 2022 and earlier it's two (fact `wsu-four`).
- Setup can't switch between Server Core and Desktop Experience (fact `wsu-core`), can't go down an
  edition, and can't upgrade to an evaluation copy.
- A virtual machine in Azure has its own method; the ISO is for servers elsewhere.

### What each role allows

From Microsoft's table, on 2026-12-26:

| Role | In place | Without downtime |
|---|---|---|
| Domain controller | Not recommended | Yes, by adding new ones |
| AD CS | Yes | No |
| File and storage | Yes | Depends on the feature |
| DHCP | Yes | Yes, with failover |
| DNS | Yes | No for one server; a second one answers meanwhile |
| Hyper-V, failover cluster | By rolling upgrade | Yes |
| IIS, WSUS, Remote Desktop | Yes | No |
| **Print** | **No** (fact `wsu-print`) | No; move the queues with `printbrm.exe` |

SQL Server, backup agents and line-of-business programs have their own lists. Check each maker's
page for the exact version before booking the window.

### In place, step by step

1. List roles, programs, scheduled tasks, shares, certificates and fixed addresses. Get each
   maker's word that it runs on 2025.
2. Take a full backup, and restore it to a machine you can start. For a virtual machine, a snapshot
   is a second way back for the first hours, not a backup.
3. Remove NIC teaming, and stop agents that hook the disk or the network.
4. Install all updates and restart. Run `setup.exe` from the ISO and choose *Keep files, settings,
   and apps*.
5. Afterward: event logs, services, shares, the application's own test, Windows Update, activation.
6. If it fails, Setup returns to the old version. Its logs are in `C:\Windows\Panther`, and
   Microsoft's SetupDiag reads them (fact `wsu-panther`).

### Replacing domain controllers

1. Check that replication is clean and the forest is at 2008 level or higher (fact
   `wsu-forest-2008`). SYSVOL must be on DFS Replication.
2. **Find what still uses RC4,** from events 4768 and 4769 on today's domain controllers, and fix or
   replace it. A 2025 domain controller issues no RC4 sign-in tickets, so an old device that knows
   nothing else can't sign in there (fact `wsu-rc4`).
3. Join a clean 2025 server, promote it, and let it replicate. Promoting the first one extends the
   schema, so back up a domain controller first.
4. Check it, then move the five operations master roles.
5. Point DNS clients, DHCP options and anything with a typed address at the new servers. **This is
   what breaks**: printers, switches and applications that name the old server.
6. Turn an old one off for two weeks. If nothing complains, turn it on and demote it properly.
6. Raise the functional level only when no older domain controller is left. The 2025 level takes
   Server 2025 controllers alone (fact `wsu-level`), and there's no simple way back.

```powershell
repadmin /replsummary
Get-ADDomainController -Filter * | Format-Table Name, OperatingSystem, OperationMasterRoles
Get-ADForest | Format-List ForestMode, SchemaMaster, DomainNamingMaster

$roles = 'PDCEmulator', 'RIDMaster', 'InfrastructureMaster', 'SchemaMaster', 'DomainNamingMaster'
Move-ADDirectoryServerOperationMasterRole -Identity DC03 -OperationMasterRole $roles -WhatIf
```

Afterward read LDAP signing, NTLM and certificate mapping in `active-directory-security`: a new
forest and an old one get different defaults.

### If 2016 has to stay a while

- Extended Security Updates run a year at a time, to 2028-01-11, 2029-01-09 and 2030-01-08 (fact
  `wsu-esu-years`). They bring security fixes only.
- Through Azure Arc, billing starts on 2027-01-13. Joining later is charged back to the start (fact
  `wsu-esu-back`), so waiting saves nothing.
- **They cost money in Azure too, for 2016** (fact `wsu-esu-azure`). A general Microsoft page still
  says free, which was so for older versions.
- Windows Server 2012 and 2012 R2 are past the end even of these, since 2026-10-13.
- Meanwhile cut it off: no internet, no email or browser on it, sign-in only for its own admins, and
  a firewall that allows what it serves and nothing else.

### Waiting for the next version

Microsoft's preview now carries the name **Windows Server 2028**, with no release date (fact
`wsu-2028`). Don't wait for it: 2025 is supported to 2034.

## Mistakes

- **Planning to finish in the last week.** The hardest server is the one left.
- **A snapshot of a domain controller as the way back.** Use a system state backup, and keep a
  second domain controller.
- **Demoting before finding who still asks for the old address.**
- **Moving a print server in place.** The role doesn't support it.
- **Raising the functional level the same day.** Wait until the old controllers have been gone a
  while.
- **Upgrading, then finding the application isn't supported.** Ask its maker first, in writing.
- **Quoting a price from a web page whose table shows no figure.** Get a quote.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| 2016 past its date | `Get-ADComputer` by operating system, after 2027-01-12, with no paid updates | `BLOCKER` | Upgrade, pay or isolate |
| 2016 with no plan | The same, before the date | `GAP` | An owner and a date each |
| 2012 R2 or older | The same | `BLOCKER` | Replace; isolate today |
| Domain controller upgraded in place | A `Source OS` key under `HKLM\SYSTEM\Setup`, left by an upgrade | `GAP` | A clean one, at the next chance |
| Only one domain controller | `Get-ADDomainController -Filter *` | `BLOCKER` | A second |
| No tested restore | The date of the last one | `BLOCKER` before an upgrade | Restore one now |
| Old functional level | `ForestMode` below 2016, with no old controllers | `GAP` | Raise it |

## Why

### A new server over an upgrade

- **The reason:** the old server stays untouched until the new one works, so going back is turning
  it on again.
- **What others do:** upgrade in place, because it's one evening. Microsoft supports that for most
  roles.
- **What it costs:** a second machine for a while, a data copy, and finding every place that uses
  the old name.
- **When to choose differently:** an application nobody can reinstall, on a virtual machine you can
  copy and rehearse on.

### Clean domain controllers

- **The reason:** Microsoft recommends it, and a second controller means nobody notices.
- **What it costs:** a day or two of overlap, and a hunt for typed addresses. Giving the new server
  the old one's address after demotion avoids most of it.
- **When to choose differently:** never, with two or more. With one, add the second first.

### Paying for updates

- **The reason:** an unpatched server on the network is worse than the bill.
- **What it costs:** more each year than most moves, for nothing new.
- **When to choose differently:** a server that will be switched off within weeks can be isolated
  instead.

The steps come from Microsoft's pages, and the commands were checked there. Nothing here was run on
a live domain.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `wsu-2016-end` | Windows Server 2016 support is extended to 2027-01-12, Pacific time | [Lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2016) | "1/13/2027" | 2026-12-26 | 2027-06-26 |
| `wsu-direct-2025` | 2012 R2 and later go straight to 2025 | [Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/get-started/install-upgrade-migrate) | "You can upgrade directly to Windows Server 2025 from Windows Server 2012 R2 and later." | 2026-12-26 | 2027-12-26 |
| `wsu-four` | Four versions at once to 2025, two before that | [Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/get-started/install-upgrade-migrate) | "nonclustered systems can upgrade up to four versions at a time" | 2026-12-26 | 2027-12-26 |
| `wsu-cluster-one` | A cluster goes one version at a time | [Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/get-started/install-upgrade-migrate) | "Cluster rolling upgrades can only advance one version at a time." | 2026-12-26 | 2027-12-26 |
| `wsu-core` | No switch between Core and Desktop Experience in place | [Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/get-started/install-upgrade-migrate) | "(or vice versa) during an in-place upgrade isn't supported" | 2026-12-26 | 2027-12-26 |
| `wsu-license` | Each version needs its own license | [Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/get-started/install-upgrade-migrate) | "each Windows Server upgrade requires a separate license" | 2026-12-26 | 2027-12-26 |
| `wsu-dc-inplace` | Don't upgrade a domain controller in place | [Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/get-started/upgrade-in-place) | "Don't use in-place upgrade for servers that run Active Directory Domain Services (AD DS)." | 2026-12-26 | 2027-12-26 |
| `wsu-dc-clean` | Promote clean servers instead | [Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/upgrade-domain-controllers) | "The recommended way to upgrade a domain is to use a clean OS install to promote new servers to DCs" | 2026-12-26 | 2027-12-26 |
| `wsu-rc4` | Domain controllers on Server 2025 issue no RC4 sign-in tickets | [Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/security/kerberos/detect-remediate-rc4-kerberos) | "domain controllers don't issue RC4 Ticket Granting Tickets" | 2026-12-28 | 2027-12-28 |
| `wsu-panther` | Setup's logs | [Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/get-started/upgrade-in-place) | "analyze the Setup log files in the C:\Windows\Panther directory" | 2026-12-26 | 2027-12-26 |
| `wsu-print` | Print can't be upgraded in place | [Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/get-started/upgrade-migrate-roles-features) | "Print and Fax Services No Yes" | 2026-12-26 | 2027-12-26 |
| `wsu-forest-2008` | 2019 and later need a 2008 forest level | [Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/upgrade-domain-controllers) | "requires a Windows Server 2008 forest functional level as a minimum" | 2026-12-26 | 2027-12-26 |
| `wsu-level` | The 2025 level takes 2025 controllers only | [Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/active-directory-functional-levels) | "Not supported means you cannot" | 2026-12-26 | 2027-12-26 |
| `wsu-esu-years` | Paid updates for 2016 end 2028-01-11, 2029-01-09, 2030-01-08 | [Lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2016) | "ESU Year 3 1/10/2029" | 2026-12-26 | 2027-12-26 |
| `wsu-esu-back` | Joining late is charged from the start | [Azure Arc](https://learn.microsoft.com/en-us/azure/azure-arc/servers/billing-extended-security-updates) | "Licenses provisioned after that date are back-billed to January 12, 2027." | 2026-12-26 | 2027-12-26 |
| `wsu-esu-azure` | They're paid for in Azure too, for 2016 | [Lifecycle FAQ](https://learn.microsoft.com/en-us/lifecycle/faq/extended-security-updates) | "For Windows Server 2016, ESUs are a paid offering in Azure and incur additional charge." | 2026-12-26 | 2027-06-26 |
| `wsu-2028` | The preview is now called Windows Server 2028 | [Windows Server Insiders](https://techcommunity.microsoft.com/discussions/windowsserverinsiders/announcing-windows-server-vnext-preview-build-29706/4574165) | Checked by hand, as the page reaches a script garbled: “The branding for this preview has been updated to Windows Server 2028” | 2026-12-26 | 2027-05-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| [Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/) | Upgrade paths, roles, domain controllers, lifecycle | CC BY 4.0: short quotes, attributed |
| [Windows Server Insiders](https://techcommunity.microsoft.com/) | The next version's name | Copyright Microsoft: a short quote |
