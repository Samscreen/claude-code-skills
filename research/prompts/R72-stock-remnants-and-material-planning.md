# RESEARCH RUN R72: Knowing what material is on the floor: stock, plate remnants and planning what to buy

For the repository Samscreen/claude-code-skills · Prompt version 2 · Written 27 December 2026, updated 28 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills, an open format that Claude, Codex, GitHub Copilot, Cursor, Gemini CLI and others read: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 27 December 2026: if you run it later, use the day you run it as today.

It informs a new module, `stock-and-material-planning`, in a skill on metal fabrication. The skills already hold steel grades, mill certificates and purchase wording, reading drawings, nesting and cutting, scheduling work, Epicor Kinetic's data and engineering, and counting carried work. Counting and planning material isn't covered.

The reader works at a job shop of 20 to 200 people that buys plate, sheet, bar, wire and hardware, makes most things to order and some to stock, and runs an ERP such as Epicor Kinetic. They work on two kinds of PC: their own at home, where they're the administrator, and a company's, where IT controls accounts, updates and what may run. Some run Windows 11 and some run Linux (Fedora or an immutable relative such as Bazzite, Ubuntu, Debian and Arch).

## Rules

1. Primary sources first: ERP makers' public documentation (Epicor, Microsoft Dynamics, Odoo, ERPNext), nesting software makers' pages on remnants, peer-reviewed studies of inventory record accuracy, cycle counting, job-shop planning and safety stock, open textbooks on operations management, the IRS and FASB pages on inventory methods, GS1's barcode documents, and trade bodies in metals. Use secondary sources only where no primary source covers the point, and label them "secondary".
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

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R72 · FORM: research-result v1
Save as: R72-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match. End each with a small table: | Point | Windows 11 | Linux | Home PC | Company PC |
5. Tools: | Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about reorder points for lumpy demand, MRP settings, remnant value, backflushing and barcode formats, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Record accuracy above 95% is needed before material planning in an ERP can be trusted.
- Cycle counting a few items daily finds causes, and a yearly count only corrects numbers.
- Most errors come from material used and not recorded, wrong units, and scrap reported late.
- Backflushing works for steady products and hides errors on one-off jobs.
- Remnants under a set size cost more to store and find than they're worth.
- Reorder-point formulas that assume steady demand order too much of slow items and run out of lumpy ones.
- A remnant must keep its heat number to be sold with a certificate.

## Questions

1. Getting the count right: causes of wrong records with measured shares, cycle counting (which items, how many, what tolerance), units (sheets, pounds, square feet), locations, issuing at the time of use or backflushing, scrap, and what accuracy a small shop reached and how long it took.
2. Plate, sheet and remnants: what to keep and what to scrap with a worked cost, marking and storing remnants, keeping heat and grade traceable, how nesting programs and ERPs hold them and pass them between each other, theoretical against actual weight, and customer-owned material.
3. What to buy and when: MRP's settings in plain words and what each does wrong when it's set badly; safety stock and reorder points for lumpy, slow and long-lead items, with a small tested calculation; steel price swings and minimum buys; shared material across jobs; and planning by a simple list or two bins where MRP is too much.
4. Making it stick: labels and scanners for a dirty shop (codes, printers, tags that survive), who may move stock, reports worth reading each day, tying counts to the accounts with a plain account of LIFO, FIFO and average cost, a 90-day plan to go from wrong to trusted, and checks an AI tool or a script can run on an exported stock file.
