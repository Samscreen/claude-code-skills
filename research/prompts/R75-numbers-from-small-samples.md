# RESEARCH RUN R75: Trusting numbers from small samples: did it change, how sure are we, and which number to watch

For the repository Samscreen/claude-code-skills · Prompt version 2 · Written 27 December 2026, updated 28 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills, an open format that Claude, Codex, GitHub Copilot, Cursor, Gemini CLI and others read: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 27 December 2026: if you run it later, use the day you run it as today.

It informs a new module, `small-data-statistics`, on plain statistics for a shop, an office and software. The skills already hold choosing and drawing charts, benchmarks of code, simulation, forecasts inside a scheduler, checking a published study, and shop inspection. None says how to tell a real change from luck with 10 to 1,000 records, or how to define a measure.

The reader isn't a statistician. They compare a fault rate before and after a repair, a lead time by month, scrap by shift, or two versions of a program, with a spreadsheet, Python or an AI tool. They work on two kinds of PC: their own at home, where they're the administrator, and a company's, where IT controls accounts, updates and what may run. Some run Windows 11 and some run Linux (Fedora or an immutable relative such as Bazzite, Ubuntu, Debian and Arch).

## Rules

1. Primary sources first: the NIST/SEMATECH e-Handbook of Statistical Methods, the American Statistical Association's statements, SciPy's, statsmodels' and R's documentation, Microsoft's pages on Excel's statistical functions, peer-reviewed papers on small samples, control charts, interrupted time series and Goodhart's law, and the original authors on process behavior charts. Use secondary sources only where no primary source covers the point, and label them "secondary".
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

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R75 · FORM: research-result v1
Save as: R75-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match. End each with a small table: | Point | Windows 11 | Linux | Home PC | Company PC |
5. Tools: | Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about p-values, the rule of 30, control limits against tolerances, averages of ratios, and Excel's functions, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- A confidence interval says more than a p-value, and "not significant" doesn't mean "no difference".
- With no failures in n tries, the true rate could still be as high as about 3 divided by n.
- The "at least 30 samples" rule has no general basis.
- A process behavior chart tells signal from noise with about 10 to 20 points, and its limits aren't tolerances.
- Counts of rare faults need their own methods, such as time between events.
- Looking at the data every day and stopping when it looks good makes false results likely.
- A percentage without its count misleads, and averaging percentages is usually wrong.
- A measure used as a target gets gamed, so pair it with one that would show the harm.

## Questions

1. Did it change? Before and after, for rates, counts, times and yes-or-no results with small samples: which method for each, worked by hand, in Excel and in Python with checked code; how many tries are needed to show a repair worked; faults that cluster; and saying the answer in one plain sentence.
2. Over time: run charts and process behavior charts (XmR), limits and signals, rare events, seasons, a step change against a slope, what else changed that week, and when a chart like this misleads. Include studies of how well they work outside factories.
3. Defining a measure: numerator, denominator, source and owner written down; medians and percentiles against averages; late data; targets and gaming, with cases; how few measures a small company should watch; and checks that two reports with the same name agree.
4. Doing it safely with tools: Excel's traps in statistics, SciPy and statsmodels defaults that surprise, bootstrapping as a plain general method, AI tools' measured mistakes in statistics and how to check their work, and showing uncertainty so a manager reads it rightly, with evidence on which wording and charts work.
