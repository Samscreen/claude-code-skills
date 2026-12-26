# RESEARCH RUN R11b: Windows Server, PowerShell and C#, what R11 didn't reach

For the repository rmccann-hub/claude-code-skills · Prompt version 2 · Updated 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professional developers and administrators will judge it, so it must be current, precise and sourced. Today is 26 December 2026.

This run informs three existing modules: windows-admin, powershell-scripts and csharp-coding. It follows R11 (26 October 2026). They already cover support dates, SMB signing, Windows LAPS, Protected Users, Credential Guard, the end of Kerberos RC4 and NTLMv1, PowerShell 5.1 against 7, and .NET 10 and 11 support dates. .NET Framework, package lock files and cryptography are covered elsewhere, so leave them out.

## Rules

1. Primary sources first: Microsoft Learn, support.microsoft.com, Windows release health, and each project's own repository, release notes and advisories. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. For any setting that can lock people out or break clients, give the audit step that comes first and the way back.
7. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
8. Don't use document-sharing sites or unofficial copies of paid benchmarks.
9. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R11b · FORM: research-result v1
Save as: R11b-RESULT.md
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

- Windows Server 2025 domain controllers require LDAP signing by default in a new forest, and no Windows Server version enforces LDAP channel binding by default.
- Microsoft hasn't dated the release that turns network NTLM off by default, and IAKerb and Local KDC haven't shipped in a generally available update.
- Delegated managed service accounts (dMSA) need a Windows Server 2025 domain controller, and Microsoft fixed BadSuccessor, the dMSA takeover path, in August 2025 (CVE-2025-53779).
- Windows Server 2016 leaves extended support on 12 January 2027.
- Install-PSResource from PSResourceGet replaces Install-Module, and PowerShellGet 2.2.5 gets security fixes only.
- WinForms dark mode (Application.SetColorMode) is still experimental in .NET 10 and 11.

## Questions

### Priority

1. LDAP signing and channel binding: the defaults on 2025 domain controllers and on 2016 to 2022, in new and upgraded forests; the policies and registry values that require each; the Directory Service events that list clients that would break; and any enforcement change shipped in 2025 or 2026 updates.
2. NTLM's road to off: what has shipped of IAKerb, Local KDC and Kerberos-first Negotiate, in which update and for which versions; whether the next Windows Server LTSC has a name and date; and the audit events and policies that find NTLM use before it's disabled.
3. Service accounts and AD CS: gMSA against dMSA (requirements, functional level, migrating a standard service account); BadSuccessor and its fix; what ESC1 to ESC16 each mean and which ones Defender for Identity assesses; and strong certificate mapping's enforcement dates and current state from KB5014754.
4. Leaving Windows Server 2016: Extended Security Updates for it (price, term, how they're bought, with and without Azure Arc); supported in-place upgrade paths to 2022 and 2025; and what Microsoft says of upgrading a domain controller in place against adding a new one.
5. Installing modules on 5.1 and 7.6: PSResourceGet's current version; whether 7.6 ships it and how 5.1 gets it; PowerShellGet 2.x and 3.x status; Install-PSResource against Install-Module (scope, repository trust, version ranges, Save-PSResource for offline hosts); and PowerShell Gallery policy changes since 2025.

### Standard

6. WinForms and WPF on .NET 10 and 11: dark mode and WPF's Fluent theme, and whether each is still experimental; high DPI (ApplicationHighDpiMode, PerMonitorV2); what .NET 11 changed for WinForms; CsWin32's current version; and toast notifications from an unpackaged app.
7. .NET 11 as shipped: the final "What's new in C# 15" (unions and closed: shipped or preview), the breaking-changes list, and the analyzer rules a .NET 11 SDK adds under AnalysisLevel latest-Recommended that would fail a net10.0 build treating warnings as errors.
8. Baselines and Group Policy: the current Windows Server 2025 security baseline's version and date, OSConfig's status, the CIS Windows Server 2025 benchmark's version, and MS16-072's effect on GPO security filtering (which group needs Read).
