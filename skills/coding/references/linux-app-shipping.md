# Shipping a Linux desktop program

Read this for giving people a desktop program on Linux: Flatpak and Flathub's rules, AppImage,
`.deb`, `.rpm` or Snap, the menu entry and icon, updates, signing, codecs, device permissions, and a
program that calls a tool on the host or in a container.

The Windows half is `windows-app-shipping`, behavior on each system `windows-and-linux`, PyPI
`python-packaging`, a Linux host `operations`' `linux`, release notes `user-experience`'s
`release-notes`, and license terms `security`'s `software-licenses`.

## Rules

1. **Ship a Flatpak first, and an AppImage where that can't work.** Image-based systems, such as
   Fedora's Atomic desktops, recommend Flatpak and don't support AppImage (fact `las-fuse2`).
2. **Read Flathub's requirements again before submitting.** Its rule on AI changed twice in 2026.
3. **An AI tool never writes a Flathub manifest or opens its pull request** (fact `las-flathub-ai`).
4. **Build on the oldest system you support** (fact `las-glibc`). A Flatpak's runtime does this.
5. **Use one application ID everywhere:** desktop file, icon, metainfo and window.
6. **Sign what people download, and publish the key somewhere else.**
7. **Ask for no permission you can't explain.**
8. **Decide how it updates before the first release.** An AppImage doesn't update itself.
9. **Check for each outside tool, codec and device at start,** and say what's missing in words.
10. **Try it on a clean PC of each kind you name,** image-based and GNOME among them.

### Which format

| Format | Choose it for | Updates | Watch for |
|---|---|---|---|
| Flatpak on Flathub | A public program with windows | The software center | Its rules, below |
| Flatpak, own repository | A company's program | The same, from your server | A signing key to look after |
| AppImage | One file; a program that runs host tools | By hand (fact `las-gearlever`) | FUSE, old glibc, no sandbox |
| `.deb`, `.rpm` | A service, a device rule, a managed fleet | Your `apt` or `dnf` repository | An administrator; one build per family |
| Snap | Ubuntu, where it's preinstalled | By itself | Full access needs Canonical's approval |

A package's scripts run as root (fact `las-deb`), so its user trusts you with the whole PC. On an
image-based system, one can hold back updates (fact `lg-bz-layering`).

### Flathub's rules

- **AI.** Disclose any AI-generated code, documentation or packaging: which parts, and about how
  much. The manifest must have none, even disclosed. No AI tool may open the pull request, write its
  commit messages, description or replies, or review it. Reviewers can still refuse disclosed work.
  This holds for any AI tool: one asked to submit explains the rule and leaves it to the person.
- **Refused** (fact `las-flathub-rules`): console programs, tray-only programs, thin wrappers round
  a script or a website, programs that need something on the host, and ones with little history.
- **Built from source, with no network,** on the newest runtime. No machine-translated text.
- **Reviewed once.** After that, a change you merge to the manifest publishes itself.

Flathub had Freedesktop 25.08 and 26.08, GNOME 50 and 51, and KDE 6.10 to 6.12 on 2026-12-27. Plan a
move each year (fact `las-runtime`). For .NET take the `dotnet10` extension: Flatpak's guide still
shows .NET 8, out of support.

### Your own repository

Built from your manifest, it's signed files on any web server:

```bash
KEY=CHANGEME # the signing key's fingerprint
flatpak-builder --force-clean --repo=repo --gpg-sign="$KEY" build com.example.StockCount.yaml
flatpak build-update-repo --gpg-sign="$KEY" --generate-static-deltas repo

# On each PC, once, after publishing repo/ and the file below:
sudo flatpak remote-add --if-not-exists example https://example.com/example.flatpakrepo
sudo flatpak install example com.example.StockCount
```

The `.flatpakrepo` file is a `[Flatpak Repo]` line, then `Title=`, `Url=https://example.com/repo/`
and `GPGKey=` with the output of `gpg --export "$KEY" | base64 --wrap=0`. Tried with Flatpak 1.14.6
for one user, not system-wide: it installed, updated, and refused another key. `flatpak
build-bundle` makes one file to pass around, without the 283 MB runtime.

### One file

```bash
ARCH=x86_64 ./appimagetool-x86_64.AppImage --runtime-file runtime-x86_64 \
  -u 'zsync|https://example.com/dl/StockCount-latest-x86_64.AppImage.zsync' \
  App.AppDir StockCount-x86_64.AppImage
./StockCount-x86_64.AppImage --appimage-version # must name type2-runtime
gpg --armor --detach-sign StockCount-x86_64.AppImage

# The oldest glibc it can run on:
find App.AppDir -type f -exec objdump -T {} + 2>/dev/null | grep -o 'GLIBC_[0-9.]*' | sort -Vu | tail -n 1
```

- **FUSE:** the static runtime needs no `libfuse2` (fact `las-fuse2`), which Fedora's Atomic
  desktops dropped in 44. It still needs `/dev/fuse` and `fusermount`: without either, ours failed,
  and `--appimage-extract-and-run` worked. Pin the runtime file, or each build downloads the latest.
- **Signing:** nothing checks a built-in signature when the file runs. We changed a signed
  AppImage's program, and it ran. Publish the `.asc`, with the key's fingerprint on your own site,
  or a build attestation (`supply-chain-security`).
- **Updates:** `-u` records an address that must never change. The user still needs a tool that
  reads it, such as Gear Lever, or a notice in your program.

### Menu entry, icon and window

`com.example.StockCount.desktop`, in `share/applications`:

```ini
[Desktop Entry]
Type=Application
Name=Stock Count
Comment=Count what is on each shelf
Exec=stock-count %U
Icon=com.example.StockCount
Terminal=false
Categories=Office;Database;
StartupWMClass=com.example.StockCount
```

`com.example.StockCount.metainfo.xml`, in `share/metainfo`, for software centers:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<component type="desktop-application">
  <id>com.example.StockCount</id>
  <metadata_license>CC0-1.0</metadata_license>
  <project_license>MIT</project_license>
  <name>Stock Count</name>
  <summary>Count what is on each shelf</summary>
  <developer id="com.example"><name>Example Co</name></developer>
  <description>
    <p>Type in what is on each shelf, and see where the count and the books disagree.</p>
  </description>
  <launchable type="desktop-id">com.example.StockCount.desktop</launchable>
  <url type="homepage">https://example.com/stock-count</url>
  <screenshots>
    <screenshot type="default"><image>https://example.com/stock-count/1.4.0/main.png</image></screenshot>
  </screenshots>
  <content_rating type="oars-1.1"/>
  <releases><release version="1.4.0" date="2026-12-01"/></releases>
</component>
```

Both passed `desktop-file-validate` 0.27 and `appstreamcli validate --no-net` 1.0.2 on 2026-12-27;
Flathub's own linter wasn't run. The icon is an SVG named for the ID, in
`share/icons/hicolor/scalable/apps`.

- **A generic icon on Wayland:** the window doesn't say whose it is. In Qt, call
  `setDesktopFileName("com.example.StockCount")` before the first window (fact `las-window`).
- **Tray:** stock GNOME shows no tray icons, so a window closed to the tray is lost.

### Devices and codecs

A rule for a USB device goes in a `.deb` or `.rpm`, as `/usr/lib/udev/rules.d/70-stock-count.rules`.
A Flatpak or an AppImage can't install one, so give the user the file and the command:

```text
ACTION!="remove", SUBSYSTEM=="hidraw", ATTRS{idVendor}=="1234", ATTRS{idProduct}=="5678", TAG+="uaccess"
```

It passed `udevadm verify`. `uaccess` gives the device to whoever is signed in at the PC;
`MODE="0666"` gives it to everyone. The file must sort before 73, and `ACTION=="add"` stopped
working in systemd 258 (fact `las-uaccess`). Optical drives have the tag already; a serial port
usually needs its group.

Flatpak's runtime brings patented codecs since 25.08, and an administrator can block them (fact
`las-codecs`). In other formats you hand them out yourself: some options turn FFmpeg GPL, and
patents are a separate question for a product you sell (fact `las-ffmpeg`).

### Calling a tool on the host or in a container

From a Flatpak, `flatpak-spawn --host` needs `--talk-name=org.freedesktop.Flatpak`, which runs
anything, unsandboxed (fact `las-spawn`); without it, ours was refused. Ship a program built round
such a tool as an AppImage or a package. For a tool in a container, Distrobox's `distrobox-export
--bin` puts a wrapper on the host. Call it by its full path, since a program started from a menu may
lack `~/.local/bin`. The first call starts the container, so show that it's working, and check that
canceling stops the tool too.

A bundled program hands its own libraries to whatever it starts. Clean the environment first (fact
`las-ldpath`):

```python
def outside_env(env: dict[str, str]) -> dict[str, str]:
    """``env`` without the bundle's paths; PyInstaller keeps the old value in ``*_ORIG``."""
    clean = dict(env)
    for name in ("LD_LIBRARY_PATH", "PYTHONHOME", "QT_PLUGIN_PATH"):
        clean.pop(name, None)
        if original := clean.pop(f"{name}_ORIG", ""):
            clean[name] = original
    return clean


started = {"LD_LIBRARY_PATH": "/b", "LD_LIBRARY_PATH_ORIG": "/o"}
assert outside_env(started) == {"LD_LIBRARY_PATH": "/o"}
```

### Windows and Linux, home and work

| Subject | Windows 11 | Linux |
|---|---|---|
| Usual form | A signed installer, per user | A Flatpak |
| Trust | A certificate you pay for | Your own key, free; no SmartScreen |
| Built on | Windows | The oldest Linux supported |

- **Your own PC:** `flatpak install --user` and an AppImage need no administrator.
- **Everyone on a company PC:** an administrator installs a Flatpak once. By default,
  signed-in users can then update it without a password, but not add another for everyone (fact
  `las-polkit`).
- **A managed PC may run nothing from the home folder.** The allow-listing service fapolicyd refuses
  it as shipped (fact `las-fapolicyd`), and so does a `noexec` mount, as our AppImage found. Ask IT
  for a system-wide Flatpak or package.
- **IT can narrow Flathub** with `--subset=verified` (fact `las-subset`). An internal program goes
  in your own repository, never Flathub, with `LicenseRef-proprietary` as its license.

## Mistakes

- **"Run `apt install libfuse2`."** Ship the static runtime instead.
- **Building on the newest Ubuntu because CI offers it.** Older systems say `GLIBC_2.39 not found`.
- **`--filesystem=host` or `--device=all` to end an error.** Find the portal.
- **"Flathub bans AI,"** or "allows AI". Both are wrong since September 2026.
- **A key in `/etc/apt/trusted.gpg.d`.** It's trusted for every repository. Use `Signed-By` with a
  file.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| AI wrote the Flathub manifest or pull request | Its history, and who opened it | `BLOCKER` | A person writes it |
| Sandbox opened to the host | `org.freedesktop.Flatpak` in `finish-args` | `BLOCKER` | Drop it, or another format |
| Runtime out of support | `runtime-version` against fact `las-runtime` | `GAP`; `BLOCKER` where it opens files or pages from outside | Move up and test |
| Old AppImage runtime | `--appimage-version` doesn't name `type2-runtime` | `BLOCKER` | Rebuild |
| IDs that differ | Desktop file, icon, metainfo, window | `DRIFT` | One ID |
| No signature or attestation | The download page | `GAP` | Rule 6 |

## Why

### Flatpak over one file

- **The reason:** it brings its own base, so one build runs everywhere, and it updates.
- **What others do:** many projects ship both.
- **What it costs:** a runtime of hundreds of megabytes, a sandbox to fit, and Flathub's review.
- **When to choose differently:** a program that drives host tools.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `las-flathub-ai` | Disclose AI work; none in the manifest or the pull request | [Requirements](https://docs.flathub.org/docs/for-app-authors/requirements) | "must disclose any AI-generated code" and "manifests must not contain AI-generated or AI-assisted content" and "must not open or automate Flathub submission pull requests" | 2026-12-27 | 2027-03-27 |
| `las-flathub-rules` | What it refuses, and how it builds | [Requirements](https://docs.flathub.org/docs/for-app-authors/requirements) | "Console softwares will not be accepted" and "rely on host components" and "must be built entirely from source code" and "version at that time of submission" and "mixed translations cannot be used" | 2026-12-27 | 2027-06-27 |
| `las-runtime` | Freedesktop: two years each; 25.08 to 2027-09, 26.08 to 2028-09 | [Freedesktop SDK](https://freedesktop-sdk.gitlab.io/documentation/wiki/Releases.html) | "2027/09" and "2028/09" | 2026-12-27 | 2027-06-27 |
| `las-spawn` | `--host` leaves the sandbox | [flatpak-spawn](https://docs.flatpak.org/en/latest/flatpak-command-reference.html) | "Run the command unsandboxed on the host." | 2026-12-27 | 2027-12-27 |
| `las-polkit` | Installing for all needs an administrator; updating doesn't | [Policy](https://raw.githubusercontent.com/flatpak/flatpak/main/system-helper/org.freedesktop.Flatpak.policy.in) | "Normal users need admin authentication to install software" and "Normal users do not require admin authentication to update an" | 2026-12-27 | 2027-12-27 |
| `las-subset` | Verified programs only | [Flathub](https://docs.flathub.org/docs/for-users/installation) | "Only allow verified apps" | 2026-12-27 | 2027-12-27 |
| `las-codecs` | Codecs come with the runtime | [Extensions](https://docs.flatpak.org/en/latest/extension.html) | "patented codecs can use flatpak mask" | 2026-12-27 | 2027-08-27 |
| `las-window` | How a desktop finds the entry | [Qt](https://doc.qt.io/qt-6/qguiapplication.html) | "needed by the windowing system" | 2026-12-27 | 2027-12-27 |
| `las-fuse2` | Fedora's Atomic desktops dropped FUSE 2 in 44 | [Fedora change](https://fedoraproject.org/wiki/Changes/AtomicDesktopDropFuse2) | "officially support AppImage nor recommend using it" and "do not require the fuse2 libraries anymore" | 2026-12-27 | 2027-12-27 |
| `las-gearlever` | Updates by hand on Bazzite | [Bazzite](https://docs.bazzite.gg/Installing_and_Managing_Software/AppImage/) | "upgrades will still need to be applied manually" | 2026-12-27 | 2027-06-27 |
| `las-glibc` | Older systems can't run a newer build | [PyInstaller](https://pyinstaller.org/en/stable/usage.html) | "always build your app on the oldest version of" | 2026-12-27 | 2027-12-27 |
| `las-ldpath` | Restore the library path first | [PyInstaller](https://pyinstaller.org/en/stable/runtime-information.html) | "restore the original path before creating the subprocess" | 2026-12-27 | 2027-12-27 |
| `las-uaccess` | How to write the rule | [systemd news](https://raw.githubusercontent.com/systemd/systemd/main/NEWS) | "a number smaller than 73" and "does not work since v258" | 2026-12-27 | 2027-12-27 |
| `las-deb` | What a third-party repository can do | [Debian wiki](https://wiki.debian.org/DebianRepository/UseThirdParty) | "command as root" and "MUST point to a file, and not a fingerprint" | 2026-12-27 | 2027-12-27 |
| `las-fapolicyd` | Allow-listing refuses home folders | [fapolicyd](https://raw.githubusercontent.com/linux-application-whitelisting/fapolicyd/main/README.md) | "prevents execution from /tmp, /var/tmp, and $HOME" | 2026-12-27 | 2027-12-27 |
| `las-ffmpeg` | LGPL, or GPL with some options | [FFmpeg](https://www.ffmpeg.org/legal.html) | "the GPL applies to all of FFmpeg" and "their licensing fees" | 2026-12-27 | 2027-12-27 |

## Sources

| Source | Used for | License |
|---|---|---|
| Flathub's and Flatpak's documentation | Flatpak | CC BY 4.0 |
| Fedora's and Debian's wikis, Bazzite | Each system | CC BY-SA or not stated: short quotes |
| PyInstaller, Qt, FFmpeg, systemd, fapolicyd | Each tool | Each project's own: short quotes |
