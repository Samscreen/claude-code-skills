# Verification: R67a Windows 11 and Linux side by side, run A (2026-12-27)

The owner ran the prompt on claude.ai and attached the report on 2026-12-27. The report below is unedited.

Checked 2026-12-27 for the module `mixed-windows-linux`. Of 31 claims, 24 were
verified, 2 were contradicted in whole or part, and 5 couldn't be verified and aren't stated as fact.
10 more rows are gaps in the report that a source filled. The report covers questions 1 to 3 only.
"Our run" is Samba 4.19.5 on Linux, serving one folder to itself. No Windows command was run, and
nothing was tried on a dual-boot PC.

| Claim | Result | Source opened |
|---|---|---|
| F1 to F3: the 2011 Secure Boot certificates expired on 24 June, 27 June and 19 October 2026 | verified | Microsoft Support, KB5062710 |
| F4: PCs without the 2023 certificates still start, without new early-boot fixes | verified | Microsoft Support, KB5062710 |
| Belief 1: a separate disk doesn't isolate the firmware; future shims need the 2023 certificate (secondary in the report) | verified at primary sources. Red Hat adds: never remove the 2011 certificate. Ubuntu says firmware doesn't check the expiry date | Red Hat's blog; Microsoft Learn, Linux distribution guidance; Ubuntu Discourse |
| Belief 1: a Windows SBAT update stopped some Linux boot loaders (a forum in the report) | verified at the primary source, for August 2024. Microsoft says the updates from September 2024 don't carry that setting | Microsoft Support, KB5041585 |
| F27, F28: Bazzite recommends a separate drive and the firmware's boot menu | verified | Bazzite docs, FAQ and install guide |
| F29: Bazzite needs the Universal Blue key enrolled | verified earlier; the `linux-gaming` skill has it | fact `lg-bz-install` |
| F5, F7 to F9: what triggers BitLocker recovery, and suspending avoids it | verified | Microsoft Learn, BitLocker recovery overview |
| F6, F10: a boot-order change and BitLocker (contested) | both pages say what the report quotes: TPM 1.2 only on one, any PC on the other. The module treats it as a risk on every PC | Microsoft Learn, recovery overview and BitLocker FAQ |
| "Secondary": `Suspend-BitLocker -RebootCount 0` for several restarts | verified at the primary source: it lasts until resumed. Not run | Microsoft Learn, Suspend-BitLocker |
| Missing: updating the Secure Boot database from Linux can make Windows ask for its key | found while checking | fwupd docs, UEFI db |
| Missing: Device Encryption turns itself on, on Windows Home too, and Microsoft can't recreate a lost key | found while checking | Microsoft Support, two pages |
| "Not found": whether enrolling a Linux key (MOK) changes PCR 7 | still open. The registry puts MOK in PCR 14, but Microsoft says nothing; not used | UAPI Group's PCR registry |
| Belief 2: Fast Startup leaves a hibernated kernel on the disk; Restart doesn't | verified at the primary source | Microsoft Learn, two pages |
| F12: whether the kernel driver refuses a hibernated volume (contested) | settled from the source code, and both sides are partly right. `ntfs3` has no such check and refuses only a dirty volume. The new `ntfs` could mount one for writing by default until 7.3.4 and 7.4 made it read-only; 7.1 and 7.2 never got the fix | Linux `fs/ntfs` and `fs/ntfs3` at v7.1, v7.3.3, v7.3.4 and v7.4; the pull request; kernel docs |
| Belief 2: Windows updates turn Fast Startup on again | unverifiable at Microsoft: only a wiki and a forum. The module says people report it | none |
| "Not found": Fast Startup by company policy | found while checking: a policy can require it, and otherwise the PC's own setting holds | Microsoft Learn, Policy CSP ADMX_WinInit |
| F11: a new `ntfs` driver in Linux 7.1, with full read and write | verified at the primary source; the 326 against 273 test figure is its author's and isn't used | kernel docs, 7.1 |
| Belief 3, second half, "not found": games belong on a Linux file system | found while checking: Bazzite calls an NTFS game library unsupported, with possible data loss | Bazzite FAQ |
| Belief 4, "not found": exFAT has no journal and no Linux permissions | found while checking: verified, and no access lists either | Microsoft Learn, file system comparison |
| Belief 6: Windows keeps the clock in local time (secondary in the report) | verified at the primary source | Microsoft's Old New Thing blog; systemd, `timedatectl` |
| Belief 6: `RealTimeIsUniversal` | unverifiable: no Microsoft page we found covers it. The module says so | Microsoft Learn, searched |
| F13, F14: keep files on the side whose tools use them | verified earlier; reused | fact `wl-wsl` |
| F17: NAT by default, mirrored networking on request | verified; not used | Microsoft Learn, WSL networking |
| F18: USB in WSL needs usbipd-win | verified; Windows can't use the device meanwhile | Microsoft Learn, Connect USB devices |
| F15, F16: WSL 3.0.5 and 3.1.0 | not checked: GitHub's API refused this session. No version is given | none |
| Missing: backing up a WSL distribution, and that unregistering deletes it | found while checking; not run | Microsoft Learn, WSL commands |
| Belief 8: Intune can limit or block WSL (page not opened in the report) | verified; Microsoft also lists updating what's inside it as unsupported | Microsoft Learn, WSL Intune settings and WSL for companies |
| F19: Defender's plug-in shows events, without antimalware or response | verified | Microsoft Learn, Defender plug-in for WSL |
| F21: Docker Desktop's free use | verified earlier; the `coding` skill has it | fact `wl-docker` |
| "Not found": a Windows license for a virtual machine | found while checking: one copy for each license, physical or virtual. Company agreements have their own terms | Microsoft's Windows 11 license terms (PDF, by hand); Microsoft Product Terms |
| Q2: a Windows 11 virtual machine needs UEFI, Secure Boot and TPM 2.0 (secondary) | verified at the primary source | Microsoft Learn, Windows 11 requirements |
| Belief 11, F22: Windows 11 24H2 and Windows Server 2025 require signing both ways | contradicted in part: Home requires neither, and Server 2025 requires it outbound only. The hardening page still says "all" | Microsoft Learn, SMB signing |
| F23: Windows 11 Pro refuses guest access | verified | Microsoft Learn, SMB security hardening |
| "A Linux PC sharing through Samba must allow signing" | contradicted in part: no setting is needed. SMB2 signing can't be turned off, and Samba 4.19.5 with its defaults signed when our client required it, and refused a guest | smb.conf manual; our run on Linux |
| "Not found": whether the Linux client signs | found while checking: it turns signing on when the server requires it. Not run | mount.cifs manual |
| "Not found": which Windows editions can be a Remote Desktop host | found while checking: not Home | Microsoft Learn, Remote Desktop |
| KRdp shares only a running session | verified: it needs a signed-in user | KRdp README |
| GNOME's Remote Login (secondary in the report) | verified at the primary source; not run | GNOME Help |
| Deskflow, RustDesk, Input Leap: versions and state | not checked, for the reason above; not used | none |
| F25, F26: third-party printer drivers | verified. The page adds that existing drivers can still be updated case by case until July 2027 | Microsoft Learn, end of servicing plan |
| "Not found": printing and scanning on Linux without a driver | found while checking: CUPS has an "everywhere" model, and `sane-airscan` takes eSCL and WSD scanners. Not run on a device | CUPS docs; sane-airscan README |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R67 · FORM: research-result v1
Save as: R67-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

> **PARTIAL RESULT: this is run A, covering questions 1 to 3. RUN B IS STILL NEEDED for questions 4 to 6 (Linux PCs in a Microsoft company; doing the job on Linux; one set of habits for both) and for the beliefs listed as deferred. Merge both into one R67-RESULT.md.**

# Windows 11 and Linux side by side: run A (one PC, WSL and VMs, sharing between PCs)

The most important finding is that a separate disk no longer isolates a dual-boot PC: both systems share one firmware and one Secure Boot database, Microsoft's 2011 Secure Boot certificates expired between 24 June and 19 October 2026, and Windows 11 24H2 now requires SMB signing by default, so the "own disk, turn off Fast Startup, use SMB" playbook still holds but needs three corrections.

**Module named:** `mixed-windows-linux` (new). **Evidence marking used throughout:** [O] = quote copied from a page opened in this run; [S] = quote taken from the search-result text of the named primary page, which was not opened in this run, so under rule 10 it must be re-checked before it counts as a source; "secondary" = not a primary source. Searches available in this run ran out before every page could be opened, so the [S] items are the main re-check list for the receiving session.

## 1. Summary

**TL;DR**
- Dual boot: keep each system on its own disk with its own EFI partition. Bazzite's FAQ says "A separate drive is recommended when possible", and its legacy install guide says "When a dedicated drive is feasible, this method is recommended." But that does not protect against shared-firmware events: Secure Boot certificate rollover (2011 CAs expired June–October 2026), DBX/SBAT revocations and BitLocker re-measurement hit both systems whatever the disk layout.
- WSL: keep projects on the file system of the tools that use them (Microsoft confirms `/mnt/c` from Linux tools is the slow path); companies can govern WSL with Intune settings and see inside it only with the Defender for Endpoint plug-in, which gives event visibility but no antimalware, vulnerability management or response actions there.
- Sharing: SMB is still the default bridge, but Windows 11 24H2 requires SMB signing on inbound and outbound connections by default (Pro, Enterprise and Education), and Windows 11 Pro blocks guest access. A Linux/Samba share must therefore authenticate and sign; this applies to ordinary PCs, not only "hardened" servers. For Windows Server 2025, Microsoft's "Control SMB signing behavior" page says outbound signing only, while its hardening page says "all outbound and inbound" (contested).

Further points:
- Microsoft KEK CA 2011 expired 24 June 2026, Microsoft UEFI CA 2011 (which signs Linux shims) 27 June 2026, and Windows Production PCA 2011 19 October 2026; devices without the 2023 certificates still boot but stop receiving early-boot security fixes.\[1\]\[2\]
- BitLocker enters recovery after firmware upgrades, boot-manager changes, TPM changes and PCR changes; suspend BitLocker before planned firmware or Secure Boot work, and have the 48-digit recovery password saved first.\[3\]\[4\]
- Fast Startup leaves NTFS volumes hibernated; Linux must not write to them. Community sources say Windows updates can turn Fast Startup back on, so check after feature updates. ArchWiki says "Windows updates may re-enable Fast Startup", and an Arch Linux Forums thread (January 2025) says "windows updates are known to re-enable fast startup & hibernation without asking or telling".
- Linux 7.1 (2026) merged a new read-write `ntfs` driver from Namjae Jeon alongside Paragon's `ntfs3`. Jeon's own figure, from his LKML pull request "[GIT PULL] ntfs updates for 7.1-rc1" (April 2026): "Better stability (passing 326 xfstests vs 273 for ntfs3)".
- Clock: Windows keeps the RTC in local time by default, Linux in UTC; fix it on one side only, preferably Windows (`RealTimeIsUniversal`), never both.\[5\]\[6\]
- Immutable desktops (Bazzite/Fedora Atomic): Secure Boot needs the Universal Blue key enrolled through MOK (`ujust enroll-secure-boot-key`), rollback is a boot-menu choice, and on separate drives the firmware boot menu is the documented way to pick Windows.\[7\]\[8\]\[9\]
- WSL: the current stable release is 3.0.5. The microsoft/WSL GitHub release page marks it "Latest" and gives 3 November 2026; trackers give 29 October, probably the tag date. 3.1.0 is a GitHub pre-release (11 December 2026). USB needs the separate usbipd-win project.
- Docker Desktop is free only for organisations with fewer than 250 employees and less than US$10 million revenue, personal use, education and non-commercial open source; government use always needs a paid plan.\[10\] Docker Engine on Linux stays open source.\[11\]
- Windows 11 in a Linux VM needs UEFI with Secure Boot (OVMF) and an emulated TPM 2.0 (swtpm).\[12\]
- Remote desktop into Linux on Wayland: GNOME Remote Desktop and KDE's KRdp both speak RDP; KRdp only shares a running session (no headless login).\[13\]\[14\]
- Microsoft stopped publishing new third-party printer drivers to Windows Update on 15 January 2026 and will block non-security driver updates from 1 July 2027; driverless IPP printing becomes the common path on both systems.\[15\]\[16\]

## 2. Corrections

| # | Belief | Verdict | Right fact | Source |
|---|---|---|---|---|
| 1 | Own disk + own EFI partition means an update to one can't stop the other starting | **Corrected (partly right)** | A separate disk stops one installer or bootloader update overwriting the other's EFI files, and Bazzite recommends it. It does not isolate firmware-level changes: Secure Boot db/DBX/SBAT and certificate updates are shared by both systems. Linux shims chain to Microsoft UEFI CA 2011, which expired 27 June 2026;\[1\]\[2\] a Windows SBAT update denied older GRUB builds (community report).\[17\] | Microsoft KB5062710 [O]; Bazzite FAQ [S]; Universal Blue forum (secondary) [S] |
| 2 | Fast Startup leaves NTFS in a state Linux shouldn't write to | **Confirmed**, with a contested detail | Confirmed. Contested: whether the kernel driver refuses a read-write mount of a hibernated volume. ArchWiki says the kernel driver has "no such safeguard"; other guides (secondary) say ntfs3 refuses read-write. Either way, don't write. Windows updates may re-enable Fast Startup.\[18\]\[19\] | ArchWiki (secondary) [S]; eglug.org (secondary) [S] |
| 3 | `ntfs3` writes NTFS well enough for sharing; games and programs belong on a Linux file system | **Corrected (out of date)** for the driver; **not found** for the games half | Linux 7.1 merged a new read-write `ntfs` driver (NTFSPlus, Namjae Jeon); `ntfs3` stays in-tree. Jeon's LKML pull request for 7.1-rc1 (April 2026) states "Better stability (passing 326 xfstests vs 273 for ntfs3)". A primary source for "games and program folders belong on a Linux file system" was not found in this run. | Linuxiac, The Register, Phoronix (secondary) [S] |
| 4 | exFAT is the plain choice for a shared USB drive; no journal, no Linux permissions | **Not found** | No primary source (kernel exfat doc or Microsoft exFAT specification) was opened. A non-primary project page says "exFAT does not support POSIX symlinks or POSIX permissions/ACLs."\[20\] | github.com/go-filesystems/exfat (secondary, via subagent) |
| 5 | Changing Secure Boot, firmware or boot order can trigger BitLocker recovery; save the key first | **Confirmed, and extended** | Confirmed. Microsoft lists firmware upgrades, boot-manager changes, TPM changes and PCR changes; the recovery overview lists boot-order changes only "On devices with TPM 1.2", while the BitLocker FAQ says a boot-order change "will cause a prompt".\[3\]\[21\] Add: suspend BitLocker before planned work.\[3\] Secure Boot certificate updates have caused one-time recovery (secondary).\[22\]\[23\] | BitLocker recovery overview [O]; BitLocker FAQ [S]; Microsoft Q&A [S] |
| 6 | The systems disagree on UTC or local time in the RTC; fix one side | **Confirmed** (secondary sources only) | Windows reads the RTC as local time; Linux as UTC. Fix with `RealTimeIsUniversal`=1 on Windows, or `timedatectl set-local-rtc 1` on Linux, not both.\[5\]\[24\] A Microsoft or systemd primary page was not opened. | GitHub NSU-ACM-SC guide, WindowsForum (secondary) [S] |
| 7 | WSL 2 is fast on its own file system, slow on `/mnt/c`; keep a project with its tools | **Confirmed** | Microsoft: store files in the WSL file system for Linux tools, in the Windows file system for Windows tools; cross-OS file performance is better in WSL 1 than WSL 2.\[25\]\[26\] Microsoft announced work on faster cross-OS file access in 2026 (a promise, not shipped).\[27\] | WSL file systems [S]; Compare WSL versions [S]; Windows Latest (secondary) [S] |
| 8 | A company can manage WSL by policy; some block it because security tools see little inside it | **Confirmed in part; corrected in part** | Policy: confirmed (Intune WSL settings, such as Allow WSL and Allow WSL1). Visibility: corrected. With the Defender for Endpoint plug-in (Plan 2), events inside WSL 2 are visible; without it, WSL was a "blind spot". Even with it, antimalware, vulnerability management and response commands are unavailable for the WSL device.\[28\]\[29\]\[30\] A measured claim that "some block it" was not found. | MDE plug-in for WSL [O]; Microsoft devblogs [S] |
| 11 | SMB is the usual way; Linux needs SMB 3 with signing to reach a hardened Windows server | **Corrected** | Signing is now the default, not a hardened-server option: Windows 11 24H2 and Windows Server 2025 require signing on all outbound and inbound SMB connections by default, and Windows 11 Pro blocks guest access. The requirement is signing plus a real account, not specifically SMB 3. Windows 11 does not install SMBv1.\[31\]\[32\] "SMB is the usual way": no primary source measuring this was found. | SMB security hardening [S]; Detect/enable SMBv1-v3 [S] |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| F1 | Expiry of Microsoft KEK CA 2011 | 24 June 2026 | https://support.microsoft.com/en-us/servicing/os/secure-boot/2025/06/windows-secure-boot-certificate-expiration-and-ca-updates | [O] "Microsoft Corporation KEK CA 2011 \| June 24, 2026" | page updated 18 May 2026; read 27 Dec 2026 |
| F2 | Expiry of Microsoft UEFI CA 2011 (third-party boot loaders) | 27 June 2026 | same | [O] "Signs third-party boot loaders and EFI applications." (row dated June 27, 2026) | same |
| F3 | Expiry of Windows Production PCA 2011 | 19 October 2026\[2\] | same | [O] "Microsoft Windows Production PCA 2011 \| October 19, 2026" | same |
| F4 | Effect of missing 2023 certificates | Device boots; loses early-boot security updates\[2\] | same | [O] "Devices that haven't received the newer 2023 certificates will continue to start and operate normally" | same |
| F5 | BitLocker recovery triggers | Firmware upgrade, boot manager change, TPM change, PCR change\[3\] | https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/recovery-overview | [O] "Upgrading critical early startup components, such as a BIOS or UEFI firmware upgrade" | updated 8 Oct 2026\[3\] |
| F6 | Boot order and BitLocker (TPM 1.2) | Listed trigger\[3\] | same | [O] "On devices with TPM 1.2, changing the BIOS or firmware boot device order" | same\[3\] |
| F7 | Avoiding recovery for planned work | Suspend, then resume | same | [O] "initiating recovery can be avoided by temporarily suspending BitLocker protection" | same\[3\] |
| F8 | Suspension auto-resumes | On reboot unless reboot count set | same | [O] "BitLocker automatically resumes protection when the device is rebooted, unless a reboot count is specified" | same\[3\] |
| F9 | Where the recovery password may be stored | File, print, Entra ID, AD | same | [O] "The recovery password might be saved as a text file, printed or stored in Microsoft Entra ID or Active Directory." | same\[3\] |
| F10 | Boot order change (general FAQ) | Prompts for recovery key\[21\] | https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/faq | [S] "a change in boot order will cause a prompt for the BitLocker recovery key" | read 27 Dec 2026 |
| F11 | New Linux NTFS driver | Merged for Linux 7.1\[33\] | https://linuxiac.com/linux-kernel-7-1-merges-new-ntfs-driver-with-full-write-support/ (secondary) | [S] "the new NTFS driver passes 326 xfstests, compared to 273 for NTFS3." | April 2026 |
| F12 | Hibernated NTFS and the kernel driver | Contested | https://wiki.archlinux.org/title/Dual_boot_with_Windows (secondary) | [S] "the NTFS driver within the Linux kernel has no such safeguard." | read 27 Dec 2026 |
| F13 | WSL file placement | Same side as the tools\[26\] | https://learn.microsoft.com/en-us/windows/wsl/filesystems | [S] "For the fastest performance speed, store your files in the WSL file system if you are working in a Linux command line" | read 27 Dec 2026 |
| F14 | Cross-OS speed WSL 1 vs 2 | WSL 1 faster across OSes\[25\] | https://learn.microsoft.com/en-us/windows/wsl/compare-versions | [S] "File performance across the Windows and Linux operating systems is faster in WSL 1 than WSL 2" | read 27 Dec 2026 |
| F15 | WSL 3.1.0 status | Pre-release, 11 Dec 2026\[34\] | https://www.igorslab.de/en/microsoft-wsl-3-1-0-new-linux-kernel-azure-linux-4-advanced-container-management-windows/ (secondary) | [S] "Microsoft explicitly marks the GitHub release as a pre-release." | Dec 2026 |
| F16 | Latest WSL stable | 3.0.5, marked "Latest" on the microsoft/WSL GitHub release page (published 3 Nov 2026; trackers give 29 Oct, probably the tag date); 3.0.3 is an older stable release (7 Oct 2026) | microsoft/WSL GitHub release page, tag 3.0.5 (via enricher); https://releasealert.dev/github/microsoft/WSL (secondary) | "OneBlue released this 03 Nov" (GitHub); [S] "3.0.5 Stable \| Oct 29, 2026" (tracker) | read 27 Dec 2026 |
| F17 | Mirrored networking limit | No IPv6 localhost\[35\] | https://learn.microsoft.com/en-us/windows/wsl/networking | [S] "IPv6 localhost address::1 is not supported" | read 27 Dec 2026 |
| F18 | USB in WSL | Not native; needs usbipd-win | https://learn.microsoft.com/en-us/windows/wsl/connect-usb | [S] "Support for connecting USB devices is not natively available in WSL" | read 27 Dec 2026\[36\] |
| F19 | Defender plug-in coverage limit | Events only\[30\] | https://learn.microsoft.com/en-us/defender-endpoint/mde-plugin-wsl | [O] "other features like antimalware, threat and vulnerability management, and response commands are not available for the WSL logical device." | ms.date 15 Sep 2026 |
| F20 | Defender plug-in current installer | 2.26.921.1 | same | [O] "Installer: `Defenderplugin-x64-2.26.921.1.msi`." | same |
| F21 | Docker Desktop free use | <250 employees AND <US$10M\[10\] | https://docs.docker.com/subscription/desktop-license/ | [O] "Small businesses (fewer than 250 employees AND less than $10 million in annual revenue)" | updated 28 Sep 2026\[11\] |
| F22 | SMB signing default | Required, inbound and outbound | https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-security-hardening | [S] "Starting with Windows 11 24H2 and Windows Server 2025, all outbound and inbound SMB connections are now required to be signed by default." | read 27 Dec 2026\[31\] |
| F23 | Guest access on Windows 11 Pro | Blocked by default | same | [S] "By default, Windows 11 Pro no longer permits SMB client guest connections or guest fallback to an SMB server." | same\[31\] |
| F24 | Samba current release | 4.25.4 (17 Dec 2026)\[37\] | https://www.samba.org/samba/ | [S] "Samba 4.25.4, 4.24.11 and 4.23.15 Security Releases are available for Download" | 17 Dec 2026 |
| F25 | Printer drivers on Windows Update | No new drivers from 15 Jan 2026\[16\] | https://learn.microsoft.com/en-us/windows-hardware/drivers/print/end-of-servicing-plan-for-third-party-printer-drivers-on-windows | [O, by subagent] "For Windows 11+ and Windows Server 2025+, no new printer drivers will be published to Windows Update." | page updated May 2025 |
| F26 | Printer driver updates blocked | From 1 July 2027 except security\[16\] | same | [O, by subagent] "Except for security-related fixes, third-party printer driver updates will no longer be allowed." | same |
| F27 | Bazzite separate drive | Recommended | https://docs.bazzite.gg/General/FAQ/ | [S] "A separate drive is recommended when possible." | read 27 Dec 2026\[7\] |
| F28 | Bazzite on separate drives | Use firmware boot menu | https://docs.bazzite.gg/General/Installation_Guide/install-guide/ | [S] "For dual booting Windows on separate drives, use your motherboard's UEFI boot menu as the GRUB bootloader may not recognize each boot entry correctly." | read 27 Dec 2026\[8\] |
| F29 | Bazzite Secure Boot | Enroll Universal Blue key | https://docs.bazzite.gg/General/Installation_Guide/secure_boot/ | [S] "Your PC already trusts Microsoft's keys, but not the Universal Blue key that Bazzite is signed with, so you need to enroll that key once." | read 27 Dec 2026\[9\] |

## 4. Findings

### Q1. One PC, two systems

**Disks and EFI partitions.** Separate disks remain the lowest-risk layout. Bazzite's documentation says "A separate drive is recommended when possible" [S], and for separate drives it tells users to "use your motherboard's UEFI boot menu as the GRUB bootloader may not recognize each boot entry correctly" [S].\[7\]\[8\] Community install guides (secondary) add: disconnect the other disk while installing each system so neither installer writes to the other's EFI partition.\[38\]\[39\] What a separate disk does **not** isolate is the firmware itself, which both systems share. That is the core correction to belief 1.

**Secure Boot and the 2026 certificate rollover.** Microsoft's KB5062710 [O] lists three 2011 certificates and their replacements: KEK CA 2011 (24 June 2026 → Microsoft Corporation KEK 2K CA 2023), Microsoft UEFI CA 2011 (27 June 2026 → Microsoft UEFI CA 2023 plus Microsoft Option ROM UEFI CA 2023), and Windows Production PCA 2011 (19 October 2026 → Windows UEFI CA 2023).\[2\] All three dates have now passed. Microsoft states that devices without the 2023 certificates "will continue to start and operate normally" but "will no longer be able to receive new security protections for the early boot process" [O].\[2\] For dual boot this matters in three ways:
- Linux shims are signed under Microsoft UEFI CA. A secondary source (certguard.app) says Linux machines "need Microsoft UEFI CA 2023 in their db to boot future shims that carry only the 2023 signature", which `mokutil --db` shows [S, secondary].\[1\]
- The same source says firmware does not check certificate expiry, so nothing stops booting on the expiry date itself. Microsoft has announced no date for adding PCA 2011 to the DBX [S, secondary].\[1\]
- Microsoft says the rollover "may affect scenarios that rely on Secure Boot trust, such as BitLocker hardening or third-party bootloaders" [O].\[2\]

**Updates that break the other system.** Two documented patterns:
1. Windows Secure Boot revocations (SBAT/DBX) that reject older GRUB or shim builds. A Universal Blue forum guide (secondary) says a Windows update to "SecureBoot Advanced Targetting (SBAT) will get updated and will deny older versions of GRUB and Ventoy 1.0.99 and below" [S].\[17\]
2. Windows updates that re-enable Fast Startup (ArchWiki, secondary [S]).\[18\]

The Linux-to-Windows direction (a Linux update breaking Windows boot) was not covered by any source opened in this run.

**BitLocker.** Microsoft's recovery overview [O] lists firmware upgrades, "Changes to the boot manager", TPM disable or clear, PCR changes and "Changes to the NTFS partition table on the disk" as recovery triggers.\[3\] It lists boot-order changes only "On devices with TPM 1.2",\[3\] while the BitLocker FAQ [S] states generally that "a change in boot order will cause a prompt for the BitLocker recovery key".\[3\]\[21\] Treat boot-order changes as a risk on TPM 2.0 machines too. A Microsoft Q&A answer [S] ties Secure Boot DB/KEK updates that alter PCR 7 to recovery when BitLocker wasn't suspended.\[40\] Two procedures follow:
- Before resizing the Windows partition, installing Linux, enrolling keys or updating firmware: save the recovery password, then suspend BitLocker. Microsoft notes that suspension "automatically resumes protection when the device is rebooted, unless a reboot count is specified" [O].\[3\] A secondary source gives `Suspend-BitLocker -RebootCount 0` for multi-reboot work.\[4\]
- Home PC: the key is usually in the Microsoft account (aka.ms/myrecoverykey, secondary [S]).\[4\] Company PC: the key sits in Entra ID or AD [O],\[3\] so IT must provide it and may forbid the change outright.

Whether enrolling a Linux MOK by itself changes PCR 7 and triggers recovery: **not found**.

**Fast Startup and NTFS.** Confirmed: with Fast Startup, Windows hibernates its kernel session, leaving NTFS volumes in a hibernated state that Linux must not write to.\[19\]\[41\] Whether the kernel driver refuses such mounts is contested (see Corrections, belief 2). Gentoo's wiki (secondary) documents `ntfs-3g -o remove_hiberfile`, which discards the hibernated session, as a destructive last resort [S].\[42\] On a company PC, Fast Startup and power settings may be set by policy: **not found** for a specific Intune or GPO source in this run.

**Shared data partitions and file systems.** A new kernel `ntfs` driver merged for Linux 7.1 (secondary reports [S]), enabled through the `NTFS_FS` option; `ntfs3` remains.\[33\]\[43\]\[44\] One secondary source (The Register) speculates that ntfs3's "days are now numbered"; that is opinion, not an announcement.\[45\] The exFAT properties in belief 4 were **not found** in a primary source. ext4, Btrfs or LUKS volumes are not readable by Windows without third-party drivers (ArchWiki, secondary [S]: "Windows cannot read filesystems such as ext4 by default").\[18\]

**Clocks.** Confirmed from secondary sources. Windows treats the RTC as local time; Linux as UTC.\[46\]\[47\]
- Fix on Windows (preferred by most guides): set `HKLM\SYSTEM\CurrentControlSet\Control\TimeZoneInformation\RealTimeIsUniversal` = 1.\[5\]\[48\]
- Fix on Linux: `timedatectl set-local-rtc 1`, which systemd warns about at DST changes (secondary).\[49\]
- Apply one fix, not both (WindowsForum, secondary [S]).\[5\]
- Company PC: Windows time is usually domain-synced. Whether the registry change is allowed or overwritten by policy: **not found**.

**Immutable Linux desktop (Bazzite/Fedora Atomic), what differs:**
- **Secure Boot:** Bazzite is signed with the Universal Blue key, which must be enrolled as a MOK [S]. Post-install command: `ujust enroll-secure-boot-key`, then confirm in MokManager [S].\[9\]\[50\] A secondary source warns a firmware update can re-enable or reset Secure Boot, requiring re-enrolment.\[51\]
- **Rollback:** "You can return to a previous system version using Bazzite Updater, the boot menu, or command-line rollback tools" [S].\[7\] This gives an extra recovery path that mutable Fedora/Ubuntu/Debian/Arch lack by default.
- **GRUB and Windows:** on the same drive, Bazzite's older guide uses `ujust regenerate-grub` to add Windows (GitHub docs, [S]). On separate drives, use the firmware menu [S].\[8\]\[39\]
- **Boot mode:** "Bazzite requires UEFI boot and GPT-partitioned installation drives" [S].\[7\]

**TPM and LUKS on Linux, Bluetooth pairing keys shared across both systems, recovering a broken Linux boot (chroot, shim reinstall):** **not covered** in run A (no sources opened); listed in section 9.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Separate disk + own ESP | Recommended | Recommended (Bazzite docs) | Your choice | Usually not allowed: dual boot of a managed PC needs IT approval (not found as a written policy source) |
| Secure Boot 2023 certificates | Delivered by Windows Update / OEM firmware | Needs UEFI CA 2023 in db for future shims (secondary) | Check Windows Security app status | IT-managed via Intune/GPO/registry (Microsoft lists these methods) |
| BitLocker before boot changes | Save key, suspend | n/a (LUKS not covered) | Key in Microsoft account (secondary) | Key in Entra ID/AD; ask IT |
| Fast Startup | Turn off on dual-boot PCs | Don't write to hibernated NTFS | Your choice | May be policy-set (not found) |
| Clock | `RealTimeIsUniversal`=1 | or `timedatectl set-local-rtc 1` | Either, once | Domain time; not found |

### Q2. WSL and virtual machines

**WSL today.** WSL has been open source since May 2025: WSL 2.6.0 (June 2025) was the "First open source release of WSL" [S, GitHub release page].\[52\]\[53\] The version line moved to 3.x in September 2026 (secondary).\[54\] The latest stable release is 3.0.5. The microsoft/WSL GitHub release page marks it "Latest" ("OneBlue released this 03 Nov"); trackers give 29 October 2026, probably the tag date. 3.0.3, which Wikipedia lists, is an older stable release (7 October 2026). 3.1.0 is a pre-release dated 11 December 2026 with Linux kernel 6.18.64.1, WSL containers (`wslc`) improvements, a "Keep WSL VM alive" setting and Arbitrary Code Guard for the service (igorslab, winaero; secondary [S]).\[34\]\[55\] The igorslab article says "the new WSL 3.1.0 package version does not introduce a completely new WSL3 architecture" [S]:\[34\] "WSL 3" is a version number, not a new design.

**File speed.** Confirmed (belief 7). Microsoft: "We recommend against working across operating systems with your files, unless you have a specific reason for doing so" [S].\[26\] A Microsoft dev-environment page [S] calls storing projects on `/mnt/c` while running npm, cargo or make "The most common performance mistake".\[56\] Microsoft's own pages give no benchmark figure; a cross-OS speed number was **not found**. Microsoft announced in March 2026 that it is working on faster Linux–Windows file performance (Windows Latest, secondary [S]);\[27\] treat it as a promise until release notes show it.

**Networking.** NAT is the default. Mirrored mode (`networkingMode=mirrored` in `%USERPROFILE%\.wslconfig`, Windows 11 22H2+) mirrors Windows interfaces into Linux.\[35\]\[56\] Microsoft lists "Connect to Windows servers from within Linux using the localhost address" and "Improved networking compatibility for VPNs", but "IPv6 localhost address::1 is not supported" [S].\[35\] Microsoft's pages disagree on its status: the networking page says "we recommend trying the new Mirrored networking mode", while the troubleshooting page calls it "currently an experimental setting" [S].\[35\]\[57\] The troubleshooting page also warns that Global Secure Access client setups may need `dnsTunneling=false` or NAT mode [S].\[57\] That matters for company PCs using Entra Global Secure Access.

**USB.** "Support for connecting USB devices is not natively available in WSL" [S]. Use usbipd-win:\[36\]
1. Install on Windows: `winget install --interactive --exact dorssel.usbipd-win` [S].\[36\]
2. Bind as administrator: `usbipd bind --busid <id>`.\[58\]
3. Attach: `usbipd attach --wsl --busid <id>`. The usbipd-win README says attach "does not require administrator privileges" [S].\[59\]

The Microsoft page assumes usbipd-win 5.0.0 or later [S].\[36\] The current usbipd-win version is **not found**. On a company PC, the install and the firewall rule it adds ("A firewall rule called usbipd to allow all local subnets to connect to the service" [S]) need IT approval.\[36\]

**Graphics.** WSLg runs Linux GUI apps. GPU acceleration through Mesa's d3d12 driver is described only on ArchWiki (secondary [S]); a Microsoft primary page on GPU support was **not opened**.\[58\]

**What WSL can't do (sourced):**
- Native USB: needs usbipd-win.
- IPv6 localhost in mirrored mode.\[35\]
- WSL 2 cross-OS file speed matching WSL 1.\[25\]
- The Defender plug-in works only on x64, not multi-session Windows, and not with custom kernels: Microsoft "does not guarantee visibility within WSL when you're running a custom kernel and custom kernel command line" [O].\[30\]

**How a company controls and watches WSL.**
- **Control:** Intune's settings catalog exposes WSL policies. The MDE page links to "Microsoft Intune wsl settings" and recommends blocking custom kernels with them [O].\[30\] Secondary summaries name Allow WSL, Allow WSL1, Allow the Inbox version, custom kernel, disk mount, debug shell and networking/firewall settings [S].\[29\]\[60\] The Intune WSL page itself was **not opened**.
- **Watch:** the Defender for Endpoint plug-in for WSL (requires Plan 2, WSL ≥ 2.0.7.0, or 2.9.12 for WSL containers; installer 2.26.921.1 [O]):\[30\]
  - It onboards WSL instances as separate Linux devices tagged WSL2 [O].\[30\]
  - It can take "up to 30 minutes for a WSL2 instance to onboard itself" [O], so short-lived instances may never appear.\[30\]
  - It gives event visibility only: "antimalware, threat and vulnerability management, and response commands are not available for the WSL logical device" [O].\[30\]
  - Microsoft's own blog described un-monitored WSL as "a blind spot for security teams" [S].\[28\]
- Home PC: none of this applies, and WSL needs no special licence. Company PC: expect Allow WSL1 = disabled, custom kernels blocked, and the plug-in deployed.\[60\]\[61\] Without Plan 2 there is no visibility inside WSL.

**Docker Desktop and replacements.** Docker Desktop is free for "Small businesses (fewer than 250 employees AND less than $10 million in annual revenue)", personal use, education and non-commercial open source.\[10\] It needs a paid Pro, Team or Business subscription for "Professional use in larger organizations" and for "Government entities" [O].\[11\] The brief's 20–100-user company qualifies as free only if revenue is also under US$10M.\[62\] Docker Engine's licensing is unchanged: "The licensing and distribution terms for Docker and Moby open-source projects, such as Docker Engine, aren't changing" [O].\[11\] So on Linux, or inside a WSL distro, Docker Engine installed from distro or Docker repositories is not subject to the Desktop subscription; the docs say this only in the Moby/Engine note.\[63\]\[64\] Secondary sources report the Docker Subscription Service Agreement was last updated 26 August 2026 [S].\[63\]\[65\] Podman Desktop and Rancher Desktop versions and licences: **not found** in this run. WSL's own container tooling (`wslc`) is pre-release (secondary).\[55\]\[66\]

**Windows in a VM on Linux.** Windows 11 needs UEFI with Secure Boot and TPM 2.0. On KVM, OVMF provides Secure Boot firmware and swtpm emulates the TPM (Gentoo wiki: "UEFI firmware (OVMF) is required" and "TPM 2.0 device is required" [S]; Fedora Magazine: `sudo dnf install @virtualization swtpm edk2-ovmf` [S]; both secondary).\[67\]\[68\]\[69\] On Debian/Ubuntu the equivalent packages are `ovmf swtpm swtpm-tools virt-manager` (secondary).\[12\]\[70\] Windows licensing for a VM (whether a home Windows 11 Pro licence covers a VM, or whether a company needs VDA/E3 rights): **not found**; run B or a licensing source must answer it. Immutable desktops: running libvirt on Bazzite/Silverblue needs a layered package or a variant image. **Not found** in a primary source this run.

**Choosing.**
- Use WSL 2 when the work is Linux command-line tooling on a Windows-managed PC: the company keeps its Windows controls, and visibility needs the plug-in.
- Use a Windows VM on Linux when a Linux person needs occasional Windows apps.
- Use dual boot when you need full GPU or hardware access on both sides (gaming, anti-cheat that requires Secure Boot) on a PC you administer.
- On a company PC, dual boot is the option IT is least likely to allow because it bypasses Windows controls. A written policy source for that was **not found**.

**AI assistants and coding agents (rule 7).** What holds for all of them: an agent running inside WSL (Claude Code, Codex CLI, Gemini CLI, Copilot CLI, Cursor's remote-WSL mode, or a local model's tooling) inherits the WSL file-speed rule; keep the repository on the file system of the agent's shell. Per-vendor differences were **not researched** in run A.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| WSL 2 | Built in; `wsl --install` | n/a (equal: native) | Free, your choice | Governed by Intune WSL settings; may be disabled |
| Project location | NTFS for Windows tools | ext4 inside WSL for Linux tools | Same | Same |
| Networking | NAT default; mirrored optional | n/a | Mirrored helps VPN/localhost | Global Secure Access may need NAT or dnsTunneling off |
| USB | usbipd-win | Native | Install yourself | Needs IT approval (service + firewall rule) |
| Security visibility | MDE on host | MDE plug-in shows WSL as Linux device | n/a | Plan 2 needed; no AV/response inside WSL |
| Docker | Docker Desktop (licence rules) | Docker Engine (open source) | Free (personal) | Paid if ≥250 staff or ≥US$10M revenue, or government |
| Windows VM | Hyper-V (not covered) | KVM + OVMF + swtpm | Licence: not found | Licence: not found |

### Q3. Sharing between PCs

**SMB.** Corrected (belief 11). Windows 11 24H2 and Windows Server 2025 require signing on "all outbound and inbound SMB connections" by default. Previously that applied only to SYSVOL/NETLOGON and domain controllers [S]. Windows 11 Pro "no longer permits SMB client guest connections or guest fallback" [S].\[31\] Microsoft's troubleshooting page warns: "Don't disable SMB protocol versions or SMB signing to work around these connection failures. Instead, enable SMB signing on the remote server" [S].\[32\] Consequences:
- A Linux PC sharing through Samba must use real accounts and allow signing.
- A Linux client reaching a Windows 11 24H2 share must sign. The Linux `cifs` client's signing behaviour was **not sourced** in this run.
- Edition differences come from Microsoft's "Control SMB signing behavior" page (Polish edition opened by the enricher, ms.date 13 Aug 2025; re-copy the English wording). It says Windows 11 24H2 Enterprise, Pro and Education require signing on outbound and inbound SMB, Windows Server 2025 requires outbound signing only, and 24H2 **Home** requires neither.
- Windows 11 does not install SMBv1: "Windows doesn't install SMBv1 in any edition of Windows 11" [S].\[32\]
- Samba's current release is 4.25.4 (17 December 2026), alongside 4.24.11 and 4.23.15 security releases [S].\[37\] Samba 4.25.1 was "the first stable release of the Samba 4.25 release series" (23 October 2026) [S, by subagent].\[71\]

**NFS and SSH/SFTP between the systems; sync tools; name and permission mismatches (case sensitivity, reserved names, ACL vs POSIX mode bits):** only one sourced fact. Microsoft notes "Windows is case-insensitive and Linux is case-sensitive" [S, WSL file systems].\[26\] The rest: **not covered**.

**Clipboard, screen and keyboard sharing.**
- **Deskflow** (open-source successor to Synergy/Barrier): v1.27.0 (1 October 2026). "Wayland support is available in Deskflow v1.17 and above" [S, github.com/deskflow/deskflow/releases/tag/v1.17.0].\[72\]\[73\] v1.27.0 adds "Clipboard support for Wayland (input capture and remote desktop portals)" [S].\[74\] Wayland needs the RemoteDesktop/InputCapture portals from the compositor (subagent summary of discussion #7499).\[75\]
- **Input Leap:** "This repository was archived by the owner on Jul 26, 2026." [S].\[76\] Do not recommend it.
- **KDE Connect:** "KDE Connect for Windows is available on the Microsoft Store or as an offline installer" [S, kdeconnect.kde.org/download.html].\[77\] The current Windows version (26.08.2 per a third-party listing) is unverified.\[78\]
- **GSConnect** (GNOME): Windows client status **not found**.

**Remote desktop each way.**
- **Into Linux (Wayland):** GNOME Remote Desktop and KDE KRdp are both RDP servers. KRdp has been part of Plasma since 6.1 and shares only a running session.\[13\]\[79\]\[80\] A KDE Discuss answer (community) says "KDE does not yet support true headless multi-user RDP sessions on Wayland" and "Plasma 6.8 removed the Plasma X11 session" [S].\[81\] GNOME added Remote Login at the login screen in GNOME 46 (secondary [S]).\[79\] Packages: `krdp` on Fedora/Debian/Arch (secondary).\[82\] Primary GNOME and KDE documentation was **not opened**.
- **Into Windows:** Windows RDP host and edition requirements (Home vs Pro): **not found** in a source opened this run.
- **Cross-platform:** RustDesk 1.5.5 (8 December 2026, github.com/rustdesk/rustdesk/releases/latest [S]).\[83\] Client and Server OSS are AGPL; "Server Pro is commercial, proprietary self-hosted server software" [S, by subagent].\[84\] Vendor prices (self-hosted, billed annually): Individual US$11.88/month for 1 user and 20 devices; Basic US$23.88/month for 10 users and 100 devices with OIDC/LDAP [S, vendor].\[85\]\[86\] A secondary source reports RustDesk's Wayland support as experimental since 1.2.0 [S].\[82\]
- **Company PC:** remote-access tools are typically allow-listed by IT. AGPL obligations apply if a company modifies and serves RustDesk. A specific policy source was **not found**.

**Printers and scanners.** Microsoft is moving Windows to its inbox IPP class driver [O, by subagent]:
- From 15 January 2026, "no new printer drivers will be published to Windows Update".\[16\]
- From 1 July 2026, "Printer driver ranking order modified to always prefer Windows IPP inbox class driver".\[16\]
- From 1 July 2027, "third-party printer driver updates will no longer be allowed" except security fixes.\[16\]
- "Windows will continue to allow vendor-supplied printer drivers to be installed via separate installation packages."\[16\]

Practical effect: buy printers that support driverless IPP (Mopria/IPP Everywhere), which both systems can use without vendor drivers. The CUPS/IPP Everywhere primary page on the Linux side was **not found** in this run. Windows Protected Print Mode (opt-in, Windows 11 24H2) is documented only via a secondary quote.\[87\] Scanners (eSCL/WSD, SANE): **not covered**.

**Passwords and passkeys on both.** KeePassXC has supported passkeys since 2.7.7.\[88\] Its docs (via a mirror) say "Passkeys are only supported with the use of the KeePassXC Browser Extension and a properly connected database" [S, mirror].\[89\] The extension exists "for Mozilla Firefox and Google Chrome / Chromium / Vivaldi" [S].\[90\] Native passkey support in Chrome and Firefox on Linux, and passkeys in the Bitwarden and 1Password Linux apps: **not found** in this run. This is the largest gap in Q3.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| SMB signing | Required by default (24H2 Pro/Ent/Edu) | Samba/cifs must sign | Home edition: not required (Microsoft "Control SMB signing behavior") | Required; don't disable (Microsoft) |
| Guest shares | Blocked on Pro | Avoid guest in Samba | Set up accounts | Blocked |
| Keyboard/mouse sharing | Deskflow | Deskflow (Wayland since 1.17, portals needed) | Free | Needs approval (not found) |
| Phone/clipboard bridge | KDE Connect (Store) | KDE Connect / GSConnect | Free | Not found |
| Remote desktop into it | RDP host (edition rules not found) | GNOME RD / KRdp (RDP) | Free | Allow-listed tools only (not found) |
| RustDesk | Client AGPL | Client AGPL | Free OSS server | Server Pro paid (vendor) |
| Printing | IPP inbox class driver preferred | Driverless IPP (CUPS not sourced) | Buy IPP-capable printers | Same; vendor driver updates end 1 Jul 2027 |
| Passkeys | Not found | KeePassXC + browser extension | Same | Not found |

### Q4. Linux PCs in a Microsoft company
Deferred to run B

### Q5. Doing the job on Linux
Deferred to run B

### Q6. One set of habits for both
Deferred to run B

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
|---|---|---|---|---|---|---|---|
| WSL | Linux on Windows | 3.0.5 stable (GitHub "Latest"); 3.1.0 pre-release | 3 Nov 2026 on GitHub (trackers: 29 Oct 2026); 11 Dec 2026 | `wsl --install`, `wsl --update` | n/a | MIT (open-source release per Phoronix, secondary); free | microsoft/WSL GitHub release page (tag 3.0.5), igorslab (secondary); MDE page [O] for commands |
| usbipd-win | USB to WSL | Not found (docs assume ≥5.0.0) | Not found | `winget install --interactive --exact dorssel.usbipd-win` | n/a (Linux side uses `usbip` tools) | Licence not verified; free | learn.microsoft.com/windows/wsl/connect-usb [S]\[36\] |
| MDE plug-in for WSL | EDR visibility in WSL | 2.26.921.1 | Not found | MSI from Defender portal, or Intune\[30\] | n/a | Needs Defender for Endpoint Plan 2 (paid)\[30\] | mde-plugin-wsl [O] |
| Docker Desktop | Containers GUI/VM | Not found | Not found | Installer | Installer | Proprietary (DSSA); free only <250 staff AND <US$10M, personal, education, non-commercial OSS\[10\] | docs.docker.com [O]\[11\] |
| Docker Engine | Containers | Not found | Not found | Inside WSL distro | Distro/Docker repo | Open source (terms "aren't changing"); free | docs.docker.com [O]\[11\] |
| virt-manager + OVMF + swtpm | Windows 11 VM on Linux | Not found | Not found | n/a | Fedora: `sudo dnf install @virtualization swtpm edk2-ovmf` | Open source; free | Fedora Magazine (secondary) [S]\[69\] |
| Samba | SMB server/client | 4.25.4 | 17 Dec 2026 | n/a (Windows has SMB built in) | distro package | GPL; free\[37\] | samba.org [S] |
| RustDesk | Remote desktop | 1.5.5 | 8 Dec 2026\[83\] | Installer | Package/Flatpak (not verified) | AGPL client and OSS server, free; Server Pro paid\[84\]\[91\] | GitHub, rustdesk.com [S] |
| Deskflow | Keyboard/mouse/clipboard sharing | 1.27.0 | 1 Oct 2026\[73\] | Installer | Package/Flatpak (not verified) | Licence not verified; free | GitHub [S] |
| KDE Connect | Phone, clipboard, files | Not verified (26.08.2 third-party)\[78\] | Not found | Microsoft Store\[77\] | distro package | GPL (version not confirmed); free | kdeconnect.kde.org [S] |
| KRdp | RDP server for Plasma (Wayland) | Ships with Plasma ≥6.1 | Not found | n/a | `sudo dnf install krdp` / `sudo apt install krdp` | Open source; free | linux.how2shout.com (secondary) [S]\[82\] |
| Bazzite `ujust` | Secure Boot key, GRUB | n/a | n/a | n/a | `ujust enroll-secure-boot-key`; `ujust regenerate-grub` | Licence not verified; free | docs.bazzite.gg [S]\[39\]\[50\] |
| BitLocker suspend | Avoid recovery during boot changes | n/a | n/a | `Suspend-BitLocker` / `manage-bde` with reboot count | n/a | Built in (Home device encryption not covered) | recovery-overview [O]\[3\] |

## 6. Changing in the next 12 months (to 27 December 2027)

- **1 July 2027 (about 6 months):** Windows will no longer allow third-party printer driver updates except security fixes [O, by subagent].\[16\] Inventory printers that lack driverless IPP.
- **12 October 2027 (under 12 months, flagged):** Windows 11 25H2 Home and Pro end of updates (secondary lifecycle summaries; the Home/Pro lifecycle page was not opened). Windows 11 24H2 Enterprise/Education also ends 12 October 2027 (secondary). 25H2 Enterprise/Education runs to 10 October 2028 (lifecycle page [S]).\[92\]\[93\]\[94\]
- **Already passed in 2026, still acting:** the 2011 Secure Boot certificates expired (24 June, 27 June and 19 October 2026) [O]. Microsoft has announced **no date** for revoking Windows Production PCA 2011 in the DBX (secondary).\[1\]\[2\] When it comes, old Windows boot media and unpatched boot managers stop booting; Linux shims signed only with UEFI CA 2023 need that certificate in db (secondary).\[1\]
- **Windows 11 24H2 Home/Pro** reached end of updates on 13 October 2026, and **23H2 Enterprise/Education** on 10 November 2026 (lifecycle page [S]: "Version 23H2 | 10/31/2023 8:00:00 AM | 11/11/2026 6:59:59 AM").\[92\]\[93\]\[95\] Any dual-boot PC still on these versions gets no SMB, BitLocker or Secure Boot fixes.
- **WSL 3.1.0** is a pre-release (11 December 2026); a stable 3.1 is likely but no date was found. Microsoft's announced work on faster cross-OS file performance and enterprise controls is a 2026 roadmap item, not yet confirmed shipped (secondary).\[27\]\[34\]
- **Linux NTFS:** the new `ntfs` driver (Linux 7.1) may displace `ntfs3`; that is speculation in secondary press, not an announced removal.\[45\]
- **KDE Plasma:** the X11 session was removed in Plasma 6.8 (community source), so xrdp-style separate X11 sessions are gone on Plasma; KRdp shares only the live session.\[81\]\[96\]

## 7. Common mistakes (run A subjects)

Per-vendor evidence of which AI assistant makes which mistake was **not found**. These are documented pitfalls an assistant or a person commonly gets wrong.

1. **"Put Linux on its own disk and Secure Boot/BitLocker can't be affected."** Wrong: the firmware, its db/DBX and the TPM are shared (KB5062710 [O]; recovery overview [O]).\[2\]\[3\]
2. **"Disable Secure Boot to install Linux, then forget it."** On Bazzite the documented path is MOK enrolment and re-enabling Secure Boot [S].\[8\]\[51\] Turning Secure Boot off or on changes measurements that BitLocker checks: Microsoft Q&A cites E_FVE_SECUREBOOT_DISABLED and E_FVE_SECUREBOOT_CHANGED [S].\[97\]
3. **Not saving or suspending BitLocker before resizing partitions.** "Changes to the NTFS partition table on the disk" and "Changes to the boot manager" are listed recovery triggers [O].\[3\]
4. **Force-mounting a hibernated NTFS volume read-write** with `-o force` or `remove_hiberfile`. This discards or corrupts the hibernated Windows session (Gentoo wiki, secondary [S]).\[19\]\[42\]
5. **Applying both clock fixes**, which makes the offset return in the other direction (secondary [S]).\[5\]
6. **Keeping a WSL project on `/mnt/c`** and blaming WSL for slow builds [S].\[26\]\[56\]
7. **Telling users to enable mirrored networking on a company PC without checking** Global Secure Access/VPN guidance [S].\[57\]
8. **Claiming Defender "covers" WSL.** The plug-in gives events only, needs Plan 2, and doesn't work on ARM64 [O]: "The plug-in is not supported on machines with an ARM64 processor."\[30\]
9. **Fixing SMB failures by disabling signing or enabling guest logons.** Microsoft says not to [S]. Fix the server: enable signing and use accounts.\[32\]
10. **Assuming Docker Desktop is free at work** because the company is under 250 staff, ignoring the US$10M revenue test and the government rule [O].\[10\]\[11\]\[98\]
11. **Recommending Input Leap**, which was archived in July 2026 [S].\[76\]
12. **Joining Linux to Entra ID:** deferred to run B.

## 8. Sources and licenses

Licences were **not verified page-by-page** in this run; entries marked "not verified" must be checked before code is adapted. Brief quotation with attribution and paraphrase are the conservative defaults for an Apache-2.0 repository; adapt code only where the licence is verified as permissive.

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| Microsoft Learn (WSL, BitLocker, SMB, Defender, lifecycle, print) | Not verified in this run | Brief, yes | Yes | Only after checking the MicrosoftDocs repo licence | "Microsoft Learn, <page title>, <URL>, read <date>" |
| Microsoft Support KB5062710 | Not verified (Microsoft Terms of Use) | Brief, yes | Yes | No code | "Microsoft Support KB5062710" + URL |
| Docker Docs / DSSA | Not verified | Brief, yes | Yes | No | "Docker Docs, Docker Desktop license agreement" + URL |
| samba.org | Site licence not verified (Samba software is GPL) | Brief, yes | Yes | No (GPL code can't be relicensed under Apache-2.0) | "samba.org" + URL |
| Bazzite docs | Not verified | Brief, yes | Yes | Not verified | "Bazzite documentation" + URL |
| ArchWiki, Gentoo wiki | Not verified | Brief, yes | Yes | Not verified | Wiki name + page URL (secondary) |
| GitHub project pages (RustDesk AGPL, Deskflow, Input Leap, usbipd-win, WSL) | Per project; RustDesk AGPL-3.0 (vendor blog) | Brief, yes | Yes | Not for AGPL/GPL code; permissive only with notice | Project name + release URL |
| KDE Discuss, Universal Blue forum | Not verified | Brief, labelled community | Yes | No | Forum + thread URL (secondary) |
| Secondary press and trackers (Phoronix, The Register, Linuxiac, igorslab, winaero, Windows Latest, WindowsForum, certguard.app, releasealert.dev) | Assumed all rights reserved (not verified) | Very brief, yes | Yes | No | Publication + URL, labelled secondary |

## 9. Not found, contested, not covered

**Contested**
- Whether the in-kernel NTFS driver refuses read-write mounts of hibernated volumes: ArchWiki says no safeguard; secondary guides say it refuses.
- WSL mirrored networking: "recommend trying" (networking page) vs "experimental" (troubleshooting page), both Microsoft.
- Windows Server 2025 SMB signing scope. The SMB hardening page says "all outbound and inbound" connections. Microsoft's "Control SMB signing behavior" page (Polish edition, translated) says Server 2025 "requires outbound SMB signing only".
- Boot-order changes as a BitLocker trigger: TPM 1.2 only (recovery overview) vs general (FAQ).

**Not found**
- Primary source for exFAT lacking a journal and POSIX permissions (belief 4).
- Primary source that games and program folders belong on a Linux file system (belief 3, second half).
- Microsoft or systemd primary page for the RTC convention (belief 6, secondary only).
- Measured evidence that companies block WSL (belief 8, second half).
- Evidence that SMB is "the usual" method (belief 11, first half).
- Current versions of usbipd-win, Docker Desktop, Podman Desktop, Rancher Desktop, KeePassXC, KDE Connect (verified), GNOME Remote Desktop, KRdp.
- Licences of Podman Desktop and Rancher Desktop.
- Windows licensing for VMs.
- Windows RDP host edition rules.
- Linux `cifs` client signing defaults.
- CUPS/IPP Everywhere primary documentation.
- Windows Protected Print Mode primary page.
- Native passkeys in Chrome/Firefox on Linux; Bitwarden and 1Password Linux passkeys.
- GSConnect Windows status.
- Whether MOK enrolment changes PCR 7.
- Whether company policy overrides `RealTimeIsUniversal` or Fast Startup.

**Not covered in run A**
- Bluetooth pairing keys shared across dual boot.
- TPM-bound LUKS and LUKS recovery.
- Recovering a broken Linux boot.
- Hyper-V VMs.
- NFS, SSH/SFTP and sync tools.
- Filename and permission mapping beyond case sensitivity.
- Scanners.
- Per-AI-vendor differences.
- Studies (none found relevant to run A; no measured effect sizes reported).

**Re-check list (rule 10):** every [S] quote above was taken from search-result text of the named page, not from the opened page, and must be opened and re-copied before it counts.

### Run B: still to do

- **Question 4.** Linux PCs in a Microsoft company: joining Active Directory or Entra ID, single sign-on, Kerberos, Intune and compliance, disk encryption with recovery keys, security agents, VPNs, certificates, Wi-Fi with 802.1X, and what an insurer or auditor asks. What's supported by the vendor, what works without support, and what doesn't work.
- **Question 5.** Doing the job on Linux: Microsoft 365 in the browser, the desktop apps people miss, document fidelity with LibreOffice and others, Teams calls and screen sharing on Wayland, ERP and CAD clients, running a Windows program with Wine or by remote app, and published accounts of organizations that moved some desks to Linux or moved back, with figures.
- **Question 6.** One set of habits for both: package managers (winget, Flatpak, Homebrew, dnf, apt), shells (PowerShell on both, Bash, Git Bash), dotfiles and settings that follow a person, developer environments without administrator rights (Dev Containers, Distrobox, mise, uv), keeping personal and company accounts and data apart on one PC, and backups that cover both systems.
- **Deferred beliefs:**
  - 9. Intune manages Ubuntu and Red Hat desktops in part: it checks compliance and sets little.
  - 10. Teams, Outlook and Office on Linux are the web versions, and OneDrive has no Microsoft client there.
  - 12. Drives, webcams, docks and fingerprint readers bought for Windows are the commonest cause of a Linux trial failing.
- **Deferred mistakes:** common mistakes about joining Linux to Entra ID.

## Sources

1. [Microsoft's Secure Boot CA Expires Today. Nothing Breaks, and That's the Problem.](https://www.certguard.app/blog/secure-boot-pca-2011-expiry-nothing-breaks)
2. [Windows Secure Boot certificate expiration and CA updates | Microsoft Support](https://support.microsoft.com/en-us/servicing/os/secure-boot/2025/06/windows-secure-boot-certificate-expiration-and-ca-updates)
3. [BitLocker recovery overview](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/recovery-overview)
4. [BitLocker Recovery Key: Where to Find It After a BIOS Change - Tier1Settings](https://tier1settings.com/find-bitlocker-recovery-key-after-bios-change/)
5. [How to Fix the Wrong Time in Windows 10 and 11 After Dual-Booting Linux](https://windowsforum.com/tutorials/how-to-fix-the-wrong-time-in-windows-10-and-11-after-dual-booting-linux.450358/)
6. [The hardware RTC vs the system clock and hwclock: the two clocks in every machine - Big Iron](https://www.bigiron.cc/guides/the-hardware-rtc-vs-the-system-clock-and-hwclock)
7. [Frequently Asked Questions](https://docs.bazzite.gg/General/FAQ/)
8. [Bazzite Installation Guide](https://docs.bazzite.gg/General/Installation_Guide/install-guide/)
9. [Secure Boot Guide](https://docs.bazzite.gg/General/Installation_Guide/secure_boot/)
10. [Docker License Management for Enterprise](https://www.usu.com/en/blog/quick-guide-to-docker-licensing)
11. [Docker Desktop license agreement](https://docs.docker.com/subscription/desktop-license/)
12. [How to Install Windows 11 Using virt-manager (TPM 2.0 & Secure Boot)](https://virt-viewer.com/guides/install-windows-11-in-virt-manager/)
13. [KDE remote desktop: KRdp setup and limits](https://deviceview.ai/guides/kde-plasma-wayland-remote-desktop)
14. [Remote Desktop on Wayland in 2025: What Changed for Linux Support Engineers](https://stackademic.com/blog/remote-desktop-on-wayland-in-2025-what-changed-for-linux-support-engineers)
15. [Windows Protected Print (WPP) Mode and the end of third-party printer drivers](https://www.myq-solution.com/windows-protected-print-mode)
16. Microsoft Learn
17. [Dual Boot Preliminary Setup and Post-Setup Guide - Bazzite - Universal Blue](https://universal-blue.discourse.group/t/dual-boot-preliminary-setup-and-post-setup-guide/2743)
18. [Dual boot with Windows - ArchWiki](https://wiki.archlinux.org/title/Dual_boot_with_Windows)
19. [How to Access Windows NTFS Drives From Linux (November 2026)?](https://eglug.org/how-to-access-windows-ntfs-drives-from-linux-reliably/)
20. [GitHub - go-filesystems/exfat · GitHub](https://github.com/go-filesystems/exfat)
21. [BitLocker FAQ](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/faq)
22. [Patch Tuesday: BitLocker Recovery from Secure Boot Changes](https://windowsforum.com/news/april-2026-patch-tuesday-bitlocker-recovery-triggered-by-secure-boot-changes.413554/)
23. [Secure Boot Certificate Rotation: Guide for Windows Admins](https://windowsforum.com/news/secure-boot-certificate-rotation-microsoft-troubleshooting-guide-for-windows-admins.406850/)
24. [Fix Wrong Time By 5 Hours In Windows Ubuntu Dual Boot](https://networkustad.co.uk/fix-wrong-time-dual-boot-windows-ubuntu/)
25. [Comparing WSL Versions](https://learn.microsoft.com/en-us/windows/wsl/compare-versions)
26. [Working across Windows and Linux file systems](https://learn.microsoft.com/en-us/windows/wsl/filesystems)
27. [Microsoft to upgrade Windows Subsystem for Linux (WSL) with faster file access, better networking and easier setup](https://www.windowslatest.com/2026/03/31/microsoft-to-upgrade-windows-subsystem-for-linux-wsl-with-faster-file-access-better-networking-and-easier-setup/)
28. [New enterprise-grade security controls for the Windows Subsystem for Linux - Windows Command Line](https://devblogs.microsoft.com/commandline/new-enterprise-grade-security-controls-for-the-windows-subsystem-for-linux/)
29. [How to Control and Harden WSL 2 on Managed Windows Fleets with Group Policy and Intune](https://thebackroomtech.com/control-harden-wsl-2-group-policy-intune/)
30. [Microsoft Defender for Endpoint plug-in for Windows Subsystem for Linux (WSL) - Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/mde-plugin-wsl)
31. [SMB security hardening in Windows Server and Windows Client](https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-security-hardening)
32. [Detect, enable, and disable SMBv1, SMBv2, and SMBv3 in Windows](https://learn.microsoft.com/en-us/windows-server/storage/file-server/troubleshoot/detect-enable-and-disable-smbv1-v2-v3)
33. [Linux Kernel 7.1 Merges New NTFS Driver With Full Write Support](https://linuxiac.com/linux-kernel-7-1-merges-new-ntfs-driver-with-full-write-support/)
34. [Microsoft WSL 3.1.0: Kernel, Azure Linux 4 and Containers](https://www.igorslab.de/en/microsoft-wsl-3-1-0-new-linux-kernel-azure-linux-4-advanced-container-management-windows/)
35. [learn.microsoft.com](https://learn.microsoft.com/en-us/windows/wsl/networking)
36. [Connect USB devices](https://learn.microsoft.com/en-us/windows/wsl/connect-usb)
37. [Samba - opening windows to a wider world](https://www.samba.org/samba/)
38. [SteamOS vs Bazzite on a Custom PC: Installation Guide (2026)](https://vgkami.com/steamos-vs-bazzite-on-a-custom-gaming-pc-which-install-path-fits-your-hardware/)
39. [docs.bazzite.gg/src/General/Installation\_Guide/legacy-install.md at main · ublue-os/docs.bazzite.gg · GitHub](https://github.com/ublue-os/docs.bazzite.gg/blob/main/src/General/Installation_Guide/legacy-install.md)
40. [BitLocker asking over and over for a recovery key - Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/5873763/bitlocker-asking-over-and-over-for-a-recovery-key)
41. [Mounting NTFS Drives in Linux: A Comprehensive Guide — linuxvox.com](https://linuxvox.com/blog/mount-ntfs-linux/)
42. [NTFS - Gentoo wiki](https://wiki.gentoo.org/wiki/NTFS/en)
43. [Linus Torvalds Blesses the "NTFS Resurrection" into Linux 7.1](https://pbxscience.com/linus-torvalds-blesses-the-ntfs-resurrection-into-linux-7-1/)
44. [Linux 7.1 finally features the improved NTFS driver!](https://officialaptivi.wordpress.com/2026/04/18/linux-7-1-finally-features-the-improved-ntfs-driver/)
45. [Linux 7.1 will have an optional new NTFS driver](https://www.theregister.com/software/2026/04/20/linux-71-will-have-an-optional-new-ntfs-driver/5226567)
46. [DEV Community](https://dev.to/hopsayer/fix-time-jumps-between-linux-and-windows-dual-boot-3omc)
47. [DEV Community](https://dev.to/igorgbr/why-does-the-system-clock-break-on-windows-linux-dual-boot-5c7n)
48. [GitHub - NSU-ACM-SC/Universal-Time-Fix-for-Dual-Boot-Linux-and-Windows: Guide to fixing time synchronization issues in Windows–Linux dual-boot systems using Windows Registry or Linux \`timedatectl\`. · GitHub](https://github.com/NSU-ACM-SC/Universal-Time-Fix-for-Dual-Boot-Linux-and-Windows)
49. [Fix How to Set RTC in Under 5 Minutes (Actually Works) - A Complete Step-by-Step Beginner's Guide to Properly Configuring Your Hardware Clock in UTC Mode Without the Dreaded 2-Hour Time Jump - Dre Dyson](https://dredyson.com/fix-how-to-set-rtc-in-under-5-minutes-actually-works-a-complete-step-by-step-beginners-guide-to-properly-configuring-your-hardware-clock-in-utc-mode-without-the-dreaded-2-hour-time-jump/)
50. [Secure Boot Configuration](https://deepwiki.com/bazzite-org/docs.bazzite.gg/4.4-secure-boot-configuration)
51. [How to Install SteamOS or Bazzite on a Custom PC (2026)](https://www.itechguides.com/steamos-vs-bazzite-on-a-custom-gaming-pc-which-to-install-and-how/)
52. [Microsoft Releases WSL 2.6 As The First Open-Source Release - Phoronix](https://www.phoronix.com/news/Microsoft-WSL-2.6-Open-Source)
53. [Release 2.6.0 · microsoft/WSL · GitHub](https://github.com/microsoft/WSL/releases/tag/2.6.0)
54. [microsoft/WSL on GitHub](https://releasealert.dev/github/microsoft/WSL)
55. [Microsoft Releases WSL 3.1.0 with Improved Linux Container Tools](https://winaero.com/microsoft-releases-wsl-3-1-0-with-improved-linux-container-tools/)
56. [WSL interop — Windows and Linux integration](https://learn.microsoft.com/en-us/windows/dev-environment/wsl-interop)
57. [Troubleshooting Windows Subsystem for Linux](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting)
58. [Install Arch Linux on WSL - ArchWiki](https://wiki.archlinux.org/title/Install_Arch_Linux_on_WSL)
59. [GitHub - dorssel/usbipd-win: Windows software for sharing locally connected USB devices to other machines, including Hyper-V guests and WSL 2. · GitHub](https://github.com/dorssel/usbipd-win)
60. [WSL Security Guide: Intune, Defender and Hardening](https://nhimg.org/wsl-security-guide)
61. [Enterprise Features](https://deepwiki.com/MicrosoftDocs/WSL/6-enterprise-features)
62. [Docker Pricing 2026: Is Docker Desktop Free for Your Team?](https://devshot.co/blog/docker-pricing)
63. [Docker licensing](https://wiki.licenseware.io/wiki/docker-licensing/)
64. [Docker (software)](<https://en.wikipedia.org/wiki/Docker_(software)>)
65. [Docker Desktop license 2026: who pays, and free options](https://runkiri.com/blog/posts/docker-desktop-license-2026/)
66. [WSL 3.1.0 Pre-Release: wslc Events, ACG and DNS Fixes · Mango Developer](https://mangodeveloper.com/articles/wsl-3-1-0-pre-release-wslc-events-acg-dns-fixes)
67. [Enable TPM 2.0 on KVM and Install Windows 11 \[Guide\]](https://computingforgeeks.com/enable-tpm-on-kvm-and-install-windows/)
68. [QEMU/Guest/Windows 11 - Gentoo wiki](https://wiki.gentoo.org/wiki/QEMU/Guest/Windows_11)
69. [Building and testing a Windows app without leaving Fedora - Fedora Magazine](https://fedoramagazine.org/building-and-testing-a-windows-app-without-leaving-fedora/)
70. [Install Windows 11 as Guest in Ubuntu using virt-manager](https://freedom251.com/install-windows-11-as-guest-in-ubuntu-using-virt-manager/)
71. [Samba - Latest News](https://www.samba.org/samba/latest_news.html)
72. [Release v1.17.0 · deskflow/deskflow · GitHub](https://github.com/deskflow/deskflow/releases/tag/v1.17.0)
73. [Release v1.27.0 · deskflow/deskflow · GitHub](https://github.com/deskflow/deskflow/releases/tag/v1.27.0)
74. [Releases · deskflow/deskflow · GitHub](https://github.com/deskflow/deskflow/releases)
75. [Wayland support: Known bugs · deskflow/deskflow · Discussion #7499 · GitHub](https://github.com/deskflow/deskflow/discussions/7499)
76. [Releases · input-leap/input-leap · GitHub](https://github.com/input-leap/input-leap/releases)
77. [Download](https://kdeconnect.kde.org/download.html)
78. [KDE.KDEConnect 26.08.2 download](http://wingetgui.com/apps/KDE-KDEConnect)
79. [Linux remote desktop: the main options compared](https://deviceview.ai/platforms/linux)
80. [KDE remote desktop in 2026: RDP, xrdp and VNC for Plasma](https://desk-plus.com/blog/en/kde-remote-desktop/)
81. [Remote desktop capabilities degraded after update to plasma 6.8.2 - Help - KDE Discuss](https://discuss.kde.org/t/remote-desktop-capabilities-degraded-after-update-to-plasma-6-8-2/52270)
82. [How to Remotely Access KDE Plasma Wayland - LinuxShout](https://linux.how2shout.com/how-to-remotely-access-kde-plasma-wayland/)
83. [Release 1.5.5 · rustdesk/rustdesk · GitHub](https://github.com/rustdesk/rustdesk/releases/latest)
84. [Why Self-Host Your Remote Desktop Software — RustDesk](https://rustdesk.com/blog/why-self-host-remote-desktop-software/)
85. [RustDesk Pricing - Self-Hosted Remote Desktop Server Plans — RustDesk](https://rustdesk.com/pricing/)
86. [RustDesk Pricing 2026: Server Pro Plans, Free vs Pro](https://rustdesk.cloudzyro.app/pricing.html)
87. [Mopria Alliance](https://en.wikipedia.org/wiki/Mopria_Alliance)
88. [KeePassXC Passkeys: Setup, Storage and Import Guide](https://www.ghacks.net/2024/03/11/keepassxc-adds-support-for-passkeys-improves-database-import-from-bitwarden-and-1password/)
89. [KeePassXC: docs/topics/Passkeys.adoc](https://fossies.org/linux/keepassxc/docs/topics/Passkeys.adoc)
90. [Documentation and FAQ](https://keepassxc.org/docs/)
91. [RustDesk Server Self Hosted: Docker, Ports and Key Setup](https://noded.cloud/blog/rustdesk-server-self-hosted)
92. [Windows 11 lifecycle for Home and Pro - Pureinfotech](https://pureinfotech.com/windows-11-lifecycle/)
93. [Windows 11 Enterprise and Education - Microsoft Lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/windows-11-enterprise-and-education)
94. [Windows 11 Version End Dates: 24H2, 25H2 and 26H2](https://smallbizitguide.com/windows-11-version-end-of-servicing-dates/)
95. [Windows 11 23H2 End of Support: Dates and Next Steps](https://www.acecloudhosting.com/blog/windows-11-23h2-end-of-support/)
96. [Linux Remote Desktop Software: 10 Picks Compared (2026)](https://www.rakibulinux.com/blogs/best-remote-desktop-software-linux-2026)
97. [Troubleshooting bitLocker recovery after restoring a Windows System Image - Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/6052821/troubleshooting-bitlocker-recovery-after-restoring)
98. [Docker Subscription Service Agreement](https://www.docker.com/legal/docker-subscription-service-agreement/?_gl=1*1pzscdi*_ga*MTg0ODQ2NDk1MS4xNzAxMjQyMDIx*_ga_XJWPQMJYHQ*MTcwMjA0Mjg0OC4yLjEuMTcwMjA0MzEyMC42MC4wLjA.)
