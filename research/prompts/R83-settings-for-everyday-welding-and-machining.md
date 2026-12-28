# RESEARCH RUN R83: Starting settings for everyday MIG welding, laser, waterjet, drilling, milling and turning

For the repository Samscreen/claude-code-skills · Prompt version 1 · Written 28 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills, an open format that Claude, Codex, GitHub Copilot, Cursor, Gemini CLI and others read: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 28 December 2026: if you run it later, use the day you run it as today.

It informs a new module, `everyday-process-settings`, in a skill on metal fabrication. The skills already hold plasma and oxy-fuel cutting settings, welding procedures and codes, small-wire TIG, tool steel and heavy-plate welding, wear surfacing, punching and bending. Missing are the settings a welder or machinist starts from on an ordinary day.

The reader runs or works in a metal fabrication shop of 20 to 200 people in the US that buys plate, sheet, bar and wire, cuts with plasma and oxy-fuel, bends, punches, welds and assembles, and has no safety, legal or engineering department to ask. They work on two kinds of PC: their own at home, where they're the administrator, and a company's, where IT controls accounts, updates and what may run. Some run Windows 11 and some run Linux (Fedora or an immutable relative such as Bazzite, Ubuntu, Debian and Arch).

## Rules

1. Primary sources first: machine, wire, gas and cutting-tool makers' published charts and handbooks (Lincoln, Miller, ESAB, Hobart, Linde, Airgas; Trumpf, Bystronic, Amada; OMAX, Flow; Kennametal, Sandvik Coromant, Iscar, Guhring), the scopes of AWS standards on AWS's free pages, open textbooks and university notes, NIST and OSHA, and peer-reviewed tests of tool life and weld penetration. Use secondary sources only where no primary source covers the point, and label them "secondary".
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

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R83 · FORM: research-result v1
Save as: R83-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match. End each with a small table: | Point | Windows 11 | Linux | Home PC | Company PC |
5. Tools: | Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about wire feed speed for a wire size, gas flow, short-circuit welding on plate, cutting speed for AR plate, chip load, and speeds copied between tool makers, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Set MIG by wire feed speed first, then voltage, then travel: amperage follows wire feed for a given wire and stick-out.
- Short-circuit transfer on plate of 1/4 inch and up risks lack of fusion that looks sound, so spray, pulse or a bigger process is used.
- 75/25 argon and carbon dioxide suits short-circuit, and spray needs more than about 80% argon.
- A shop laser beats plasma on thin sheet and small holes, and waterjet on thick, heat-sensitive or mixed materials, at a higher cost per inch.
- Speed wears a tool faster than feed does, so when a tool fails early, slow the surface speed before the feed.
- AR400 can be drilled with cobalt or carbide at low speed and steady feed, and AR500 needs carbide.
- A chart is a starting point: the settings that count come from a test piece on the shop's own machine.

## Questions

1. MIG and flux-cored welding on carbon steel from 22 gauge to 3/4 inch: starting tables of wire, feed speed, voltage, amps, gas and flow, stick-out and travel by thickness and position, agreed across at least three makers, with the spread; transfer modes and where each is allowed; joint fit-up; and a five-minute test piece (section, etch, bend or break) that shows the setting is right.
2. Stainless, galvanized and mixed joints on the same machine: what changes in wire, gas, heat and fume; feeding aluminum; common faults (porosity, undercut, cold lap, spatter, burnback) as a table of cause, check and fix, in the order to try them.
3. Laser and waterjet for a buyer or a new owner: what each cuts well with thickness, tolerance, edge and small-hole limits; assist gases, abrasives and running cost with dates; when to send work out; and what a drawing or DXF for an outside cutter must say.
4. Drilling, tapping, sawing, milling and turning in A36, A572, 4140, 304 and 316 stainless, AR400, AR500 and 6061: starting surface speeds, chip loads, depths and coolant by tool material, with the arithmetic from surface speed to rpm in both unit systems, tool-life signs, holding thin and warped plate, and a small tested calculator (Python and a spreadsheet formula) with worked examples.
