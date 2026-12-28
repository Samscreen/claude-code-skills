# Windows and Linux side by side

Read this to run Windows 11 and Linux together: both on one PC (dual boot), Linux inside Windows
(WSL), Windows in a virtual machine, or files, screens and printers shared between PCs. Linux PCs in
a company run on Microsoft's tools, joined to its accounts and management, aren't covered yet.

Code that runs on both is `windows-and-linux`'s; one system's upkeep, `linux`'s or
`windows-admin`'s; firewalls and VPNs, `networking-security`'s; domains,
`active-directory-security`'s; games, the `linux-gaming` skill's.

## Rules

1. **Back up both systems to another disk, and save the BitLocker recovery key off the PC, before
   touching partitions, firmware, Secure Boot or the boot order.** A lost key is lost data (fact
   `mwl-key`). Windows Home may be encrypted without anyone choosing it (fact `mwl-home`).
2. **Pick the smallest setup that does the job.** Linux command-line tools: WSL. A few Windows
   programs on a Linux PC: a virtual machine. Full use of the hardware by both: dual boot. On a
   company's PC, ask IT before any of them.
3. **Give each system its own disk, and choose between them in the firmware's boot menu.** That
   keeps an installer off the other's boot files. The firmware, Secure Boot keys and TPM stay
   shared.
4. **Suspend BitLocker before a change to firmware, keys or partitions, then resume it** (fact
   `mwl-suspend`).
5. **Add the 2023 Secure Boot certificates; never remove the 2011 ones** (fact `mwl-shim`).
6. **Turn Fast Startup off before Linux writes to a Windows disk,** and never force a mount. A
   company's policy can keep it on.
7. **Fix the clock on one side only.** With both fixes, it's wrong again.
8. **Share over SMB with a real account and signing,** never as a guest.

### Set up dual boot

We couldn't run the Windows commands in this module, taken from Microsoft's pages, nor `mokutil` and
`fwupdmgr`, which need a real PC.

1. Copy the files to a disk you then unplug, and open one from another PC.
2. Find the 48-digit recovery key: `aka.ms/myrecoverykey` at home, `aka.ms/aadrecoverykey` or IT at
   work. Print it.
3. In Windows, as administrator:

   ```powershell
   Suspend-BitLocker -MountPoint "C:" -RebootCount 0
   powercfg /hibernate off
   ```

   The first leaves the disk readable by anyone until you resume it. The second turns off Hibernate
   and Fast Startup. On Windows Home the first may not work: have the key in hand.
4. Shrink a partition only from Windows' Disk Management. With two disks, unplug the Windows one
   while installing Linux.
5. Start each system twice, then run `Resume-BitLocker -MountPoint "C:"`.

If Linux stops appearing, look for it in the firmware's menu before repairing anything.

### The certificates that expired

Microsoft's 2011 certificates expired between June and October 2026. PCs still start, without new
early-boot fixes (fact `mwl-expiry`), but a Linux boot loader signed only with the 2023 key won't on
firmware that lacks it. Windows Update or the PC maker adds it; so can Linux, with BitLocker
suspended first (fact `mwl-db`):

```bash
mokutil --db | grep "Microsoft UEFI CA 2023"  # no output: not there
sudo fwupdmgr refresh && sudo fwupdmgr update
```

### Shared disks

| Need | Use | Watch for |
|---|---|---|
| A USB drive for both | exFAT | No journal and no permissions (fact `mwl-exfat`): eject it, and keep a copy |
| A data partition | NTFS | Fast Startup off; repair it with Windows' `chkdsk`, not from Linux |
| Games and programs on Linux | A Linux file system | NTFS breaks them (fact `lg-bz-issues`) |

Don't count on Linux to refuse a hibernated volume. `ntfs3`, which desktops usually pick, doesn't
check: it refuses only one marked dirty, unless forced (fact `mwl-ntfs3`). The newer `ntfs`, from
Linux 7.1, could write to one until 7.3.4 (fact `mwl-ntfs`). `findmnt -t ntfs,ntfs3,fuseblk` shows
which is in use.

### Sharing between PCs

| Job | Do | Limit |
|---|---|---|
| Files | An SMB share with an account | Windows 11 Pro requires signing since 24H2, and refuses guests; Home doesn't require it (fact `mwl-smb`) |
| Screen of a Windows PC | Remote Desktop | Home can't be the host (fact `mwl-rdp`) |
| Screen of a Linux PC | GNOME's Remote Login, or KDE's KRdp, both over RDP | KRdp needs someone signed in |
| Printer | One that prints over IPP without a driver | New drivers no longer reach Windows Update (fact `mwl-print`) |
| Scanner | One that speaks eSCL | Check it with `scanimage -L` |

Samba needs no setting for this: 4.19's defaults signed when our client required it, and refused a
guest. Update or replace an old NAS that can't sign (fact `win-smb`).

### Where the answer differs

| Subject | Windows 11 | Linux | A company's PC |
|---|---|---|---|
| Disk key | BitLocker, in the Microsoft account | LUKS: keep a recovery key as well as the TPM | In Entra ID or Active Directory: IT holds it |
| Clock | Local time | UTC. `timedatectl set-local-rtc 1` works, with trouble at clock changes (fact `mwl-rtc`) | Leave it to IT |
| Windows in a VM | Hyper-V, not on Home | KVM with UEFI, Secure Boot and a TPM 2.0 | One license per copy (fact `mwl-vm`) |

We found no Microsoft page for the other clock fix, `RealTimeIsUniversal` in Windows' registry.

### WSL

- Keep a project on the side whose tools use it (fact `wl-wsl`).
- Back up with `wsl --export Ubuntu D:\ubuntu.tar`. `wsl --unregister` deletes everything in it
  (fact `mwl-wsl`).
- A USB device needs `usbipd-win`, and Windows loses it while Linux has it.
- At work, Intune can limit or block WSL. Windows' updates don't patch what's inside it, and
  Defender's plug-in shows only events there (fact `mwl-edr`).

## Mistakes

- **Turning Secure Boot off to fix a boot.** BitLocker may then ask for its key. Update the
  boot loader.
- **`force`, or deleting `hiberfil.sys`, to get a write mount.** Either can lose Windows' data.
  Start Windows, then choose Restart, which shuts it down fully (fact `mwl-fast`).

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Recovery key | Nobody can produce it for each encrypted PC | `BLOCKER` | Save it before any other change |
| BitLocker left suspended | `manage-bde -status C:` says protection is off | `BLOCKER` | Resume it |
| Fast Startup on a dual-boot PC | Power options, after each big update: people report it coming back | `DRIFT` | Off |

## Why

- **The advice:** one system each on its own disk, or one inside the other.
- **The reason:** two systems writing one disk, or a key nobody saved, is how files are lost.
- **What others do:** split one disk, which works until an installer rewrites it.
- **What it costs:** a second disk, and a restart to switch.
- **When to choose differently:** a laptop with one disk slot. Then full backups matter more.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `mwl-key` | Microsoft can't recover a lost key | [Keys](https://support.microsoft.com/en-us/windows/security/encryption/find-your-bitlocker-recovery-key) | "recreate a lost BitLocker recovery key" | 2026-12-27 | 2027-12-27 |
| `mwl-home` | Device encryption turns itself on, Home included | [Encryption](https://support.microsoft.com/en-us/windows/security/encryption/device-encryption-in-windows) | "including those running Windows Home" | 2026-12-27 | 2027-06-27 |
| `mwl-suspend` | A restart count of 0 suspends until resumed | [Suspend-BitLocker](https://learn.microsoft.com/en-us/powershell/module/bitlocker/suspend-bitlocker) | "remains suspended until you run the Resume-BitLocker cmdlet" | 2026-12-27 | 2027-12-27 |
| `mwl-expiry` | PCs without the 2023 certificates still start, unpatched | [KB5062710](https://support.microsoft.com/en-us/servicing/os/secure-boot/2025/06/windows-secure-boot-certificate-expiration-and-ca-updates) | "will continue to start and operate normally" | 2026-12-27 | 2027-03-27 |
| `mwl-shim` | A 2023-only shim needs the new one; keep both | [Red Hat](https://www.redhat.com/en/blog/expiration-secure-boot-signing-certificates-2026) | "do not remove or revoke the 2011 certificate" | 2026-12-27 | 2027-06-27 |
| `mwl-db` | A key update from Linux can make Windows ask for the key | [fwupd](https://fwupd.github.io/libfwupdplugin/uefi-db.html) | "BitLocker recovery code may be needed, if the device is dual-booted" | 2026-12-27 | 2027-06-27 |
| `mwl-fast` | Fast Startup is on by default; Restart skips it | [Fast Startup](https://learn.microsoft.com/en-us/troubleshoot/windows-client/setup-upgrade-and-drivers/updates-not-install-with-fast-startup) | "This behavior doesn't occur when you restart your computer" | 2026-12-27 | 2027-12-27 |
| `mwl-ntfs3` | `ntfs3` refuses a dirty volume unless forced | [ntfs3](https://docs.kernel.org/filesystems/ntfs3.html) | "Forces the driver to mount partitions even if volume is marked dirty" | 2026-12-27 | 2027-06-27 |
| `mwl-ntfs` | `ntfs` mounts a hibernated volume read-only from 7.4, and 7.3.4 | [Pull request](https://lists.openwall.net/linux-kernel/2026/10/24/200) | "read-only regardless of the errors= policy" | 2026-12-27 | 2027-03-27 |
| `mwl-exfat` | exFAT has no journal, permissions or access lists | [File systems](https://learn.microsoft.com/en-us/windows/win32/fileio/filesystem-functionality-comparison) | "POSIX file permissions" | 2026-12-27 | 2027-12-27 |
| `mwl-rtc` | systemd advises against a local-time clock | [timedatectl](https://www.freedesktop.org/software/systemd/man/latest/timedatectl.html) | "the RTC in the local timezone is not fully supported" | 2026-12-27 | 2027-12-27 |
| `mwl-wsl` | Unregistering a distribution deletes its data | [WSL commands](https://learn.microsoft.com/en-us/windows/wsl/basic-commands) | "associated with that distribution will be permanently lost" | 2026-12-27 | 2027-12-27 |
| `mwl-edr` | Defender's WSL plug-in shows events, no antimalware | [Plug-in](https://learn.microsoft.com/en-us/defender-endpoint/mde-plugin-wsl) | "are not available for the WSL logical device" | 2026-12-27 | 2027-06-27 |
| `mwl-smb` | Signing by edition | [Signing](https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-signing) | "24H2 Home edition doesn't require outbound or inbound SMB signing" | 2026-12-27 | 2027-06-27 |
| `mwl-rdp` | Home can't host it | [Remote Desktop](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/remotepc/remote-desktop-allow-access) | "Windows Home editions can't serve as Remote Desktop hosts" | 2026-12-27 | 2027-12-27 |
| `mwl-vm` | A Windows license covers one copy, physical or virtual | [License (PDF)](https://www.microsoft.com/content/dam/microsoft/usetm/documents/windows/11/oem-%28pre-installed%29/UseTerms_OEM_Windows_11_English.pdf) | "obtain a separate license for each instance" | 2026-12-27 | 2027-12-27 |
| `mwl-print` | No new drivers since January 2026 | [Drivers](https://learn.microsoft.com/en-us/windows-hardware/drivers/print/end-of-servicing-plan-for-third-party-printer-drivers-on-windows) | "no new printer drivers will be published to Windows Update" | 2026-12-27 | 2027-07-02 |

## Sources

All are used for short quotes.

| Source | License |
|---|---|
| Microsoft Learn, Support, license terms | All rights reserved, or CC BY 4.0 where a page says so |
| Linux kernel docs, mailing list | GPL-2.0; the author's |
| Red Hat's blog | All rights reserved |
| fwupd, systemd | LGPL-2.1-or-later |
