# RESEARCH RUN R67b: Linux PCs in a company that runs on Microsoft, and doing the job on them

For the repository Samscreen/claude-code-skills · Prompt version 3 · Written 27 December 2026, updated 28 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills, an open format that Claude, Codex, GitHub Copilot, Cursor, Gemini CLI and others read: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 27 December 2026: if you run it later, use the day you run it as today.

It informs a new module, `linux-pcs-at-work`. It's the first half of what the first R67 run didn't reach. The skills already hold dual boot, WSL, virtual machines and sharing between two PCs (from the first run), administering Windows Server and Active Directory, Microsoft 365 conditional access, protecting a company's PCs and the first hours of a break-in, and Linux administration, so leave those out except where a company's Linux desktop needs them.

The reader is the one IT person of a company of 20 to 100 users on Active Directory, Entra ID and Microsoft 365 that has, or is thinking of, one to five Linux PCs. They work on two kinds of PC: their own at home, where they're the administrator, and a company's, where IT controls accounts, updates and what may run. Some run Windows 11 and some run Linux (Fedora or an immutable relative such as Bazzite, Ubuntu, Debian and Arch).

## Rules

1. Primary sources first: Microsoft Learn (Intune for Linux, Entra ID, Microsoft Edge, Defender for Endpoint on Linux, Teams and Microsoft 365 system requirements), SSSD's, Samba's, Himmelblau's, Red Hat's, Ubuntu's, Fedora's and Universal Blue's documentation, systemd's and cryptsetup's, NetworkManager's, the browsers' own pages, LibreOffice's and ONLYOFFICE's, Wine's and CodeWeavers', and published accounts by organizations of their own moves. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. **Both systems, both places.** For every tool, command, path and recommendation, say whether it holds on Windows 11, on Linux, or on both, and give the equal where it doesn't. Say where the answer changes between a person's own PC and a company's: Windows Home against Pro and Enterprise, administrator rights, policy and updates IT controls, licenses that are free only for personal use, and company data. Write "the same on both" where you checked and it is, and "not found" where you couldn't tell.
7. **Any AI tool.** Where an answer involves an AI assistant or coding agent, give what holds for all of them first, then the differences for Claude, ChatGPT and Codex, Gemini, GitHub Copilot, Cursor, and models run on one's own PC. Don't answer for one vendor alone, and don't present one product's feature as if every tool had it.
8. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
9. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
10. Open every page you cite and copy the quote from the page itself, never from a search result's summary. In our last eighteen runs, of 480 checked claims 71 were wrong in whole or part and 61 more couldn't be used, mostly versions, dates, rates, and "not found" for things that exist.
11. Give a price, a limit or a speed only with its date, its plan or hardware, and what it was measured against. Label a vendor's own figures "vendor".
12. Depth over breadth. There are only four questions, so one run can finish them: answer each one fully before starting the next, and list what you didn't reach under "Not covered". Keep the facts table to the 40 facts that matter most, and leave out a version number that changes no advice. A quote you didn't copy from the opened page doesn't count as a source: open the page, or put the claim under "Not found".
13. Prefer a source that opens for anyone, with no sign-in and no script needed to show its text: a session opens every link again. Where GitHub holds the page's source, give its `raw.githubusercontent.com` link. List each page that refused you, with what you hoped to find there, under "Not found".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R67b · FORM: research-result v1
Save as: R67b-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match. End each with a small table: | Point | Windows 11 | Linux | Home PC | Company PC |
5. Tools: | Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about joining Linux to Entra ID, Intune's Linux support, Defender on Linux, and Office on Linux, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## Already settled (don't research these again; correct one only if a primary source now says otherwise)

- Dual boot, BitLocker, Secure Boot certificates, Fast Startup, WSL and Samba signing were checked in the first run.

## What we believe (confirm or correct each)

- Intune manages Ubuntu and Red Hat desktops in part: it checks compliance and sets little.
- Entra ID has no Microsoft-supported way to sign in to a Linux desktop itself, and Himmelblau is the open-source one.
- Joining Active Directory with SSSD and `realmd` is well supported, and gives Kerberos single sign-on to file shares and internal sites.
- Conditional access that requires a compliant device can be met on Linux only from Microsoft Edge.
- Teams, Outlook and Office on Linux are the web versions, and OneDrive has no Microsoft client there.
- LibreOffice opens most Word and Excel files, and breaks some layouts, macros and tracked changes.
- Drives, webcams, docks and fingerprint readers bought for Windows are the commonest cause of a Linux trial failing.
- Defender for Endpoint supports Linux desktops from version 101.26102.0001, on listed systems (Fedora 33 to 44), and no Microsoft page says whether Defender for Business, its small-company plan, covers them.
- No compliance rule or cyber insurer forbids Linux desktops, but each asks for proof of encryption, updates and endpoint protection that the usual tools don't collect from them.

## Questions

1. Identity: joining Active Directory (SSSD, realmd, Samba) and Entra ID (Himmelblau and anything Microsoft ships), single sign-on in the browser and to file shares, MFA and passkeys at the login screen, offline sign-in, and what happens when the person leaves. For each: supported by whom, on which distributions, and what fails on an image-based desktop.
2. Control and proof: what Intune does on Linux today, setting by setting; other tools a small company could run instead (Ansible, Fleet, Landscape, Satellite) with cost; LUKS with recovery keys kept by the company; Defender and other endpoint agents, with which plan covers a Linux desktop and its price, and whether an image-based desktop is supported; updates; Wi-Fi with 802.1X, certificates and VPN clients; and what cyber insurers and common audit lists (CIS, NIST SP 800-171) actually ask, and how to show it from Linux.
3. The job itself: Microsoft 365 in each browser, what the web versions of Word, Excel, Outlook and Teams still lack, Teams calls and screen sharing on Wayland, file fidelity in LibreOffice and ONLYOFFICE with any measured comparisons, ERP and CAD clients, and running one Windows program by Wine, CrossOver, a virtual machine or a published remote app, with licenses.
4. Evidence: organizations that moved some or all desks to Linux, or moved back, with numbers, dates and their stated reasons; which jobs fit and which don't; the full cost, support time included; and a trial plan of about a month with the checks that should end it.
