# RESEARCH RUN R41: Building, signing and shipping Windows desktop apps

For the repository rmccann-hub/claude-code-skills · Prompt version 1 · Written 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professional developers will judge it, so it must be current, precise and sourced. Today is 26 December 2026.

This run informs a new module on Windows desktop apps, in Python and in C#. The skills already cover C# and Python language rules, Python packaging for PyPI, window and dialog behavior, WCAG, GUI test drivers and GitHub Actions security, so leave those out. The reader is a small company or a single developer shipping an internal tool or a small public app, with no dedicated release team.

## Rules

1. Primary sources first: Microsoft Learn, the CA/Browser Forum, each certificate authority's own pages, and each project's own documentation, release notes and advisories. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. Prices: give the amount, the currency, what it covers and the date you read it.
7. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution. For each tool, name its license and any fee for commercial use.
8. Never recommend turning off SmartScreen, Defender or another protection as a fix.
9. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R41 · FORM: research-result v1
Save as: R41-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Tools: | Tool | Purpose | Current version | Released | Install or run command | License | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI coding assistants make, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Publicly trusted code signing certificates must keep their private key on certified hardware or in a cloud service, and their maximum life was cut to about 15 months in 2026.
- An extended validation (EV) certificate no longer gives an app instant SmartScreen reputation.
- Microsoft's cloud signing service, once called Trusted Signing, is the cheapest route for a small US company, and it has eligibility limits.
- PyInstaller's one-file programs draw more antivirus false positives than its one-folder programs.
- WinForms dark mode (Application.SetColorMode) stopped being experimental in .NET 10. WPF's ThemeMode is still experimental in .NET 11.
- An app with no package identity can show Windows notifications only after it registers itself.

## Questions

### Priority

1. Code signing today: the CA/Browser Forum's current rules on key storage and certificate life; Microsoft's cloud signing service (current name, price, who is eligible, countries, and how long identity checks take); the main alternatives, with prices, including any free one for open-source projects; timestamping, and what happens to a signed program when its certificate expires.
2. SmartScreen and antivirus: how SmartScreen reputation is earned now, by file and by publisher; whether EV still matters; Smart App Control's treatment of unsigned programs, and which Windows versions have it on; how to report a false positive to Microsoft; and what PyInstaller's and Nuitka's own docs advise.
3. Turning Python into a Windows program: PyInstaller, Nuitka, Briefcase and cx_Freeze compared: current version, Python versions supported (3.15 among them), one-file against one-folder, start-up time, data files, licenses and commercial limits, reproducible builds, and past security advisories.
4. Installers and updates: MSIX with App Installer, WiX, Inno Setup, NSIS and Velopack compared: current version, license and any fee, per-user install without administrator rights, automatic updates, uninstalling cleanly, and signing. Also what submitting to winget needs.
5. How a .NET desktop app looks right: WinForms dark mode and its known gaps, high-DPI settings for WinForms and WPF, WPF's Fluent theme and its status, and WinUI 3 with the Windows App SDK (current version, support dates, unpackaged apps).

### Standard

6. Publishing a .NET desktop app: self-contained against framework-dependent, single file, trimming and Native AOT, and which of them WinForms and WPF support in .NET 10 and 11.
7. Notifications, starting with Windows, and a single running copy: the documented way to do each from an unpackaged app.
8. Where files go: Microsoft's guidance on Program Files, ProgramData, AppData Local and Roaming, for settings, logs, databases and caches, and what an upgrade or uninstall should leave.
9. Signing in GitHub Actions with no stored key or password: which services support a workflow's own identity token, with each vendor's own example.
