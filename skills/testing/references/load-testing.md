# Load testing

Read this for how many people an in-house web tool can serve at once: turning people into requests,
finding the limit safely, and what to fix first.

Timing one piece of code is `benchmarking`'s; finding slow code, `performance-and-concurrency`'s.
Page weight, polling and long tables are `web-speed`'s; caches, `caching`'s; caps and refusals,
`slow-dependencies`'. Running the tool as a service is `internal-tools-on-windows`', and queries
`sql-craftsman`'s.

## Rules

1. **Load only a server you own or have written permission to test,** and a copy of it. Never live
   production without its owner's word, an agreed time and rate, and someone watching to stop it.
2. **Leave other systems out.** Where the tool reads an ERP or sends mail, put a stand-in that waits
   as long as the real one. Even reads take connections.
3. **Count requests a second, not people.** Take the busiest minute from your own log.
4. **Send on a schedule, whether or not the last answer came** (an open load), and time each
   request from when it was due.
5. **Raise the rate in steps, and stop by rule:** errors past 1%, or 5% of answers over your limit.
6. **Check what came back.** A sign-in page is a 200 too.
7. **Load from a second PC, and watch both.** On one PC, the two compete.
8. **Fix what ran out, and test again.** Don't buy a server first.

### From people to requests

Requests a second = people × requests a page ÷ seconds between pages. Leave out files the browser
has cached.

| Load | Sum | A second |
|---|---|---|
| 50 people, a page every 30 s, 4 requests each | 50 × 4 ÷ 30 | 7 |
| The same 50 signing in within 10 s, 10 requests each | 50 × 10 ÷ 10 | 50 |
| 5 wall screens, 3 requests every 10 s | 5 × 3 ÷ 10 | 1.5, or 15 at once if in step |

These are sums, not findings: we found no published figures for small tools. Averages hide the peak
(fact `ldt-average`), so count by the second:

```sh
awk '{print $4}' access.log | sort | uniq -c | sort -rn | head
```

That suits nginx's default log. For IIS's, count the times in PowerShell with `Group-Object`. Logs
name people: keep a company's on its own machines.

Back again: people = requests a second × seconds between pages ÷ requests a page. Plan on half.

### Open or closed load

- **Closed:** a fixed number of pretend users, each waiting for its answer before asking again, so
  the test slows when the server does.
- **Open:** requests start on time, whatever the server does.

Under a closed load, a freeze delays the requests that would have shown it. That's **coordinated
omission** (facts `ldt-omission`, `ldt-wrk2`). We froze a server for 3 seconds of a 20-second run:

| Load | Requests | 95% within | 99% within |
|---|---|---|---|
| Closed, 1 user | 168 | 0.01 s | 0.01 s |
| Open, 10 a second | 201 | 1.97 s | 2.78 s |
| Open, but with only 5 virtual users | 176, and 25 never sent | 0.01 s | 2.76 s |

So an open tool misses it too when it runs out of virtual users. k6 counts these as
`dropped_iterations` (fact `ldt-dropped`): make any drop fail the test.

**Closed isn't wrong in itself.** By a 2006 study's rule of thumb, visits of about 5 requests or
fewer act open, and 10 or more, closed (fact `ldt-models`). Fifty staff in a tool all day wait for
their pages, and never queue 200 deep. So:

- **Open, to find the limit.** It errs on the safe side; a closed one can greatly understate waits
  (same fact).
- **Then closed, as a rehearsal:** as many users as you have, pausing as people do.

### A script that finds the limit

It needs only Python 3.11 or later. Save it as `ramp.py` in `Downloads/output-load-test`.

```python
"""Raise the load in steps, stop at the limit: python ramp.py "expected text" URL [URL ...]"""

import http.client
import random
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlsplit

MAY_TEST = {"127.0.0.1", "localhost"}  # add only a server you own or may load
STEPS = (10, 20, 30, 40, 60)  # requests a second
HOLD = 5.0  # seconds a step, for practice; use 60 or more on a real tool
SLOW = 0.5  # stop when 5% of requests take longer than this
MOST_WAITING = 200

now = time.perf_counter
direct = urllib.request.build_opener(urllib.request.ProxyHandler({}))  # skip the office proxy


def p95(seconds: list[float]) -> float:
    return sorted(seconds)[int(len(seconds) * 0.95)]


def step(rate: float, text: bytes, urls: list[str]) -> str:
    """Send at ``rate`` whatever the server does. Return why to stop, or an empty string."""
    waits: list[float] = []
    late: list[float] = []
    good: list[float] = []
    bad: list[float] = []

    def ask(due: float) -> None:
        late.append(now() - due)
        try:
            with direct.open(random.choice(urls), timeout=10) as reply:
                right = text in reply.read()
        except (OSError, http.client.HTTPException):
            right = False
        (good if right else bad).append(now())
        waits.append(now() - due)

    start = due = now()
    sent, stop = 0, ""
    with ThreadPoolExecutor(MOST_WAITING) as pool:
        while not stop and (due := due + random.expovariate(rate)) < start + HOLD:
            time.sleep(max(0.0, due - now()))
            pool.submit(ask, due)
            sent += 1
            if len(bad) > max(2, sent * 0.01):
                stop = "errors"
            elif sent - len(waits) >= MOST_WAITING:
                stop = "too many waiting"
        end = now()
    if not stop and p95(late) > 0.05:
        stop = "this PC can't keep up"
    elif not stop and p95(waits) > SLOW:
        stop = "too slow"
    answered = sum(done <= end for done in good) / (end - start)
    print(
        f"aimed {rate}/s, sent {sent / (end - start):.1f}, answered {answered:.1f}, "
        f"95% within {p95(waits):.2f} s, worst {max(waits):.2f} s: {stop or 'ok'}"
    )
    return stop


if __name__ == "__main__":
    expected, addresses = sys.argv[1].encode(), sys.argv[2:]
    if not {urlsplit(url).hostname for url in addresses} <= MAY_TEST:
        sys.exit("Not in MAY_TEST. Add a server only with its owner's word.")
    for rate in STEPS:
        if step(rate, expected, addresses):
            break
```

Practice on this server: two at a time, 0.05 s each, so its limit is 40 a second:

```python
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

two_at_a_time = threading.Semaphore(2)  # like a pool of two database connections


class Page(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        with two_at_a_time:
            time.sleep(0.05)
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Open jobs")

    def log_message(self, *args: object) -> None:
        pass


ThreadingHTTPServer(("127.0.0.1", 8099), Page).serve_forever()
```

Run `python3 ramp.py "Open jobs" http://127.0.0.1:8099/`, with `py` on Windows. Give several
addresses for a mix. Our run, both on one shared 4-core Linux server, Python 3.13; Windows untried:

| Aimed at | Sent | Answered | 95% within | Worst |
|---|---|---|---|---|
| 10 a second | 11.7 | 11.3 | 0.07 s | 0.09 s |
| 20 | 16.9 | 16.3 | 0.08 s | 0.10 s |
| 30 | 35.8 | 35.4 | 0.32 s | 0.36 s |
| 40 | 41.2 | 37.4 | 0.55 s: stopped | 0.92 s |

Arrivals are random, as people's are, so run it three times: two of our five passed 40, stopped at
60, answering 39. Answers stop rising there and waits climb: that's the knee.

### Tools

- **k6 2.4.0** (fact `ldt-k6`) is the next step: one program on both systems, open with
  `constant-arrival-rate`, stopped by `abortOnFail`. Run one rate at a time: its percentiles cover
  the whole run, so our ramp stopped at 60, not 40. It's AGPL-3.0, which you needn't accept to run
  it (fact `ldt-agpl`).
- **Locust** for long visits written in Python. It's closed: its rates are "at most", and
  `--processes` isn't on Windows (fact `ldt-locust`).
- **NBomber** for .NET is free at home and paid at work (fact `ldt-nbomber`).

### How long, and with what

- **One a second for a minute** proves the script. Warm up, and throw that away. Then steps of a
  minute, 5 to 60 minutes at your busiest rate, a sign-in burst, and hours for leaks (fact
  `ldt-types`).
- **A copy with as much data as the real one,** and made-up accounts. An empty database is fast.
- **Watch each core, not the average,** plus disk, connections and the database's waits. Linux:
  `top`, then `1`. Windows: Task Manager set to logical processors.
- **Say it whole:** "30 a second for 10 minutes, 95% within 0.12 s, no errors; stopped at 40, pool
  full; this mix, this machine, this much data."

### Whose PC, whose network

| | At home | At a company |
|---|---|---|
| Permission | Yours, for your own gear | The owner and IT, in writing: a burst looks like an attack |
| Second PC | On a cable; Wi-Fi skews it | On the users' network, not a VPN |
| Tools | Any | Approved and licensed; IT may block unknown programs |
| Cloud | Your own app, by the host's rules | The same. A vendor's service isn't yours to test |

### What gave out, and what to do

| At the limit | Likely cause | First fix |
|---|---|---|
| One core full, others idle | One process doing the work | Profile it; then more processes. Gunicorn starts from 2 × cores + 1 (fact `ldt-gunicorn`); on Windows, `uvicorn --workers` |
| Processor idle, everyone waits | A blocking call in `async def`; a full thread or connection pool | In FastAPI, plain `def`, which gets 40 threads (fact `ldt-threads`) |
| Saves wait, or `database is locked` | SQLite: one writer at a time (fact `ldt-sqlite`) | Short transactions; slow work outside them |
| Database busy | A missing index, or too many connections | Fix the query. PostgreSQL: about 2 × cores + disks active (fact `ldt-pool`) |
| Exactly 10 at once | IIS on Windows 10 or 11 (fact `iwt-iis-client`) | Windows Server |
| Spikes on the minute | Screens and jobs in step | An offset each (fact `ldt-jitter`); one stored answer for all |
| Nothing on the server | The testing PC or the network | A second PC |

Measured on that server, FastAPI in one process:

- A page that sleeps 0.1 s in `async def` held 9 a second, and not 15. In plain `def`: 300.
- Reading 50 rows from SQLite held 200 a second: 1,500 people, by the first line of the sums above.
  Past 250, results varied widely.

Then refuse early: a quick 503 past the limit keeps the tool alive (fact `slow-uvicorn`). Test that,
and that it recovers (fact `ldt-recover`). A second server comes last: it doesn't help a full
database, and SQLite can't be shared between machines (fact `iwt-wal`).

## Mistakes

- **"It handles 500 users",** with no rate, mix or wait behind it.
- **An average as the result,** or percentiles averaged together.
- **"Stay under 70% busy" as a law.** Where the bend comes depends on the work: find yours.
- **What AI assistants get wrong:** k6 with `vus` and `duration`, a closed load, called the limit;
  hundreds of database connections "for scale".

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Permission | A script aimed at a live or outside address | `BLOCKER` | A copy; a list of allowed hosts |
| No stop | No limit on errors or waiting | `BLOCKER` | Rule 5 |
| Closed load as the limit | `vus` alone, or drops ignored | `GAP` | An open run |
| Content unchecked | Only the status is read | `GAP` | Look for the page's words |
| A bare result | No rate, mix, data size or machine | `GAP` | The sentence above |

## Why

- **The reason:** one shared thing gives out first, such as a lock, a pool or a blocking call, and a
  ramp finds it in minutes.
- **What others do:** Google breaks parts, then watches them recover (fact `ldt-recover`).
- **What it costs:** a copy, and a second PC.
- **When to choose differently:** ten people, no complaints. Set time limits.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `ldt-models` | Requests a visit decide the model | [Schroeder](https://www.usenix.org/legacy/event/nsdi06/tech/full_papers/schroeder/schroeder_html/index.html) | "can greatly underestimate response times" and "similarly to a closed system when the expected number of requests per session is large" | 2026-12-27 | 2027-12-27 |
| `ldt-omission` | k6 on its closed loads | [k6](https://grafana.com/docs/k6/latest/using-k6/scenarios/concepts/open-vs-closed/) | "this problem is known as coordinated omission" | 2026-12-27 | 2027-12-27 |
| `ldt-wrk2` | Time from when it was due | [wrk2](https://raw.githubusercontent.com/giltene/wrk2/master/README.md) | "from the time the transmission *should* have occurred" | 2026-12-27 | 2027-12-27 |
| `ldt-dropped` | Late drops can mean a slowing server | [k6](https://grafana.com/docs/k6/latest/using-k6/scenarios/concepts/dropped-iterations/) | "iterations drop if there are no free VUs" | 2026-12-27 | 2027-06-27 |
| `ldt-k6` | k6 2.4.0, 2026-11-12 | [Go proxy](https://proxy.golang.org/go.k6.io/k6/v2/@latest) | "v2.4.0" and "2026-11-12" | 2026-12-27 | 2027-03-27 |
| `ldt-agpl` | Running k6 needs no acceptance | [License](https://raw.githubusercontent.com/grafana/k6/master/LICENSE.md) | "You are not required to accept this License in order to receive or run a copy" | 2026-12-27 | 2027-12-27 |
| `ldt-locust` | Waits cap the rate; one process a core | [Locust](https://docs.locust.io/en/stable/writing-a-locustfile.html), [workers](https://docs.locust.io/en/stable/running-distributed.html) | "Wait time can only constrain the throughput, not launch new Users to reach the target" and "so it doesn’t work on Windows" | 2026-12-27 | 2027-06-27 |
| `ldt-nbomber` | Work use needs a license | [NBomber](https://nbomber.com/docs/getting-started/license/) | "NBomber is not free for organizational use." | 2026-12-27 | 2027-06-27 |
| `ldt-types` | Kinds of test and their length | [k6](https://grafana.com/docs/k6/latest/testing-guides/test-types/) | "Mid (5-60 minutes)" | 2026-12-27 | 2027-12-27 |
| `ldt-average` | Five-minute averages hid full seconds | [Gregg](https://www.brendangregg.com/usemethod.html) | "CPU utilization hit 100% for seconds at a time" | 2026-12-27 | 2027-12-27 |
| `ldt-gunicorn` | A start, not a law | [Gunicorn](https://gunicorn.org/design/) | "Too many workers waste resources and can reduce throughput." | 2026-12-27 | 2027-06-27 |
| `ldt-threads` | `def` pages share 40 threads | [Starlette](https://starlette.dev/threadpool/) | "only 40 threads can run at the same time" | 2026-12-27 | 2027-06-27 |
| `ldt-sqlite` | WAL: readers don't wait, writers do | [SQLite](https://www.sqlite.org/wal.html) | "there can only be one writer at a time" | 2026-12-27 | 2027-12-27 |
| `ldt-pool` | A starting point, never studied on SSDs | [PostgreSQL wiki](https://wiki.postgresql.org/wiki/Number_Of_Database_Connections) | "somewhere near ((core_count * 2) + effective_spindle_count)" | 2026-12-27 | 2027-12-27 |
| `ldt-jitter` | Clients line up on the minute | [AWS](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) | "we consider adding some jitter to all timers, periodic jobs, and other delayed work" | 2026-12-27 | 2027-12-27 |
| `ldt-recover` | Break it, then watch it come back | [SRE book](https://sre.google/sre-book/addressing-cascading-failures/) | "as it returns to nominal load after having been pushed well beyond that load" | 2026-12-27 | 2027-12-27 |

## Sources

| Source | Used for | License |
|---|---|---|
| Schroeder and others, NSDI 2006 | Open and closed loads | Theirs: short quotes |
| wrk2; k6; Locust, Starlette, Gunicorn | Settings, omission | Apache-2.0; AGPL-3.0; MIT, BSD, MIT: short quotes |
| SQLite; PostgreSQL's wiki, Google, AWS, Microsoft, Gregg, NBomber | The rest | Public domain; their own terms: short quotes |
| Our runs, 2026-12-27 | Every "we", "our" and "measured" | Our own words |
