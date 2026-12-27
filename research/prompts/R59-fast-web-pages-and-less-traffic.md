# RESEARCH RUN R59: Fast web pages, and sending less over the network

For the repository rmccann-hub/claude-code-skills · Prompt version 1 · Written 27 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 27 December 2026: if you run it later, use the day you run it as today.

This run informs a new module on the speed of web pages and on network traffic. It follows R55, which didn't reach bandwidth. The readers' web programs are mostly in-house tools and wall displays on a local network, and some public sites. The skills already hold cache expiry and HTTP cache headers, conditional requests with `ETag`, content security, accessible tables, database indexes and time limits on requests, so leave those out except where a question asks. The reader is one developer who builds with AI coding agents. The programs are desktop apps, command-line tools and small in-house web tools, for 1 to 50 users, in Python, C, C#, TypeScript, Go, Rust and SQL. They run on ordinary Windows 11 and Linux PCs with 4 to 16 cores, some of them old, and now and then on one modest server.

## Rules

1. Primary sources first: the W3C's and WHATWG's specifications, RFCs, web.dev and Chrome's documentation, MDN, browser release notes, WebKit's and Mozilla's documentation, the HTTP Archive's Web Almanac, server documentation (nginx, Caddy, IIS, FastAPI and Starlette, ASP.NET Core, Node.js), and peer-reviewed papers. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
7. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
8. Open every page you cite and copy the quote from the page itself, never from a search result's summary. In our last 26 runs about one checked claim in five didn't match its source, mostly versions, dates and "not found" for things that exist.
9. Give a speed or memory figure only with the hardware, the software version, the input size and the baseline it was measured against. Label a vendor's own figures "vendor". A ratio with no baseline goes under "Not found".
10. Depth over breadth. There are six questions: answer each one fully before starting the next, and list what you didn't reach under "Not covered". A quote you didn't copy from the opened page doesn't count as a source: open the page, or put the claim under "Not found".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R59 · FORM: research-result v1
Save as: R59-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Tools: | Tool | Purpose | Current version | Released | Install or run command | License | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about loading scripts, compression, images, framework bundles and Lighthouse scores, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Core Web Vitals are Largest Contentful Paint, Interaction to Next Paint and Cumulative Layout Shift, with targets of 2.5 seconds, 200 milliseconds and 0.1 at the 75th percentile.
- A Lighthouse score from one run on a developer's PC says little about what people get.
- On a local network the server's own time and the browser's work matter more than the size of what is sent.
- Most small in-house tools need no JavaScript framework, and are faster without one.
- A table of more than about a thousand rows needs paging, or drawing only the rows in view.
- Browsers support zstd and Brotli now, but Brotli at its highest level is too slow for answers built on request.
- Compressing very small answers costs more than it saves.
- HTTP/2 and HTTP/3 help over the internet and hardly at all on a wired local network.
- Server-Sent Events suit a page that only listens, and use less than polling every few seconds.
- A page left open for weeks on a wall display leaks memory unless it's written, or reloaded, with that in mind.

## Questions

1. Measuring: the current Core Web Vitals with their thresholds and any change announced, lab tools against measurements from real people, measuring an in-house page that no public tool can reach, Chrome's performance panel in a short method, and a check in CI with current tools and a sensible margin.
2. Loading: the order of scripts, styles, fonts and images, `defer`, `modulepreload`, `fetchpriority`, speculation rules and `content-visibility`, with each one's browser support today. Images (AVIF, WebP, sizes) and fonts. What gives the most for a small tool made of server-rendered pages.
3. Staying quick once open: long tables and lists, what makes the browser redo layout, moving work to a worker, updating only what changed, how much a framework costs in size and time with measured figures, and pages left open for weeks on a wall display (memory leaks, timers, reloading safely).
4. Compression and format: gzip, Brotli, zstd and shared dictionaries, with levels, browser and server support, measured size and time on JSON and HTML, how to switch each on in nginx, Caddy, IIS, FastAPI, ASP.NET Core and Node.js, the smallest answer worth compressing, and the BREACH risk. When JSON should become something else.
5. Sending less: changes since the last answer (cursors, change tokens, deleted rows), Server-Sent Events, WebSockets and polling compared by traffic and server cost for 1 to 50 users, batching, paging, resuming a broken transfer, and files synced by changed blocks. Metered connections, and how a program notices one.
6. The server's side for a small tool: finding whether time goes to the database, the program or the network (`Server-Timing`, tracing), worker settings for 1 to 50 users, streaming a long answer, HTTP/2 and HTTP/3 on a local network, and published evidence that page speed changes what people do at work, not only in shops.
