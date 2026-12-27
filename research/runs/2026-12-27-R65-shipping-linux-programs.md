# Verification: R65 shipping a desktop program on Linux (2026-12-27)

The owner ran the prompt on claude.ai and attached the report on 2026-12-27. The report below is unedited.

Checked 2026-12-27 for the module `linux-app-shipping`. Of 26 claims, 24 were verified, 1 was contradicted
in part, and 1 couldn't be verified. 14 more rows are gaps in the report that a source or a test filled. "Our run" was on
Ubuntu 24.04 in a cloud container, with Flatpak 1.14.6, flatpak-builder 1.4.2, appimagetool 1.9.1 and the
`20251108` AppImage runtime.

| Claim | Result | Source opened |
|---|---|---|
| C1, facts 1 to 4: Flathub requires AI work to be disclosed, allows none in the manifest, and bars AI tools from the submission | verified, and stricter than the summary: an AI tool may not write commit messages, descriptions, review comments or replies, and nobody may ask one to review | Flathub, Requirements |
| C1: near-total ban reported 2026-05-29, amended 2026-09-04, reversal reported in October (the date was "search result only") | verified for the May ban's text, the September date and the October report | GamingOnLinux, both articles |
| C2, facts 5 to 9, 16: no end-of-life runtime, source builds, no network, both architectures, the latest runtime | verified | Flathub, Requirements |
| C2: updates skip review (search result only) | verified, with a caveat: a later change that would have affected the review may trigger another | Flathub, Submission and Requirements |
| Table 4.1: Flathub rebuilds when the manifest changes (search result only) | verified | Flathub, Maintenance |
| Facts 10 to 15, 17, 18: portals over permissions; tray-only, console, wrapper, host-dependent and new programs refused; desktop file and icon required | verified; most have exceptions case by case | Flathub, Requirements |
| C3: Fedora's Atomic desktops 44 dropped FUSE 2 | verified; Fedora's change page adds that it doesn't officially support or recommend AppImage | Fedora wiki, change page; Planet KDE, 2026-04-27 |
| C3: the static runtime needs `/dev/fuse` and `fusermount`, but not `libfuse2` (search result only) | verified: it ran with no `libfuse2` installed, and failed without either of the others | type2-runtime README; our run |
| C4, facts 38 to 40: `flatpak-spawn --host` needs `org.freedesktop.Flatpak` and runs unsandboxed | verified: refused without the permission, worked with it | Flatpak command reference; our run |
| C5: a global shortcuts portal since 1.16; 1.20 adds registration for unsandboxed programs; 1.21 wants a valid ID (search result only) | verified, except that 1.20's registration came in its prerelease, 1.19.4 | xdg-desktop-portal `NEWS.md` |
| 4.4: an unsandboxed program must register an ID first since 1.20 | contradicted in part: 1.20 lets it register, and 1.21 also improved guessing the ID; the requirement for a valid one is 1.21's | xdg-desktop-portal `NEWS.md` |
| C5: stock GNOME shows a tray only with an extension (search result only) | verified in effect: the extension adds it, and Flatpak's guide says some distributions show none | GNOME Extensions; Flatpak, Desktop integration |
| C6, C7: Fedora points to Flatpak; Bazzite's AppImage updates are applied by hand | verified | Fedora wiki; Bazzite documentation |
| C8: build on the oldest base, because of glibc | verified at two makers | Tauri, AppImage; PyInstaller, Usage |
| C11: the window's ID should match the desktop file's name | verified; the protocol's own page is behind a browser check, so its text was read on a copy, and the module cites Qt | Qt, `QGuiApplication`; wayland.app |
| C13, facts 20 to 25: Freedesktop 24.08 ended, 25.08 to 2027/09, 26.08 to 2028/09; two years, and about one for GNOME | verified | Freedesktop SDK, Releases; Flathub, Runtimes |
| Facts 27, 28: glibc 2.44, and 2.45 around 2027-02-01 | verified; not used | sourceware.org |
| Facts 29 to 32: AppImage's own FUSE page is out of date | verified | AppImage documentation |
| Fact 41: PyInstaller 6.22.3 | verified; not used here | PyInstaller changelog |
| Facts 42, 43: Electron 43 and 45 end dates | verified, both tentative; not used | Electron release schedule |
| Facts 44 to 46: .NET 8 and 9 ended 2026-11-10 | verified | .NET support policy |
| Tools: Flatpak 1.18.6, from Wikipedia | verified: the newest stable tag. Its makers tell stable systems to stay on 1.18 until 1.20 | `git ls-remote --tags`; Flatpak `NEWS` |
| Mistake 5: "manifests and PRs must be human-made" | verified | Flathub, Requirements |
| 4.3: an appimagetool can embed update information, sign and write a `.zsync` file (search result only) | verified for the official tool, which does all three; go-appimage's version wasn't opened | appimagetool README; our run |
| Tools: appimagetool 1.9.1 and runtime `20251108` (search result only) | verified as the newest numbered tags | `git ls-remote --tags` on both repositories |
| Missing: does anything check an AppImage's signature? | found while checking: the documentation says showing it doesn't validate it, and a signed AppImage whose program we replaced still ran, while a detached signature showed the change | AppImage, Signing AppImages; our run |
| Missing: your own Flatpak repository | found while checking: built, signed, served over HTTP on this machine, installed for one user, updated, and refused with another key | Flatpak, Hosting a repository; our run |
| Missing: single-file bundles | found while checking: 7 KB for a small program, with no runtime inside | Flatpak, Single-file bundles; our run |
| Missing: who may install and update on a shared PC | found while checking: an administrator installs system-wide, and signed-in users update with no password by default | Flatpak's polkit policy file; Flathub, User vs system install |
| Missing: limiting Flathub on a company PC | found while checking: `--subset=verified` | Flathub, Installation |
| Missing: codecs | found while checking: `codecs-extra` comes with the runtime since 25.08 and can be masked; FFmpeg's license and patent notes cover shipping your own | Flatpak, Extensions; FFmpeg, Legal |
| Missing: udev | found while checking: `uaccess`, a file name before 73, and `ACTION=="add"` broken since systemd 258; optical drives are tagged already | systemd `NEWS` and its rules files; `udevadm verify` 255 |
| C9, missing: Snap | found while checking: preinstalled on Ubuntu, Manjaro and a few others; updates checked four times a day; unconfined snaps are vetted first | Snap documentation, three pages |
| C10, missing: `.deb` and `.rpm` | found while checking: a package's scripts run as root, and a repository's key is best limited with `Signed-By`. When to make one stays a judgment. A `.deb` was built, installed and removed; no `.rpm` was built | Debian wiki; our run |
| Missing: allow-listing and `noexec` | found while checking: fapolicyd's shipped policy refuses programs in home folders, and an AppImage on a `noexec` mount got "Permission denied" | fapolicyd README; our run |
| Missing: current GNOME and KDE runtimes, and .NET | found while checking: GNOME 50 and 51, KDE 6.10 to 6.12, `dotnet10` for 24.08 to 26.08 | `flatpak remote-ls flathub`, our run |
| Missing: a bundled program's libraries leaking into the tools it starts | found while checking | PyInstaller, Run-time Information |
| Missing: a tool in a container | found while checking: the wrapper `distrobox-export --bin` writes; not run here | Distrobox documentation |
| Missing: a desktop file and metainfo that validate | written and passed | `desktop-file-validate` 0.27; `appstreamcli validate --no-net` 1.0.2 |
| C12: whether users check signatures | unverifiable, as the report says: no study found, and none looked for again | None |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R65 · FORM: research-result v1
Save as: R65-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R65 — Shipping a desktop program on Linux (`linux-app-shipping`)

Bottom line: ship a Flatpak on Flathub as the main Linux channel and an AppImage built with the static type-2 runtime as the single-file download. Fedora Atomic 44 has removed FUSE 2,\[1\] Flathub now refuses end-of-life runtimes, and Flathub's AI rules changed in autumn 2026, so several of our beliefs are out of date.

Research date: 27 December 2026. Every page quoted in the Facts table was opened on that date. Claims seen only in search-result text are marked "unverified (search result only)" and listed in section 9. Under rule 10 they do not count as sourced.

## 1. Summary

**TL;DR**
- Use Flatpak on Flathub as the primary Linux channel. Fedora's Atomic team tells users whose AppImages broke to look for a Flatpak instead, and Bazzite says AppImage upgrades must be applied by hand.
- Build AppImages with the static type-2 runtime. Fedora Atomic Desktops 44 removed FUSE 2, and per Fedora's own post some old-runtime AppImages "may not work anymore".
- Since autumn 2026 Flathub's AI policy is disclosure, not a ban. Two rules apply to every AI tool alike: manifests must not contain AI-generated content, and AI agents must not open or automate submission pull requests.

**Further points**
- Flathub refuses new submissions on an end-of-life runtime. Freedesktop 24.08 is end of life, 25.08 is supported until 2027/09 (flag: under 12 months away) and 26.08 until 2028/09.\[2\]\[3\]
- GNOME runtime branches are "usually" supported for about a year, and Freedesktop branches for 2 years.\[4\] Plan one runtime bump a year.
- Flathub builds from source with no network at build time, on x86_64 and aarch64 by default. Pre-built binaries are allowed only as a case-by-case exception for "well-known vendors".\[3\]
- Flathub rejects tray-only apps, console tools, thin web wrappers, host-dependent apps and apps with little development history.\[3\] Check eligibility before you plan Flathub as your only channel.
- Calling a host tool from a Flatpak with `flatpak-spawn --host` requires talking to `org.freedesktop.Flatpak` on D-Bus, which runs commands unsandboxed.\[5\]\[6\] In practice it is a full sandbox escape, and Flathub makes portals mandatory wherever a suitable portal exists.\[3\]\[7\]
- glibc 2.44 is the current stable release (25 July 2026), and 2.45 is due around 1 February 2027.\[8\] A binary needs at least the glibc it was linked against, so build AppImages on the oldest base you support.\[9\] Tauri's AppImage page (updated 17 May 2026) says to build "using the oldest base system you intend to support", and names Ubuntu 22.04 and Debian 12 as suitable baselines.
- The official AppImage user docs are stale. They still say most distributions ship FUSE 2 and tell users to install `libfuse2` (renamed `libfuse2t64` in Ubuntu 24.04).\[10\] Don't copy that advice into user instructions.
- .NET 8 and .NET 9 both reached end of support on 10 November 2026. Move .NET desktop apps to .NET 10 LTS, which is supported to 14 November 2028.\[11\]
- Electron 43 reaches end of life on 5 January 2027 (tentative) and Electron 45 on 27 April 2027 (tentative). Electron 46 stable is due 5 January 2027.\[12\]
- PyInstaller 6.22.3 (12 September 2026) is the newest release in its changelog.\[13\]\[14\]
- Under Wayland the window's app ID should match the desktop file's name.\[15\]\[16\] The xdg-shell protocol text calls app IDs that "match the basename of the application's .desktop file" a best practice, not a requirement. Many project bug reports show a generic icon when the names don't match.
- No study found measures how often Linux users verify signatures. The belief about signatures stays unconfirmed.

## 2. Corrections

| # | What we believed | Status | Correct fact | Source |
|---|---|---|---|---|
| C1 | Flathub has rules on programs made with AI | **Out of date / incomplete** | The live policy requires disclosure of AI-generated code, documentation and packaging, with the affected parts and approximate extent. The Flathub manifest itself must not contain AI-generated or AI-assisted content. AI tools must not open or automate submission PRs or write their commit messages, descriptions or replies. Disclosed material is judged at reviewer discretion, and "Disclosure does not create a presumption of acceptance". The near-total ban (reported by GamingOnLinux on 29 May 2026) has been replaced. GamingOnLinux and Linuxiac reported the reversal on 8 October 2026; the "September 4th" amendment date is still unverified (search result only). | docs.flathub.org/docs/for-app-authors/requirements |
| C2 | Flathub reviews each new program and rebuilds it from source | **Mostly right, needs two caveats** | Source builds are required, but "Exceptions may be granted to well-known vendors on a case-by-case basis". The build runs with no network access. Review applies to new submissions. That updates skip review is still unverified (search result only): the Submission page says "At no point an update ever needs to go through this process". Flathub also rejects whole categories (tray-only, console, minimal wrappers, host-dependent, short history). | docs.flathub.org/docs/for-app-authors/requirements |
| C3 | Type 2 AppImages once needed FUSE 2, which Ubuntu 22.04+ don't install, and the newer static runtime doesn't need it | **Right, but out of date on scope** | Fedora Atomic Desktops 44 (released April 2026) removed FUSE 2 from all Atomic images, so old-runtime AppImages fail there too. Fedora says some AppImages "may not work anymore".\[1\]\[17\]\[18\] AppImage's own docs still describe FUSE 2 as standard, and they give the renamed Ubuntu 24.04 package `libfuse2t64`. That the static runtime still needs `/dev/fuse` and `fusermount`/`fusermount3` (just not libfuse2) is unverified (search result only: several project PRs).\[10\]\[17\]\[19\] | planet.kde.org Fedora 44 post; docs.appimage.org FUSE page |
| C4 | A Flatpak can't run a tool on the host or in a container without a wide permission | **Right, sharpened** | `flatpak-spawn --host` "requires access to the org.freedesktop.Flatpak D-Bus interface". The command then runs unsandboxed on the host, which in practice is a full escape. Without `--host`, `flatpak-spawn` can only start a copy of the app's own sandbox, never a host or Distrobox tool.\[5\] Flathub also refuses apps that "rely on host components" for core features.\[3\]\[6\] | man7.org flatpak-spawn(1); Flathub requirements |
| C5 | Tray icons, global shortcuts, screen capture and window positions work differently on Wayland, and portals are the way to most of them | **Partly wrong** | Global shortcuts and screen capture go through portals: a Global Shortcuts portal has existed since xdg-desktop-portal 1.16 (unverified (search result only)). The tray is not a portal. It uses StatusNotifierItem over D-Bus, and stock GNOME shows it only with an extension (unverified (search result only)).\[20\]\[21\]\[22\] Flathub rejects apps that are tray-only.\[3\]\[23\] On window positions I found no primary source. | Flathub requirements; section 9 |
| C6 | Flatpak is the first choice … and is what immutable systems expect | **Confirmed for Fedora Atomic and Bazzite. "Every distribution" not checked** | Fedora's Atomic team tells users with broken AppImages to look for a Flatpak.\[1\] Bazzite documents AppImage as a manual-upgrade path through Gear Lever.\[24\] "Updates itself" is accurate only in the sense that the user's software centre or `flatpak update` pulls updates. | Planet KDE Fedora 44 post; docs.bazzite.gg AppImage page |
| C7 | AppImage suits a single download … updates, menus and signing are the developer's to add | **Confirmed** | Bazzite: Gear Lever handles desktop integration and checks for updates, but "upgrades will still need to be applied manually".\[24\] | docs.bazzite.gg |
| C8 | Build AppImages on the oldest distribution supported, because of glibc | **Confirmed** | Tauri's AppImage page (updated 17 May 2026) says to build "using the oldest base system you intend to support", with Ubuntu 22.04 and Debian 12 as suitable baselines. It warns that a newer base "can raise the minimum glibc version". glibc 2.44 is current. | sourceware.org/glibc; v2.tauri.app/distribute/appimage |
| C9 | Snap matters mainly on Ubuntu | **Not found** | No primary source opened in this run. | — |
| C10 | `.deb`/`.rpm` are worth making only when users ask or the program needs system services | **Not found** | This is a judgement, not a sourced fact. No primary source opened. | — |
| C11 | Desktop file name must match the application ID under Wayland | **Confirmed as best practice, not a hard rule** | The xdg-shell protocol text for set_app_id suggests, as a best practice, "app ID's that match the basename of the application's .desktop file" (Jonas Ådahl's wayland-devel patch, 5 May 2015). Flathub requires that the app ID exactly match the MetaInfo ID tag and that graphical apps ship a desktop file. Projects report a generic icon when the names don't match (unverified (search result only)). | Flathub requirements; lists.freedesktop.org wayland-devel (xdg-shell) |
| C12 | Few Linux users check a signature, so attestations and repository signing matter more | **Not found** | No study found. | — |
| C13 | (implicit) the 24.08 runtime is fine | **Wrong** | Freedesktop 24.08 is marked EOL, and Flathub will not accept submissions on an EOL runtime.\[2\]\[3\] | freedesktop-sdk Releases page; Flathub requirements |

## 3. Facts table

All quotes copied from the opened page on 27 Dec 2026. "Date" is the source's own date where shown, otherwise the date read.

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | Flathub AI disclosure | Disclosure required | https://docs.flathub.org/docs/for-app-authors/requirements | "Submitters must disclose any AI-generated code, documentation, packaging, or other material"\[3\] | read 2026-12-27 |
| 2 | AI in manifests | Prohibited | same | "Flathub manifests must not contain AI-generated or AI-assisted content."\[3\] | read 2026-12-27 |
| 3 | AI agents and submission PRs | Prohibited | same | "AI tools or agents must not open or automate Flathub submission pull requests"\[3\] | read 2026-12-27 |
| 4 | Disclosure does not guarantee acceptance | Reviewer discretion | same | "Disclosure does not create a presumption of acceptance."\[3\] | read 2026-12-27 |
| 5 | EOL runtimes | Rejected | same | "Submissions using an end-of-life runtime, extension or baseapp will not be accepted."\[3\] | read 2026-12-27 |
| 6 | Build from source | Required | same | "All source available submissions must be built entirely from source code."\[3\] | read 2026-12-27 |
| 7 | Vendor exception | Case by case | same | "Exceptions may be granted to well-known vendors on a case-by-case basis"\[3\] | read 2026-12-27 |
| 8 | Build network | None | same | "There is no network access during the build process."\[3\] | read 2026-12-27 |
| 9 | Architectures | x86_64 + aarch64 | same | "Flathub builds on both `x86_64` and `aarch64` by default."\[3\] | read 2026-12-27 |
| 10 | Portals over static permissions | Mandatory where suitable | same | "using the portal becomes mandatory instead of static permissions"\[3\] | read 2026-12-27 |
| 11 | Tray-only apps | Rejected | same | "Applications that operate exclusively as tray applets will not be accepted."\[3\] | read 2026-12-27 |
| 12 | Console software | Rejected | same | "Console softwares will not be accepted."\[3\] | read 2026-12-27 |
| 13 | Host-dependent apps | Rejected (exceptions possible) | same | "Applications that rely on host components or complicated post installation setups"\[3\] | read 2026-12-27 |
| 14 | Web wrappers | Rejected unless polished | same | "Simple web wrapper applications that embed local or remote content"\[3\] | read 2026-12-27 |
| 15 | Development history | Required | same | "Submissions must demonstrate a meaningful history of development or existence"\[3\] | read 2026-12-27 |
| 16 | Runtime on submission | Latest | same | "must be the latest version at that time of submission"\[3\] | read 2026-12-27 |
| 17 | Desktop file | Required | same | "All graphical applications must include a desktop file."\[3\] | read 2026-12-27 |
| 18 | Icon | SVG or ≥256 px PNG | same | "preferably a SVG icon or at least a 256x256 PNG icon"\[3\] | read 2026-12-27 |
| 19 | Flathub docs license | CC BY 4.0 | same | "Licensed under Creative Commons Attribution 4.0 International License."\[3\] | read 2026-12-27 |
| 20 | Freedesktop 26.08 support | to 2028/09 | https://freedesktop-sdk.gitlab.io/documentation/wiki/Releases.html | "26.08        \| 2026/08      \| 2028/09"\[2\] | imported 2026-12-27 |
| 21 | Freedesktop 25.08 support | to 2027/09 (**<12 months**) | same | "25.08        \| 2025/08      \| 2027/09"\[2\] | imported 2026-12-27 |
| 22 | Freedesktop 24.08 | EOL | same | "24.08        \| 2024/08      \| 2026/09         \| EOL"\[2\] | imported 2026-12-27 |
| 23 | 26.08.0 final release date | 2026-08-31 | same | "20260831 \| 26.08.0    \| Final release"\[2\] | imported 2026-12-27 |
| 24 | Freedesktop runtime support | 2 years | https://docs.flathub.org/docs/for-app-authors/runtimes (subagent) | "has a 2 year support period after which they are declared EOL"\[4\] | read 2026-12-27 |
| 25 | GNOME runtime support | ~1 year | same (subagent) | "Usually a given branch of the runtime is supported for an year"\[4\] | read 2026-12-27 |
| 26 | KDE runtime branching | Per Qt6 release | same (subagent) | "Qt6 branches are created on new Qt6 releases"\[4\] | read 2026-12-27 |
| 27 | glibc current | 2.44, 2026-07-25 | https://sourceware.org/glibc/ | "The current stable version of glibc is 2.44, released on July 25th, 2026."\[8\] | read 2026-12-27 |
| 28 | glibc next | 2.45 ~2027-02-01 | same | "releasing on or around February 1st, 2027"\[8\] | read 2026-12-27 |
| 29 | AppImage docs: libfuse2 rename | `libfuse2t64` on 24.04 | https://docs.appimage.org/user-guide/troubleshooting/fuse.html | "In Ubuntu 24.04, the libfuse2 package was renamed to libfuse2t64."\[10\] | page © 2018-2022; read 2026-12-27 |
| 30 | AppImage docs stale on FUSE | Still says FUSE 2 is normal | same | "Most Linux distributions come with a functional FUSE 2.x setup."\[10\] | same |
| 31 | No-FUSE fallback | extract-and-run | same | "./my.AppImage --appimage-extract-and-run [...]"\[10\] | same |
| 32 | FUSE in Docker | Usually blocked | same | "Most Docker installations do not permit the use of FUSE inside containers"\[10\] | same |
| 33 | Fedora Atomic 44 drops FUSE 2 | Some AppImages break | https://planet.kde.org/siosms-blog-2026-04-27-whats-new-for-fedora-atomic-desktops-in-fedora-44/ | "If you are using AppImages, some of them may not work anymore."\[1\] | 2026-04-27 |
| 34 | Cause | Old runtime | same | "Some AppImages are still using an old AppImage runtime that relies on FUSE 2"\[1\] | 2026-04-27 |
| 35 | Fedora's advice | Prefer Flatpak | same | "Looking for a Flatpak for the application and giving it another try."\[1\] | 2026-04-27 |
| 36 | Bazzite AppImage updates | Manual | https://docs.bazzite.gg/Installing_and_Managing_Software/AppImage/ | "upgrades will still need to be applied manually"\[24\] | page updated 2026-12-08 |
| 37 | Bazzite AppImage manager | Gear Lever | same | "It is highly recommended to install Gear Lever to manage AppImages."\[24\] | 2026-12-08 |
| 38 | flatpak-spawn --host | Unsandboxed | https://man7.org/linux/man-pages/man1/flatpak-spawn.1.html | "Run the command unsandboxed on the host."\[5\] | rendered 2026-12-13 |
| 39 | Permission needed | org.freedesktop.Flatpak | same | "This requires access to the org.freedesktop.Flatpak D-Bus interface."\[5\]\[6\] | 2026-12-13 |
| 40 | flatpak-spawn without --host | Copy of own sandbox | same | "uses the Flatpak portal to create a copy of the sandbox"\[5\]\[6\] | 2026-12-13 |
| 41 | PyInstaller latest | 6.22.3, 2026-09-12 | https://www.pyinstaller.org/en/stable/_sources/CHANGES.rst.txt | "6.22.3 (2026-09-12)"\[13\] | read 2026-12-27 |
| 42 | Electron 45 | Stable 2026-10-20, EOL 2027-04-27† | https://releases.electronjs.org/schedule (subagent) | "45.0.0 \| Aug 27, 2026 \| Oct 8, 2026 \| Oct 20, 2026 \| Apr 27, 2027†"\[12\] | read 2026-12-27 |
| 43 | Electron 43 EOL | 2027-01-05† (**<12 months**) | same (subagent) | "Jan 5, 2027†" (43 row)\[12\] | read 2026-12-27 |
| 44 | .NET 10 | LTS, EOS 2028-11-14 | https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core (subagent) | "November 11, 2025 \| 10.0.16 \| December 8, 2026 \| LTS \| Active \| November 14, 2028"\[11\] | page updated 2026-12-08 |
| 45 | .NET 8 and 9 | Out of support since 2026-11-10 | same (subagent) | listed under "Out of support versions"\[11\] | 2026-12-08 |
| 46 | .NET LTS length | 3 years | same (subagent) | "LTS releases get free support and patches for three years."\[11\] | 2026-12-08 |

## 4. Findings

### 4.1 Choosing a format

**Position.** Make a Flatpak the default for any GUI program. Add an AppImage (static runtime) when you want a no-install download or can't meet Flathub's rules. Make `.deb`/`.rpm` only for programs that install system services or udev rules, or for company fleets that deploy through their distribution's tools (this last point is judgement, not sourced). Nix, the AUR and Homebrew are usually packaged by others; whether to maintain them yourself is not found in primary sources this run. pipx and uv suit command-line Python tools, and Flathub refuses console software anyway.\[3\]

| Format | Developer must provide | User needs | Updates | Sandbox | Evidence |
|---|---|---|---|---|---|
| Flatpak (Flathub) | Manifest; builds from source with no network; desktop file, icon, MetaInfo; GUI app with real history | Flatpak + Flathub remote | Flathub rebuilds when the manifest repo changes (unverified (search result only)); user's software centre installs them | Yes, permissions plus portals | Facts 1–18 |
| Flatpak (own repo or bundle) | Same build, your own hosting and signing | Add your remote | Through your remote | Yes | Not opened: Flatpak docs on repos and bundles |
| AppImage | One file, static type-2 runtime, built on the oldest base | Execute permission; FUSE (or extract-and-run) | Your job: zsync update info, or Gear Lever with manual upgrade | None | Facts 29–37 |
| Snap | — | — | — | — | Not found this run |
| `.deb` / `.rpm` | Per-distribution packaging and repository | Admin rights to install | Through the distro or your repository | None | Not found this run |
| AUR / Homebrew / Nix | Recipes | Tooling | Community | None | Not found this run |
| Container (Distrobox/Podman) | Image | Podman/Distrobox | Image pulls | Partial | Bazzite lists Distrobox for software without a Flatpak (unverified (search result only))\[25\] |
| pipx / uv | PyPI package | Python tooling | `pipx upgrade` / `uv tool upgrade` | None | Not opened |

**Size and start-up time:** not found. I found no measured, dated comparison from a primary source. Don't publish numbers.

**What each distribution favours today:**
- Fedora Atomic and Bazzite favour Flatpak (Facts 35–37).\[1\]\[24\]\[26\]
- Ubuntu ships Snap and its Snap Store as the default; this is secondary (Wikipedia, search result only).\[27\]
- Debian, Arch and openSUSE: not found.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Default channel | MSIX/winget (see the Windows module) | Flatpak via Flathub | User installs from Flathub or software centre | Not found: whether IT allows Flathub varies by organisation |
| No-install single file | Portable .exe | AppImage | Works | May be blocked by noexec home or execution policy (not found) |
| System package | MSI | .deb/.rpm | Needs admin | IT usually deploys these (judgement) |

### 4.2 Flatpak from start to finish

**Manifest.** Name it after the app ID and put it at the top level of the repository. Order keys logically (id, runtime, runtime-version, sdk, command, finish-args, modules…). YAML uses 2-space indents, LF line endings and UTF-8 (Flathub requirements). The ID is reverse-DNS, has 3–5 components, and must match the MetaInfo ID exactly. For GitHub-hosted projects it takes the `io.github.` prefix with at least 4 components.\[3\]

**Runtimes and support dates.**
- Freedesktop 25.08 is supported until 2027/09: **flag, reaches end of support within 12 months**. 26.08 is supported until 2028/09. 24.08 is EOL (Facts 20–22).\[2\]
- Branch cadence: GNOME branches last about a year, Freedesktop branches 2 years, and KDE Qt6 branches follow Qt releases (Facts 24–26).\[4\]
- Current GNOME and KDE runtime version numbers: not found on the opened page.
- Due within 6 months: no Freedesktop major (the next is 27.08, expected August 2027 if the annual August pattern holds).
- New submissions must use the latest runtime (Fact 16).\[3\]

**Per language.**
- Python with Qt: use the KDE runtime, plus a generated pip-sources manifest (flatpak-builder-tools, named in Flathub's requirements as community tools for npm, yarn, cargo and pip).\[3\]
- Rust: use the cargo generator from the same tools.
- Electron: Flathub's Electron2.BaseApp has a branch/25.08 (unverified (search result only)).\[28\] Note the rule against thin web wrappers (Fact 14).
- .NET: not found. I opened no Flathub or Flatpak .NET extension page.

**Permissions and portals.** Keep static permissions to a minimum. A portal is mandatory where a suitable one exists (Fact 10).\[3\] Don't grant `--talk-name=org.freedesktop.Flatpak` (Facts 38–39).\[5\]

**Flathub submission, review and rules.**
- Human review of new apps; build from source with no network; eligibility categories (Facts 5–18).\[3\]\[29\]
- AI policy (Facts 1–4). This applies identically to every AI tool: Claude, ChatGPT/Codex, Gemini, GitHub Copilot, Cursor and local models. The policy names no vendor, so there are no per-tool differences.
- Flathub itself runs a language model over failed build logs, with an opt-out `"disable-llm-diagnosis": true` in flathub.json (unverified (search result only), Maintenance page).\[30\]

**Own repository, single-file bundle, offline or company use:** not opened, so not found this run.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Build Flatpak | WSL2 only (not verified) | flatpak-builder | Same | Same; CI preferred |
| Install | n/a | `flatpak install flathub <id>` | No root needed for user installs (not opened) | Not found |
| Runtime EOL risk | n/a | Annual runtime bump | Same | Same |

### 4.3 AppImage from start to finish

**Runtime and tools.**
- Use the static type-2 runtime (AppImage/type2-runtime, many projects pin build 20251108) and appimagetool 1.9.1 (AppImage/appimagetool).\[31\]\[32\] Both are unverified (search result only): the type2-runtime GitHub page refused automated access.
- The static runtime links FUSE statically, so libfuse2 isn't needed on the target.\[17\]\[33\] It still needs a FUSE device and `fusermount`/`fusermount3` (unverified (search result only)).\[19\]\[34\]
- electron-builder selects it with `toolsets.appimage: "1.0.3"` (unverified (search result only), several project PRs).\[35\]\[36\]

**Build on an old base in CI.** Build inside a container of the oldest distribution you support; Tauri's AppImage page (updated 17 May 2026) names Ubuntu 22.04 and Debian 12 as suitable baselines. FUSE is usually unavailable in Docker, so use `--appimage-extract-and-run` to test there (Facts 31–32),\[10\] and test the real FUSE path on a VM.

**glibc and libstdc++.** glibc 2.44 is current, with 2.45 due around 1 February 2027 (Facts 27–28).\[8\] libstdc++ specifics: not found.

**FUSE.** See C3 and Facts 29–34. Don't tell users to install libfuse2. Ship the static runtime instead.\[18\]

**Desktop integration.** The user's integrator (Gear Lever on Bazzite) creates the desktop entry (Facts 36–37).\[24\]\[37\] Integrators can rename the desktop file, which breaks window matching. Setting `StartupWMClass` plus a desktop file name in the app is a fix reported by projects (unverified (search result only)).\[38\]

**zsync updates and signing.** go-appimage's appimagetool can embed update information, sign and write a .zsync on GitHub Actions (unverified (search result only)).\[39\] The primary signing docs were not opened.

**Not found:** Qt plugins, graphics drivers, arm64 specifics.

**Immutable systems.** Fedora Atomic 44 has no FUSE 2 (Fact 33), so old-runtime AppImages fail. The only way back is layering `fuse-libs`, which needs a reboot (unverified (search result only)).\[17\]

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Single-file app | Portable .exe | AppImage | Runs without admin | Not found: noexec or allow-listing may block it |
| FUSE needed | n/a | Yes, or extract-and-run | Usually present | Not found |
| Build host | n/a | Oldest supported distro container | Same | Same |

### 4.4 Fitting the desktop

- **Desktop entry, icon, AppStream:** Flathub requires a desktop file, an SVG or ≥256 px PNG icon, and a MetaInfo file that passes validation, with the ID matching exactly (Facts 17–18).\[3\]
- **Wayland matching:** the xdg-shell protocol suggests, as a best practice, app IDs that "match the basename of the application's .desktop file". Projects report that GNOME and KDE match a window to its launcher this way or by `StartupWMClass`. For Qt, call `QGuiApplication::setDesktopFileName()` before creating windows (unverified (search result only)). Check on GNOME and KDE: the dock icon must be the app's icon, not a generic one.
- **Tray:** Qt's tray uses StatusNotifierItem. GNOME needs the AppIndicator/KStatusNotifierItem extension, which Ubuntu and Fedora enable (unverified (search result only)).\[20\]\[21\]\[22\] Always provide a non-tray path; Flathub rejects tray-only apps (Fact 11).\[3\] Check on GNOME with the extension off: the app must still be usable.\[40\]
- **Global shortcuts:** use the GlobalShortcuts portal. xdg-desktop-portal ≥1.20 makes non-sandboxed apps register an app ID first, and 1.21 requires a valid app ID (unverified (search result only)).\[41\]\[42\]\[43\]
- **Not found:** MIME types, D-Bus activation, notifications, autostart, file dialogs, fractional scaling, dark mode.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Launcher metadata | Start-menu shortcut / MSIX manifest | .desktop + icon + MetaInfo | Same | Same |
| Tray | Notification area, always present | SNI; GNOME needs an extension | User can enable it | IT may lock extensions (not found) |
| Global shortcut | RegisterHotKey | Portal | Same | Not found |

### 4.5 Programs that need something outside

- **Host or container tools:** from a Flatpak this requires `org.freedesktop.Flatpak` and amounts to a full escape (Facts 38–40).\[5\] Flathub generally refuses host-dependent apps (Fact 13).\[3\]\[6\]\[7\] If your program drives host tools, Distrobox or Podman, ship it as an AppImage or native package rather than a Flatpak (judgement based on the above).
- **USB:** a USB portal was introduced in xdg-desktop-portal 1.20, and Flatpak 1.16 lets apps list the USB devices they intend to use (unverified (search result only)).\[44\]\[45\]
- **Not found:** optical drives, serial ports, udev rules and groups, system services, ffmpeg and patent-limited codecs.
- **Start-up check (recommendation):** probe for each dependency at start-up, inside the sandbox where you have one, and show a dialog naming the missing component and the command for the user's distribution. Hide only the dependent feature, not the whole app.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Run host tool | CreateProcess | Native package/AppImage; Flatpak needs escape | Same | Policy may forbid (not found) |
| Device access | Driver/WinUSB | udev + groups, or portal | Admin needed for udev rules | IT controls (not found) |

### 4.6 Updates, trust and support

- **Update methods:**
  - Flatpak: Flathub plus the user's software centre.\[29\]
  - AppImage: zsync update information, or Gear Lever with manual upgrade (Fact 36).\[24\]
  - Native packages: your own repository.
- **Signing, attestations, checksums:** whether users check signatures is not found (C12). Publish SHA-256 checksums next to downloads (judgement; the Windows and supply-chain modules cover attestations).
- **Crash reports:** not found.
- **Test matrix (recommendation based on current versions):**
  - Ubuntu 26.04 LTS (released 23 April 2026, standard support to 2031; secondary) and 24.04\[46\]\[47\]\[48\]
  - Fedora 44 Workstation and Silverblue/Kinoite 44 (released April 2026, Fact 33 page)\[1\]
  - Debian 13 "trixie" (the Debian tracker shows a `deb13u1` stable-security build of Flatpak; search result only)\[49\]
  - Arch (rolling)
  - Bazzite
  - Include one FUSE-3-only host to catch AppImage runtime regressions.\[50\]
- **Ending support:** Flathub won't accept submissions on EOL runtimes (Fact 5).\[3\] Announce runtime and framework end dates in release notes before September 2027 (Freedesktop 25.08) and before April 2027 (Electron 45).
- **Company PC without install rights:** a per-user Flatpak or an AppImage avoids root. Whether IT permits either is not found.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Auto-update | Store/winget/in-app | Flathub; AppImage manual or zsync | Same | IT may pin or block (not found) |
| Test VMs | Hyper-V (Pro/Enterprise only; not verified this run) | QEMU/GNOME Boxes | Same | Not found |

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
|---|---|---|---|---|---|---|---|
| Flatpak | Sandboxed app format | 1.18.6 (secondary, unverified) | 2026-11-24 (secondary)\[51\] | n/a | distro package `flatpak` | LGPL (not verified this run); free | Wikipedia (search result only) |
| Freedesktop SDK | Flatpak base runtime | 26.08 (25.08 still supported)\[2\] | 2026-08-31 | n/a | `flatpak install flathub org.freedesktop.Platform//26.08` | Not found on opened page | freedesktop-sdk Releases |
| appimagetool | Build AppImage | 1.9.1 (unverified)\[31\] | not found | n/a | download AppImage from AppImage/appimagetool | MIT (search result only)\[52\] | section 9 |
| type2-runtime | AppImage runtime | build 20251108 (unverified)\[53\] | 2025-11-08 (unverified) | n/a | embedded by appimagetool | not found | section 9 |
| Gear Lever | AppImage integration | not found | not found | n/a | `flatpak install flathub it.mijorus.gearlever` (search result only)\[54\] | not found | Bazzite docs |
| glibc | C library (constraint) | 2.44 | 2026-07-25 | n/a | system | LGPL (not verified this run) | sourceware.org |
| PyInstaller | Freeze Python apps | 6.22.3 | 2026-09-12\[14\] | `pip install pyinstaller` | same | GPL-2.0 with bootloader exception (not verified this run) | PyInstaller changelog |
| Electron | Desktop runtime | 45.8.2 (line 45)\[55\] | 2026-12-17\[55\] | `npm i electron` | same | MIT (not verified this run); free | releases.electronjs.org |
| .NET | Runtime/SDK | 10.0.16 (LTS)\[11\] | 2026-12-08 | winget/installer | distro or Microsoft packages | MIT (not verified this run); free | dotnet support policy |
| Tauri | Rust desktop framework | not found (secondary v2.10.1)\[56\] | not found | — | — | not found | section 9 |
| Nuitka, linuxdeploy, Snapcraft, Distrobox, Podman | — | not found | — | — | — | — | Not covered |

## 6. Changing in the next 12 months

- **2027-01-05:** Electron 43 end of life (tentative); Electron 46 stable (tentative).\[12\]
- **~2027-02-01:** glibc 2.45 release.\[8\]
- **2027-03-02:** Electron 44 end of life (tentative).\[12\]
- **2027-04-27:** Electron 45 end of life (tentative).\[12\]
- **2027/09:** Freedesktop SDK 25.08 end of life.\[2\] GNOME and KDE runtimes built on it follow their own shorter cycles. Move to 26.08 now.
- **Already passed (act now):**
  - .NET 8 and 9 end of support (2026-11-10).\[11\]
  - Freedesktop 24.08 EOL (2026/09).\[2\]
  - Fedora Atomic 44 FUSE 2 removal (April 2026).\[1\]
- **Flathub policy can change.** The AI policy changed twice in 2026.\[57\]\[58\] Re-read the requirements page before each new submission.

## 7. Common mistakes (including AI assistants)

No source tested specific assistants. The items below are mistakes the cited sources contradict, and they apply equally to Claude, ChatGPT/Codex, Gemini, GitHub Copilot, Cursor and local models. Per-vendor differences: not found.

1. Telling users to `apt install libfuse2` (or saying "AppImages need FUSE 2"). The fix is to ship the static runtime, because Fedora Atomic 44 has no FUSE 2 at all (Facts 29–33).\[17\]\[18\]\[33\]\[34\]
2. Building the AppImage on `ubuntu-latest`. This raises the minimum glibc; build on the oldest supported base (Fact 27; Tauri's AppImage page, updated 17 May 2026).
3. Adding `--talk-name=org.freedesktop.Flatpak` or `--filesystem=host` to "make it work". This is a sandbox escape, and Flathub makes portals mandatory (Facts 10, 38–39).\[3\]\[5\]\[59\]
4. Keeping `runtime-version: '24.08'`. It is EOL, and Flathub rejects it (Facts 5, 22).\[3\]\[28\]
5. Saying "Flathub bans AI-assisted apps". That is out of date: the policy is now disclosure, but manifests and PRs must be human-made (Facts 1–4).\[3\] Having an agent write the Flathub manifest or open the PR breaks the rules.
6. Assuming a tray icon always appears on GNOME. Flathub rejects tray-only apps (Fact 11).\[3\]
7. Leaving the Qt desktop file name unset under Wayland. The result is a generic icon; xdg-shell recommends app IDs that match the .desktop file's basename.
8. Recommending `rpm-ostree install` on immutable systems as the normal path. Bazzite and Fedora steer users to Flatpak (Facts 35–37).\[1\]\[24\]\[26\]
9. Quoting AppImage's own FUSE page as current. The page is © 2018-2022 and outdated (Fact 30).\[10\]

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| docs.flathub.org | CC BY 4.0 (stated on page)\[3\] | Yes, brief | Yes | Yes, snippets (CC BY 4.0 is compatible with attribution) | "Flathub Documentation, CC BY 4.0", plus URL |
| freedesktop-sdk.gitlab.io | Not found | Brief factual quote (fair use; legal check advised) | Yes | No, until license confirmed | Name + URL |
| docs.appimage.org | Not found (© The AppImage project) | Brief | Yes | No, until license confirmed | Name + URL |
| sourceware.org/glibc | Not found | Brief | Yes | No | Name + URL |
| docs.bazzite.gg | Not found on page | Brief | Yes | No | Name + URL |
| planet.kde.org (Siosm's blog) | Not found | Brief | Yes | No | Author + URL |
| man7.org flatpak-spawn(1) | Not found on page (flatpak project man page) | Brief | Yes | No | Name + URL |
| PyInstaller changelog | Not found on page | Brief | Yes | No | Name + URL |
| releases.electronjs.org | Not found | Brief | Yes | No | Name + URL |
| dotnet.microsoft.com | Microsoft terms (not checked) | Brief | Yes | No | Name + URL |

## 9. Not found, contested, not covered

**Header discrepancy:** the brief names the repository as Samscreen/claude-code-skills, but the required first line says rmccann-hub/claude-code-skills. I reproduced the required line exactly. The owner should confirm which is right.

**Unverified (seen only in search results; open before relying):**
- type2-runtime README and appimagetool 1.9.1. GitHub refused automated access.
- Electron-builder `toolsets.appimage: "1.0.3"`.
- Flatpak 1.18.6 (Wikipedia).\[51\]
- xdg-desktop-portal 1.16/1.20/1.21 changes (NEWS file and mailing-list patches).
- Wayland app_id matching beyond the xdg-shell best-practice text (project issues).
- GNOME tray extension.\[60\]
- Tauri's current stable version. The AppImage glibc guidance is now confirmed on Tauri's opened page.
- Ubuntu 26.04 dates (secondary).\[46\]
- The Flathub Submission and Maintenance page statements.
- Bazzite's software-intro page (the GitHub copy failed to load).
- GamingOnLinux and Linuxiac coverage of the AI policy timeline. The May 2026 ban was reported on 29 May and the reversal on 8 October 2026; the 4 September amendment date is unverified.

**Not found:**
- Snap's role and current version.
- When `.deb`/`.rpm` are worth making.
- Size and start-up benchmarks.
- Current GNOME and KDE runtime version numbers.
- Flatpak .NET extension.
- Own Flatpak repository, bundles, offline use.
- AppImage signing, Qt plugins, GPU drivers, arm64.
- MIME, D-Bus activation, notifications, autostart, file dialogs, scaling, dark mode.
- udev, serial, optical, codecs, system services.
- Crash reporting.
- Any study on signature checking (rule 8: none found).
- Per-AI-vendor behaviour.
- Company policy effects (noexec, allow-listing, Flathub blocking).

**Contested:** none found among the opened primary sources. The AppImage docs (FUSE 2 is standard) conflict with Fedora's 2026 practice (FUSE 2 removed).\[1\] Treat the AppImage page as stale rather than as a contested view.

**Not covered (depth limit):** Nuitka, Tauri versions, Snapcraft, OBS, Nix, Distrobox and Podman docs, systemd units, Homebrew on Linux, and the AUR.

## Sources

1. [What’s new for Fedora Atomic Desktops in Fedora 44](https://planet.kde.org/siosms-blog-2026-04-27-whats-new-for-fedora-atomic-desktops-in-fedora-44/)
2. [Release Timeline and Planning - Freedesktop SDK](https://freedesktop-sdk.gitlab.io/documentation/wiki/Releases.html)
3. [Requirements | Flathub Documentation](https://docs.flathub.org/docs/for-app-authors/requirements)
4. [Runtimes | Flathub Documentation](https://docs.flathub.org/docs/for-app-authors/runtimes)
5. [flatpak-spawn(1) - Linux manual page](https://man7.org/linux/man-pages/man1/flatpak-spawn.1.html)
6. [flatpak-spawn(1) — flatpak — Debian experimental — Debian Manpages](https://manpages.debian.org/experimental/flatpak/flatpak-spawn.1.en.html)
7. [Linux: a Flatpak (#365) by hamstu · Pull Request #371 · KimochiApp/kimochi · GitHub](https://github.com/hamstu/kimochi/pull/371)
8. [The GNU C Library](https://sourceware.org/glibc/)
9. [AppImage](https://v2.tauri.app/distribute/appimage/)
10. [I get some errors related to something called “FUSE” — AppImage documentation](https://docs.appimage.org/user-guide/troubleshooting/fuse.html)
11. [.NET and .NET Core official support policy | .NET](https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core)
12. [Schedule | Electron Releases](https://releases.electronjs.org/schedule)
13. [Changelog for PyInstaller ========================= .. NOTE:](https://www.pyinstaller.org/en/stable/_sources/CHANGES.rst.txt)
14. [pyinstaller/pyinstaller on GitHub](https://releasealert.dev/github/pyinstaller/pyinstaller)
15. [Fix missing app ID and icon on Wayland. by lightbulbjim · Pull Request #468 · IJHack/QtPass · GitHub](https://github.com/IJHack/QtPass/pull/468)
16. [Missing application icon on Wayland docks due to app\_id mismatch · Issue #47 · flathub/com.github.dail8859.NotepadNext · GitHub](https://github.com/flathub/com.github.dail8859.NotepadNext/issues/47)
17. [\[feature\]: AppImage should not require libfuse2 (Fedora Atomic Desktops 44+ no longer ship FUSE 2) · Issue #932 · aaddrick/claude-desktop-debian · GitHub](https://github.com/aaddrick/claude-desktop-debian/issues/932)
18. [F44 Change Proposal: AtomicDesktopDropFuse2 \[SelfContained\] - devel-announce - Fedora mailing-lists](https://lists.fedoraproject.org/archives/list/devel-announce@lists.fedoraproject.org/message/ZD5WOIUN6NTGMAJXSAX4DCHRIWZ5K424/)
19. [build(appimage): switch to the static AppImage runtime (toolset 1.0.3) by siw0o0 · Pull Request #3176 · IsmaelMartinez/teams-for-linux · GitHub](https://github.com/IsmaelMartinez/teams-for-linux/pull/3176)
20. [Tray icon through StatusNotifierItem on GNOME (#46) by eteen12 · Pull Request #104 · eteen12/DragShift · GitHub](https://github.com/eteen12/DragShift/pull/104)
21. [Fedora OS](https://en.woterm.com/docs/manual/installation/fedora-os/)
22. [How to Enable System Tray Icons in GNOME](https://freedom251.com/how-to-enable-system-tray-icons-in-gnome/)
23. [xdg-desktop-portal/NEWS.md at 1.20.0 · flatpak/xdg-desktop-portal · GitHub](https://github.com/flatpak/xdg-desktop-portal/blob/1.20.0/NEWS.md)
24. [AppImage](https://docs.bazzite.gg/Installing_and_Managing_Software/AppImage/)
25. [docs.bazzite.gg/src/Installing\_and\_Managing\_Software/software-intro.md at main · ublue-os/docs.bazzite.gg · GitHub](https://github.com/ublue-os/docs.bazzite.gg/blob/main/src/Installing_and_Managing_Software/software-intro.md)
26. [Bazzite Installation on the Framework Desktop - Framework Guides](https://guides.frame.work/Guide/Bazzite+Installation+on+the+Framework+Desktop/415)
27. [Ubuntu](https://en.wikipedia.org/wiki/Ubuntu)
28. [flatpak: build on the supported Freedesktop 25.08 runtime (#61) by dlroqa · Pull Request #62 · dlroqa/Lightweight · GitHub](https://github.com/dlroqa/Lightweight/pull/62)
29. [Flathub Safety: A Layered Approach from Source to User](https://docs.flathub.org/blog/app-safety-layered-approach-source-to-user)
30. [Maintenance](https://docs.flathub.org/docs/for-app-authors/maintenance)
31. [Newer AppImage tool releases to pin · Issue #177 · ketansingrole/KChess-V2 · GitHub](https://github.com/ketansingrole/KChess-V2/issues/177)
32. [Release: AppImage job with pinned, checksum-verified appimagetool by kiehntre · Pull Request #759 · EmuWiz/emuwiz · GitHub](https://github.com/EmuWiz/emuwiz/pull/759)
33. [#50 - Drop fuse (version 2) from all Atomic Desktops images - atomic-desktops/tracker - Fedora Forge](https://forge.fedoraproject.org/atomic-desktops/tracker/issues/50)
34. [GitHub - AppImage/type2-runtime at 8f39b89e2ac31e1640b3d3f7e9a5108e6ce805fa · GitHub](https://github.com/AppImage/type2-runtime/tree/8f39b89e2ac31e1640b3d3f7e9a5108e6ce805fa)
35. [fix(#1054): use static appimage runtime for fuse3 by Vazgen005 · Pull Request #1055 · Sharkord/sharkord · GitHub](https://github.com/Sharkord/sharkord/pull/1055)
36. [Linux AppImage: static runtime, starts without libfuse2 (#564) by meinharrd · Pull Request #566 · solardev-xyz/freedom-browser · GitHub](https://github.com/solardev-xyz/freedom-browser/pull/566)
37. [Install flatpak (fjord launcher) from new remote repository not working - Bazzite - Universal Blue](https://universal-blue.discourse.group/t/install-flatpak-fjord-launcher-from-new-remote-repository-not-working/11288)
38. [linux: let GNOME match score's window to its desktop entry by edumeneses · Pull Request #2311 · ossia/score · GitHub](https://github.com/ossia/score/pull/2311)
39. [appimagetool command - github.com/probonopd/go-appimage/src/appimagetool - Go Packages](https://pkg.go.dev/github.com/probonopd/go-appimage/src/appimagetool)
40. [LX · Tray icon through StatusNotifierItem · Issue #46 · eteen12/DragShift · GitHub](https://github.com/eteen12/DragShift/issues/46)
41. [\[Bug\]: globalShortcut on Wayland never calls the host \`Registry.Register\` portal handshake, so \`register()\` fails on xdg-desktop-portal ≥ 1.20 (GNOME 50) · Issue #51875 · electron/electron · GitHub](https://github.com/electron/electron/issues/51875)
42. [claude-desktop-debian/docs/learnings/wayland-global-shortcuts-portal.md at main · aaddrick/claude-desktop-debian · GitHub](https://github.com/aaddrick/claude-desktop-debian/blob/main/docs/learnings/wayland-global-shortcuts-portal.md)
43. [\[meta-oe\]\[PATCH\] xdg-desktop-portal: update...](https://ratatoskr.run/openembedded-devel/2026/03/14866024/t)
44. [Flatpak 1.16 is out!](https://feaneron.com/2025/01/14/flatpak-1-16-is-out/)
45. [\[oe\] \[meta-oe\]\[PATCH 3/3\] xdg-desktop-portal: update 1.18.4 -\> 1.20.0](https://www.mail-archive.com/openembedded-devel@lists.openembedded.org/msg100815.html)
46. [Ubuntu 26.04 LTS Features: Kernel 7.0, GNOME 50](https://computingforgeeks.com/ubuntu-2604-lts-features/)
47. [Ubuntu 26.04 LTS Release Date & Schedule - OMG! Ubuntu](https://www.omgubuntu.co.uk/2025/11/ubuntu-26-04-release-schedule)
48. [Ubuntu 26.04: Release Date and New Features in Resolute Raccoon - LinuxConfig](https://linuxconfig.org/ubuntu-26-04-release-date-and-new-features-in-resolute-raccoon)
49. [Debian Package Tracker](https://tracker.debian.org/pkg/flatpak/news/)
50. [fix(linux): build the AppImage with the static runtime so it starts without libfuse2 by tunwinlat · Pull Request #141 · tunwinlat/muskeg-hub · GitHub](https://github.com/tunwinlat/muskeg-hub/pull/141)
51. [Flatpak](https://en.wikipedia.org/wiki/Flatpak)
52. [Release appimagetool 1.9.1 (x86\_64) · cga-management/third-party-mirror · GitHub](https://github.com/cga-management/third-party-mirror/releases/tag/appimagetool-1.9.1)
53. [fix(appimage): embed the static type2 runtime so libfuse2 is not needed (#932) by yannicklescure · Pull Request #935 · aaddrick/claude-desktop-debian · GitHub](https://github.com/aaddrick/claude-desktop-debian/pull/935)
54. [How to Properly Use Fedora Atomic Desktops: Silverblue, Kinoite, and Bazzite Explained](https://zihad.com.bd/posts/fedora-atomic-silverblue-kinoite-bazzite-usage/)
55. [All](https://releases.electronjs.org/release)
56. [Tauri (software framework)](<https://en.wikipedia.org/wiki/Tauri_(software_framework)>)
57. [Flathub walked back their generative AI ban, replaced with a disclosure policy](https://www.gamingonlinux.com/2026/10/flathub-walked-back-their-generative-ai-ban-replaced-with-a-disclosure-policy/)
58. [Flathub moves to ban nearly all apps and submissions made with generative AI](https://www.gamingonlinux.com/2026/05/flathub-moves-to-ban-nearly-all-apps-and-submissions-made-with-generative-ai/)
59. [fix(site): show every sandbox escape in red by jing2uo · Pull Request #1828 · flatpark/flatpark · GitHub](https://github.com/flatpark/flatpark/pull/1828)
60. [AppIndicator and KStatusNotifierItem Support - GNOME Shell Extensions](https://extensions.gnome.org/extension/615/appindicator-support/)
