# Machine controllers on the shop network

Read this for CNC machines, cutting tables and other equipment run by an old Windows PC that nobody
may patch: what it runs, how to fence it off, how programs reach it, and how to back it up and
replace it. 911 there is covered briefly; `business-phones` has the rest.

General segmentation and VPNs are `networking-security`'s. Ordinary Windows machines are
`windows-admin`'s, NTLM signing `active-directory-security`'s, and backup schedules
`backup-and-recovery`'s. Making the cut file is `cad-to-cut`'s.

## Rules

1. **List every controller first,** and read its Windows edition from the machine, not the sticker.
2. **Back it up and prove the restore first.** Then the rest can be undone.
3. **Give controllers their own network, closed in both directions.** Treat an obsolete one as
   untrusted, and never use it as a jump host or a firewall (fact `sfn-ncsc`).
4. **Let a controller fetch its programs from one transfer PC.** It never reaches the office file
   server, and the office never opens a connection to it.
5. **Keep SMBv1 on that transfer PC alone,** and only for a machine that has nothing newer.
6. **Ask the maker in writing before adding anything** to a controller, a patch or scanner included.
7. **Keep vendor access off until someone asks,** and close it when the call ends.
8. **Set a replacement date.** Fencing is a stopgap (fact `sfn-ncsc`).
9. **Run each machine with its network cable out, once a year.**

### What each one runs

```bat
reg query "HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion"
dism /online /get-currentedition
```

The first also works on XP: read `ProductName` and `CurrentBuildNumber`. The second needs Windows 7
or later and an administrator prompt. Look up any build missing here on Microsoft's lifecycle pages.

| Build | Windows | Security updates |
|---|---|---|
| 19044, `IoTEnterpriseS` | 10 IoT Enterprise LTSC 2021 | To 2032-01-13 (fact `sfn-ltsc21`) |
| 19044, `EnterpriseS` | 10 Enterprise LTSC 2021 | To 2027-01-12, then paid to 2030-01-08 (fact `sfn-ltsc21`) |
| 17763 | LTSC 2019, either kind | To 2029-01-09 (fact `sfn-ltsc19`) |
| 14393 | LTSB 2016, either kind | Ended 2026-10-13; paid to 2029-10-09 (fact `sfn-ltsb16`) |
| 7600, 7601 | 7, or Embedded Standard 7 | Ended 2020; the paid ones ended 2023 (fact `sfn-win7`) |
| 2600 | XP, or XP Embedded | Ended 2014 and 2016 (fact `sfn-xp`) |

- **The IoT test works only from version 1903.** Older IoT editions read as Enterprise (fact
  `sfn-edition`), which does no harm: their dates match.
- **Paid updates for Enterprise LTSC 2021 cost $61 a device in year one and double each year** (fact
  `sfn-esu`). If the maker won't let you install them, they buy nothing.
- Also record its software version, network ports, addresses, dongles and who supports it.

### The network

| From | To | Allow |
|---|---|---|
| Office programming PCs | Transfer PC | File sharing, named accounts |
| One controller | Transfer PC | TCP 445, and 139 only if an old control needs it |
| Vendor gateway | One controller | The tool's port, while a session is open |
| Controller | Internet, office, other controllers | Nothing |
| Anything else | Controllers | Nothing, and log it |

- **A firewall doesn't see traffic inside one VLAN.** Turn on port isolation at the switch, or one
  infected controller reaches the rest.
- **Leave the machine's inner network alone.** A second port often runs to its drives.
- Connections start from the machine side (fact `sfn-ncsc`). Add a license server or production
  counting one rule at a time.

### Getting programs to the machine

| The control runs | Use |
|---|---|
| Windows 7, 10 or 11 | SMB 2 or 3. Windows 7 speaks 2.1, so it **doesn't** need SMBv1 (fact `sfn-dialects`) |
| Windows XP | SMBv1 only, from the transfer PC |
| Not Windows | What its manual lists: SMB, FTP, NFS or serial |
| No network, or not trusted | A USB stick, as below |

- **The transfer PC** is current and patched, holds copies only, and isn't in the domain. The
  office writes to it; each controller reads one folder through its own account. Windows 11 24H2 and
  later refuses a control that can't sign SMB; Windows Server 2025 accepts one (fact `sfn-sign`). Test
  each, and don't turn signing off on office machines.
- **To find who uses SMBv1,** run `Set-SmbServerConfiguration -AuditSmb1Access $true` and read event
  3000 in *Microsoft-Windows-SMBServer/Audit*. Then remove it everywhere else. Windows Server 2028's
  preview has none to turn on (fact `sfn-smb1`).
- **XP signs in with NTLMv1 unless told otherwise** (fact `sfn-dialects`), and Windows 11 24H2 and
  Server 2025 dropped that (fact `win-ntlmv1`). With the maker's agreement, set
  `LmCompatibilityLevel` to 3 on the control.
- **An old control may lose its share in May 2027,** when Windows servers refuse sign-ins without
  NTLM signing (fact `ads-ntlm-phase2`), local accounts included. Test each one first.
- **USB:** company sticks only, one per machine, labeled. Scan on another, current PC, since the
  controller can't. Turn Autorun off, write-protect when the machine only reads, and reformat before
  a stick moves to another machine (fact `sfn-usb`).

### Scanning, antivirus and allowlists

- **Scan on the transfer PC,** where a delay stops nothing.
- **On a controller, prefer an allowlist** if the maker permits one. Its programs rarely change
  (fact `sfn-beckhoff`).
- **Where the maker permits antivirus, set it to report only,** and scan during maintenance. Siemens
  says a scanner must never delete, quarantine or block on its systems (fact `sfn-sie-av`).

### Letting the vendor in

Use one gateway, with named accounts and multi-factor sign-in. Someone in the shop opens it for one
machine and a set time, watches, and closes it. Look for default passwords, and for modems, cellular
routers and remote desktop tools left behind.

### Backing up a controller

1. **Turn off the write filter first,** if there is one. It throws changes away at restart, and
   Beckhoff says an image taken with it on restores wrongly (fact `sfn-beckhoff`).
2. **Image the whole disk** with the machine off, from other boot media or with the disk in another
   PC. Then turn the filter back on.
3. **Export parameters, offsets, tool data and programs** from the control's own screens. Some
   controls keep these in battery-backed memory, which no disk image holds: ask the maker.
4. **Record each dongle:** photo, serial number, driver version, and what the maker needs to replace
   it. An image doesn't copy a dongle.
5. **Restore to a spare disk, never the original.** Start the machine on it, home it, and run a
   known part. Label it and leave it at the machine; keep the image offline (fact `bak-offline`).

### The order, for two people

One machine at a time, least important first, at a planned stop, with its operator there.

| Step | To undo it |
|---|---|
| 1. List and photograph everything | Nothing changed |
| 2. Image, export, restore to a spare | Put the original disk back |
| 3. Build the VLAN and transfer PC | Remove them |
| 4. Move one machine, allowing and logging all traffic for two weeks | Old switch port and address, kept on the cabinet |
| 5. Point it at the transfer PC; leave the old share read-only | Map the old share |
| 6. Allow only what the log shows is needed; block the rest during a test job | Turn off the one blocking rule |
| 7. Close vendor access and the old share; after the last machine, SMBv1 in the office | Open what's missed |

### Replacing it, and running without the network

- **Ask whether only the PC can be replaced.** Some makers sell a new one that keeps the CNC.
- With the cable out, the machine must start, load a program it holds, finish and stop safely. Fix
  what prevents it, such as a license check or a mapped drive (fact `sfn-cisa`).

### 911 on the shop's phones

These rules cover multi-line systems made, sold or installed after 2020-02-16 (fact `sfn-911-who`),
and an older one once its core is upgraded (fact `bp-core`). States can add more.

- **911 works with no prefix,** and where the system can, it also alerts someone likely to notice,
  on site or off (fact `sfn-911`).
- **The call carries a location** a responder can use, down to building or floor.
- **Moving phones to a new VLAN can break that location,** where it comes from the subnet or switch
  port. Recheck after the change, and agree test calls with the 911 center first.

## Mistakes

- **"LTSC gets ten years."** Enterprise LTSC 2021 got five.
- **Putting the controller in the domain** so it can reach a share.
- **Blocking on day one.** An unknown license check stops the machine.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Internet reach | A controller reaches an outside address | `BLOCKER` | Block it at the firewall |
| Standing vendor access | Remote tool, modem or router always on | `BLOCKER` | Turn it off; open on request |
| No tested restore | No spare disk has run the machine | `BLOCKER` | Image, then restore to a spare |
| SMBv1 | On anywhere but the transfer PC | `GAP` | Audit event 3000, then remove |
| No replacement date | An ended Windows with no plan | `GAP` | Date, owner, quote |
| 911 | A prefix needed, or an old location | `BLOCKER` | Fix the phone system's setup |

## Why

### A closed network of their own

- **The reason:** the controller can't be fixed, so limit what reaches it.
- **What others do:** CISA, the FBI and NCSC ask for it (facts `sfn-cisa`, `sfn-ncsc`).
- **When to choose differently:** one machine fed by USB can stay off every network.

### Backup before anything else

- **The reason:** an old disk may not survive the restart your change needs.
- **What it costs:** a spare disk and a planned stop.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `sfn-ltsc21` | IoT is supported to 2032-01-13; Enterprise to 2027-01-12, and by paid updates to 2030-01-08 | [IoT](https://learn.microsoft.com/en-us/lifecycle/products/windows-10-iot-enterprise-ltsc-2021); [Enterprise](https://learn.microsoft.com/en-us/lifecycle/products/windows-10-enterprise-ltsc-2021) | "1/14/2032" and "1/13/2027" and "1/8/2030" | 2026-12-26 | 2027-06-26 |
| `sfn-esu` | Price of those updates; IoT can't have them | [Windows IT Pro Blog](https://techcommunity.microsoft.com/blog/windows-itpro-blog/plan-for-windows-10-enterprise-ltsc-2021-end-of-support/4539866) | Checked by hand, 2026-12-26: “The cost of the Year 1 license is $61 USD per device.” | 2026-12-26 | 2027-03-26 |
| `sfn-ltsc19` | Both kinds are supported to 2029-01-09 | [Enterprise](https://learn.microsoft.com/en-us/lifecycle/products/windows-10-enterprise-ltsc-2019); [IoT](https://learn.microsoft.com/en-us/lifecycle/products/windows-10-iot-enterprise-ltsc-2019) | "1/10/2029" | 2026-12-26 | 2027-06-26 |
| `sfn-ltsb16` | LTSB 2016 ended 2026-10-13; paid updates to 2029-10-09, through the maker for IoT | [Lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/windows-10-2016-ltsb) | "10/14/2026" and "10/9/2029" | 2026-12-26 | 2027-06-26 |
| `sfn-win7` | Windows 7 ended 2020-01-14 and Embedded Standard 7 ended 2020-10-13; paid updates ended 2023-01-10 and 2023-10-10 | [7](https://learn.microsoft.com/en-us/lifecycle/products/windows-7); [Embedded](https://learn.microsoft.com/en-us/lifecycle/products/windows-embedded-standard-7) | "1/11/2023" and "10/11/2023" | 2026-12-26 | 2027-12-26 |
| `sfn-xp` | XP ended 2014-04-08; XP Embedded ended 2016-01-12 | [XP](https://learn.microsoft.com/en-us/lifecycle/products/windows-xp); [Embedded](https://learn.microsoft.com/en-us/lifecycle/products/windows-xp-embedded) | "4/9/2014" and "1/13/2016" | 2026-12-26 | 2027-12-26 |
| `sfn-edition` | DISM names `IoTEnterpriseS`; before 1903, IoT reads as Enterprise | [IoT FAQ](https://learn.microsoft.com/en-us/windows/iot/iot-enterprise/faq) | "the methods listed would show the values for Windows Enterprise" | 2026-12-26 | 2027-06-26 |
| `sfn-dialects` | Windows 7 has SMB 2.1; XP has SMBv1 only, and sends NTLMv1 by default | [MS-SMB2](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-smb2/a64e55aa-1152-48e4-8206-edd96444e7f7); [policy](https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-localpoliciessecurityoptions) | "None. They support the SMB Protocol" and "windows XP: send LM and NTLM responses" | 2026-12-26 | 2027-12-26 |
| `sfn-smb1` | Event 3000 logs SMBv1 clients; Windows Server 2028 Preview has no SMBv1 | [SMB versions](https://learn.microsoft.com/en-us/windows-server/storage/file-server/troubleshoot/detect-enable-and-disable-smbv1-v2-v3) | "event ID of 3000" and "Windows Server no longer includes SMBv1" | 2026-12-26 | 2027-06-26 |
| `sfn-sign` | Signing required both ways, or outbound only | [SMB signing](https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-signing) | "require both outbound and inbound SMB signing" and "Windows Server 2025 requires outbound SMB signing only" | 2026-12-26 | 2027-06-26 |
| `sfn-ncsc` | Obsolete products are untrusted, and measures around them temporary; connections start inside, and access opens only when needed | NCSC, [principle 1](https://www.ncsc.gov.uk/collection/operational-technology/secure-connectivity/principle-1) and [2](https://www.ncsc.gov.uk/collection/operational-technology/secure-connectivity/principle-2) | "should not be used to implement security controls" and "temporary measures" and "use just-in-time access" | 2026-12-26 | 2027-06-26 |
| `sfn-cisa` | Off the internet, IT and machines apart, and able to run by hand | [CISA and FBI](https://www.ic3.gov/CSA/2025/250506.pdf) | Checked by hand, 2026-12-26: “ability to operate OT systems manually” | 2026-12-26 | 2027-06-26 |
| `sfn-usb` | Handling USB sticks for machines | [SP 1334](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1334.pdf) | Checked by hand, 2026-12-26: “scan from an approved alternate device” | 2026-12-26 | 2027-12-26 |
| `sfn-sie-av` | A scanner must not remove, quarantine or block | [Siemens guidelines](https://assets.new.siemens.com/siemens/assets/api/uuid:c9a2de6e-6bd0-4c32-bba0-f64cac44fcc9/industrial-security-operational-guidelines-en.pdf) | Checked by hand, 2026-12-26: “Remove files or block access thereto or move into Quarantine” | 2026-12-26 | 2027-06-26 |
| `sfn-beckhoff` | Write filter off during a backup; an allowlist where the same program always runs | [Beckhoff guideline 1.9](https://download.beckhoff.com/download/document/product-security/Guidelines/IPC_Security_Guideline_Win10_en.pdf) | Checked by hand, 2026-12-26: “the UWF must be disabled in that system” and “described whitelist method should be used” | 2026-12-26 | 2027-06-26 |
| `sfn-911-who` | Covers systems made, sold or installed after 2020-02-16; the manager is presumed responsible | [9.15](https://www.law.cornell.edu/cfr/text/47/9.15); [9.17](https://www.law.cornell.edu/cfr/text/47/9.17) | "after February 16, 2020" and "shall be presumed to be responsible" | 2026-12-26 | 2027-12-26 |
| `sfn-911` | No prefix; an alert, if the system can without an upgrade; a location | [47 CFR 9.16](https://www.law.cornell.edu/cfr/text/47/9.16) | "to another person or organization regardless of location" and "automated dispatchable location no later than January 6, 2021" | 2026-12-26 | 2027-12-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| [Microsoft Learn](https://learn.microsoft.com/) and its IT Pro Blog | Windows, SMB. Lifecycle pages give an end as the next morning, UTC | © Microsoft; short quotes |
| [NCSC](https://www.ncsc.gov.uk/collection/operational-technology/secure-connectivity) | Obsolete devices, connections | Open Government Licence v3.0 |
| NIST, CISA and the FBI | USB, first steps | US government work |
| Siemens and Beckhoff | Their products | All rights reserved; short quotes |
| [47 CFR part 9](https://www.law.cornell.edu/cfr/text/47/part-9) | 911 duties | Public domain text |
