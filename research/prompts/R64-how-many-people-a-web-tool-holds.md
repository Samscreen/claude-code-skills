# RESEARCH RUN R64: How many people a web tool can serve at once

For the repository Samscreen/claude-code-skills · Prompt version 1 · Written 27 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills, an open format that Claude, Codex, GitHub Copilot, Cursor, Gemini CLI and others read: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 27 December 2026: if you run it later, use the day you run it as today.

It informs a new module, `load-testing`, on finding a web tool's limit before its users do. The skills already hold profiling, benchmarking statistics, caching, database indexes, fast web pages, server-sent events, containers and logging, so leave those out except where many users at once change the answer.

The reader is one developer with small in-house web tools: FastAPI, ASP.NET Core or Node.js, on SQLite, PostgreSQL or SQL Server, for 5 to 100 people, on one server or an ordinary PC. A few pages stay open on wall screens all day. They work on two kinds of PC: their own at home, where they're the administrator, and a company's, where IT controls accounts, updates and what may run. Some run Windows 11 and some run Linux (Fedora or an immutable relative such as Bazzite, Ubuntu, Debian and Arch).

## Rules

1. Primary sources first: the documentation and release notes of k6, Locust, Gatling, JMeter, NBomber, Playwright, Uvicorn, Gunicorn, Granian, Kestrel, Node.js, nginx, Caddy, IIS, SQLite, PostgreSQL and SQL Server, Google's SRE books, Brendan Gregg's and Gil Tene's own writing, and peer-reviewed work on queueing and load generation. Use secondary sources only where no primary source covers the point, and label them "secondary".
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

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R64 · FORM: research-result v1
Save as: R64-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match. End each with a small table: | Point | Windows 11 | Linux | Home PC | Company PC |
5. Tools: | Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about load-testing tools, worker counts, percentiles, SQLite under many writers and server limits, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Fifty people using an in-house tool make fewer than five requests a second, which one ordinary PC serves easily.
- The limit of a small tool is almost always the database or one slow call, not the web framework.
- A test that sends the next request only after the last one answers hides the worst delays (coordinated omission).
- Averages hide what people feel. The 95th and 99th percentile and the slowest page matter.
- Response time climbs steeply once a resource passes about 70 to 80% busy.
- SQLite in WAL mode serves many readers and one writer at a time, which is enough for most in-house tools.
- More workers than cores helps only when they wait on something else.
- Connection pools set too large slow a database down.
- A load test run from the same PC as the server measures both.
- Pages left open that all refresh on the minute cause a spike, and a random delay fixes it.
- Testing against the live system is acceptable only out of hours, read-only and with the owner's word.

## Questions

1. How much load is real: turning people into requests per second (page views, polling, wall screens, the rush when everyone signs in), from logs or by estimate, and what small in-house tools actually see, with published figures.
2. Tools compared today: k6, Locust, Gatling, JMeter, NBomber, Artillery, oha, wrk2, Vegeta and browser-driven tests. License, state, scripting language, open or closed load model, what each needs on Windows 11 and Linux, and which to pick for one developer.
3. Running a test that tells the truth: open against closed models, coordinated omission, warm-up, steps, spikes and long soaks, how long and how often, realistic data and sign-in, where to run it from, what to record on the server at the same time, and how to say what the result does and doesn't show.
4. Finding what gives first: reading a knee in the curve, CPU, memory, disk, locks, pools, file handles, workers and the network, on Windows and on Linux, with commands, and a short order to look in.
5. Limits and settings of common small stacks, with evidence: Uvicorn, Gunicorn and Granian workers, async code that blocks, Kestrel and IIS, Node.js on one core, SQLite writers, SQL Server and PostgreSQL connections and SQL Server Express's limits, reverse proxies and open connections for live updates.
6. Coping when the limit comes: refusing politely, time limits, queues, rate limits, caching, a second server, what to fix first at 10, 50, 200 and 1,000 users, a check in CI that notices a tool getting slower, and testing safely when a tool reads a live ERP system.
