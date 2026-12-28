# RESEARCH RUN R78: What the December runs left out: Linux packages, app approvals, IIS under load, and three model bills

For the repository Samscreen/claude-code-skills · Prompt version 3 · Written 28 December 2026, updated 28 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills, an open format that Claude, Codex, GitHub Copilot, Cursor, Gemini CLI and others read: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 28 December 2026: if you run it later, use the day you run it as today.

It informs five existing modules: `linux-app-shipping`, `microsoft-365-automation`, `load-testing`, `python-web-apps` and `ai-running-costs`. Each question is one that R61, R63, R64, R65 or R69 couldn't reach. Those modules already hold Flatpak, AppImage, icons, updates and signing on Linux; Power Automate, Microsoft Graph and limiting an app to one mailbox; k6, Locust, closed and open load, and the knee of a curve; and plans, prompt caching and spending limits for Anthropic, OpenAI and Google. Leave those out except where a primary source says one is now wrong.

The reader is one person who builds and looks after software for a small company, usually with an AI coding agent, on Windows 11 and Linux. They work on two kinds of PC: their own at home, where they're the administrator, and a company's, where IT controls accounts, updates and what may run. Some run Windows 11 and some run Linux (Fedora or an immutable relative such as Bazzite, Ubuntu, Debian and Arch).

## Rules

1. Primary sources first: Debian's, Fedora's, Ubuntu's (Snapcraft), Arch's (AUR), Homebrew's, systemd's and Nuitka's documentation, Microsoft Learn (Entra ID consent, Power Automate for desktop, IIS, HTTP.sys, Conditional Access), Microsoft's security blog, CISA, Epicor's own statements where public, k6's, Locust's and wrk's documentation, the HTTP/2 and HTTP/3 RFCs, and Mistral's, DeepSeek's and Microsoft Foundry's own price and billing pages. Use secondary sources only where no primary source covers the point, and label them "secondary".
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

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R78 · FORM: research-result v1
Save as: R78-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match. End each with a small table: | Point | Windows 11 | Linux | Home PC | Company PC |
5. Tools: | Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about when a `.deb` is worth making, Snap's rules, who can approve an app in Entra ID, IIS's limits, and list prices, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- A `.deb` or `.rpm` is worth making only when a program needs a system service, a driver, or a company's own package server.
- Snap matters mainly on Ubuntu.
- Nuitka makes a faster start than PyInstaller, and a longer build.
- Letting only administrators approve apps in Entra ID, with a request form, stops most consent phishing.
- An unattended desktop flow needs its own licensed account and a PC that stays signed in, and breaks when the screen changes.
- IIS on Windows Server queues 1,000 requests for each application pool, then answers 503.
- IIS can sign people in with Windows accounts and pass the name to a Python app behind it, if only IIS can reach the app's port. Microsoft's `ms-identity-python` covers Django, Flask and Quart, and not FastAPI.
- A load test run from the server itself measures both programs.
- DeepSeek's and Mistral's prices are far below the largest makers', and their terms on data differ.

## Questions

1. Linux packages beyond Flatpak and AppImage: `.deb`, `.rpm`, Snap, Homebrew, the AUR, and Nuitka against PyInstaller; what each needs to build, sign, update and remove; systemd services, timers and per-user units; what an image-based desktop accepts; and a table that picks one by the kind of program.
2. Microsoft 365: consent phishing with dated cases, who may approve an app, publisher checks and the request process, finding and removing apps already approved; unattended desktop flows, with licenses, sign-in, locked screens and failures; and Conditional Access for apps that sign in with no person.
3. Web tools under load on Windows: IIS and HTTP.sys queues, application pool settings and recycling, ASP.NET Core and Python behind IIS, signing people in to a small Python app there (Windows accounts through IIS, or Entra ID, with the set-up for FastAPI and Flask), what HTTP/2 and HTTP/3 change for a page that polls, the test PC's own limits on Windows and Linux, and a safe written plan for testing a tool that reads a live ERP.
4. Three more model bills: Mistral, DeepSeek and Microsoft Foundry, with today's prices, caching, batch, limits that stop spending, where data is held, training on it, and use at work; then dated, first-hand accounts of large surprise bills, their cause and what each maker refunded.
