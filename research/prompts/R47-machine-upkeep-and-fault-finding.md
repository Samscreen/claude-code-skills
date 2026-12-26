# RESEARCH RUN R47: Keeping shop machines running and finding faults that come and go

For the repository rmccann-hub/claude-code-skills · Prompt version 1 · Written 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 26 December 2026: if you run it later, use the day you run it as today.

This run informs a new module on maintenance and fault finding for shop machines, with one section on plasma tables. The skills already hold cut charts, gases, amperage, consumable life by type, pierce limits and cut quality for plasma and oxyfuel, root cause analysis for bad parts, and statistics for small samples, so leave those out. The reader is the maintenance person, or the manager doing that job, in a US metal fabrication shop of 20 to 200 people. They look after CNC cutting tables, mills, press brakes, presses, welders and compressors, and have manuals, a multimeter and a spreadsheet, but no maintenance software and no controls engineer.

## Rules

1. Primary sources first: machine, plasma and drive makers' manuals and service bulletins on their own sites (Hypertherm, ESAB, Kjellberg, Lincoln, Koike, Messer, Haas, Mazak, Siemens, Fanuc, Rockwell and others), the published reliability studies themselves, NASA's and the US military's public maintenance guides, NFPA's free pages, the National Electrical Code's free view, and OSHA for electrical work. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every manual, give its document number, revision and date. For software, give the current version, its release date and its price. For standards, give the current edition.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
7. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
8. Open every page you cite and copy the quote from the page itself, never from a search result's summary. In our last 23 runs about one checked claim in five didn't match its source, mostly versions, dates and "not found" for things that exist.
9. Don't quote or summarize iso.org or ASTM's standards: both bar AI use of their content. Name the standard and cite someone else who describes it. Never link an unofficial copy of a standard or a manual.
10. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R47 · FORM: research-result v1
Save as: R47-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Tools and instruments: | Tool | Purpose | Current version or model | Price and date | License | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about machine maintenance, grounding and electrical noise, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Most failures aren't related to age. In the airline study behind reliability-centered maintenance, only about one component type in ten showed a clear wear-out age, so replacing good parts on a schedule often doesn't help and sometimes causes faults.
- Wear parts on a cutting table are the exception, and should be counted by arc hours, starts or pierces, not by calendar date.
- "Reactive maintenance costs three to five times as much as planned" is repeated everywhere, with no study behind it that a reader can check.
- For a fault that comes and goes, writing down where, when and at what setting each one happened finds the cause faster than swapping parts.
- Swapping parts without a test makes a fault that comes and goes harder to find, because it often goes quiet for a while by itself.
- Plasma makers want a star ground: table, gantry, power supply and controls each run to one point, with a ground rod nearby. Joining them in a chain adds noise.
- A ground rod doesn't clear an electrical fault and isn't a replacement for the equipment grounding conductor.
- Moving cables on a gantry table fail inside the insulation where they bend, so a fault that clusters at one position on the rail points to the cable or hose before it points to a circuit board.

## Questions

### Priority

1. Finding a fault that comes and goes: a step-by-step method a non-engineer can follow, with the evidence behind it. Cover what to record, comparing good runs with bad, counting faults by position, time, setting and part, changing one thing at a time, tests that make the fault appear on demand, when a swap is a fair test, and when to stop and call the maker. Say how many trouble-free starts show that a fix worked when a fault happens once in 20, 50 or 200 starts, with the calculation.
2. Grounding and electrical noise on CNC plasma tables, from makers' own documents: star ground against a chain, what each maker says to do with the gantry and torch carriage, ground rods and the electrical code's limits on them, bonding against isolation, conductor type and size, cable shields and which end to ground, separating power from signal cables, ferrites and filters, and measuring each with ordinary instruments. Quote where makers disagree.
3. Pilot arc and arc transfer faults: how non-contact and high-frequency starting work, every cause makers list for a torch that fails to fire or transfer, and the order to check them. Cover leads, hoses, the pilot arc relay, spark gap or ignition circuit, work clamp, gas pressure and flow, coolant condition, consumables, torch height and program settings. Include published service life or replacement intervals for contactors, relays, torch leads and coolant.
4. An upkeep plan for a small shop: which jobs to do by hours, starts, date or condition, how to start from the makers' schedules and adjust them to a machine that runs two to four times the hours the maker assumed, and what to drop. Give a sample plan for a cutting table, a CNC mill, a press brake and a compressor, each line sourced.
5. Spare parts: deciding what to keep on the shelf from lead time, cost of a stopped machine and chance of failure, parts that expire on the shelf, old controllers and drives with no replacement, repairing boards against exchanging them, and keeping the backups that make a new controller useful.

### Standard

6. Records worth keeping: the smallest log that finds patterns, spreadsheet against maintenance software with prices for under ten users, and evidence on whether small shops keep using the software.
7. Which measures help: mean time between failures, availability and overall equipment effectiveness, how each misleads in a shop that makes one-off parts, and where the 85 percent target comes from.
8. Condition checks a small shop can afford: vibration, thermal camera, oil and coolant samples, electrical insulation tests, and logs from the machine itself, with evidence that each finds faults early.
9. What only a qualified person may do inside a plasma power supply or drive cabinet, with capacitor discharge, arc flash rules and lockout.
