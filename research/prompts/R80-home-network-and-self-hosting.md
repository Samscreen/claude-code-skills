# RESEARCH RUN R80: A home network, storage and services of one's own that keep working

For the repository Samscreen/claude-code-skills · Prompt version 2 · Written 28 December 2026, updated 28 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills, an open format that Claude, Codex, GitHub Copilot, Cursor, Gemini CLI and others read: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 28 December 2026: if you run it later, use the day you run it as today.

It informs a new module, `home-server-and-network`. The skills already hold Linux containers, Bazzite, dual boot, network security for a company, backups and PC protection for a company, and ripping music and video discs. Nothing covers the home: the router, a place to keep files and media, and services a person runs for their family.

The reader is a capable home user who isn't a network engineer, looks after a household's PCs and phones, and wants to own their files rather than rent space for them. They work on two kinds of PC: their own at home, where they're the administrator, and a company's, where IT controls accounts, updates and what may run. Some run Windows 11 and some run Linux (Fedora or an immutable relative such as Bazzite, Ubuntu, Debian and Arch).

## Rules

1. Primary sources first: router and NAS makers' documentation and support-end lists, OpenWrt, OPNsense, TrueNAS, Unraid, Debian and Fedora documentation, each self-hosted project's own documentation, release notes and license, CISA and NCSC home network guides, the FCC on routers, WireGuard and Tailscale documentation, and drive-failure data with its method. Use secondary sources only where no primary source covers the point, and label them "secondary".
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

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R80 · FORM: research-result v1
Save as: R80-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match. End each with a small table: | Point | Windows 11 | Linux | Home PC | Company PC |
5. Tools: | Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about RAID as a backup, opening ports, end-of-life routers, licenses that changed, and phone photo backup, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- RAID keeps a server running and isn't a backup.
- Nothing at home should be opened to the internet when a mesh VPN such as Tailscale or plain WireGuard does the job.
- The router is the device most often left past its last update.
- An old office PC running Linux is a better first server than a new NAS, except for its power use.
- Jellyfin is the open choice for one's own films and music, and Plex has moved features behind payment.
- Immich is ready to replace a cloud photo library, provided there's a second copy elsewhere.
- Smart-home devices belong on a separate network, and many stop working properly when they're put there.
- The family has to be able to get their files if the person who runs it can't.

## Questions

1. The network: choosing a router by how long it gets updates, open firmware or the maker's, Wi-Fi that covers the house, separate networks for guests and smart devices and what breaks, DNS filtering, and reaching home from outside with no open port. Give a safe setup for one evening and one for a weekend.
2. Where files live: an old PC, a NAS or a mini PC compared by price, noise and power used in a year; TrueNAS, Unraid, Synology and plain Linux; drives, file systems and checks for silent damage; and a backup of it all with one copy elsewhere, encrypted, restored as a test, and its yearly cost.
3. What to run: media (Jellyfin, Plex, Navidrome), photos (Immich and others), files and calendars (Nextcloud and lighter ones), passwords, and home automation. For each: license, last release, what it needs, phones and TVs it reaches, how it updates and what an update has broken, and getting everything back out.
4. Keeping it running: containers with Compose or Podman Quadlets, updates that don't break at night, knowing when it's down, power cuts, moving to a new machine, writing it down so somebody else can keep it going, and what people who stopped self-hosting gave as their reason.
