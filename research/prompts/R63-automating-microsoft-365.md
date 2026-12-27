# RESEARCH RUN R63: Automating Microsoft 365: Power Automate, Graph, SharePoint and Outlook

For the repository Samscreen/claude-code-skills · Prompt version 1 · Written 27 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills, an open format that Claude, Codex, GitHub Copilot, Cursor, Gemini CLI and others read: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 27 December 2026: if you run it later, use the day you run it as today.

It informs a new module, `microsoft-365-automation`, on programs and flows that send mail, move files, keep lists and start approvals. The skills already hold administering Microsoft 365 and its conditional access, email authentication (SPF, DKIM, DMARC), what to do when someone leaves, Word and Excel files made by code, and Google Workspace scripting, so leave those out except where automation changes the answer.

The reader is one developer who looks after automation for a company of 20 to 100 users on Microsoft 365 Business or E3, with an ERP system and SQL Server beside it, and who also has a personal Microsoft account at home. They work on two kinds of PC: their own at home, where they're the administrator, and a company's, where IT controls accounts, updates and what may run. Some run Windows 11 and some run Linux (Fedora or an immutable relative such as Bazzite, Ubuntu, Debian and Arch).

## Rules

1. Primary sources first: Microsoft Learn, the Microsoft 365 roadmap and message center posts that are public, the Graph changelog, Power Platform licensing guides, Microsoft Graph SDK repositories, PnP documentation, and Microsoft's security blog. Use secondary sources only where no primary source covers the point, and label them "secondary".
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

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R63 · FORM: research-result v1
Save as: R63-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match. End each with a small table: | Point | Windows 11 | Linux | Home PC | Company PC |
5. Tools: | Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about Graph permissions, Power Automate licensing, throttling and retired Exchange or SharePoint features, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Power Automate suits short flows a non-programmer will look after. Code on Graph suits anything with loops, tests or more than about 20 steps.
- A flow belongs to the person who made it, and stops when their account goes, unless a service principal or a shared owner holds it.
- Premium connectors, which include HTTP requests and SQL Server, need a paid license for each user or each flow.
- An app with application permissions can read every mailbox, unless it's held to some of them.
- `Sites.Selected` limits an app to named SharePoint sites.
- Certificates or managed identities are better than client secrets, which expire and stop a job without warning.
- Graph slows a caller down with 429 and `Retry-After`, and a client that ignores it is slowed for longer.
- Change notifications expire within days and have to be renewed, so a delta query is needed as a backstop.
- Basic sign-in for SMTP is ending, and many scanners and older programs still send mail that way.
- SharePoint 2013 workflows, add-ins and Azure ACS have been retired.
- Graph covers personal Microsoft accounts only in part, and Power Automate for a home account has fewer connectors.

## Questions

1. Choosing: Power Automate cloud flows, desktop flows, Logic Apps, Azure Functions, Office Scripts, PowerShell and a small service on Graph. A decision table by who looks after it, cost, limits, testing and version control, with licenses and prices today.
2. Graph done safely: delegated against application permissions, the least permission for common jobs (send as one mailbox, read one mailbox, one site, one team), holding an app to some mailboxes today, consent, certificates, managed and federated identities, and checking what existing apps can do.
3. SharePoint and OneDrive from code: lists against a database, item limits and indexed columns, large uploads, delta queries, change notifications, versions and retention, permissions inherited or broken, and syncing with a server's folder.
4. Mail and calendars from code: sending as a person or a shared mailbox, sending limits, attachments, reading a mailbox reliably without missing or repeating a message, approvals by mail or Teams, and what replaces SMTP sign-in for scanners and old programs, with dates.
5. Keeping it running: ownership when someone leaves, environments and solutions, version control, testing a flow, alerts when one stops or is switched off for not running, secrets that expire, throttling and retries, and doing each thing once when a step repeats.
6. Safety and records: data loss prevention policies for connectors, flows that send company data out, malicious app consent, logs of what an automation did and for how long they're kept, AI agents and assistants that act through the same permissions, and what a small company should switch off first.
