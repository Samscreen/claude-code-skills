# A small web app in Python

Read this for building an in-house web tool in Python that one person can look after: Flask,
FastAPI or Django, SQLite, table changes, forms, background work, sign-in, tests and updates.

Running it on Windows, IIS sign-in and backups are `internal-tools-on-windows`'; on Linux,
`staying-up`'s. Settings are `configuration`'s, error bodies `error-responses`', attacks
`web-security`'s, live pages `web-speed`'s, load `load-testing`'s, pins `python-packaging`'s.

**Contents:** Rules (data, forms, jobs, sign-in, tests), Mistakes, Audit, Why, Facts, Sources.

## Rules

1. **One program that makes its own pages.** No separate front end until a page needs one.
2. **Two processes from the same code:** the web app, and one worker for anything slow or timed.
3. **SQLite on the server's own disk,** never a share (fact `iwt-wal`).
4. **Commit before you answer.** A page that says "saved" must be true.
5. **A refused form comes back with what was typed,** and says what to fix.
6. **A save names the version it changes,** so two people can't overwrite each other unseen.
7. **Every change checks which site sent it,** and who is asking.
8. **Pin exact versions,** and test an update on a copy.

### Which framework

| | Choose it for | Trap |
|---|---|---|
| Flask 3.1.3 | Forms and tables. One release in the last 12 months (fact `pwa-flask`) | No guard against forged forms: add Flask-WTF |
| FastAPI 0.170.0 | Pages and an API, or live updates | 119 releases in those months, 12 of them marked breaking between 2026-10-08 and 2026-11-13 (fact `pwa-fastapi`) |
| Django 6.1.4 | Users, roles and an admin screen you'd otherwise write | 6.0 ends 2027-04-30: start on 5.2 LTS or 6.1 (fact `pwa-django`) |

Use the same one for every tool. Below is FastAPI; the shape carries over. **htmx** updates part of
a page with no front end to build. We found no study of the upkeep.

Start with `main.py`, `db.py`, `jobs.py`, `templates/`, `static/` and `tests/`. Past a few thousand
lines, split by subject, as in `orders/`. Keep rules in functions that know nothing of the web.

### The data

Python's `sqlite3` is enough for a few tables, as in `db.py`:

```python
"""One SQLite file; each request and each job opens its own connection."""

import os
import sqlite3
from collections.abc import Iterator
from contextlib import closing, contextmanager

STEPS = (  # add to the end; never change one that has run
    """CREATE TABLE part (id INTEGER PRIMARY KEY, name TEXT NOT NULL, qty INTEGER NOT NULL,
    version INTEGER NOT NULL DEFAULT 1)""",
    """CREATE TABLE job (id INTEGER PRIMARY KEY, kind TEXT NOT NULL, key TEXT NOT NULL UNIQUE,
    state TEXT NOT NULL DEFAULT 'waiting', tries INTEGER NOT NULL DEFAULT 0, due REAL NOT NULL,
    percent INTEGER NOT NULL DEFAULT 0, error TEXT)""",
)


def connect() -> sqlite3.Connection:
    conn = sqlite3.connect(os.environ["TOOL_DB"], timeout=10, isolation_level=None)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys=ON")
    return conn


@contextmanager
def transaction(begin: str = "BEGIN IMMEDIATE") -> Iterator[sqlite3.Connection]:
    with closing(connect()) as conn:  # closed without COMMIT, the work is undone
        conn.execute(begin)
        yield conn
        conn.execute("COMMIT")


def migrate() -> None:
    with closing(connect()) as conn:
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute("PRAGMA foreign_keys=OFF")  # has no effect after BEGIN
        conn.execute("BEGIN IMMEDIATE")
        done = conn.execute("PRAGMA user_version").fetchone()[0]
        if done > len(STEPS):
            raise RuntimeError("Changed by a newer version of this program.")
        for step in STEPS[done:]:
            conn.execute(step)
        if conn.execute("PRAGMA foreign_key_check").fetchone():
            raise RuntimeError("A step broke a link between tables.")
        conn.execute(f"PRAGMA user_version={len(STEPS)}")
        conn.execute("COMMIT")
```

- **`BEGIN IMMEDIATE` for anything that writes.** A plain `BEGIN` that read, then wrote, failed at
  once with `database is locked`, whatever its `timeout`: another had written (fact `pwa-busy`).
- **Rebuild a table only with foreign keys off.** Most column changes copy the table and drop the
  old one, which deletes its rows first (fact `pwa-drop`). With keys on, linked rows went too, and
  in Alembic's batch mode as well.
- **On a live tool:** try it on a copy, stop both processes, back up, start.
- **SQLAlchemy with Alembic** pays past a dozen tables. Open one session for each request, job or
  thread (fact `pwa-session`).

### Forms

From `main.py`. The template holds the version in a hidden field, and fills its boxes from `part`:

```python
"""The web process: python -m uvicorn main:app"""

import re
from typing import Annotated
from urllib.parse import urlsplit

from fastapi import Depends, FastAPI, Form, HTTPException, Request
from fastapi.responses import RedirectResponse, Response
from fastapi.templating import Jinja2Templates

from db import migrate, transaction

pages = Jinja2Templates("templates")


def same_site(request: Request) -> None:
    origin = urlsplit(request.headers.get("origin", "")).netloc
    if request.method not in ("GET", "HEAD") and origin != request.headers.get("host"):
        raise HTTPException(403, "This form came from another site.")


app = FastAPI(
    dependencies=[Depends(migrate, scope="lifespan"), Depends(same_site)],
    openapi_url=None,  # no list of addresses for strangers
    max_body_size=1_000_000,
)


@app.post("/parts/{part_id}")
def save(
    request: Request,
    part_id: int,
    version: Annotated[int, Form()],
    name: Annotated[str, Form()] = "",  # text, so a wrong one gets here
    qty: Annotated[str, Form()] = "",
) -> Response:
    typed = {"id": part_id, "name": name, "qty": qty, "version": version}
    errors = []
    if not 1 <= len(name.strip()) <= 60:
        errors.append("Name: 1 to 60 characters.")
    if not re.fullmatch("[0-9]{1,5}", qty.strip()):
        errors.append("Quantity: a whole number, 0 to 99999.")
    if errors:
        return pages.TemplateResponse(request, "part.html", {"part": typed, "errors": errors}, 422)
    with transaction() as conn:
        saved = conn.execute(
            "UPDATE part SET name = ?, qty = ?, version = version + 1 WHERE id = ? AND version = ?",
            (name.strip(), int(qty), part_id, version),
        )
        now = conn.execute("SELECT * FROM part WHERE id = ?", (part_id,)).fetchone()
    if saved.rowcount:
        return RedirectResponse(f"/parts/{part_id}", 303)
    if now is None:
        raise HTTPException(404, "Someone deleted this part.")
    typed["version"] = now["version"]  # a second save is then a choice
    errors = [f"Someone else changed this part. It now says {now['name']}, {now['qty']}."]
    return pages.TemplateResponse(request, "part.html", {"part": typed, "errors": errors}, 409)
```

- **Take each field as text.** Declare an `int`, and FastAPI answers a wrong one itself, with JSON,
  and what was typed is gone.
- **Don't commit after `yield` in a dependency.** That part runs after the answer is sent (fact
  `pwa-yield`): our commit failed, and the page said saved. Commit in the route, or use
  `Depends(..., scope="function")`.
- **Don't hand out `sqlite3` connections that way either.** Under load 22 of 40 requests failed, on
  the wrong thread.
- **With htmx 2, a 422 page isn't shown** until you set `responseHandling`; htmx 4 shows it (fact
  `pwa-htmx`).
- **Uploads** have no limit without `max_body_size`.

### Work outside the request

`BackgroundTasks` run in the web process, and a restart loses them. So `jobs.py`:

```python
"""The worker, a service of its own: python jobs.py"""

import signal
import sqlite3
import threading
import time
import traceback
from collections.abc import Callable

from db import migrate, transaction

LEASE = 120.0  # seconds a job may go without beat()
MOST_TRIES = 3
Beat = Callable[[int], None]


def add(kind: str, key: str) -> None:
    with transaction() as conn:
        conn.execute(
            "INSERT INTO job (kind, key, due) VALUES (?, ?, ?) ON CONFLICT (key) DO NOTHING",
            (kind, key, time.time()),
        )


def take() -> sqlite3.Row | None:
    now = time.time()
    with transaction() as conn:
        row: sqlite3.Row | None = conn.execute(
            "UPDATE job SET state = 'running', tries = tries + 1, due = ? WHERE id ="
            " (SELECT id FROM job WHERE state IN ('waiting', 'running') AND due <= ?"
            " ORDER BY due LIMIT 1) RETURNING *",
            (now + LEASE, now),
        ).fetchone()
    return row


def note(job: sqlite3.Row, state: str, due: float, percent: int, error: str = "") -> bool:
    with transaction() as conn:
        written = conn.execute(
            "UPDATE job SET state = ?, due = ?, percent = ?, error = ?"
            " WHERE id = ? AND state = 'running' AND tries = ?",
            (state, due, percent, error, job["id"], job["tries"]),
        )
    return written.rowcount == 1  # 0: another worker has it now


def run_one(work: dict[str, Callable[[Beat], None]]) -> bool:
    if (job := take()) is None:
        return False

    def beat(percent: int) -> None:
        if not note(job, "running", time.time() + LEASE, percent):
            raise RuntimeError("Taken over.")

    try:
        if job["tries"] > MOST_TRIES:
            raise RuntimeError("The worker died each time.")
        work[job["kind"]](beat)
        note(job, "done", time.time(), 100)
    except Exception:
        state = "waiting" if job["tries"] < MOST_TRIES else "failed"
        note(job, state, time.time() + 30 * 2 ** job["tries"], 0, traceback.format_exc())
    return True


def pull_orders(beat: Beat) -> None:
    beat(50)  # your work goes here


if __name__ == "__main__":
    stop = threading.Event()
    for name in (signal.SIGINT, signal.SIGTERM):
        signal.signal(name, lambda *_: stop.set())  # after this job
    migrate()
    while not stop.is_set():
        add("pull", f"pull {time.time() // 900}")  # one for each 15 minutes
        if not run_one({"pull": pull_orders}):
            stop.wait(2)
```

- **It's killed halfway:** after two minutes the job runs again. So make each safe to run twice:
  write a whole pull in one transaction, and note each mail as sent.
- **It fails:** it tries again after 1 and 2 minutes, then stays `failed` with its error. List those
  on a page, and have `/health` count them and say how late the oldest job is.
- **It's slow:** `beat` keeps it; a page can show `percent`.
- **A queue library** is for several servers. Celery doesn't support Windows, and RQ runs there with
  `SimpleWorker` alone (fact `pwa-queues`). APScheduler can't share its jobs between processes, so
  in a web app with two workers each job runs twice.

### Sign-in

- **One function says who is asking,** and every page depends on it.
- **At a company, hold no passwords.** On a Windows domain, let IIS sign people in. With Entra ID,
  IT registers the tool; Microsoft's `ms-identity-python` covers Django, Flask and Quart, not
  FastAPI (fact `pwa-entra`).
- **At home,** listen on `127.0.0.1`. If every visitor is one made-up user, refuse any other
  address.
- **Forged forms:** Django checks by itself. The `Origin` test above works on plain HTTP, where
  Chrome sent no `Sec-Fetch-Site`; a `no-referrer` policy breaks it (fact `hdr-referrer-null`).

### Tests and updates

- **A real database file for each test,** and `with TestClient(app)`: without `with`, startup code
  never runs. It needs `httpx2` now.
- **Test what hurts:** a refused form, the second of two savers, another site's form, a killed job,
  a failed step, and the main form in a browser.
- **Update** Django's patches and security fixes the same week, the rest monthly, reading each
  *Breaking Changes* heading since yours.
- **Old code to replace:** `@app.on_event`, deprecated for the `scope="lifespan"` above;
  `TemplateResponse("page.html", {"request": ...})`, which failed here, as the request comes first;
  `pydantic.v1`; an htmx address with no version.

## Mistakes

- **A timer in each web process:** two pulls, two mails.
- **`create_all()` taken for a migration.** It never adds a column.
- **What AI assistants write:** the old code above; Celery and Redis for one mail a day; `async def`
  around `sqlite3`, which holds up every other page.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Work that can vanish | `BackgroundTasks` for a pull or a mail | `BLOCKER` | A job table |
| Forged forms | A POST with no token or `Origin` test | `BLOCKER` | Rule 7 |
| Saves over others | `UPDATE` by `id` alone | `GAP` | A version |
| Floating versions | `fastapi` with no `==` | `DRIFT` | Pin it |
| Built for thousands | Redis or a front end, for ten people | `OVER` | Two processes |

## Why

- **The reason:** one person can understand, back up and hand over one program and one file.
- **When to choose differently:** with two servers, PostgreSQL or SQL Server; for a drag-and-drop
  planner, a front end for that page. **The cost** is staying on one server.
- **What we ran:** this app on Linux, Python 3.13: 15 tests, a browser, eight starts at once, four
  workers on 200 jobs with none run twice, a worker killed. Not Windows, nor sign-in.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `pwa-flask` | 3.1.3, 2026-02-19 | [PyPI](https://pypi.org/pypi/flask/json) | "3.1.3" and "2026-02-19" | 2026-12-28 | 2027-03-28 |
| `pwa-fastapi` | 0.170.0, 2026-12-28; counts ours | [Notes](https://raw.githubusercontent.com/fastapi/fastapi/master/docs/en/docs/release-notes.md) | "0.170.0 (2026-12-28)" and "Drop support for Python 3.10" | 2026-12-28 | 2027-03-28 |
| `pwa-django` | 6.0 ends 2027-04-30, 6.1 ends 2027-12-31, 5.2 LTS ends 2028-04-30 | [Django](https://www.djangoproject.com/download/) | "The latest official version is 6.1.4" | 2026-12-28 | 2027-04-28 |
| `pwa-busy` | A read that turns into a write can fail | [SQLite](https://www.sqlite.org/lang_transaction.html) | "write transaction if possible, or return SQLITE_BUSY" | 2026-12-28 | 2027-12-28 |
| `pwa-drop` | Dropping a table deletes its rows | [SQLite](https://www.sqlite.org/foreignkeys.html) | "performs an implicit DELETE" | 2026-12-28 | 2027-12-28 |
| `pwa-session` | A session is for one thread | [SQLAlchemy](https://docs.sqlalchemy.org/en/21/orm/session_basics.html) | "should be used in only one thread or task at a time" | 2026-12-28 | 2027-06-28 |
| `pwa-yield` | After `yield` is after the answer | [FastAPI](https://raw.githubusercontent.com/fastapi/fastapi/master/docs/en/docs/tutorial/dependencies/dependencies-with-yield.md) | "**after the response** is sent to the client" | 2026-12-28 | 2027-06-28 |
| `pwa-htmx` | npm's `latest` is 2.0.11 | [htmx 4](https://four.htmx.org/migration-guide-htmx-4/), [npm](https://registry.npmjs.org/-/package/htmx.org/dist-tags) | "htmx 2 did not swap 4xx and 5xx responses" | 2026-12-28 | 2027-03-28 |
| `pwa-queues` | Windows support; shared jobs | [Celery](https://docs.celeryq.dev/en/stable/faq.html), [RQ](https://python-rq.org/docs/workers/), [APScheduler](https://apscheduler.readthedocs.io/en/3.x/faq.html) | "Windows is no longer supported", "on Windows" and "duplicate execution or the scheduler missing jobs" | 2026-12-28 | 2027-06-28 |
| `pwa-entra` | Which frameworks it covers | [Microsoft](https://raw.githubusercontent.com/azure-samples/ms-identity-python/main/README.md) | "Choose the package declaration that matches your web framework" | 2026-12-28 | 2027-06-28 |

## Sources

| Source | Used for | License |
|---|---|---|
| FastAPI, SQLAlchemy, Alembic, APScheduler, Microsoft; Flask, Django, Celery, RQ | Behavior, versions | MIT; BSD: short quotes |
| SQLite; htmx | Locks; pages | Public domain; 0BSD |
| Our runs, 2026-12-28 | "Here", "our" and "we" | Our own words |
