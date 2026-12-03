# Linux gaming

Read this for Windows games on Linux: Proton and GE-Proton, a version per game, ProtonDB and
Deck ratings, anti-cheat, Bazzite on desktops and handhelds, ntsync, Lutris, Heroic, Bottles,
gamescope, MangoHud, and common problems' documented fixes.

Administering a Linux host, its boot, SELinux and the journal is `operations`' `linux`; reading
a log as evidence is `log-analysis`. This module holds no detail of any one person's machine.

## Rules

1. **Ask for the game, its Proton version, the GPU and driver, and the OS image first.**
   Compatibility is per game and per version; advice without them is a guess.
2. **Start from Valve's Proton, and change the version per game, never for every game.** Try
   Experimental when its changelog names the game, GE-Proton when only it has the fix.
3. **Keep the last working version installed** beside a new one: an update can break a game.
4. **Read a rating for what it measures:** Valve's test on its device, or other players'
   reports. Neither predicts a third machine.
5. **Anti-cheat is the developer's switch.** A player can't turn it on; never suggest working
   around it, which risks a ban.
6. **On an image-based system, change the system last:** Flatpak, Homebrew or Distrobox first,
   `rpm-ostree` layering only as a last resort, and roll back a bad update before repairing it.
7. **Copy saves out before deleting a prefix** or moving a game without Steam Cloud to another
   version. A prefix holds the game's Windows-side files, saves among them.
8. **Take versions from the Facts or their sources,** never from memory.

### Which Proton

| Build | From | Use it when | Watch for |
|---|---|---|---|
| Proton | Valve (fact `lg-proton-tag`) | By default | Fixes reach it after Experimental |
| Proton Experimental | Valve | The changelog names the game (fact `lg-proton-changelog`) | Changes often |
| GE-Proton | A community build (facts `lg-ge-readme`, `lg-ge-tag`) | Only it has the fix | Updates can break games (fact `lg-ge-regression`) |

### Choosing a version for one game

- **In Steam:** Properties, Compatibility, "Force the use of a specific Steam Play compatibility
  tool", then the version (fact `lg-ge-readme`). Steam ships several Protons and picks one by
  default (fact `lg-proton-readme`).
- **GE-Proton** installs by extracting a release into `~/.steam/steam/compatibilitytools.d/` and
  restarting Steam; Flatpak Steam keeps that folder under `~/.var/app/`.
- **Launch options** set Proton's variables for one game, before `%command%`. This one writes
  `~/steam-<appid>.log` (fact `lg-proton-readme`):

```text
PROTON_LOG=1 %command%
```

### Ratings

- **Steam Deck and Steam Machine:** Verified, Playable, Unsupported or Unknown, from Valve's
  review, set separately per device; Unsupported often means anti-cheat or a missing codec (fact
  `lg-deck-ratings`).
- **ProtonDB:** players' reports. Prefer those nearest the user's GPU, Proton version and date.
  Their launch options suit their systems: Bazzite's docs say `gamemoderun`, often copied from
  there, stops games launching on Bazzite (fact `lg-bz-issues`).

### Anti-cheat

- **Easy Anti-Cheat** runs under Proton only once the developer enables it for the build, and
  **BattlEye** after a manual step per title (fact `lg-anticheat`).
- **Kernel-mode anti-cheat** isn't supported (fact `lg-anticheat`): those games need Windows.
- **Prefer a native Linux build** where one exists: Bazzite's docs warn of a ban for running
  Counter-Strike 2 through Proton (fact `lg-bz-issues`).

### Bazzite

A Fedora Atomic image (fact `lg-bz-image`): an update is a whole new image, applied at the next
reboot (fact `lg-bz-update`).

| Image | For |
|---|---|
| `bazzite`, `bazzite-gnome` | AMD and Intel GPUs |
| `-nvidia` | NVIDIA Maxwell to Volta (fact `lg-bz-images`) |
| `-nvidia-open` | NVIDIA Turing and newer |
| `bazzite-deck` and variants | Handhelds and TV PCs, booting into Steam Gaming Mode (fact `lg-bz-install`) |

- **Roll back:** pick the previous entry in the boot menu, or set it as default and reboot. Two
  deployments are kept; pin one to keep it longer (fact `lg-bz-rollback`):

```sh
rpm-ostree status -v      # deployments, newest first, with their index
sudo ostree admin pin 1   # keep the previous deployment past the next update
rpm-ostree rollback       # make the previous deployment the default; reboot to apply
```

- **An older build** within 90 days can be rebased to, with no security updates until back on
  stable (fact `lg-bz-rebase`).
- **Software:** layering can pause updates (fact `lg-bz-layering`); Bottles is a Flatpak (fact
  `lg-bottles`).
- **Secure Boot** needs Universal Blue's key: `ujust enroll-secure-boot-key` (fact
  `lg-bz-install`).

### The ntsync driver

- **In the kernel from Linux 6.14** (fact `lg-ntsync-kernel`). Proton 11 can use it or fsync
  (fact `lg-proton-readme`); GE-Proton turns it on when present (fact `lg-ge-readme`).
  `ls -l /dev/ntsync` shows whether the driver is loaded.
- **Its published gains are against upstream Wine:** 50 to 150 percent in some games, none in
  others (fact `lg-ntsync-gains`). Proton already had fsync, so expect less; measure the game.

### Games outside Steam

Lutris (many stores and emulators) and Heroic (Epic, GOG and Amazon) run GE-Proton through umu,
which recreates Steam's runtime: the only supported way outside Steam (fact `lg-ge-readme`).
Bottles runs Windows programs, each in its own prefix. Versions: fact `lg-tool-tags`.

### Gamescope and MangoHud

- **gamescope**, Valve's compositor, runs nested on a desktop: the game sees its own screen at a
  set resolution and refresh rate, upscaled and frame-limited (fact `lg-gamescope`). NVIDIA's
  own driver needs 515.43.04 or later.
- **MangoHud** overlays frame rate, temperatures and load.

```text
gamescope -w 1280 -h 720 -W 2560 -H 1440 -F fsr -- %command%
mangohud %command%
```

### Common problems

| Symptom | Documented fix |
|---|---|
| Stutter in the first minutes | Shaders compiling: wait in the menu; `DXVK_HUD=compiler` shows it (fact `lg-dxvk-shaders`) |
| Controller missing or stops | Find the game or device in Proton's changelog and try that version (fact `lg-proton-changelog`) |
| Steam Cloud saves gone after Proton 10 | `corrupted_pfx` folders in the library hold them (fact `lg-proton-cloud-saves`) |
| Locked out after switching Proton | Denuvo counts a switch as new hardware; over 5 in 24 hours locks it a day (fact `lg-bz-issues`) |
| Failures from a Windows drive | Move the library off NTFS (fact `lg-bz-issues`) |

## Mistakes

- **GE-Proton or Experimental as the default for every game,** so one update breaks them all.
- **`rpm-ostree install` for an ordinary app** on Bazzite, which can stop the next update.
- **Quoting ntsync's 678 percent:** one game, against upstream Wine (fact `lg-ntsync-gains`).
- **Telling a player to get around anti-cheat.**
- **Copying ProtonDB launch options unread,** from a setup unlike the user's.
- **Reporting a GE-Proton bug to Valve,** which its author asks people not to do.
- **A version, image name or driver series from memory,** a common AI assistant error.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Wrong image for the GPU | An NVIDIA card on a non-NVIDIA image, or the wrong series | `BLOCKER` | Rebase to the matching image |
| Layered packages | Packages listed as layered in `rpm-ostree status` | `GAP` | Flatpak, Homebrew or Distrobox (rule 6) |
| Library on NTFS | A Steam library on a Windows partition | `GAP` | A Linux filesystem |
| No pinned fallback | No pinned deployment before a major update | `DRIFT` | Pin the working one (rule 6) |
| One forced tool for all games | Steam Play's default set to GE-Proton or Experimental | `DRIFT` | Proton by default; force per game (rule 2) |

## Why

### Per game, with a working version kept

- **The reason:** fixes land game by game, and a build that fixes one can break another, as
  GE-Proton 11-15 did (fact `lg-ge-regression`). **Cost:** disk space for each build kept.
  **Choose differently** when the game's developer names a version.

### Ratings and anti-cheat

- **The reason:** a rating answers a narrower question than "will it run here", and only the
  developer decides anti-cheat. **Cost:** reading before promising.

### The image changed last

- **The reason:** a layered package is rebuilt with every image and can stop updates and
  rebasing until removed; a rollback restores a known system in one reboot. **Cost:** some tools
  live in a container or a Flatpak, with their own paths.

### Measured gains, not headlines

- **The reason:** ntsync's figures compare it with upstream Wine, which never had Proton's fsync.
  **Cost:** a frame-rate check with MangoHud before and after.

## Facts

Versions, dates and defaults, each named elsewhere in this module by its ID. Checked 2026-12-03.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `lg-proton-tag` | Proton's newest release is 11.0-3 | `git ls-remote --tags https://github.com/ValveSoftware/Proton.git` | `refs/tags/proton-11.0-3` | 2026-12-03 | 2027-03-03 |
| `lg-proton-readme` | Several Protons, a log, ntsync and fsync | [README](https://raw.githubusercontent.com/ValveSoftware/Proton/proton_11.0/README.md) | "Steam ships with several versions of Proton" and "useful debug log" and "Do not use ntsync." and "futex-based in-process synchronization" | 2026-12-03 | 2027-06-03 |
| `lg-proton-changelog` | Experimental first; Proton 11 on Wine 11.0 | [Changelog](https://raw.githubusercontent.com/wiki/ValveSoftware/Proton/Changelog.md) | "previously worked with Proton Experimental" and "Rebased on top of [Wine 11.0]" | 2026-12-03 | 2027-03-03 |
| `lg-proton-cloud-saves` | Saves lost after Proton 10 are in `corrupted_pfx` | [10.0-1f](https://github.com/ValveSoftware/Proton/releases/tag/proton-10.0-1f), [copy](https://newreleases.io/project/github/ValveSoftware/Proton/release/proton-10.0-1f) | "check for directories containing corrupted_pfx in the name" | 2026-12-03 | 2027-12-03 |
| `lg-ge-tag` | GE-Proton's newest release is 11-16 | `git ls-remote --tags https://github.com/GloriousEggroll/proton-ge-custom.git` | `refs/tags/GE-Proton11-16` | 2026-12-03 | 2027-03-03 |
| `lg-ge-readme` | Not Valve's; umu; ntsync | [README](https://raw.githubusercontent.com/GloriousEggroll/proton-ge-custom/master/README.md) | "not affiliated with Valve's Proton" and "outside of Steam is only supported using" and "Force the use of a specific Steam Play compatibility tool" and "NTSync enablement if the kernel supports it." | 2026-12-03 | 2027-06-03 |
| `lg-ge-regression` | 11-16 fixed shaders 11-15 broke | [11-16](https://github.com/GloriousEggroll/proton-ge-custom/releases/tag/GE-Proton11-16), [copy](https://newreleases.io/project/github/GloriousEggroll/proton-ge-custom/release/GE-Proton11-16) | "the shader miscompiles introduced in 11-15" | 2026-12-03 | 2027-06-03 |
| `lg-anticheat` | Developer enables; no kernel anti-cheat | [Steamworks](https://partner.steamgames.com/doc/steamhardware/proton) | "manually enable support for your build" and "Each title requires a manual configuration step" and "Kernel-space solutions are not currently supported" | 2026-12-03 | 2027-06-03 |
| `lg-deck-ratings` | Four ratings, per device | [Steamworks](https://partner.steamgames.com/doc/steamhardware/compat) | "ratings are independent for any given title" and "Some anti-cheat providers are currently unsupported" | 2026-12-03 | 2027-06-03 |
| `lg-bz-image` | Bazzite is a Fedora Atomic image | [Bazzite](https://docs.bazzite.gg/General/Fedora_Atomic_Comparison/) | "part of the Fedora Atomic Desktop family" | 2026-12-03 | 2027-06-03 |
| `lg-bz-update` | Updates apply at reboot | [Updating](https://docs.bazzite.gg/Installing_and_Managing_Software/Updates_Rollbacks_and_Rebasing/updating_guide/) | "will apply on the next reboot" | 2026-12-03 | 2027-06-03 |
| `lg-bz-rollback` | Two deployments; pin one | [Rollbacks](https://docs.bazzite.gg/Installing_and_Managing_Software/Updates_Rollbacks_and_Rebasing/rolling_back_system_updates/) | "the system will have 2 deployments always available" and "sudo ostree admin pin 1" | 2026-12-03 | 2027-06-03 |
| `lg-bz-rebase` | 90 days back, no security updates | [Rebasing](https://docs.bazzite.gg/Installing_and_Managing_Software/Updates_Rollbacks_and_Rebasing/rebase_guide/) | "within the last 90 days" and "there will be no security updates" | 2026-12-03 | 2027-06-03 |
| `lg-bz-layering` | Layering is a last resort | [rpm-ostree](https://docs.bazzite.gg/Installing_and_Managing_Software/rpm-ostree/) | "Use this method as a last resort" and "Pause system updates" | 2026-12-03 | 2027-06-03 |
| `lg-bz-images` | NVIDIA image per card series | [FAQ](https://docs.bazzite.gg/General/FAQ/) | "Maxwell, Pascal, and Volta cards" and "Turing and newer cards" | 2026-12-03 | 2027-06-03 |
| `lg-bz-install` | Gaming Mode; Secure Boot key | [Installing](https://docs.bazzite.gg/General/Installation_Guide/install-guide/) | "automatically boot into the Steam Gaming Mode session" and "Universal Blue's key must be enrolled" | 2026-12-03 | 2027-06-03 |
| `lg-bz-issues` | Denuvo lockout, NTFS, `gamemoderun`, CS2 | [Gaming issues](https://docs.bazzite.gg/Gaming/Common_gaming_issues/) | "more than 5 times within a 24-hour period" and "not on an NTFS (Windows) partition" and "commonly found on ProtonDB" and "VAC-banned for running CS2 through Proton" | 2026-12-03 | 2027-06-03 |
| `lg-bottles` | Bottles ships only as a Flatpak | [Bottles](https://docs.usebottles.com/getting-started/installation) | "We currently only offer Bottles as a flatpak package" | 2026-12-03 | 2027-06-03 |
| `lg-ntsync-kernel` | ntsync is in Linux 6.14 | [Linux 6.14](https://kernelnewbies.org/Linux_6.14) | "Linux 6.14 was released on Monday, 24 Mar 2025." and "NT synchronization primitive driver" | 2026-12-03 | 2027-12-03 |
| `lg-ntsync-gains` | Gains vary, against upstream Wine | [Patch series](https://lore.kernel.org/all/20240416010837.333694-1-zfigura%40codeweavers.com/) | "50 to 150 percent are not atypical" and "no change can be observed" and "860.7 678%" | 2026-12-03 | 2027-12-03 |
| `lg-tool-tags` | Lutris 0.5.23, Heroic 2.22.4, Bottles 67.7 | `git ls-remote --tags https://github.com/lutris/lutris.git`, `git ls-remote --tags https://github.com/Heroic-Games-Launcher/HeroicGamesLauncher.git`, `git ls-remote --tags https://github.com/bottlesdevs/Bottles.git` | `refs/tags/v0.5.23`, `refs/tags/v2.22.4`, `refs/tags/67.7` | 2026-12-03 | 2027-03-03 |
| `lg-gamescope` | Nested; NVIDIA 515.43.04+ | [README](https://raw.githubusercontent.com/ValveSoftware/gamescope/master/README.md) | "It also runs on top of a regular desktop" and "version 515.43.04+ is required" | 2026-12-03 | 2027-06-03 |
| `lg-dxvk-shaders` | Wait for shaders to compile | [DXVK](https://raw.githubusercontent.com/doitsujin/dxvk/master/README.md) | "wait for shader compilation to finish before starting the game" | 2026-12-03 | 2027-06-03 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| Valve's and GE-Proton's documentation and release notes | Proton, ratings, anti-cheat | Short quotes, facts in our own words |
| Bazzite documentation | Images, updates, rollback, software, known issues | Short quotes; commands are ours |
| The kernel mailing list, Kernel Newbies | ntsync | Short quotes |
| [ProtonDB data](https://raw.githubusercontent.com/bdefore/protondb-data/master/README.md), [MangoHud](https://raw.githubusercontent.com/flightlessmango/MangoHud/master/README.md), and the other tools' docs | Tools | Short quotes |
| Research R15 and R15b | Leads, each checked again at its source | Our own |
