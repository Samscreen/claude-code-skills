# RESEARCH RUN R62: Getting data off shop machines: run time, starts, faults and alarms

For the repository Samscreen/claude-code-skills · Prompt version 1 · Written 27 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills, an open format that Claude, Codex, GitHub Copilot, Cursor, Gemini CLI and others read: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 27 December 2026: if you run it later, use the day you run it as today.

It informs a new module, `machine-data`, on reading what a plasma table, a machining center, a press brake or a welder already knows and turning it into numbers people can use. The skills already hold separating a machine network from the office network, keeping an old controller safe, wall displays, charts, scheduling, SQL and logging, so leave those out except where reading a machine changes the answer.

The reader is one developer in a metal fabrication shop with 5 to 20 machines of mixed age and make. The first questions are arc hours, pierce counts, run time against standing time, fault codes with their times, and alarms. They work on two kinds of PC: their own at home, where they're the administrator, and a company's, where IT controls accounts, updates and what may run. Some run Windows 11 and some run Linux (Fedora or an immutable relative such as Bazzite, Ubuntu, Debian and Arch).

## Rules

1. Primary sources first: the MTConnect Institute's standard, schemas and agent, the OPC Foundation's specifications and companion specifications, controller makers' documentation (Hypertherm's CNC and power supplies, Fanuc FOCAS and MTConnect, Siemens, Haas, Mazak, Heidenhain, Mitsubishi, Beckhoff), Modbus and MQTT specifications, NIST publications, CISA and the UK's NCSC on machine networks, ISO 22400 as described by free sources, and peer-reviewed studies of machine monitoring. Use secondary sources only where no primary source covers the point, and label them "secondary".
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

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R62 · FORM: research-result v1
Save as: R62-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match. End each with a small table: | Point | Windows 11 | Linux | Home PC | Company PC |
5. Tools: | Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about MTConnect, OPC UA, FOCAS, Modbus, OEE and reading a controller's log files, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- MTConnect only reads, which makes it the safest first choice, and OPC UA can also write.
- Many machining centers since about 2015 can give MTConnect or OPC UA, often as a paid option that has to be switched on.
- Plasma cutting has no companion specification of its own that machines in the field use, so its data comes from the controller's files, its serial or network port, or a sensor.
- A current clamp on the main cable gives run time from any machine, whatever its age, without touching its controller.
- A counter that's been reset or rolled over looks like a sudden loss, so store raw readings and work out differences later.
- A controller's clock is often wrong, so stamp each reading on the collector as well.
- A stop with no reason attached is worth little, and people stop entering reasons when the list has more than about ten.
- OEE compares badly between different machines and pushes people to game it. Run time and lost time with reasons are more useful in a job shop.
- Reading a controller too often can slow it, so once a second is plenty for run state and once a minute for counters.
- Connecting a data collector to a machine doesn't void its warranty if it only reads, but changing the controller's software might.

## Questions

1. What each kind of machine offers: machining centers, plasma and oxy-fuel tables, lasers, press brakes, welders and robots, by the main controller makers. For each: the ways to read it (MTConnect, OPC UA, a maker's library, files, serial, discrete signals), whether it's an option to buy, what it gives, and how to find out what a given machine has.
2. MTConnect and OPC UA in practice today: current versions, the free agents, servers and client libraries and their state, how to try each on a simulator, security settings that matter, and which to choose with a mixed shop.
3. Machines that offer nothing: current clamps, stack-light sensors, relay taps, pulse counters and cameras. What each can and can't tell, accuracy, cost, who may fit one under US electrical safety rules, and reading a controller's log files or screen instead.
4. Storing and trusting it: a data model for state changes, counters, faults and jobs, resets and rollovers, clocks, gaps when the network drops, how long to keep what, a database that suits 20 machines, and tying a machine's time to a job in an ERP system.
5. Collecting safely: read-only connections, one collector between the machine network and the office, polling rates, what has gone wrong when a collector disturbed a machine, warranty and service agreements, and running the collector on Windows or Linux as a service that restarts by itself.
6. What to do with it: which few numbers helped a small shop in published studies, with effect sizes, what makes operators trust or resent it, privacy and labor rules on watching people through machines in the US, and finding patterns in faults (time of day, hours on a consumable, position on the table) without fooling yourself.
