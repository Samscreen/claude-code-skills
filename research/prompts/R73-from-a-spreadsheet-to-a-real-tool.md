# RESEARCH RUN R73: From a spreadsheet or a request to a working tool: finding out what to build

For the repository Samscreen/claude-code-skills · Prompt version 2 · Written 27 December 2026, updated 28 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills, an open format that Claude, Codex, GitHub Copilot, Cursor, Gemini CLI and others read: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 27 December 2026: if you run it later, use the day you run it as today.

It informs a new module, `from-request-to-tool`, on requirements, sizing and replacing a spreadsheet with software. The skills already hold architecture, plans and decision records, refactoring old code, studying how people work, rollouts, forms and tables, and Excel models. None covers turning a request, or a spreadsheet a team lives in, into an agreed description and a small first version.

The readers are one person who builds and looks after software for a small company, usually with an AI coding agent, where a request arrives as a sentence, a screenshot or a workbook ten years old. They work on two kinds of PC: their own at home, where they're the administrator, and a company's, where IT controls accounts, updates and what may run. Some run Windows 11 and some run Linux (Fedora or an immutable relative such as Bazzite, Ubuntu, Debian and Arch).

## Rules

1. Primary sources first: peer-reviewed studies of requirements, spreadsheet errors, estimating and software project outcomes, the UK Government Service Manual, the EuSpRIG papers, ISO and IEEE pages that are free to read on requirements, GOV.UK and Digital.gov guides, published postmortems, and the documentation of AI coding tools' planning and specification features. Use secondary sources only where no primary source covers the point, and label them "secondary".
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

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R73 · FORM: research-result v1
Save as: R73-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match. End each with a small table: | Point | Windows 11 | Linux | Home PC | Company PC |
5. Tools: | Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about the Standish CHAOS figures, the cost-of-late-bugs curve, spreadsheet error rates, user stories and estimates, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Most large working spreadsheets hold at least one error, though the well-known 88% figure comes from small samples.
- The Standish CHAOS failure rates and the "100 times dearer to fix later" curve have weak evidence.
- A spreadsheet is the right tool until several people edit it at once, history matters, or a wrong number costs real money.
- A workbook's hidden rules live in its exceptions: colors, comments and one person's memory.
- Running the old and new side by side on the same data finds more than any review.
- Examples with real numbers are understood better than written requirements.
- Estimates by comparison with past work beat ones built up from parts, and ranges beat single numbers.
- AI coding agents build the wrong thing faster when the request is vague, and a short written specification helps.

## Questions

1. Finding out what's needed: questions that get past the first request, watching the work, examples with real data as the specification, what must not change, who decides, writing it on a page or two, and evidence on which practices lower rework.
2. Reading an old workbook: measured error rates and their sources; tools and steps to map its formulas, links, macros, hidden sheets and hand-typed overrides; telling a rule from a habit and a bug from a wish; and proof that a new program gives the same numbers, or a better one, agreed line by line.
3. Whether and how small: keep the sheet, fix it, buy, use a low-code tool, or build, with the full cost over five years; choosing the first version; estimating with ranges and what studies found about its accuracy, including work done with AI agents; and when to stop.
4. Changing over: parallel running, cutover, moving old data, keeping the sheet's good parts such as paste and quick edits, what brings people back to the spreadsheet, support by one person, handing over, and specifications as input to AI coding agents: what the main tools offer, and what measured results say.
