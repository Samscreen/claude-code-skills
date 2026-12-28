# Verification: R69 small web apps in python (2026-12-28)

The owner ran the prompt on claude.ai and attached the report on 2026-12-28. The report below is unedited.

Checked 2026-12-28 for the module `python-web-apps`. Of 21 claims, 14 were verified, 6 were contradicted in whole or part, and 1 couldn't be checked and isn't used. 9 more rows are gaps that a source or a run filled. "Our run" is one shared 4-core Linux server, Python 3.13, FastAPI 0.170.0, Starlette 1.11.2, Uvicorn 0.58.0 and the standard library's `sqlite3`. Nothing was run on Windows.

| Claim | Status | Checked against (2026-12-28) |
|---|---|---|
| FastAPI 0.169.1 is the latest | contradicted (by 0.170.0, released 2026-12-28) | PyPI; FastAPI release notes |
| FastAPI runs on Python 3.10 (implied by the version table) | contradicted (3.10 was dropped in 0.162.6; it needs 3.11) | FastAPI release notes; PyPI |
| Use a lifespan context manager for start-up work | contradicted in part: FastAPI has recommended lifespan dependencies since 0.166 | FastAPI docs; our run (`on_event` warns the same) |
| RQ can't run on Windows without WSL | contradicted in part: RQ 3's workers page names `SimpleWorker` for Windows, while its main docs page still asks for WSL. RQ's own pages disagree | python-rq.org |
| One database session a request through a `yield` dependency, committed at the end | contradicted: since 0.118 code after `yield` runs after the answer. A failing commit still returned 200 and "saved"; with `scope="function"` it returned 500 | FastAPI docs; our run |
| Three processes: web, scheduler, worker | contradicted as a need: a unique key lets the worker queue what's due, so two do | our run |
| Flask 3.1.3, 2026-02-19 | verified | PyPI |
| Django 6.0, 6.1 and 5.2 LTS support dates | verified | djangoproject.com |
| SQLite in WAL mode has one writer; a lock waits for `busy_timeout` | verified; another module's fact is reused | SQLite docs; our run |
| A read that becomes a write can fail at once | verified: "database is locked" after 0.0 s with a 5 s timeout | SQLite docs; our run |
| SQLAlchemy: one session for one thread; 2.1 needs Python 3.11 | verified | SQLAlchemy docs; PyPI |
| Celery doesn't support Windows | verified | Celery FAQ |
| APScheduler 3 can't share a job store between processes | verified; the report's 3.11.4.post1 is 3.11.4 on PyPI | APScheduler FAQ; PyPI |
| htmx 4 swaps 4xx and 5xx answers, and htmx 2 didn't | verified in the docs and npm's tags; not run in a browser | four.htmx.org; npm |
| Python 3.10 ended 2026-10, 3.11 ends 2027-10 | verified; not used | python.org |
| Server-sent events in 0.135.0, body limits in 0.164.0 | verified; a too-large form returned 413 | FastAPI release notes; our run |
| `BackgroundTasks` lose work at a restart | verified in kind: a job table's worker, killed halfway, ran the job again | our run |
| The report's job-table example, marked "not run" | verified: 8 of 8 tests pass as written | our run |
| Forms keep what was typed and show the message by the box | verified: a refused form kept "many" in Chrome | our run, Playwright |
| Check `Origin` on a POST | verified, with a gap: over plain HTTP on a name such as `tools.example.com`, Chrome sent `Origin` and no `Sec-Fetch-Site` | our run, Playwright |
| Starlette's own release notes | couldn't be checked: refused here. Its behavior was tested in the installed 1.11.2 instead | none |
| Gap: a `sqlite3` connection from a `yield` dependency | found: 22 of 40 requests failed with 500, wrong thread | our run |
| Gap: Alembic's batch mode with foreign keys on | found: it deleted every child row where `ON DELETE CASCADE` was set, and none with foreign keys off | our run |
| Gap: old start-up and template calls | found: Starlette 1.11.2 has no `on_event`, and the old `TemplateResponse` order gives 500 | our run |
| Gap: `TestClient` | found: wants `httpx2`; `httpx` is deprecated | our run |
| Gap: two starts migrating at once | found: 8 processes at once, four rounds, one migration each | our run |
| Gap: two workers taking one job | found: 4 workers, 200 jobs, none run twice | our run |
| Gap: how fast FastAPI changes | found: 119 releases since 2025-12-28, 12 marked breaking between 2026-10-08 and 11-13 (our count) | FastAPI release notes |
| Gap: htmx's license, "not found" in the report | found: 0BSD | npm |
| Gap: evidence for server pages over a front end | one self-reported port, 21,500 to 7,200 lines, on htmx's own site; not a study, not used | htmx.org |
| The rest: Litestar, Waitress, Huey, Dramatiq, Procrastinate, React figures, WinSW, IIS | versions read on PyPI (Dramatiq is 2.2.1, not 2.2.0); not used | PyPI |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R69 · FORM: research-result v1
Save as: R69-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R69: A small Python web app that one person can look after (state on 28 December 2026)

Bottom line: for a 5–100 user office tool, build one server-rendered app (FastAPI or Flask, or Django if you need its built-in users and admin), give it a jobs table in the same SQLite file for any work that matters, and run the scheduler and job worker as their own processes. Three things changed since "What we believe" was written. Starlette 1.0 removed the old startup hooks. SQLAlchemy 2.1 is now the current line and needs Python 3.11 or newer. SQLite's WAL mode does not work when the database file sits on a network share.

**TL;DR**
- Most of "What we believe" holds, with four corrections. Startup hooks are not just deprecated: Starlette 1.0 removed them. SQLAlchemy's rule is "one session per thread or task", not "per request". WAL needs a local disk, not a share. And the claims that htmx is easier to maintain and that network sign-in is safer have no primary evidence; this run found none.
- Versions you must act on: Python 3.10 reached end of life on 2026-10-01 and 3.11 is scheduled to end in 2027-10.\[1\] Django 6.0 ends in April 2027 and 6.2 LTS is due in April 2027.\[2\] FastAPI is at 0.169.1 (27 Dec 2026) and releases almost daily, so pin it exactly.\[3\]
- For background work on a single Windows or Linux server, a jobs table in SQLite is the safest default. Claim jobs with `BEGIN IMMEDIATE`, give each a lease that expires, retry with backoff, and dedupe with a unique key. Avoid Celery on Windows, which it has not supported since 4.x.\[4\] A complete example with eight pytest tests is in Findings 3. It was **not run**.

## 1. Summary

1. FastAPI's current release is 0.169.1 (27 Dec 2026, GitHub releases).\[3\]\[5\] It is still on 0.x and ships several releases a week. Pin `fastapi==` exactly and update on purpose. The release series has no published end-of-support date (not found).
2. `@app.on_event("startup"/"shutdown")` is deprecated in FastAPI, and FastAPI skips those handlers if you pass `lifespan=`.\[6\] Starlette 1.0 (22 March 2026) removed `on_event`, `on_startup`/`on_shutdown` and `add_event_handler` from Starlette itself.\[7\]\[8\] Use a lifespan context manager, or FastAPI's newer lifespan dependencies.\[6\]
3. Starlette is at 1.11.2 (19 Dec 2026, secondary source). 1.11.2 rejects `:` in `StaticFiles` paths on Windows and changes some route matches to 404.\[7\]
4. Flask's current release is 3.1.3 (19 Feb 2026).\[9\]\[10\] Flask's end-of-support policy: not found.
5. Django's current release is 6.1.4. Support ends: 6.0 in April 2027, 6.1 in December 2027, 5.2 LTS in April 2028. 6.2 LTS is due in April 2027. From January 2028 releases are named by year ("Django 2028"), and every feature release gets three years of support.\[2\]
6. SQLAlchemy 2.1.0 came out on 24 Sep 2026. 2.1.10 and 2.0.59 followed on 4 Dec 2026. 2.1 needs Python 3.11 or newer and no longer installs greenlet by default, so async code needs `sqlalchemy[asyncio]`.\[11\]
7. SQLAlchemy: a Session "should be used in only one thread or task at a time". The rule is one Session per thread and one AsyncSession per task.\[12\] One session per request is how you follow that rule in a web app; it is not the rule itself.
8. Pydantic 2.14 (8 Oct 2026) dropped Python 3.9. The latest patch found is 2.14.4 (19 Nov 2026, from a search snippet).\[13\]\[14\]
9. Python: 3.10 is end of life (2026-10-01). 3.11 is scheduled to end in 2027-10, which falls inside 12 months.\[1\] 3.15.3 (8 Dec 2026) is current.\[1\]\[15\]\[16\] SQLAlchemy 2.1 and Pydantic 2.14 already require 3.10 or 3.11 as a minimum.
10. SQLite WAL lets readers and the writer run at the same time, but there is "only be one writer at a time". WAL "does not work over a network filesystem".\[17\] Keep the `.db` file on the app server's own disk.
11. APScheduler 3.x: you cannot share a job store between processes. Its FAQ recommends running the scheduler "in a dedicated process". A scheduler started in each web worker fires once per worker.\[18\]\[19\]
12. Celery: "Windows is no longer supported" (since 4.x; the stable docs are 5.7.0).\[4\]\[20\] On a Windows server, use a jobs table instead.\[4\]
13. htmx 4.0.0 shipped on 28 Aug 2026 with deliberate breaking changes. htmx 2 stays supported "indefinitely" and remains npm `latest` until early 2027 (secondary sources).\[21\]\[22\] Pin your htmx version.
14. FastAPI has built-in server-sent events (`EventSourceResponse`, added in 0.135.0, from a search snippet).\[23\] A page that only displays changes needs no WebSocket.
15. This run found no primary evidence on SPA-versus-htmx maintenance cost, and no sourced guidance on Entra ID or Kerberos for any of the four frameworks. Both are listed under "Not found".

## 2. Corrections

| # | What we believed | What is true | Source |
|---|---|---|---|
| C1 | "One process with SQLite in WAL mode carries most tools of this size." | Partly. WAL gives concurrent readers plus one writer, which suits this load. But every process must be on the same host: WAL "does not work over a network filesystem".\[17\] Many small offices keep files on a NAS or share, so the database must sit on the app server's local disk. The "carries most tools" capacity claim: not found (no measured source). | https://www.sqlite.org/wal.html |
| C2 | "`on_event` startup hooks are replaced by the lifespan handler." | Stronger than that. FastAPI deprecates them and skips them when `lifespan=` is set.\[6\] Starlette 1.0.0rc1 (23 Feb 2026) removed `on_event()`, `on_startup`/`on_shutdown` and `add_event_handler()` from Starlette. FastAPI also offers `Depends(..., scope="lifespan")` (lifespan dependencies, added in 0.166.0, from a search snippet).\[6\] | https://fastapi.tiangolo.com/advanced/lifespan/ ; https://packagetrack.dev/pypi/starlette (secondary)\[3\]\[7\] |
| C3 | "SQLAlchemy sessions belong to one request, and sharing one between threads corrupts data." | The documented rule is "Session per thread, AsyncSession per task". A Session "cannot be shared among concurrent threads or asyncio tasks without careful synchronization".\[12\] The docs say it is unsafe, not that it "corrupts data". Background jobs must open their own Session. | https://docs.sqlalchemy.org/en/21/orm/session_basics.html \[12\] |
| C4 | "FastAPI's `BackgroundTasks` are lost when the process stops." | True in effect, but the docs do not state it. BackgroundTasks run in the web process after the response. The docs point to "bigger tools like Celery" for heavier work in other processes.\[24\] No persistence or retry is documented, so treat the work as lost on restart. "Lost" is our inference. | https://fastapi.tiangolo.com/tutorial/background-tasks/ \[24\] |
| C5 | "A scheduler started inside the web process runs twice when there are two workers." | It runs once per process: N workers means N runs, and a dev auto-reloader adds one more.\[19\] Pointing every worker at one shared persistent job store does not fix it; APScheduler's FAQ answers "You can't" share one.\[18\] Fix: one dedicated scheduler process.\[19\] | https://apscheduler.readthedocs.io/en/3.x/faq.html \[18\] |
| C6 | (implicit) Current SQLAlchemy is 2.0 | 2.1 has been current since 24 Sep 2026 (2.1.10 on 4 Dec 2026). It needs Python 3.11 or newer, makes greenlet optional, and makes psycopg 3 the default for `postgresql://`. 2.0 still gets fixes (2.0.59 on 4 Dec 2026). | https://www.sqlalchemy.org/blog/2026/09/24/sqlalchemy-2.1.0-released/ \[11\] |
| C7 | (implicit) Any supported Python is fine | 3.10 reached end of life on 2026-10-01, and SQLAlchemy 2.1 refuses it. 3.11 ends in 2027-10 (scheduled), so a new tool should start on 3.13 or newer.\[1\]\[16\] | https://devguide.python.org/versions/ \[1\]\[11\] |
| C8 | (implicit) Django LTS is the safe pin | Still true, but the policy changes. 6.2 (April 2027) is the last LTS. From "Django 2028" there is one release every January, each supported for three years. | https://www.djangoproject.com/download/ \[2\] |
| C9 | "Server-sent events are simpler than WebSockets for a page that only shows changes." | Supported, not proven. FastAPI now ships SSE natively (0.135.0, from a search snippet), and htmx 4 ships first-party SSE and WebSocket extensions (secondary).\[25\] No primary source compares how hard the two are to build. | https://fastapi.tiangolo.com/tutorial/server-sent-events/ (snippet) |
| C10 | "Most in-house tools should trust the network's sign-in (Entra ID or Kerberos) and hold no passwords." | Not confirmed. This run opened no MSAL, Django `RemoteUserMiddleware`, SPNEGO or OWASP page. Treat it as an unsourced position. | Not found |
| C11 | "FastAPI or Flask … with htmx is easier to keep than a separate React front end; Django earns its size once there are users, roles and an admin screen." | Unconfirmed opinion. No study on maintenance cost was found. htmx itself broke compatibility in 4.0 (28 Aug 2026).\[21\] The "easier to keep" argument rests on there being one codebase and one deploy, not on evidence. | Not found; htmx 4: https://morello.dev/blog/htmx-4 (secondary) |

## 3. Facts table

Marked "[snippet]" where the quote came from a search-result page summary and the page itself was not opened or did not render that passage. Rule 10 says those do not count until reopened. They are kept because no contrary source was seen.

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | FastAPI latest | 0.169.1 | https://github.com/fastapi/fastapi/releases | "0.169.1 Latest" | 2026-12-27 [snippet]\[5\] |
| 2 | FastAPI old events | deprecated; skipped if lifespan set | https://fastapi.tiangolo.com/advanced/lifespan/ | "FastAPI skips the deprecated event handlers"\[6\] | read 2026-12-28 [snippet] |
| 3 | BackgroundTasks limit | heavy work → separate tool | https://fastapi.tiangolo.com/tutorial/background-tasks/ | "you might benefit from using other bigger tools like Celery."\[24\] | read 2026-12-28\[24\] |
| 4 | FastAPI SSE | built-in since 0.135.0 | https://fastapi.tiangolo.com/tutorial/server-sent-events/ | "Added in FastAPI 0.135.0." | read 2026-12-28 [snippet; fetch refused]\[23\] |
| 5 | Starlette latest | 1.11.2 | https://packagetrack.dev/pypi/starlette (secondary) | "Starlette 1.11.2 prevents regex backtracking" | 2026-12-19\[7\] |
| 6 | Starlette on Windows | colon paths rejected in StaticFiles | https://packagetrack.dev/pypi/starlette (secondary) | "rejects paths containing `:` when running on Windows" | 2026-12-19\[7\] |
| 7 | Starlette 1.0 removals | `on_event()` removed | https://packagetrack.dev/pypi/starlette (secondary) | "Remove on\_event() decorator from Starlette and Router." | 2026-02-23 (rc1) [snippet]\[7\] |
| 8 | Flask latest | 3.1.3 | https://pypi.org/project/Flask/ | "3.1.3 This release" … "Feb 19, 2026" | 2026-02-19 [snippet]\[9\] |
| 9 | Django latest | 6.1.4 | https://www.djangoproject.com/download/ | "The latest official version is 6.1.4." | read 2026-12-28\[2\] |
| 10 | Django 6.0 end | April 2027 | https://www.djangoproject.com/download/ | "6.0.11 \| August 4, 2026 \| April 2027" | read 2026-12-28\[2\] |
| 11 | Django 5.2 LTS end | April 2028 | https://www.djangoproject.com/download/ | "5.2.20 \| December 3, 2025 \| April 2028" | read 2026-12-28\[2\] |
| 12 | Django 6.2 LTS | due April 2027, ends April 2030 | https://www.djangoproject.com/download/ | "April 2027 \| December 2027 \| April 2030" | read 2026-12-28\[2\] |
| 13 | Django new policy | 3 years per release from 2028 | https://www.djangoproject.com/download/ | "Starting with Django 2028, every feature release receives the same three-year support period." | read 2026-12-28\[2\] |
| 14 | Install command differs by OS | `py` on Windows | https://www.djangoproject.com/download/ | "py -m pip install Django==6.1.4" | read 2026-12-28\[2\] |
| 15 | SQLAlchemy 2.1.0 | needs Python ≥3.11 | https://www.sqlalchemy.org/blog/2026/09/24/sqlalchemy-2.1.0-released/ | "Python 3.11 is the minimum version" | 2026-09-24\[11\] |
| 16 | SQLAlchemy async extra | greenlet optional | https://www.sqlalchemy.org/blog/2026/09/24/sqlalchemy-2.1.0-released/ | "no longer installs by default" | 2026-09-24\[11\] |
| 17 | SQLAlchemy current | 2.1.10 | https://docs.sqlalchemy.org/en/21/changelog/changelog_21.html | "Release: 2.1.10 current release \| Release Date: December 4, 2026" | 2026-12-04 [snippet]\[26\] |
| 18 | Session concurrency | one thread/task at a time | https://docs.sqlalchemy.org/en/21/orm/session_basics.html | "should be used in only one thread or task at a time."\[12\] | read 2026-12-28\[12\] |
| 19 | Alembic docs version | 1.20.1 | https://alembic.sqlalchemy.org/en/latest/ops.html | "Operation Reference — Alembic 1.20.1 documentation"\[27\] | read 2026-12-28 |
| 20 | Alembic on SQLite | batch "recreate" | https://alembic.sqlalchemy.org/en/latest/ops.html | "the “recreate” style of migration required by SQLite"\[27\] | read 2026-12-28 [snippet] |
| 21 | Pydantic 2.14 | drops 3.9, adds 3.15 | https://pydantic.dev/articles/pydantic-v2-14-release | "This release drops support for Python 3.9 and adds support for Python 3.15." | 2026-10-08 [snippet]\[28\] |
| 22 | Pydantic latest | 2.14.4 | https://docs.pydantic.dev/latest/changelog/ | "v2.14.4 (2026-11-19)" | 2026-11-19 [snippet; fetch failed]\[14\] |
| 23 | Python 3.10 | end of life 2026-10-01 | https://devguide.python.org/versions/ | "3.10  \| PEP 619  \| end-of-life  \| 2021-10-04  \| 2026-10-01"\[1\] | read 2026-12-28 [snippet]\[1\] |
| 24 | Python 3.11 | end of life scheduled 2027-10 | https://devguide.python.org/versions/ | "3.11 \| PEP 664 \| security \| 2022-10-24 \| *2027-10*" | page updated 2026-05-27\[1\] |
| 25 | Python current | 3.15.3 | https://www.python.org/downloads/ | "Python 3.15.3 Dec. 8, 2026" | 2026-12-08 [snippet]\[15\] |
| 26 | SQLite default journal | rollback (DELETE) | https://www.sqlite.org/wal.html | "An SQLite database connection defaults to journal_mode=DELETE."\[17\] | read 2026-12-28 |
| 27 | WAL concurrency | readers and writer in parallel | https://www.sqlite.org/wal.html | "readers do not block writers and a writer does not block readers"\[17\] | read 2026-12-28 |
| 28 | WAL writers | one at a time | https://www.sqlite.org/wal.html | "there can only be one writer at a time"\[17\] | read 2026-12-28 |
| 29 | WAL and shares | not on network filesystems | https://www.sqlite.org/wal.html | "WAL does not work over a network filesystem"\[17\] | read 2026-12-28 |
| 30 | `synchronous=NORMAL` trade | durability loss on power cut | https://www.sqlite.org/wal.html | "transactions are no longer durable and might rollback following a power failure or hard reset"\[17\] | read 2026-12-28 |
| 31 | APScheduler 3.x shared store | not possible | https://apscheduler.readthedocs.io/en/3.x/faq.html | "Short answer: You can't."\[18\] | docs 3.11.4.post1, read 2026-12-28\[18\] |
| 32 | APScheduler fix | dedicated process | https://apscheduler.readthedocs.io/en/3.x/faq.html | "Run the scheduler in a dedicated process"\[19\] | read 2026-12-28\[18\] |
| 33 | Celery on Windows | unsupported | https://docs.celeryq.dev/en/stable/faq.html | "Since Celery 4.x, Windows is no longer supported due to lack of resources." | docs 5.7.0, read 2026-12-28\[4\]\[20\] |
| 34 | htmx 4.0.0 | released 28 Aug 2026 | https://morello.dev/blog/htmx-4 (secondary) | "htmx 4.0.0 shipped today, August 28, 2026." | 2026-08-28 [snippet]\[21\] |
| 35 | htmx 2 support | indefinite | https://morello.dev/blog/htmx-4 (secondary, quoting announcement) | "will continue to be supported indefinitely" | 2026-08-28 [snippet]\[21\] |
| 36 | Litestar support | current + previous major | https://litestar.dev/about/litestar-releases | "When 3.0 is released, we will drop support for 1.x."\[29\] | read 2026-12-28 |

## 4. Findings

### 4.1 Choosing and laying out

**Framework choice for this reader.**

- **FastAPI** (0.169.1). Async-first and typed with Pydantic. It has built-in SSE, form models, request-body limits (0.164.0, from a secondary snippet) and Jinja2 templates through Starlette. It is the right choice when the tool is half API and half pages, or when you want SSE.
  - Its risk is churn. Releases are near-daily on 0.x, with "Breaking Changes" sections in the release notes (e.g. 0.143.0, 2026-10-08, from a search snippet).\[5\]\[30\] No formal support window was found.
- **Flask** (3.1.3, Feb 2026). The slowest-moving of the four: one stable release in the past 12 months, per the PyPI history.\[10\] It is the right choice for a forms-and-tables tool written in synchronous code. Its support policy was not found.
- **Django** (6.1.4). The only one with a published support calendar. Its built-in auth, permissions and admin are why it "earns its size". The docs for those features were not opened in this run, so treat that point as the repository's existing belief, not newly confirmed.
  - Pin 5.2 LTS (to April 2028) or move to 6.2 LTS after April 2027. Avoid starting on 6.0, which ends in April 2027.\[2\]
- **Litestar**. Its policy was opened: it supports the current and the previous major, aims for a major every 12–18 months, and keeps deprecations for the rest of a major series.\[29\]
  - Current version: 2.25.0 per the litestar.dev/about snippet, while `main` reports 3.0.0b0 (snippet).\[31\]\[32\] Whether 3.0 has shipped as of today: not found.
  - For a one-person shop its smaller ecosystem matters more than its features. Choose it only if you already know it.

**Server-rendered pages with htmx versus a separate front end.** No study measuring maintenance effort (sample, effect size, replication) was found, so rule 8 cannot be met: not found. The reasoned position is that one codebase, one deploy and one language suit a single maintainer, but it is a judgment, not evidence. Two version facts matter:

- htmx 4 (28 Aug 2026) moved to `fetch()`, made attribute inheritance explicit, and swaps error responses by default (secondary sources).\[33\]
- htmx 2 stays npm `latest` until early 2027. If you load htmx from a CDN without a version you will be moved to 4 then, so pin a version or vendor the file.\[25\]\[34\]

**Folder layout.** No primary source gives a line-count-based layout, so the layouts below are recommendations, not sourced facts.

At about 2,000 lines:
```
app/
  main.py          # create_app(), lifespan, routers included
  settings.py      # one Settings object, read once from env/.env
  db.py            # engine, session factory, get_session dependency
  models.py        # SQLAlchemy models
  routes/          # one module per screen: orders.py, stock.py
  templates/       # base.html + one folder per screen; partials/ for htmx fragments
  static/
  jobs.py          # jobs table (see 4.3)
worker.py          # job worker entry point (separate process)
scheduler.py       # scheduler entry point (separate process)
migrations/        # Alembic
tests/
```
At about 20,000 lines, split by business area, not by technical layer: `app/orders/{routes.py,models.py,service.py,templates/}`, `app/stock/...`, with `app/core/` for settings, db, auth and jobs. Keep `service.py` free of web objects so jobs and tests can call it without HTTP.

**Settings, startup, shutdown.**

- Read settings once at startup (pydantic-settings exists; its version was not verified in this run).
- In FastAPI, open shared resources (engine, HTTP client) in a lifespan context manager or a lifespan dependency, and close them after `yield`. Never mix `lifespan=` with `on_event`.\[6\]\[35\]
- Flask uses an app factory. Django uses `settings.py` plus `AppConfig.ready()`. The Flask and Django docs were not opened in this run.

**Moving an old app to current patterns (checklist):**

1. Replace `@app.on_event` with lifespan; Starlette 1.0 removed it at its level.
2. Replace Starlette-level `@app.route`, `@app.middleware` and `@app.exception_handler` decorators on plain Starlette apps; 1.0 removed them (secondary).\[7\]
3. Pydantic v1 patterns become v2. FastAPI has a "Migrate from Pydantic v1 to Pydantic v2" guide (seen in the navigation, not opened).
4. SQLAlchemy `Query` style becomes 2.0/2.1 `select()` style. Add `sqlalchemy[asyncio]` if you use async.
5. Python: move to 3.13 or newer.
6. Pin htmx.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Python launcher | `py -m pip …` (Django's own instructions) | `python -m pip …` in a venv | Same on both | Python install may need IT approval: not found |
| Frameworks | All four are pure-Python pip installs: same on both | Same | Same | Same; all permissively licensed (Section 8) |
| Starlette StaticFiles | 1.11.2 rejects `:` paths (Windows-only check)\[7\] | Not applicable | Same | Same |
| htmx file | Vendor a pinned copy | Same | CDN acceptable | Vendor it: proxy or CDN policy is an IT matter (not found) |

### 4.2 Data and requests

**SQLAlchemy or plain `sqlite3`.**

- Use plain `sqlite3` (standard library) for a jobs table or a few tables.
- Use SQLAlchemy 2.1 plus Alembic once you have more than a handful of models or need migrations.
- Both need the same pragmas per connection (`journal_mode=WAL` once per file, plus a busy timeout). SQLite connections default to `journal_mode=DELETE`.\[17\]
- Do not put the file on a share: WAL "does not work over a network filesystem".\[17\]
- `PRAGMA synchronous=NORMAL` in WAL mode trades durability on power loss for speed.\[17\] For order or stock data, keep FULL unless you have measured a need.

**Sessions and transactions per request.**

- Create one Session per request through a yield dependency (FastAPI), the request teardown (Flask), or Django's built-in per-request handling.
- Commit at the end and roll back on error.
- Never pass the request's Session to a thread, a BackgroundTask or a job. The documented rule is "Session per thread, AsyncSession per task".\[12\]\[36\]

**Alembic on a live SQLite file.**

- Most ALTER operations on SQLite need Alembic's batch mode. Batch mode copies the table and runs in "online" mode (snippet).\[27\] Set `render_as_batch=True` in `env.py` (secondary sources agree; the Alembic batch page was not opened).\[37\]\[38\]
- Procedure for a running tool (recommendation):
  1. Stop the worker and scheduler.
  2. Take a copy with the Python `Connection.backup` API (not verified in this run).
  3. Run `alembic upgrade head`.
  4. Restart.
- A batch migration rebuilds whole tables, so do not run it while users write.\[27\]

**Forms that keep what was typed.**

- On a failed validation, re-render the same template with the submitted values and per-field errors, rather than redirecting.
- FastAPI supports form models (Pydantic models for `Form` data, seen in the docs navigation).
- With htmx 2 an error status is not swapped by default. htmx 4 swaps error responses by default (secondary).\[34\] The return status you choose therefore depends on the htmx version: test this when upgrading.

**Two people editing the same row.**

- Use optimistic locking: a `version` integer column, with `UPDATE … SET …, version = version + 1 WHERE id = ? AND version = ?`.
- If no row was updated, show "changed by someone else" with both values.
- SQLAlchemy's `version_id_col` mapper option does this. That doc page was not opened in this run: verify.
- SQLite's single writer means there is no row-level lock to rely on.

**File uploads.**

- FastAPI/Starlette parse multipart. Starlette 1.11.0 decodes multipart text as UTF-8 with a latin-1 fallback (secondary).\[7\]
- Set an explicit request body limit. FastAPI added configurable limits in 0.164.0 (secondary snippet); Starlette added `max_body_size` (secondary).\[7\]\[39\]
- Store uploads outside `static/` and under generated names. The OWASP File Upload cheat sheet was not opened: not found.

**Pages that change without a reload.** Use htmx polling or SSE for one-way updates. FastAPI has `EventSourceResponse` (0.135.0, from a snippet).\[23\] Use WebSockets only for two-way interaction.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| SQLite file location | Local NTFS disk, not a mapped drive or UNC share | Local disk, not NFS/SMB | Same | "Home drives" are often network shares, so check (WAL fails over a network filesystem)\[17\] |
| Backups | Python backup API | Same | Same | Same |
| Alembic batch mode | Same on both | Same on both | Same | Same |
| Antivirus and `-wal`/`-shm` files | Effect of real-time scanning: not found | Not applicable | — | IT exclusions needed: not found |

### 4.3 Work outside the request

**A jobs table compared with queue libraries, for one server.**

- **Celery**: not supported on Windows ("Since Celery 4.x, Windows is no longer supported due to lack of resources."), and it needs a broker.\[20\] Avoid it here.\[4\]
- **RQ, Dramatiq, Huey, Procrastinate.** These details come from the enrichment pass. Versions are read from doc page titles, not PyPI.
  - **RQ**: "RQ supports Redis >= 6.2 and Valkey >= 7.2." (python-rq.org/docs, read 2026-12-28). Its docs also say workers need `fork()` and cannot run on Windows without WSL (snippet only). Features marked "New in version 3.0" put RQ at 3.x or later; exact version not found.
  - **Dramatiq 2.2.0** (dramatiq.io docs): "RabbitMQ is the recommended message broker, but Dramatiq also supports Redis." (snippet).
  - **Huey 3.5.6** (huey.readthedocs.io): `SqliteHuey` is "Huey that utilizes sqlite3 for queue and result storage." It is the only one of the four whose docs show SQLite storage.
  - **Procrastinate** (procrastinate.readthedocs.io, snippet): Python 3.11+, "leveraging PostgreSQL 13+ to store task definitions". Its GitHub README says PostgreSQL 15+, so the minimum version is contested. The docs have a "Running on Windows" how-to (seen in the navigation, not opened).
- **APScheduler 3.x**: a scheduler, not a durable queue across processes. "You can't" share its job store between processes; run it in a dedicated process.\[18\]\[19\] APScheduler 4 is designed for shared data stores (PyPI page of 4.0.0a5, a pre-release).\[40\] Its status as of today: not found.

Recommendation: on one server with SQLite, a jobs table in the same file is the simplest dependable design. It survives restarts, needs no extra service, and works the same on Windows and Linux. Run three processes from the same code: the web app, `worker.py` and `scheduler.py`. On Windows run each as a service; on Linux run each as a systemd unit (the repository's existing "running a web tool as a service on Windows" skill applies).

**The example covers:**

- **One run at a time**: claims happen inside `BEGIN IMMEDIATE`, which takes SQLite's write lock up front. A kind that already has a live lease is skipped.
- **Retries**: exponential backoff (30 s, 60 s, …), up to `max_attempts`.
- **A job that dies halfway**: each claim holds a lease. A worker that dies stops renewing it, and another worker re-claims the job after expiry. A stale worker cannot mark the job done.
- **Progress**: `report(pct)` writes progress and renews the lease.
- **Restarts**: everything lives in the table.
- **Scheduler apart from the web workers**: `schedule_due` uses a unique key per time slot, so even two schedulers enqueue only once.

**Execution status: NOT RUN.** This run had no code-execution tool. The code was written for Python 3.11–3.15 and pytest, using only the standard library besides pytest. Neither operating system was tested.

`jobs.py`
```python
"""Small SQLite jobs table: enqueue, claim with lease, retry, progress."""
import json
import sqlite3
import time
import traceback

SCHEMA = """
CREATE TABLE IF NOT EXISTS jobs (
  id INTEGER PRIMARY KEY,
  kind TEXT NOT NULL,
  payload TEXT NOT NULL DEFAULT '{}',
  status TEXT NOT NULL DEFAULT 'queued'
    CHECK (status IN ('queued','running','done','failed')),
  attempts INTEGER NOT NULL DEFAULT 0,
  max_attempts INTEGER NOT NULL DEFAULT 3,
  run_after REAL NOT NULL,
  locked_by TEXT,
  lease_until REAL,
  progress INTEGER NOT NULL DEFAULT 0,
  last_error TEXT,
  unique_key TEXT UNIQUE,
  created_at REAL NOT NULL,
  finished_at REAL
);
CREATE INDEX IF NOT EXISTS jobs_ready ON jobs(status, run_after);
"""


class LeaseLost(Exception):
    """Another worker now owns the job; stop quietly."""


def connect(path):
    conn = sqlite3.connect(path, timeout=30, isolation_level=None)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA busy_timeout=30000")
    conn.executescript(SCHEMA)
    return conn


def _now(now):
    return time.time() if now is None else now


def enqueue(conn, kind, payload=None, *, unique_key=None, delay=0.0,
            max_attempts=3, now=None):
    now = _now(now)
    cur = conn.execute(
        "INSERT OR IGNORE INTO jobs (kind, payload, max_attempts, run_after,"
        " unique_key, created_at) VALUES (?, ?, ?, ?, ?, ?)",
        (kind, json.dumps(payload or {}), max_attempts, now + delay,
         unique_key, now))
    return cur.lastrowid if cur.rowcount == 1 else None


def claim(conn, worker_id, *, lease_seconds=60.0, now=None):
    now = _now(now)
    conn.execute("BEGIN IMMEDIATE")
    try:
        conn.execute(
            "UPDATE jobs SET status='failed', last_error='lease expired',"
            " finished_at=? WHERE status='running' AND lease_until < ?"
            " AND attempts >= max_attempts", (now, now))
        row = conn.execute(
            """SELECT id FROM jobs
               WHERE ((status='queued' AND run_after <= ?)
                   OR (status='running' AND lease_until < ?))
                 AND kind NOT IN (SELECT kind FROM jobs
                                  WHERE status='running' AND lease_until >= ?)
               ORDER BY run_after, id LIMIT 1""",
            (now, now, now)).fetchone()
        if row is not None:
            conn.execute(
                "UPDATE jobs SET status='running', locked_by=?, lease_until=?,"
                " attempts=attempts+1 WHERE id=?",
                (worker_id, now + lease_seconds, row["id"]))
        conn.execute("COMMIT")
    except BaseException:
        conn.execute("ROLLBACK")
        raise
    if row is None:
        return None
    return conn.execute("SELECT * FROM jobs WHERE id=?", (row["id"],)).fetchone()


def set_progress(conn, job_id, worker_id, pct, *, lease_seconds=60.0, now=None):
    now = _now(now)
    cur = conn.execute(
        "UPDATE jobs SET progress=?, lease_until=? WHERE id=?"
        " AND status='running' AND locked_by=?",
        (max(0, min(100, int(pct))), now + lease_seconds, job_id, worker_id))
    return cur.rowcount == 1


def complete(conn, job_id, worker_id, *, now=None):
    cur = conn.execute(
        "UPDATE jobs SET status='done', progress=100, finished_at=?,"
        " locked_by=NULL, lease_until=NULL"
        " WHERE id=? AND status='running' AND locked_by=?",
        (_now(now), job_id, worker_id))
    return cur.rowcount == 1


def fail(conn, job, worker_id, error, *, base_delay=30.0, now=None):
    now = _now(now)
    if job["attempts"] >= job["max_attempts"]:
        sql = ("UPDATE jobs SET status='failed', last_error=?, finished_at=?,"
               " locked_by=NULL, lease_until=NULL WHERE id=? AND locked_by=?")
        args = (error, now, job["id"], worker_id)
    else:
        retry_at = now + base_delay * 2 ** (job["attempts"] - 1)
        sql = ("UPDATE jobs SET status='queued', last_error=?, run_after=?,"
               " locked_by=NULL, lease_until=NULL WHERE id=? AND locked_by=?")
        args = (error, retry_at, job["id"], worker_id)
    return conn.execute(sql, args).rowcount == 1


def run_one(conn, worker_id, handlers, *, lease_seconds=60.0, now=None):
    job = claim(conn, worker_id, lease_seconds=lease_seconds, now=now)
    if job is None:
        return None

    def report(pct):
        if not set_progress(conn, job["id"], worker_id, pct,
                            lease_seconds=lease_seconds, now=now):
            raise LeaseLost(job["id"])

    try:
        handlers[job["kind"]](json.loads(job["payload"]), report)
    except LeaseLost:
        return job["id"]
    except Exception:
        fail(conn, job, worker_id, traceback.format_exc(limit=5), now=now)
    else:
        complete(conn, job["id"], worker_id, now=now)
    return job["id"]


def work_forever(path, worker_id, handlers, *, poll=2.0):
    """Entry point for worker.py; stop with Ctrl+C or the service manager."""
    conn = connect(path)
    try:
        while True:
            if run_one(conn, worker_id, handlers) is None:
                time.sleep(poll)
    except KeyboardInterrupt:
        pass
    finally:
        conn.close()


def schedule_due(conn, *, every=900, now=None):
    """Call from scheduler.py each minute; enqueues one ERP pull per slot."""
    now = _now(now)
    slot = int(now // every)
    return enqueue(conn, "erp_pull", {"slot": slot},
                   unique_key=f"erp_pull:{slot}", now=now)
```

`test_jobs.py`
```python
import pytest

import jobs


@pytest.fixture
def db(tmp_path):
    path = str(tmp_path / "app.db")
    conn = jobs.connect(path)
    yield path, conn
    conn.close()


def row(conn, jid):
    return conn.execute("SELECT * FROM jobs WHERE id=?", (jid,)).fetchone()


def test_wal_enabled(db):
    _, conn = db
    assert conn.execute("PRAGMA journal_mode").fetchone()[0] == "wal"


def test_unique_key_dedups(db):
    _, conn = db
    assert jobs.enqueue(conn, "erp_pull", unique_key="k", now=0) is not None
    assert jobs.enqueue(conn, "erp_pull", unique_key="k", now=0) is None
    assert conn.execute("SELECT COUNT(*) FROM jobs").fetchone()[0] == 1


def test_claim_is_exclusive_across_connections(db):
    path, conn = db
    other = jobs.connect(path)
    try:
        jobs.enqueue(conn, "mail", now=0)
        assert jobs.claim(conn, "w1", now=1) is not None
        assert jobs.claim(other, "w2", now=1) is None
    finally:
        other.close()


def test_retry_backoff_then_failed(db):
    _, conn = db
    jid = jobs.enqueue(conn, "report", now=1000)

    def boom(payload, report):
        raise ValueError("ERP down")

    h = {"report": boom}
    assert jobs.run_one(conn, "w1", h, now=1000) == jid
    r = row(conn, jid)
    assert (r["status"], r["attempts"], r["run_after"]) == ("queued", 1, 1030)
    assert jobs.run_one(conn, "w1", h, now=1010) is None
    jobs.run_one(conn, "w1", h, now=1030)
    jobs.run_one(conn, "w1", h, now=1090)
    r = row(conn, jid)
    assert r["status"] == "failed" and r["attempts"] == 3
    assert "ERP down" in r["last_error"]


def test_dead_worker_job_is_reclaimed(db):
    _, conn = db
    jid = jobs.enqueue(conn, "report", now=0)
    assert jobs.claim(conn, "w1", lease_seconds=60, now=0)["id"] == jid
    assert jobs.claim(conn, "w2", now=30) is None
    again = jobs.claim(conn, "w2", lease_seconds=60, now=61)
    assert again["id"] == jid and again["attempts"] == 2
    assert jobs.complete(conn, jid, "w1", now=62) is False
    assert jobs.complete(conn, jid, "w2", now=62) is True


def test_progress_then_done(db):
    _, conn = db
    seen = []

    def work(payload, report):
        report(50)
        seen.append(conn.execute("SELECT progress FROM jobs").fetchone()[0])

    jid = jobs.enqueue(conn, "report", {"month": "2026-12"}, now=0)
    jobs.run_one(conn, "w1", {"report": work}, now=0)
    r = row(conn, jid)
    assert seen == [50] and r["status"] == "done" and r["progress"] == 100


def test_one_run_at_a_time_per_kind(db):
    path, conn = db
    other = jobs.connect(path)
    try:
        a = jobs.enqueue(conn, "erp_pull", now=0)
        b = jobs.enqueue(conn, "erp_pull", now=0)
        assert jobs.claim(conn, "w1", now=1)["id"] == a
        assert jobs.claim(other, "w2", now=1) is None
        jobs.complete(conn, a, "w1", now=2)
        assert jobs.claim(other, "w2", now=3)["id"] == b
    finally:
        other.close()


def test_scheduler_enqueues_once_per_slot(db):
    _, conn = db
    assert jobs.schedule_due(conn, now=900) is not None
    assert jobs.schedule_due(conn, now=1799) is None
    assert jobs.schedule_due(conn, now=1800) is not None
```

**How to run it (not run here):**

- Windows 11: `py -m venv .venv`, then `.venv\Scripts\activate`, then `py -m pip install pytest`, then `py -m pytest -q`.
- Linux: `python3 -m venv .venv && . .venv/bin/activate && python -m pip install pytest && python -m pytest -q`. On Bazzite or Fedora Atomic, a venv in your home folder needs no root (not verified in this run).

**Design notes:**

- `isolation_level=None` gives autocommit, so the explicit `BEGIN IMMEDIATE` controls the transaction.
- The per-kind exclusion makes every kind single-flight. Mail is serialized too, which is fine at this scale; add an `exclusive` column if not.
- Long reports must call `report()` more often than once per `lease_seconds`, or another worker will take the job over.
- In the web app, show progress by polling `SELECT status, progress` from an htmx fragment, or stream it over SSE.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Jobs table (example) | Same code | Same code | Same | Same; no extra service to get approved |
| Celery | Unsupported since 4.x\[20\] | Supported | — | Unsupported on Windows servers |
| Running worker and scheduler as services | Service wrapper or Task Scheduler (existing skill; not re-verified) | systemd units (not re-verified) | Admin rights needed to install a service | IT may forbid services: not found |
| APScheduler in web workers | Duplicates per worker\[19\] | Same | Same | Same |
| Stop signal | `KeyboardInterrupt` handled; service-stop not verified | Add a SIGTERM handler | — | — |

### 4.4 Sign-in, tests and upkeep

**Entra ID and Kerberos sign-in.** This run did not open MSAL Python, Django `RemoteUserMiddleware`, pyspnego/requests-gssapi or the OWASP Authentication/Session/CSRF cheat sheets. Per-framework guidance is therefore **not found**, and "What we believe" item 8 is unconfirmed. Structural points that do not depend on those pages:

- Network sign-in moves password storage out of the app.
- Kerberos assumes the client PC is joined to the company domain. Personal home PCs usually are not, so a home-PC development path needs a fallback login. That fallback is a design inference, not sourced.

**Roles, sessions, CSRF.** Server-rendered forms need CSRF protection whatever the sign-in method. The secondary FastAPI changelog digest (0.165.2) says FastAPI documented "CSRF risks with Pydantic's Json type" (snippet).\[3\] The Django/Flask-WTF CSRF docs were not opened.

**Testing.**

- FastAPI documents `TestClient`, "Testing a Database", "Testing Lifespan Dependencies" and "Testing Dependencies with Overrides" (all seen in the docs navigation, not opened).\[6\]
- Recommendation: test against a real SQLite file in `tmp_path`, as the example does, not an in-memory database, because WAL needs a file.
- Browser tests (Playwright): not verified in this run.

**Logging, health checks, error pages.** No primary source opened. As a recommendation: expose `/healthz` that runs `SELECT 1` and reports the oldest queued job's age, so a stuck worker is visible.

**Breaking changes from roughly the last two years (sourced in this run):**

- Starlette 1.0 (22 Mar 2026): removed `on_event`, `on_startup`/`on_shutdown`, `add_event_handler`, and the `@app.route`/`@app.middleware`/`@app.exception_handler` decorators; Jinja2 autoescape is on by default (secondary).\[7\]\[8\]
- Starlette 1.10–1.11.2 (to 19 Dec 2026): multidict equality keeps the order of values under a repeated key; multipart is decoded as UTF-8; some same-segment route patterns now give 404; colon paths are rejected on Windows (secondary).\[7\]
- FastAPI 0.151.0 (20 Oct 2026): JSON bodies distinguish explicit `null` from an omitted value (secondary snippet).\[41\]
- SQLAlchemy 2.1 (24 Sep 2026): Python 3.11 or newer, greenlet optional, new default PostgreSQL/Oracle drivers.\[11\]
- Pydantic 2.14 (8 Oct 2026): Python 3.9 dropped.\[13\]
- htmx 4 (28 Aug 2026): fetch core, explicit inheritance, new event names, error responses swapped (secondary).\[34\]\[42\]
- Python 3.10 end of life (1 Oct 2026).\[43\] Django 4.2 LTS ended 7 Apr 2026 (download page table).\[1\]\[2\]

**How often to update (recommendation):**

- Django: always apply patch releases. Django's download page says patch releases are "100% compatible with the associated feature release, unless this is impossible for security reasons or to prevent data loss". It concludes that the answer to "should I upgrade to the latest patch release?" "will always be 'yes.'"
- FastAPI and Starlette: pin exactly, review weekly, and read each "Breaking Changes" heading.
- SQLAlchemy, Alembic, Pydantic, Flask: monthly.
- Python: one feature version behind current, and never past end of life.
- htmx: pinned, upgraded deliberately.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Kerberos/SPNEGO | Not found | Not found | Usually not domain-joined (inference) | Domain-joined; IT owns SPNs: not found |
| Entra ID (MSAL) | Not found | Not found | Not found | App registration needs a tenant admin: not found |
| Tests with real SQLite file | Same on both | Same on both | Same | Same |
| Update cadence | Same on both | Same | You control updates | IT may freeze versions: not found |

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
|---|---|---|---|---|---|---|---|
| Python | Runtime | 3.15.3 | 2026-12-08 [snippet]\[15\] | python.org installer; `py -3.15` | distro package; `python3` | PSF License (not re-verified); free | https://www.python.org/downloads/ |
| FastAPI | Web framework | 0.169.1 | 2026-12-27 [snippet]\[5\] | `py -m pip install "fastapi[standard]==0.169.1"` | `python -m pip install "fastapi[standard]==0.169.1"` | MIT (not re-verified); free | https://github.com/fastapi/fastapi/releases |
| Starlette | ASGI toolkit under FastAPI | 1.11.2 | 2026-12-19 (secondary)\[7\] | installed with FastAPI | same | BSD-3 (not re-verified); free | https://packagetrack.dev/pypi/starlette |
| Flask | Web framework | 3.1.3 | 2026-02-19 [snippet] | `py -m pip install Flask==3.1.3` | `python -m pip install Flask==3.1.3` | BSD-3 (not re-verified); free | https://pypi.org/project/Flask/ |
| Django | Web framework | 6.1.4 (5.2.20 LTS) | not found | `py -m pip install Django==6.1.4` | `python -m pip install Django==6.1.4` | BSD (stated on page); free | https://www.djangoproject.com/download/ |
| Litestar | Web framework | 2.25.0 [snippet]; 3.0 not found\[31\] | not found | `py -m pip install litestar` | `python -m pip install litestar` | MIT [snippet]; free\[31\] | https://litestar.dev/about/litestar-releases |
| SQLAlchemy | ORM/SQL toolkit | 2.1.10 (also 2.0.59) | 2026-12-04 | `py -m pip install "sqlalchemy==2.1.10"` | same with `python -m pip` | MIT (not re-verified); free | https://www.sqlalchemy.org/blog/2026/09/24/sqlalchemy-2.1.0-released/ |
| Alembic | Migrations | 1.20.1 (docs title)\[27\] | not found | `py -m pip install alembic` | `python -m pip install alembic` | MIT (not re-verified); free | https://alembic.sqlalchemy.org/en/latest/ops.html |
| Pydantic | Validation | 2.14.4 | 2026-11-19 [snippet] | installed with FastAPI | same | MIT (not re-verified); free | https://docs.pydantic.dev/latest/changelog/ |
| htmx | Partial page updates | 4.0.2 (2.x still supported) | 4.0.0: 2026-08-28 (secondary)\[21\]\[44\] | vendor pinned `htmx.min.js` | same | not verified | https://morello.dev/blog/htmx-4 |
| SQLite | Database | not found (bundled with `sqlite3`) | not found | built in | built in | Public domain (not re-verified) | https://www.sqlite.org/wal.html |
| APScheduler | Scheduler | 3.11.4.post1 (docs)\[45\] | not found | `py -m pip install "apscheduler<4"` | same | MIT (not re-verified) | https://apscheduler.readthedocs.io/en/3.x/faq.html |
| Celery | Task queue | 5.7.0 (docs)\[4\] | not found | Not supported on Windows\[20\] | `python -m pip install celery` + broker | BSD-3 (not re-verified) | https://docs.celeryq.dev/en/stable/faq.html |

## 6. Changing in the next 12 months

- **Python 3.11** end of life is scheduled for **2027-10**, inside 12 months: flag.\[1\] Plan moves to 3.13 or newer. 3.16 is expected 2027-10-06 (python.org downloads snippet).\[15\]\[16\]
- **Django 6.0** ends in **April 2027**: flag. **Django 6.1** mainstream support ends April 2027 and security support ends December 2027. **Django 6.2 LTS** is due in **April 2027**, within 6 months. **Django 2028** follows in January 2028 with the new yearly scheme.\[2\]
- **htmx**: npm `latest` moves from 2.x to 4.x "until early 2027" (secondary), so unpinned CDN users will be upgraded across breaking changes.\[25\]
- **Litestar 3.0**: `main` reports 3.0.0b0 [snippet] and the roadmap says "Q3-Q4 2026" [snippet]. When 3.0 ships, 1.x support ends and 2.x continues.\[29\]\[31\]\[32\]
- **FastAPI**: no announced 1.0 date was found. Expect continued near-daily 0.x releases.
- **SQLAlchemy 2.0**: still receiving releases (2.0.59).\[11\] Its end-of-support date was not found.
- **APScheduler 4**: still pre-release as far as was found (4.0.0a5 on PyPI); final release date not found.\[40\]

## 7. Common mistakes (including AI-assistant mistakes)

**What holds for every AI tool:** a model's training data lags behind releases like FastAPI 0.169, Starlette 1.11, SQLAlchemy 2.1, Pydantic 2.14 and htmx 4. Any assistant may reproduce older patterns unless the repository pins versions and its skills state the current ones. This is an inference: no study measuring it was found (rule 8: not found).

**Vendor differences:**

- FastAPI now ships "an official FastAPI skill for coding agents" (changelog digests, secondary snippets).\[39\] Any tool that reads Agent Skills can use it. The repository states Claude, Codex, GitHub Copilot, Cursor and Gemini CLI read Agent Skills; this run did not verify each.
- ChatGPT web chat and models run on one's own PC see only what you paste: not verified per product.

**Mistakes, with sources:**

1. Writing `@app.on_event("startup")`, or mixing it with `lifespan=` and expecting both to run. It is deprecated in FastAPI, skipped when `lifespan=` is set, and removed from Starlette 1.0 (Corrections C2).\[6\]\[7\]\[8\]\[46\]
2. Passing the request's SQLAlchemy Session into `BackgroundTasks`, a thread or `asyncio.gather` tasks. The rule is one Session per thread and one AsyncSession per task (C3).\[12\]
3. Using BackgroundTasks for ERP pulls or month-end reports. Nothing persists or retries them; FastAPI points to separate tools (C4).\[24\]
4. Starting APScheduler inside `create_app()` with several Uvicorn/Gunicorn workers or a reloader. That gives one scheduler per process (C5).\[18\]\[19\]
5. Assuming SQLAlchemy 2.0 is current, or installing 2.1 on Python 3.10 (it fails: 2.1 needs 3.11 or newer), or using async without `sqlalchemy[asyncio]` (C6).\[11\]
6. Pydantic v1 idioms in v2 code. FastAPI keeps a migration guide (seen in navigation); Pydantic 2.14 needs Python 3.10 or newer (snippet).
7. Putting the SQLite file on a network drive with WAL on (C1), or treating WAL as multi-writer.\[17\]
8. Recommending Celery for a Windows server (Facts #33).\[4\]\[20\]
9. Loading htmx from an unversioned CDN URL (Section 6).\[25\]

## 8. Sources and licenses

General rule for an Apache-2.0 repository:

- A short quote with attribution is acceptable for any source.
- Paraphrase with a link is always fine.
- Adapting code from MIT or BSD projects needs the original copyright notice and license text kept with the adapted code.
- Licenses marked "not re-verified" were not opened in this run; check them before adapting code.

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| fastapi.tiangolo.com | MIT (not re-verified) | Yes, brief | Yes | Yes, keep MIT notice | "FastAPI documentation, MIT" + URL |
| packagetrack.dev (secondary, Starlette notes) | Starlette BSD-3 (not re-verified); site terms not checked | Brief | Yes | From the Starlette repo only | Starlette + URL, "secondary" |
| djangoproject.com | BSD (stated on page) | Yes, brief | Yes | Yes, keep BSD notice | "Django Software Foundation" + URL |
| sqlalchemy.org, alembic.sqlalchemy.org | MIT (not re-verified) | Yes, brief | Yes | Yes, keep MIT notice | "SQLAlchemy authors, MIT" + URL |
| pydantic.dev | MIT (not re-verified) | Brief | Yes | Yes, keep notice | Pydantic + URL |
| sqlite.org | Public domain (not re-verified) | Yes | Yes | Yes | "sqlite.org" + URL |
| devguide.python.org / python.org | PSF (not re-verified) | Brief | Yes | Check first | "Python Software Foundation" + URL |
| apscheduler.readthedocs.io, docs.celeryq.dev, litestar.dev | MIT / BSD-3 / MIT (not re-verified) | Brief | Yes | Yes, keep notice | Project + URL |
| morello.dev, abit.ee (secondary blogs) | Not checked | Short quote only | Yes | No | Author + URL, "secondary" |
| pypi.org, github.com release pages | Each project's | Versions and dates only | Yes | No | Project + URL |

## 9. Not found, contested, not covered

**Not found** (searched or attempted, no usable primary source):

- A study on the maintenance cost of SPA versus server-rendered pages or htmx (rule 8).
- Support or end-of-life policies for FastAPI and for Flask.
- The exact current RQ version.
- Release dates for RQ, Dramatiq 2.2.0, Huey 3.5.6 and Procrastinate.
- Procrastinate's minimum PostgreSQL version is contested: 13+ in its docs, 15+ in its README.
- The same details for Uvicorn and pytest.
- Release dates for Alembic 1.20.1 and APScheduler 3.11.4.post1; whether Litestar 3.0 has shipped; APScheduler 4 status.
- MSAL Python (Entra ID), Django `RemoteUserMiddleware`, Kerberos/SPNEGO on Windows and Linux (pyspnego, requests-gssapi), and the OWASP Authentication, Session Management, CSRF and File Upload cheat sheets. None were opened.
- Capacity numbers for "one process with SQLite carries most tools" (rule 11 requires hardware and date).
- Windows Home versus Pro/Enterprise differences for running services; IT policy effects on pip, CDN and services.
- htmx's licence.

**Pages that refused or failed:**

- https://fastapi.tiangolo.com/tutorial/server-sent-events/: direct fetch refused. Wanted: an SSE quote and the version it was added in.
- https://docs.pydantic.dev/latest/changelog/: redirect returned a client error. Wanted: the 2.14.4 date.
- https://fastapi.tiangolo.com/release-notes/ and https://fastapi.tiangolo.com/advanced/lifespan/: opened, but only the navigation rendered within the token limit. Wanted: verbatim release and deprecation lines. Next run, try the raw.githubusercontent.com copy of `docs/en/docs/release-notes.md` (path not verified).

**Contested or uncertain:**

- Alembic's current version: the docs page title says 1.20.1, while its search metadata says 1.21.0.\[27\] Treat 1.20.1 as the documented version until PyPI confirms.
- htmx dates rest only on secondary\[21\] sources that quote the announcement (2.x supported "indefinitely"; npm `latest` until early 2027). Confirm on htmx.org.

**Not covered in depth:** Question 4 (sign-in per framework, roles, sessions/CSRF details, browser testing, logging and error pages) is largely unanswered beyond the structure above. File uploads and optimistic locking rest on recommendations, not opened sources. Rerun Question 4 as its own run.

## Sources

1. [Status of Python versions](https://devguide.python.org/versions/)
2. [Download Django](https://www.djangoproject.com/download/)
3. [FastAPI Updates by Tiangolo - December 2026 - Releasebot](https://releasebot.io/updates/tiangolo/fastapi)
4. [Frequently Asked Questions — Celery 5.7.0 documentation](https://docs.celeryq.dev/en/stable/faq.html)
5. [Releases · fastapi/fastapi · GitHub](https://github.com/fastapi/fastapi/releases)
6. [Lifespan Dependencies - FastAPI](https://fastapi.tiangolo.com/advanced/lifespan/)
7. [starlette changelog and release notes](https://packagetrack.dev/pypi/starlette)
8. [Starlette 1.0.0: Eight Years on Zero-Ver and Finally a Stable Release](https://abit.ee/en/soft/starlette-python-framework-100-fastapi-asgi-async-web-development-release-mcp-sdk-en)
9. [Flask · PyPI](https://pypi.org/project/Flask/)
10. [Flask (PyPI) — latest version 3.1.3](https://vigia.coredls.cloud/pypi/flask)
11. [SQLAlchemy](https://www.sqlalchemy.org/blog/2026/09/24/sqlalchemy-2.1.0-released/)
12. [Session Basics — SQLAlchemy 2.1 Documentation](https://docs.sqlalchemy.org/en/21/orm/session_basics.html)
13. [pydantic · PyPI](https://pypi.org/project/pydantic/2.14.0/)
14. [Changelog](https://docs.pydantic.dev/latest/changelog/)
15. [Download Python](https://www.python.org/downloads/)
16. [Python versions and end-of-life dates](https://academy.vercaa.com/lessons/python-version-support-and-end-of-life-dates)
17. [Write-Ahead Logging](https://www.sqlite.org/wal.html)
18. [Frequently Asked Questions — APScheduler 3.11.4.post1 documentation](https://apscheduler.readthedocs.io/en/3.x/faq.html)
19. [APScheduler Running Twice: Gunicorn Workers and Reloaders](https://cronradar.com/blog/apscheduler-duplicate-runs)
20. [Frequently Asked Questions — Celery 5.6.2 documentation](https://docs.celeryq.dev/en/latest/faq.html)
21. [htmx 4: What's New, What Breaks, Why It's Not latest](https://morello.dev/blog/htmx-4)
22. [The rare major that deliberately breaks things: htmx 4](https://talkingtech.io/the-rare-major-that-deliberately-breaks-things-htmx-4/)
23. [Server-Sent Events (SSE) - FastAPI](https://fastapi.tiangolo.com/tutorial/server-sent-events/)
24. [Background Tasks - FastAPI](https://fastapi.tiangolo.com/tutorial/background-tasks/)
25. [htmx 4.0 moves its core to fetch and makes streaming HTML a first-class path](https://beyondthe.news/dossiers/htmx-4-fetch-streaming-html-sse-websocket-history-inheritance)
26. [2.1 Changelog — SQLAlchemy 2.1 Documentation](https://docs.sqlalchemy.org/en/21/changelog/changelog_21.html)
27. [Operation Reference — Alembic 1.20.1 documentation](https://alembic.sqlalchemy.org/en/latest/ops.html)
28. [Pydantic v2.14: Python 3.15 Support, Lazy Imports, TypeForm & More](https://pydantic.dev/articles/pydantic-v2-14-release)
29. <https://litestar.dev/about/litestar-releases>
30. [Release Notes - FastAPI](https://fastapi.tiangolo.com/release-notes/)
31. [About Litestar](https://litestar.dev/about/)
32. [litestar/pyproject.toml at main · litestar-org/litestar · GitHub](https://github.com/litestar-org/litestar/blob/main/pyproject.toml)
33. [htmx 4: What's New, What Breaks, Why It's Not latest - DEV Community](https://dev.to/morellodev/htmx-4-whats-new-what-breaks-why-its-not-latest-4bld)
34. [HTMX 4 is here](https://flaviocopes.com/htmx-4/)
35. [FastAPI asynccontextmanager lifespan: Production Patterns](https://www.logiclooptech.dev/fastapi-asynccontextmanager-lifespan-production-patterns/)
36. [DEV Community](https://dev.to/derricktab/safe-threading-with-sqlalchemy-in-fastapi-4e9e)
37. [Database Migration — pepys\_import documentation](https://pepys-import.readthedocs.io/en/latest/database_migration.html)
38. [What Is Alembic? Database Migrations Explained](https://pythonresources.com/guides/what-is-alembic/)
39. [FastAPI Changelog, Release Notes, and Developer Reactions · Changes.Watch](https://www.changes.watch/products/fastapi)
40. [pypi.org](https://pypi.org/project/APScheduler/4.0.0a5)
41. [fastapi changelog and release notes](https://packagetrack.dev/pypi/fastapi)
42. [HTMX 4.0.0 released: what changed and what's new](https://daily.dev/posts/htmx-4-0-0-released-what-changed-and-what-s-new-stp97vuxo)
43. [Python release cycle and end of life](https://wiki.licenseware.io/wiki/python-release-cycle-and-end-of-life/)
44. [Htmx](https://en.wikipedia.org/wiki/Htmx)
45. [apscheduler.schedulers.base — APScheduler 3.11.4.post1 documentation](https://apscheduler.readthedocs.io/en/3.x/modules/schedulers/base.html)
46. [FAPI006 lifespan-events: deprecated on\_event handlers, and lifespan mixed with events · Issue #225 · SirCypkowskyy/inwards · GitHub](https://github.com/SirCypkowskyy/inwards/issues/225)
