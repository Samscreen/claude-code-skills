# RESEARCH RUN R82: Shop safety beyond the machine: lifting, hot work, chemicals, power and records

For the repository Samscreen/claude-code-skills · Prompt version 1 · Written 28 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills, an open format that Claude, Codex, GitHub Copilot, Cursor, Gemini CLI and others read: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 28 December 2026: if you run it later, use the day you run it as today.

It informs a new module, `shop-safety-program`, in a skill on metal fabrication. The skills already hold guarding a machine, lockout, noise and welding fume. Everything around the machine is missing: moving heavy plate, fire, chemicals, electricity, air, and the records OSHA asks for.

The reader runs or works in a metal fabrication shop of 20 to 200 people in the US that buys plate, sheet, bar and wire, cuts with plasma and oxy-fuel, bends, punches, welds and assembles, and has no safety, legal or engineering department to ask. They work on two kinds of PC: their own at home, where they're the administrator, and a company's, where IT controls accounts, updates and what may run. Some run Windows 11 and some run Linux (Fedora or an immutable relative such as Bazzite, Ubuntu, Debian and Arch).

## Rules

1. Primary sources first: OSHA's standards as published on ecfr.gov (29 CFR 1904, 1910 and the parts it names), OSHA's own directives, letters of interpretation, small-business handbook and citation statistics, NIOSH, the CSB's reports, BLS injury figures, the makers' operator manuals, and the scopes of ASME B30, NFPA 51B, 70E and 660 and ANSI Z49.1 on their publishers' free pages. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. **Both systems, both places.** For every tool, command, path and recommendation, say whether it holds on Windows 11, on Linux, or on both, and give the equal where it doesn't. Say where the answer changes between a person's own PC and a company's: Windows Home against Pro and Enterprise, administrator rights, policy and updates IT controls, licenses that are free only for personal use, and company data. Write "the same on both" where you checked and it is, and "not found" where you couldn't tell.
7. **Any AI tool.** Where an answer involves an AI assistant or coding agent, give what holds for all of them first, then the differences for Claude, ChatGPT and Codex, Gemini, GitHub Copilot, Cursor, and models run on one's own PC. Don't answer for one vendor alone, and don't present one product's feature as if every tool had it.
8. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
9. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
10. Open every page you cite and copy the quote from the page itself, never from a search result's summary. In our last eight runs, of 218 checked claims 30 were wrong in whole or part and 28 more couldn't be used, mostly versions, dates, and "not found" for things that exist.
11. Give a price, a limit or a speed only with its date, its plan or hardware, and what it was measured against. Label a vendor's own figures "vendor".
12. Depth over breadth. There are only four questions, so one run can finish them: answer each one fully before starting the next, and list what you didn't reach under "Not covered". Keep the facts table to the 40 facts that matter most, and leave out a version number that changes no advice. A quote you didn't copy from the opened page doesn't count as a source: open the page, or put the claim under "Not found".
13. Prefer a source that opens for anyone, with no sign-in and no script needed to show its text: a session opens every link again. Where GitHub holds the page's source, give its `raw.githubusercontent.com` link. List each page that refused you, with what you hoped to find there, under "Not found".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R82 · FORM: research-result v1
Save as: R82-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match. End each with a small table: | Point | Windows 11 | Linux | Home PC | Company PC |
5. Tools: | Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about crane and forklift inspection intervals, who may certify a forklift driver, how long a fire watch lasts, which injuries are recordable, and compressed-air pressure limits, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Moving material hurts more people in a fabrication shop than the machines do.
- An employer certifies its own forklift drivers, after training and an evaluation on the truck and in the place they'll use it, at least every three years.
- Slings, chains, magnets, clamps and below-the-hook devices need a check before each use and a recorded one at set intervals, and homemade lifters need rated and marked capacities.
- A fire watch stays at least 30 minutes after hot work by OSHA, and longer by NFPA 51B's current edition.
- Each chemical needs a safety data sheet people can reach on their shift, and the rule for labels and sheets changed in 2024, with dates still to come.
- A shop with more than 10 employees keeps the OSHA 300 log, posts the summary from February 1 to April 30, and may have to send it in electronically.
- Aluminum, and fine dust in a plasma table's collector, can burn or explode.
- Blowing off clothes or skin with shop air is dangerous at any pressure, and cleaning air is limited to 30 psi at the nozzle.

## Questions

1. Lifting and moving: overhead and jib cranes, slings, chains, hooks, plate magnets, clamps and homemade lifters; forklifts; rolling over and standing plate; storing plate, bar and gas cylinders. For each: what the rule asks (inspect, by whom, how often, what record), what goes wrong with measured shares, and a check a person can do in two minutes at the start of a shift.
2. Fire, dust, gas and air: a hot-work permit and fire watch for work away from the welding area, plasma and oxy-fuel table fires, water-table hydrogen, dust collectors and combustible dust, propane and oxygen storage and piping, flashback arrestors, and compressed air. Give a one-page permit that can be printed.
3. Chemicals and electricity: hazard communication after the 2024 update with each compliance date, safety data sheets, labels on small containers, coatings, galvanizing fume and cutting fluids, urethane and hot melt; and electrical work: who is qualified, arc-flash labels and studies, extension cords and temporary power, and when to stop and call an electrician.
4. The program and its records: which written programs a shop of this size must have and which are advice, the OSHA 300, 300A and 301 forms and who must send them in by when, training that must be recorded, what to do in the first hours after a serious injury and which must be reported in 8 or 24 hours, free help (OSHA's On-Site Consultation Program), state-plan differences, and a one-year calendar a single person can keep. Say what an AI tool can check from photographs, records or drawings, and what it mustn't decide.
