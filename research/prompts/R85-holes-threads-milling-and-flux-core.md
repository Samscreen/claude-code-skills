# RESEARCH RUN R85: Drilling, tapping, milling and flux-core settings, and what a laser hour costs

For the repository Samscreen/claude-code-skills · Prompt version 1 · Written 28 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills, an open format that Claude, Codex, GitHub Copilot, Cursor, Gemini CLI and others read: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 28 December 2026: if you run it later, use the day you run it as today.

It informs the existing module `everyday-process-settings`, which is full, so expect a second module on holes, threads and milled faces. The module already holds MIG settings by plate thickness, gas-shielded flux-core for one .045 in wire, laser and waterjet basics, drill, mill, turning and saw speeds in mild steel, and a table from wear sign to cure. Other modules hold wear plate, plasma and oxy-fuel settings, bolts and threads on drawings, machine guarding, and quality, so leave those out.

The reader sets up jobs in a fabrication shop of 20 to 200 people that cuts, welds, drills, taps and mills plate from 1/8 to 3 in, in small lots, and wants a safe first setting that a test piece then improves. They work on two kinds of PC: their own at home, where they're the administrator, and a company's, where IT controls accounts, updates and what may run. Some run Windows 11 and some run Linux (Fedora or an immutable relative such as Bazzite, Ubuntu, Debian and Arch).

## Rules

1. Primary sources first: toolmakers' own data sheets and calculators (OSG, Guhring, Sandvik Coromant, Kennametal, Seco, Harvey Tool, Emuge, Walter, Iscar), plate makers' machining guides (SSAB, NLMK, Nucor, Cleveland-Cliffs), filler metal makers' data sheets (Lincoln Electric, Hobart, ESAB, Miller), laser makers' cutting tables and power data (Trumpf, Bystronic, Amada, IPG, nLight), gas suppliers, US Army and university machining references, OSHA, and peer-reviewed tests of tool life. Use secondary sources only where no primary source covers the point, and label them "secondary".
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

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R85 · FORM: research-result v1
Save as: R85-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match. End each with a small table: | Point | Windows 11 | Linux | Home PC | Company PC |
5. Tools: | Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about surface speed against revolutions, feed by tooth against feed by turn, tap drill sizes, flux-core polarity, and settings for hard plate, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## Already settled (don't research these again; correct one only if a primary source now says otherwise)

- In mild steel, OSG gives its cobalt drills 105 to 130 surface feet a minute; in 500 Brinell plate, SSAB and OSG give 23 to 30.
- Cobalt drills stop at about 500 Brinell.
- Revolutions a minute are 3.82 times surface feet a minute, divided by the diameter in inches.

## What we believe (confirm or correct each)

- Speed is set by the metal and the tool's material, and feed by the drill's size; too slow a feed wears a tool as surely as too fast a speed.
- Carbide drills run three to four times as fast as high-speed steel in mild steel, and break where the setup moves.
- Cobalt drills at low speed and steady feed will drill 400 to 500 Brinell plate, and a solid carbide drill needs a rigid machine.
- A 75% thread is the common tap drill, and 60 to 65% taps far more easily with little lost strength in thick plate.
- 304 stainless hardens if the tool rubs, so never let it dwell.
- 6061 needs sharp, polished tools and coolant or alcohol, or it welds to the edge.
- Most self-shielded flux-core wires run on electrode negative, and most gas-shielded ones on electrode positive.
- A laser's assist gas costs more an hour than its electricity when it cuts with nitrogen.

## Questions

1. Holes and threads: drilling in A36, 4140, 304, 6061 and wear plate of 400 to 500 Brinell with high-speed steel, cobalt, solid carbide and indexable drills, by size, with speed, feed, coolant, pecking and expected life; reaming and countersinking; tap types, tap drills, speeds and lubricant for 1/4 to 1 in threads; thread milling; and which holes are cheaper to cut on the plasma table or laser and tap afterwards.
2. Milled faces and slots: end mills and face mills in the same metals, with chip load by tooth, width and depth of cut, chip thinning worked out in an example, holding thin plate still, finish, and milling a flame-cut or plasma-cut edge.
3. Self-shielded and pulsed welding: makers' tables for common self-shielded wires (E71T-8, E71T-11, E70T-4) by size and position, polarity, stick-out and limits on thickness and layers; what pulse changes on thin sheet and out of position, with figures; and storage of wire and what damp does.
4. What an hour costs: a fiber laser of 3 to 15 kW by thickness with oxygen, nitrogen and air, counting gas, power, lenses, nozzles and service, each from a named source; the same for a drill and an end mill by hole or by inch; and one worked table a shop can refill with its own prices.
