# RESEARCH RUN R71: Work instructions and training that people on a shop floor or in an office follow

For the repository Samscreen/claude-code-skills · Prompt version 2 · Written 27 December 2026, updated 28 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills, an open format that Claude, Codex, GitHub Copilot, Cursor, Gemini CLI and others read: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 27 December 2026: if you run it later, use the day you run it as today.

It informs a new module, `work-instructions`, on writing them, keeping them current, and teaching from them. The skills already hold how to study work and why workarounds exist, writing help for software, plain writing, wall displays, quality records, and Word documents. None covers a step-by-step instruction for a physical or office task.

The reader writes procedures and instructions for a metal fabrication company of 20 to 200 people, some of whom read English as a second language, on paper, on a shared screen or on a tablet. They work on two kinds of PC: their own at home, where they're the administrator, and a company's, where IT controls accounts, updates and what may run. Some run Windows 11 and some run Linux (Fedora or an immutable relative such as Bazzite, Ubuntu, Debian and Arch).

## Rules

1. Primary sources first: ISO 9001 and ISO 10013 pages that are free to read, NIST's and OSHA's training and hazard communication documents, the US War Manpower Commission's Training Within Industry manuals, FAA and NASA procedure-writing guides, the Digital.gov plain language guidance, ANSI Z535 overviews by its publisher, and peer-reviewed studies of instructions, pictures, checklists, translation and training transfer. Use secondary sources only where no primary source covers the point, and label them "secondary".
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

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R71 · FORM: research-result v1
Save as: R71-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match. End each with a small table: | Point | Windows 11 | Linux | Home PC | Company PC |
5. Tools: | Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about ISO 9001's document rules, OSHA's training rules, checklists, learning styles and readability scores, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- ISO 9001 requires documented information to be controlled, and doesn't require written procedures for every task. Say which edition is in force, since a new one was due in 2026.
- One action a step, with the reason and a picture where the hand or eye goes, is read and followed best.
- Photos age quickly, and line drawings teach some tasks better.
- People follow an instruction they helped write more often than one handed to them.
- The Training Within Industry four-step method still has the best record for teaching a manual job.
- Checklists help most for steps skilled people skip, and long ones are ticked without reading.
- Machine translation of safety steps needs a check by a person who does the work and speaks the language.
- "Learning styles" have no good evidence behind them.

## Questions

1. What to write and for whom: procedure, work instruction, checklist, job aid and training plan told apart; which tasks earn one; how much detail for a new or a skilled person; what ISO 9001 and OSHA require and don't, with quotes; and safety warnings, placed where they're read.
2. How to write one that's followed: steps, reasons, pictures against drawings against video, numbers and tolerances, decision points, units, reading level and second languages, with measured effects from studies; and a complete example for a shop task and an office task.
3. Teaching from it: Training Within Industry's job instruction, showing and watching, spaced practice, sign-off that means something, skills matrices, refreshers, and what studies found about each; and AI-made training material, with its measured faults.
4. Keeping it true: finding out where people have left the instruction and why, owners and review dates, approval without a queue, one current copy on the floor on paper or a screen, revision history, photos and QR codes that still work in five years, tools a small company can afford, and letting an AI tool draft or check instructions without inventing steps.
