# RESEARCH RUN R62b: What each kind of shop machine really reports, and cheap ways to read the ones that don't

For the repository Samscreen/claude-code-skills · Prompt version 3 · Written 27 December 2026, updated 28 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills, an open format that Claude, Codex, GitHub Copilot, Cursor, Gemini CLI and others read: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 27 December 2026: if you run it later, use the day you run it as today.

It informs the existing module `machine-data`, which is nearly full, so expect a second module on machines by maker and kind. The module already holds MTConnect and OPC UA in general, Haas, Hypertherm, Siemens and Fanuc entry points, a collector that records its own gaps, and the rule to measure machines, not people. Other modules hold the machines' network, their upkeep, starting settings for everyday processes, and telling a real change from luck with few records.

The reader is one person in a fabrication shop of 20 to 200 people with plasma and oxy-fuel tables, press brakes, punches, welders, a milling machine and compressors of mixed ages. They work on two kinds of PC: their own at home, where they're the administrator, and a company's, where IT controls accounts, updates and what may run. Some run Windows 11 and some run Linux (Fedora or an immutable relative such as Bazzite, Ubuntu, Debian and Arch).

## Rules

1. Primary sources first: the machine makers' manuals and interface documents (Hypertherm, Mazak, Okuma, Haas, Heidenhain, Fanuc, Siemens, Mitsubishi, Trumpf, Amada, Bystronic, Lincoln Electric, Miller, Fronius, Atlas Copco), the MTConnect standard and its agent's source, OPC Foundation companion specifications, sensor and gateway makers' data sheets, NFPA, OSHA and IEC documents, state statutes and agency pages for monitoring law, and peer-reviewed studies. Use secondary sources only where no primary source covers the point, and label them "secondary".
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

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R62b · FORM: research-result v1
Save as: R62b-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match. End each with a small table: | Point | Windows 11 | Linux | Home PC | Company PC |
5. Tools: | Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about MTConnect data names, machine options, current sensors and monitoring law, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## Already settled (don't research these again; correct one only if a primary source now says otherwise)

- Hypertherm's EDGE Connect serves MTConnect on port 5134, on by default from Phoenix 10.21.
- Hypertherm's XPR has MTConnect, off by default and supplied as a kit; its serial protocol reads arc time and error history.
- Haas Next Generation controls serve MTConnect on port 8082; Fanuc's FOCAS and Siemens' OPC UA can write as well as read.
- Fitting a sensor inside a cabinet is work for a qualified person with the power locked out.

## What we believe (confirm or correct each)

- Hypertherm's MTConnect data has run state and program name, but no pierce count or fault code.
- Mazak and Okuma sell MTConnect support as an option on many controls and include it on the newest.
- Press brakes and punches rarely publish anything a third party can read.
- Welding makers sell their own monitoring services, and few let a shop read a power source directly.
- A clamp-on current sensor with a small gateway costs under $300 a machine and tells running from idle, not good from bad.
- No US federal law stops an employer from monitoring machines, and a few states require notice when people are monitored electronically.

## Questions

1. Cutting tables and machine tools: for Hypertherm, Mazak, Okuma, Haas, Heidenhain, Fanuc, Siemens and Mitsubishi, exactly which data items each publishes (run state, program, part count, alarms, arc or spindle time, pierces), by which interface and port, which option or version is needed, and what it costs. Quote a real `/probe` listing where one is public.
2. Press brakes, punches, lasers, welders and compressors: the same table for the main makers, what the maker's paid service gives, whether the raw data can be exported, and who owns it by the contract.
3. Machines with nothing to read: relay taps, stack-light readers, clamp-on current sensors, vibration sensors and cameras compared by cost, accuracy (with tests), installation rules, and what each can and can't tell. Name open-source gateways that keep the data in the building.
4. Using it well: published results of machine monitoring in small shops with figures and who paid for the study, what goes wrong in the first year, how few measures a small shop should watch, any evidence that control charts help, warranty and liability wording on third-party collectors, and state laws on monitoring people at work, with the notice each requires.
