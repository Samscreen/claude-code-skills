# Data from shop machines

Read this to get run time, starts, faults or part counts off a shop machine, by MTConnect, OPC UA,
the maker's own interface or a sensor, and to store them so the numbers can be trusted.

The machines' network is `shop-floor-network`'s; running a service, `internal-tools-on-windows`' and
`linux`'s; repairs, `machine-upkeep`'s; screens, `visual-design`'s; larger databases, `data`'s.

## Rules

1. **Write the question first,** such as "what stopped the table last week?". Run time and the
   longest stops answer most.
2. **Ask the machine before fitting a sensor.** Many controls already count what you want.
3. **Only read.** Many of these interfaces also write (facts `mdt-siemens`, `mdt-haas`,
   `mdt-fanuc`): use an account with no write rights, and never tap the cable between a control and
   its supply.
4. **Run one collector** for everyone: controls allow few connections (fact `mdt-siemens`).
5. **Store raw readings, and never overwrite one.** Work out differences in the query. A counter
   that falls was reset, or belongs to a new job.
6. **Keep two times:** the machine's and the collector's, both UTC.
7. **"Unknown" is a state.** `UNAVAILABLE` isn't stopped, and a gap isn't running. Show unknown
   hours beside run hours.
8. **Prove it:** compare one shift against a person's notes before anyone uses the numbers.
9. **Measure machines, not people,** and tell operators first what's collected, who sees it and why.

### Which way in

| Machine | Try first | Know before |
|---|---|---|
| Haas, Next Generation Control | MTConnect: `http://ADDRESS:8082/MODEL/current` | Setting 143 opens another port that can write variables: leave it off (fact `mdt-haas`) |
| Hypertherm EDGE Connect control | MTConnect: `http://ADDRESS:5134/current` | On by default from Phoenix 10.21 (fact `mdt-edge`) |
| Hypertherm XPR supply | MTConnect, or arc time through the table's control | MTConnect is off by default and comes as a kit (fact `mdt-xpr`) |
| Siemens SINUMERIK | OPC UA | A paid license, and a sampling limit (fact `mdt-siemens`) |
| Fanuc | Fanuc's MTConnect Server | An option on the control; its FOCAS library can write (fact `mdt-fanuc`) |
| Any other | The options list from its maker | A published OPC UA model for its kind doesn't mean yours has it |
| Nothing to read | A spare "in cycle" relay, a stack light, or a current sensor | Below |

- **MTConnect answers in a browser:** `/probe` lists what a machine reports, `/current` its state
  now.
- **OPC UA:** with uv, `uvx --from asyncua uadiscover -u opc.tcp://ADDRESS:4840` lists a server's
  security modes (fact `mdt-asyncua`). Choose sign and encrypt, check its certificate, and
  subscribe.
- **Files, such as a job log:** read a copy. Formats change, so stop on a line you can't read.
- **How often:** no general safe rate was found. Take the maker's limit, else start at 5 seconds.

| | Windows 11 | Linux |
|---|---|---|
| Is the port open? | `Test-NetConnection ADDRESS -Port 5134` | `nc -vz ADDRESS 5134` |

**At home,** practice on the public demo agent, `https://demo.mtconnect.org`. **At work,** ask whoever runs the network before
scanning a port, and the maker about warranty. The data is the company's: keep it off personal
accounts and unapproved AI tools.

### Sensors are electrical work

- **Fitting one inside a cabinet is a qualified person's job,** locked out, any drive left for its
  label's wait, then tested dead (fact `tf-wait`).
  "Qualified" means trained and shown able on that equipment (fact `mdt-osha`). At home, use an
  electrician too.
- **A current sensor shows power drawn, not good work.** Warm-up and idle draw too: record each
  state for a few minutes and set the threshold between them. It can't tell a fault from lunch.

### A collector that admits what it missed

An agent numbers its observations and holds the newest, so a collector that was off can catch up.
Two things break that: the agent restarts from 1 with a new `instanceId`, or its buffer rolls past
your place (fact `mdt-agent`). This records each as a gap. It needs Python 3.11 and nothing else:
run `python collector.py http://192.0.2.10:5000`. As a service, give `machines.db` its full path. Tested on Linux against
the public agent and a simulated one that restarted and overran; not on Windows.

```python
"""Copy an MTConnect agent's events into SQLite, noting what was missed. It only reads."""

import sqlite3
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import UTC, datetime

TYPES = " or ".join(f'@type="{t}"' for t in ("EXECUTION", "PART_COUNT", "ACCUMULATED_TIME"))
PATH = f'//DataItem[@category="CONDITION" or {TYPES}]'
ALARMS = ("Normal", "Warning", "Fault", "Unavailable")
SCHEMA = """
CREATE TABLE IF NOT EXISTS observation (
  source TEXT, instance TEXT, seq INTEGER, device TEXT, item TEXT, kind TEXT, value TEXT,
  code TEXT, machine_at TEXT, collected_at TEXT, PRIMARY KEY (source, instance, seq)) STRICT;
CREATE TABLE IF NOT EXISTS gap (
  source TEXT, start_at TEXT, end_at TEXT, reason TEXT, lost INTEGER) STRICT;
CREATE TABLE IF NOT EXISTS position (
  source TEXT PRIMARY KEY, instance TEXT, next INTEGER, agent_at TEXT, collected_at TEXT) STRICT;
CREATE VIEW IF NOT EXISTS execution_span AS
WITH s AS (SELECT o.source, device, item, value, machine_at AS start_at, coalesce(
    lead(machine_at) OVER (PARTITION BY o.source, device, item ORDER BY julianday(machine_at), seq),
    iif(o.instance = p.instance, p.agent_at, machine_at)) AS end_at
  FROM observation o JOIN position p ON p.source = o.source WHERE kind = 'Execution')
SELECT *, coalesce((SELECT min(g.start_at) FROM gap g WHERE g.source = s.source
  AND g.start_at BETWEEN s.start_at AND s.end_at AND s.end_at <= g.end_at), end_at) AS known_until
FROM s;
"""
Answer = tuple[ET.Element, dict[str, str]]


class Refused(ValueError):
    """The agent sent its error document."""


def ask(source: str, request: str, **query: object) -> Answer:
    url = f"{source}/{request}?{urllib.parse.urlencode({'path': PATH, **query})}"
    try:
        with urllib.request.urlopen(url, timeout=10) as reply:
            document = ET.fromstring(reply.read())
    except urllib.error.HTTPError as error:
        document = ET.fromstring(error.read())
    head = document.find("{*}Header")
    if head is None or "nextSequence" not in head.attrib:
        raise Refused(" ".join("".join(document.itertext()).split()))
    return document, head.attrib


def store(db: sqlite3.Connection, source: str, answer: Answer) -> None:
    """Save each observation once, then the place to go on from."""
    (document, head), now = answer, datetime.now(UTC).isoformat()
    for device in document.iterfind(".//{*}DeviceStream"):
        for item in device.iterfind(".//*[@sequence]"):
            tag, text, a = item.tag.split("}")[-1], (item.text or "").strip(), item.attrib
            what = (tag, text, None)
            if tag in ALARMS:
                what = (a["type"], tag, f"{a.get('nativeCode', '')} {text}".strip())
            row = (source, head["instanceId"], int(a["sequence"]), device.attrib["uuid"],
                   a["dataItemId"], *what, a["timestamp"], now)
            db.execute(f"INSERT OR IGNORE INTO observation VALUES ({','.join('?' * 10)})", row)
    place = (source, head["instanceId"], int(head["nextSequence"]), head["creationTime"], now)
    db.execute("INSERT OR REPLACE INTO position VALUES (?, ?, ?, ?, ?)", place)


def poll(db: sqlite3.Connection, source: str, count: int = 1000) -> bool:
    """Read one batch, all or nothing. True means more is waiting."""
    query = "SELECT instance, next, agent_at FROM position WHERE source = ?"
    instance, place, seen = db.execute(query, (source,)).fetchone() or (None, 0, "")
    answer = None
    if instance:
        try:
            answer = ask(source, "sample", count=count, **{"from": place})
        except Refused:
            pass  # nothing new, a gap or a restart: /current tells which
    if answer is None or answer[1]["instanceId"] != instance:
        answer = ask(source, "current")
        head = answer[1]
        first, following = int(head["firstSequence"]), int(head["nextSequence"])
        same = head["instanceId"] == instance
        if same and first <= place < following:
            raise ValueError(f"{count} at a time refused; the buffer holds {head['bufferSize']}")
        store(db, source, answer)
        if not (same and place == following):
            if instance:
                why = ("buffer overrun", first - place) if same else ("agent restarted", None)
                gap = (source, seen, head["creationTime"], *why)
                db.execute("INSERT INTO gap VALUES (?, ?, ?, ?, ?)", gap)
            answer = ask(source, "sample", count=count)  # no "from": the oldest it still holds
    store(db, source, answer)
    db.commit()
    return int(answer[1]["nextSequence"]) <= int(answer[1]["lastSequence"])


if __name__ == "__main__":
    connection = sqlite3.connect("machines.db")
    connection.executescript(SCHEMA)
    while True:
        try:
            while poll(connection, sys.argv[1].rstrip("/")):
                pass
        except (OSError, ET.ParseError, ValueError) as problem:
            connection.rollback()  # the place is kept, so the next try goes on from it
            print(datetime.now(UTC).isoformat(), problem, file=sys.stderr, flush=True)
        time.sleep(5)
```

- **Run hours:** `sum(julianday(known_until) - julianday(start_at)) * 24` from `execution_span`
  where `value` is `ACTIVE`. **Unknown** runs from `known_until` to `end_at`, plus `UNAVAILABLE`.
- **Clock error** is `collected_at` against `agent_at` in `position`. If it grows, fix the agent's.
- **Jobs** go in their own table, with start and end, joined by overlapping times.
- One SQLite file on the collector's own disk suits a few machines; keep raw rows a year or more.

## Mistakes

- **Treating every `OUT_OF_RANGE` as lost data.** By the standard it also means nothing is new; the
  public agent differed (fact `mdt-agent`). Compare `instanceId` and the numbers.
- **Showing the last state as current** when the collector is down.
- **Comparing OEE (overall equipment effectiveness) between machines.** In one study of 884, 702 had
  100% performance, the system's default (fact `mdt-oee`).
- **A long list of stop reasons.** Start with a few and "other".
- **What AI assistants get wrong:** ports, option names and versions; and `from=0`, which the
  standard allows and the public agent refused.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Write rights | An account or port that can change the machine | `BLOCKER` | A read-only account; close the port |
| Work in a live cabinet | Sensors fitted by someone unqualified | `BLOCKER` | An electrician, locked out and proven dead |
| Silent gaps | No record of restarts and outages | `GAP` | A gap table, shown on the report |
| Only totals, or one time, kept | No raw readings; no collector time | `GAP` | Store both |
| Named operators in reports | A person's name beside run time | `DRIFT` | Report by machine and job |

## Why

### Raw rows and gaps

- **The reason:** a mistake in the sums can be fixed later only if the readings are there, and a
  hidden gap reads as an idle machine.
- **What it costs:** disk, and a report that says "unknown".
- **When to choose differently:** for one weekly figure, write down the control's own hour counter.
  With many makes and nobody to maintain a collector, buy a system that exports raw data.

### Machines, not people

- **The reason:** a review of 94 samples found no evidence that monitoring people improves their
  work, and more stress. Being open about it went with better attitudes (fact `mdt-ravid`).
- **The law:** the US labor board's counsel withdrew a memo on electronic monitoring in 2025 (fact
  `mdt-nlrb`), not the law under it, and states and other countries add rules. Ask a lawyer before
  tying data to names.
- **When to choose differently:** an operator who asks to log their own stops.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `mdt-agent` | MTConnect 2.5: read-only; a cleared buffer means a new `instanceId`; `from` outside the buffer gets 404. The public agent (2.8) sent 400, took the next number and refused `from=0` | [Part 1](https://docs.mtconnect.org/MBSD_MTConnect_Part_1_2-5-0.pdf) | Checked by hand, 2026-12-27: “the API is read-only” and “Each time an agent is restarted with an empty buffer” | 2026-12-27 | 2027-06-27 |
| `mdt-haas` | Port 8082 is MTConnect's; Setting 143's port takes E commands, which write | [Haas](https://www.haascnc.com/service/online-manuals/next-gen-control-electrical---service-manual/ngc---machine-data-collection.html) | Checked by hand, 2026-12-27: “8082 fixed TCP port” and “You can use an E command to write to any writable macro variable” | 2026-12-27 | 2027-12-27 |
| `mdt-edge` | EDGE Connect's agent, port 5134 | [Hypertherm](https://kb.hyperthermcam.com/help/prodmgr/Content/Main/Production%20Manager/productionmgr_ECSetup.htm) | "In Phoenix 10.21 and later, MTConnect is enabled by default" | 2026-12-27 | 2027-12-27 |
| `mdt-xpr` | XPR: MTConnect is off until enabled; command 781 reads arc time in seconds | [Manual](https://xnet.hypertherm.com/docs/en/XPR300_IM/urj1755266396656.html); [protocol](https://www.hypertherm.com/Download?fileId=HYP182148&zip=False) | "The Ethernet LAN setting for MTConnect is disabled by default" | 2026-12-27 | 2027-12-27 |
| `mdt-siemens` | 840D sl and 828D: license, read and write, 10 or 5 sessions, 1,000 or 500 samples a second | [Manual, 2019](https://cache.industry.siemens.com/dl/files/643/109772643/att_1001368/v1/840Dsl_828D_OPCUA_config_man_0819_en-US.pdf) | Checked by hand, 2026-12-27: “OPC UA provides read/write access on data in SINUMERIK” and “requires an OPC UA license” | 2026-12-27 | 2027-12-27 |
| `mdt-fanuc` | FOCAS2 reads and writes; MTConnect Server needs an option on the control | [FOCAS2](https://www.fanucamerica.com/products/software/cnc/focas2-library); [catalog](https://www.fanucamerica.com/uploads/files/data-sheets/cnc-function-catalog.pdf) | "FOCAS2 can read and write data regarding" | 2026-12-27 | 2027-12-27 |
| `mdt-asyncua` | asyncua 3.0.1, Python 3.11 or later | [PyPI](https://pypi.org/pypi/asyncua/json) | "asyncua-3.0.1" | 2026-12-27 | 2027-03-27 |
| `mdt-osha` | Live parts: power off first; only qualified people otherwise | [1910.333](https://www.law.cornell.edu/cfr/text/29/1910.333); [1910.399](https://www.law.cornell.edu/cfr/text/29/1910.399) | "shall be deenergized before the employee works on or near them" and "has demonstrated skills and knowledge" | 2026-12-27 | 2027-12-27 |
| `mdt-oee` | 23 Swedish firms, 2013 to 2014 | [Hedman and others](https://publications.lib.chalmers.se/records/fulltext/246913/local_246913.pdf) | Checked by hand, 2026-12-27: “702 out of 884 machines had the value 100%” | 2026-12-27 | 2027-12-27 |
| `mdt-ravid` | Monitoring people: a meta-analysis | [Ravid and others](https://api.crossref.org/works/10.1111/peps.12514) | "Results provide no evidence that EPM improves worker performance" | 2026-12-27 | 2027-12-27 |
| `mdt-nlrb` | GC 23-02 rescinded 2025-02-14 | [NLRB](https://www.nlrb.gov/news-outreach/news-story/gc-25-05-rescission-of-certain-general-counsel-memoranda) | "on electronic monitoring" | 2026-12-27 | 2027-06-27 |

## Sources

| Source | Used for | License |
|---|---|---|
| MTConnect Standard | Agents, sequence numbers | © AMT; short quotes |
| Haas, Hypertherm, Siemens and Fanuc | Their own machines | All rights reserved; short quotes |
| PyPI | asyncua's version | LGPL-3.0 or later |
| 29 CFR 1910; NLRB | Electrical work, monitoring | US government work |
| Hedman 2016; Ravid 2023 | OEE, monitoring people | CC BY-NC-ND; © Wiley; short quotes |
