# RESEARCH RUN R43: Running a small internal tool on a Windows machine

For the repository rmccann-hub/claude-code-skills · Prompt version 2 · Written 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 26 December 2026: if you run it later, use the day you run it as today.

This run informs a new module on keeping an internal web tool alive on Windows, and part of one on a local reporting copy of a cloud business system. The skills already hold writing, testing, packaging and releasing the code, Windows installers and code signing, Windows Server upgrades, Active Directory, NTLM and LDAP signing, certificate services, backup and recovery in general, SQL and transactions, logging, and wall displays, so leave those out. The reader is one developer at a company of 20 to 200 people who has built a web app in Python or C#, used by 5 to 50 people inside the building, and runs it on one Windows PC or server joined to a local Active Directory. Today it may run in a console window someone has to leave open.

## Rules

1. Primary sources first: Microsoft Learn, each project's own documentation, repository and releases page (WinSW, NSSM, Servy, Shawl, Caddy, Uvicorn, Waitress, Hypercorn, Litestream and any other you name), SQLite's documentation, and Python's. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
7. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
8. Open every page you cite and copy the quote from the page itself, never from a search result's summary. In our last 23 runs about one checked claim in five didn't match its source, mostly versions, dates and "not found" for things that exist.
9. Don't quote or summarize iso.org or ASTM's standards: both bar AI use of their content. Name the standard and cite someone else who describes it. Never link an unofficial copy of a standard or a manual.
10. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R43 · FORM: research-result v1
Save as: R43-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Tools: | Tool | Purpose | Current version | Released | Install or run command | License | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make when they set up Windows services, IIS or scheduled tasks, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- NSSM's last stable release is 2.24, from 2014, and it still works on Windows 11 and Windows Server 2025, but nobody maintains it.
- WinSW 2.x is maintained enough to use, and its version 3 never left pre-release.
- A scheduled task set to run at startup, whether or not anyone is signed in, is a fair stand-in for a service, but it stops after three days unless that limit is turned off, and restarts only as its failure settings say.
- HttpPlatformHandler lets IIS run a Python web app, and Microsoft still supports it. With a reverse proxy instead, IIS needs URL Rewrite and Application Request Routing, and the app has to be told the user's name safely.
- IIS with Windows Authentication signs in domain users with no password box, uses Kerberos where the service name is registered, and falls back to NTLM otherwise.
- A service should run as a group managed service account, not as a person or as LocalSystem.
- Copying a live SQLite file isn't a backup. The backup API or VACUUM INTO is, and a database in WAL mode must not sit on a network share.
- PyInstaller's one-file programs unpack to a temporary folder at each start, which matters when the program runs as a service.

## Questions

### Priority

1. Keeping it running: Windows service, scheduled task or IIS, compared for a Python app and for an ASP.NET Core app. For each: starting before anyone signs in, restarting after a crash, stopping cleanly so no work is lost, one instance only, the account it runs as, and where its output goes. Which service wrappers are maintained today, with each one's last release, open security problems and license.
2. Sign-in: how an internal app learns who the user is on a domain. IIS Windows Authentication in front of a Python app and in front of Kestrel, how the name reaches the app, how a header is forged when the app's own port is left reachable, browser settings, Kerberos service names, and what Microsoft's retirement of NTLM changes. When Entra ID sign-in is simpler.
3. HTTPS inside the building: a certificate from the company's own authority against a public one validated through DNS, the lifetimes public authorities now allow and the dates they shrink, renewing without a person, and what happens in browsers when an internal app stays on plain HTTP.
4. Knowing it's down, stale or wrong before the users do: a health address, what should check it when there's no monitoring product, alerting by email or Teams now that Microsoft has retired old connectors and basic sign-in for SMTP, and a data age that a stopped feed can't fake.
5. Updating and going back: replacing the program while people use it, keeping the previous version ready, database changes that the old version can still read, backing up SQLite and settings with a restore tested, and a one-page handover so someone else can restart, restore and update it. Give the page's contents.

### Standard

6. A local reporting copy of a cloud business system: pulling only what changed, catching deletions, reconciling totals, limits on calls and licenses, showing the data's age, and withdrawing a number that was wrong. Say when a copy isn't worth having.
7. One PC or something else: a desktop left on, a small server, a virtual machine, a container on Windows Server, or Azure App Service, with yearly cost and what each needs from a two-person IT team. Include sleep, updates and automatic restarts, power loss, and who can sign in.
8. Defender, firewall rules, SmartScreen, Smart App Control and app control policies: what blocks an unsigned internal program or a script, and the narrowest exception.
