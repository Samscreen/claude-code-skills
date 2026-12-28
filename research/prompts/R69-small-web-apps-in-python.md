# RESEARCH RUN R69: Building a small web app in Python that one person can look after

For the repository Samscreen/claude-code-skills · Prompt version 2 · Written 27 December 2026, updated 28 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills, an open format that Claude, Codex, GitHub Copilot, Cursor, Gemini CLI and others read: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 27 December 2026: if you run it later, use the day you run it as today.

It informs a new module, `python-web-apps`, on building in-house web tools with FastAPI, Flask or Django. The skills already hold Python itself, REST design, web security and headers, input checks, SQL design, running a web tool as a service on Windows, load testing, page speed and interface design. What's missing is putting an app together: its shape, its background work, its forms and sign-in, and its tests.

The readers are one person who builds and looks after software for a small company, usually with an AI coding agent, where 5 to 100 people use a few web tools on the office network, fed from an ERP and spreadsheets. They work on two kinds of PC: their own at home, where they're the administrator, and a company's, where IT controls accounts, updates and what may run. Some run Windows 11 and some run Linux (Fedora or an immutable relative such as Bazzite, Ubuntu, Debian and Arch).

## Rules

1. Primary sources first: FastAPI's, Starlette's, Uvicorn's, Pydantic's, Flask's, Django's, SQLAlchemy's, Alembic's, Jinja's and htmx's documentation and changelogs, Python's own documentation, SQLite's, APScheduler's, Celery's, RQ's, Dramatiq's, Huey's and Procrastinate's documentation, and OWASP cheat sheets. Use secondary sources only where no primary source covers the point, and label them "secondary".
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

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R69 · FORM: research-result v1
Save as: R69-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match. End each with a small table: | Point | Windows 11 | Linux | Home PC | Company PC |
5. Tools: | Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about FastAPI, Pydantic and SQLAlchemy versions, async code, startup events, sessions and background tasks, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- For a small internal tool, FastAPI or Flask with server-made pages and a little htmx is easier to keep than a separate React front end, and Django earns its size once there are users, roles and an admin screen.
- FastAPI's `BackgroundTasks` are lost when the process stops, so work that matters needs a table of jobs.
- One process with SQLite in WAL mode carries most tools of this size.
- A scheduler started inside the web process runs twice when there are two workers.
- FastAPI's `on_event` startup hooks are replaced by the lifespan handler.
- SQLAlchemy sessions belong to one request, and sharing one between threads corrupts data.
- Server-sent events are simpler than WebSockets for a page that only shows changes.
- Most in-house tools should trust the network's sign-in (Entra ID or Kerberos) and hold no passwords.

## Questions

1. Choosing and laying out: FastAPI, Flask, Django and Litestar today for this kind of tool, with their support policies; server-made pages with htmx against a separate front end, with evidence on upkeep; a folder layout that stays clear at 2,000 and at 20,000 lines; settings, startup and shutdown; and moving an existing app from old patterns to current ones.
2. Data and requests: SQLAlchemy or plain `sqlite3`, sessions and transactions per request, migrations with Alembic on a live SQLite file, checking forms and keeping what was typed when one is refused, two people editing the same row, file uploads, and pages that change without a reload.
3. Work outside the request: scheduled pulls from an ERP, long reports and mail. Compare a jobs table with the queue libraries for one server on Windows or Linux; one run at a time, retries, a job that dies halfway, showing progress, restarts, and running the scheduler apart from the web workers. Include a small, complete, tested example.
4. Sign-in, tests and upkeep: Entra ID and Kerberos sign-in in each framework, roles, sessions and CSRF for server-made pages; testing with the framework's client, a real database and a browser; logging, health checks and error pages; and what to update how often, with the breaking changes of the last two years.
