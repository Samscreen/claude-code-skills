# RESEARCH RUN R46: Buying, accepting and safely starting a shop machine

For the repository rmccann-hub/claude-code-skills · Prompt version 1 · Written 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 26 December 2026: if you run it later, use the day you run it as today.

This run informs a new module on a machine from the first quote to its first safe production part. The skills already hold cutting, bending, rolling, punching and welding practice, first-piece checks, gauges and calibration, and handling files between CAD and a cutting table, so leave those out. Leave out tax, lease terms and legal advice as well: name the professional to ask. The reader runs a US metal fabrication shop of 20 to 200 people with one or two maintenance people and no safety engineer. They are buying, receiving or moving a CNC mill, a press brake or leaf-type bending press, a plasma or oxyfuel table, or a used machine.

## Rules

1. Primary sources first: OSHA regulations, directives and letters of interpretation (osha.gov, ecfr.gov), NIOSH, the free pages of ANSI, the B11 committee and NFPA, machine makers' own installation and pre-installation guides, purchase terms and acceptance test procedures, and the US Consumer Product Safety Commission or EPA where they apply. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Editions: for every regulation and standard, give the section or number, the current edition and its date, and any revision due within 12 months. Say whether OSHA enforces it, cites it as evidence of a recognized hazard, or does neither.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
7. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
8. Open every page you cite and copy the quote from the page itself, never from a search result's summary. In our last 23 runs about one checked claim in five didn't match its source, mostly versions, dates and "not found" for things that exist.
9. Don't quote or summarize iso.org or ASTM's standards: both bar AI use of their content. Name the standard and cite someone else who describes it. Never link an unofficial copy of a standard or a manual.
10. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R46 · FORM: research-result v1
Save as: R46-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Forms and checklists: | Form | Purpose | Who publishes it | Date | License | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about machine guarding, lockout and buying equipment, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- OSHA has no rule of its own for press brakes or hydraulic presses. 29 CFR 1910.217 covers mechanical power presses only, so press brakes fall under the general guarding rule, 1910.212.
- Lockout, 1910.147, needs a written procedure for each machine, a review at least once a year, and training. Minor tool changes during normal production are exempt only when another measure protects the person.
- OSHA doesn't approve or certify machines or guards, and a CE mark means nothing to OSHA.
- The buyer, not the seller, answers to OSHA for the guarding on a used machine, whatever its age.
- An industrial machine's electrical panel must be marked with its short-circuit current rating, and the shop's available fault current must not exceed it.
- A new machine should pass one acceptance test at the maker's plant and another after installation, with the last payment held until the second passes.
- The cheapest time to get manuals, electrical prints, controller backups, passwords, spare parts lists and software keys is before the order is signed.
- Plasma cutting regularly goes over OSHA's noise limit, and cutting stainless or painted plate needs an air sample before anyone says the fume is safe.

## Questions

### Priority

1. The purchase order: what to put in writing so the machine can be run, repaired and moved ten years from now. Cover manuals, electrical and hydraulic prints, controller and parameter backups, software licenses and keys, passwords, spare parts, training, response time for service, remote access, warranty start, and who pays when it fails the test. Give clauses from real published purchase terms where their license allows, otherwise in your own words.
2. Before it arrives: power (voltage, phase, fault current, disconnect), compressed air quality, gases, floor load and anchoring, crane and door clearance, extraction, network, and lead times for each. Use makers' pre-installation guides for a CNC mill, a press brake and a cutting table, and show how they differ.
3. Acceptance tests: what to test at the maker's plant and again on the shop floor, for a CNC mill, a press brake and a cutting table. Name the published test methods, how many parts to run, how to agree on pass or fail beforehand, and what makes a buyer accept a machine that isn't right.
4. Safety before the first production part: guarding by machine type, including what the B11 standards expect of a press brake, a hydraulic or leaf-type press, a mill and a cutting table. Cover light curtains, two-hand controls, laser guarding and safety distance, the risk assessment itself, who may sign it, and when to call a safety professional.
5. Lockout for a new or moved machine: writing the procedure, every energy source including gravity, springs, hydraulic accumulators, capacitors and gas, the yearly review, group lockout, contractors, and what the minor servicing exception really allows. Include OSHA's status on its planned update of the rule.

### Standard

6. Buying used: what to inspect, controllers and drives nobody supports any more, asbestos or PCBs in old machines, missing guards, and what it costs to bring one up to date.
7. Air and noise around a new cutting or welding machine: which exposures OSHA limits, when a sample is needed, OSHA's free consultation for small businesses, water tables and hydrogen under aluminum, and fire and dust in collectors.
8. What the best small shops keep on file for each machine, how long, and in what order they would need it on a bad day.
9. Comparing quotes line by line: total cost over ten years, what sellers leave out, and evidence on how far real costs run over the quote.
