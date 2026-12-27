# RESEARCH RUN R65: Shipping a desktop program on Linux

For the repository Samscreen/claude-code-skills · Prompt version 1 · Written 27 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills, an open format that Claude, Codex, GitHub Copilot, Cursor, Gemini CLI and others read: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 27 December 2026: if you run it later, use the day you run it as today.

It informs a new module, `linux-app-shipping`, beside an existing one on shipping Windows programs. The skills already hold shipping on Windows (installers, code signing, SmartScreen, updates), Python packaging, one program for both systems (paths, names, line endings), GNOME and KDE guidelines, supply-chain attestations and release notes, so leave those out except where Linux changes the answer.

The reader is one developer who ships desktop programs in Python with Qt, in C, C#, Rust or TypeScript, for a few to a few thousand users, and wants each to install with a double-click or one command. They work on two kinds of PC: their own at home, where they're the administrator, and a company's, where IT controls accounts, updates and what may run. Some run Windows 11 and some run Linux (Fedora or an immutable relative such as Bazzite, Ubuntu, Debian and Arch).

## Rules

1. Primary sources first: Flatpak's, Flathub's, AppImage's, Snapcraft's, Fedora's, Debian's, Arch's, openSUSE Build Service's and Nix's documentation, freedesktop.org specifications, Universal Blue's and Bazzite's documentation, systemd's documentation, glibc's release notes, Distrobox's and Podman's documentation, and PyInstaller's, Nuitka's, Tauri's, Electron's and .NET's packaging pages. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. **Both systems, both places.** For every tool, command, path and recommendation, say whether it holds on Windows 11, on Linux, or on both, and give the equal where it doesn't. Say where the answer changes between a person's own PC and a company's: Windows Home against Pro and Enterprise, administrator rights, policy and updates IT controls, licenses that are free only for personal use, and company data. Write "the same on both" where you checked and it is, and "not found" where you couldn't tell.
7. **Any AI tool.** Where an answer involves an AI assistant or coding agent, give what holds for all of them first, then the differences for Claude, ChatGPT and Codex, Gemini, GitHub Copilot, Cursor, and models run on one's own PC. Don't answer for one vendor alone, and don't present one product's feature as if every tool had it.
8. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
9. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
10. Open every page you cite and copy the quote from the page itself, never from a search result's summary. In our last four runs about one checked claim in four was wrong in whole or part, mostly versions, dates and "not found" for things that exist.
11. Give a price, a limit or a speed only with its date, its plan or hardware, and what it was measured against. Label a vendor's own figures "vendor".
12. Depth over breadth. There are six questions: answer each one fully before starting the next, and list what you didn't reach under "Not covered". A quote you didn't copy from the opened page doesn't count as a source: open the page, or put the claim under "Not found".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R65 · FORM: research-result v1
Save as: R65-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match. End each with a small table: | Point | Windows 11 | Linux | Home PC | Company PC |
5. Tools: | Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about AppImage, Flatpak, glibc, desktop entries, Wayland and immutable systems, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Flatpak is the first choice for a program with a window, since it works on every distribution, updates itself and is what immutable systems expect.
- AppImage suits a single download with no installation, but updates, menus and signing are the developer's to add.
- An AppImage made on a new distribution fails on an older one, because of glibc, so build on the oldest one supported.
- Type 2 AppImages once needed FUSE 2, which Ubuntu 22.04 and later don't install, and the newer static runtime doesn't need it.
- A program in a Flatpak can't run a tool on the host or in a container without a wide permission.
- Flathub reviews each new program and rebuilds it from source, and has rules on programs made with AI.
- Snap matters mainly on Ubuntu.
- A `.deb` and an `.rpm` are worth making only when users ask or the program needs system services.
- Under Wayland the desktop file's name has to match the program's application ID, or the icon and window grouping are wrong.
- Tray icons, global shortcuts, screen capture and window positions work differently on Wayland, and portals are the way to most of them.
- Few Linux users check a signature, so attestations and a repository's own signing matter more than a GPG file beside the download.

## Questions

1. Choosing a format: Flatpak, AppImage, Snap, `.deb`, `.rpm`, AUR, Homebrew on Linux, Nix, a container and pipx or uv. What each needs from the developer and the user, size, start-up time, updates, sandbox, and which each main distribution and immutable system favors today.
2. Flatpak from start to finish: manifest, runtimes and their support dates, Python with Qt, .NET, Rust and Electron, permissions and portals, Flathub's submission, review and rules today, a repository of one's own, a single-file bundle, and offline or company use.
3. AppImage from start to finish: today's runtime and tools, building on an old base in CI, glibc and libstdc++, FUSE, desktop integration, updates by zsync, signing, Qt plugins and graphics drivers, arm64, and known failures on immutable systems.
4. Fitting the desktop: desktop entries, icons, AppStream metadata, MIME types, D-Bus activation, the tray, notifications, autostart, file dialogs, fractional scaling, dark mode, Wayland against X11, and a check for each on GNOME and KDE.
5. Programs that need something outside: calling a tool on the host or inside Distrobox or Podman, optical drives, USB and serial devices, udev rules and groups, system services, ffmpeg and patent-limited codecs, and finding out at start-up what's missing and saying so.
6. Updates, trust and support: update methods compared, signing and attestations, checksums, crash reports, which distributions and versions to test and how in CI and virtual machines, telling users about an end of support, and a company PC where users can't install software.
