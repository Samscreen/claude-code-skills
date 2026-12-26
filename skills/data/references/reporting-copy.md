# A reporting copy of cloud ERP data

Read this for keeping a second copy of a cloud ERP's data for reports, dashboards and small in-house
tools: getting it out, licenses, paging, deletes, bad loads, the age on each report, where to keep
it, and who may read costs and pay.

`epicor-kinetic` holds the REST calls and keys, `epicor-data-and-reports` the queries,
`sql-craftsman` tables and logins, `power-query-and-dax` the model, `internal-tools-on-windows` the
page and the scheduled job, `backup-and-recovery` the backups. Epicor Kinetic's public cloud is the
worked example. Much of it comes from a user forum, so test it on a pilot.

## Rules

1. **Ask whether a copy is needed.** Use one for history, joins across systems, or many readers. A
   question that must be right this minute reads the ERP itself. Nothing writes back from the copy.
2. **List the ways out before building.** Public cloud gives no SQL login to the live database (fact
   `rc-no-sql`). What's left: saved queries (BAQs) over REST; a read-only replica, sold separately
   (facts `edr-readonly`, `rc-replica`); or a paid download. Start with one narrow BAQ per table.
   REST isn't built for bulk (fact `rc-bulk`), so price the replica when the nightly read no longer
   fits its window.
3. **Assume the job takes a license from a person.** A plain REST call uses an ordinary user's
   license; the job must ask for the Web Service kind in the `License` header (facts `rc-claim`,
   `rc-license-header`). When all of those are in use, calls run on a shared one, each slowed by 20
   seconds (fact `rc-shared`). Make one call at a time, off hours. If you open a session, close it
   in a `finally`. Then watch the license count while the job runs: accounts differ on when a claim
   ends.
4. **Give the job its own user that can only read,** not a person's or an administrator's. Put the
   access scope on that user as well as the key, since a session skips the key's scope (fact
   `rc-scope`), and users report that an empty scope blocks nothing. Prove it: a write, and a query
   outside the scope, must both fail.
5. **Page by key, not by position.** With `$skip`, a row deleted during the read makes the next page
   miss one, and a row added makes it repeat one. Ask for `key gt last`, sorted by a unique key,
   until a page is empty. A page of 100 rows is the business objects' default, not the end (fact
   `rc-100`).
6. **Count at the source.** A second small query returns the row count and one total, such as open
   value. Read it before and after the pages; if it moved, read again. A count alone can agree and
   be wrong.
7. **Reload whole tables until that's too slow.** A full reload shows deletes and late corrections.
   A "changed since" read never shows a deleted row (fact `rc-deletes`). Where history forces it,
   re-read an overlap, since a change still open during the last read is missed (fact `rc-overlap`),
   save the bookmark in the same transaction as the rows, and compare every key each week.
8. **A bad load never replaces a good one.** Check the whole read first: keys unique, count and
   total equal to the ERP's, no large drop. Then replace the table in one transaction. If a check
   fails, keep the old rows, log it and tell one person by name. A real drop needs a person to pass
   it.
9. **Show the age of the data on every report,** as "Data as of" the time the read began, taken from
   the last good load. The time the page was drawn, or the job last ran, looks fresh when the feed
   is dead. Past a set limit, say so in words at the top.
10. **Reconcile with a report people trust.** Each week compare open orders, inventory value and
    last month's hours with the ERP's own printed figures, at the same cut-off. Write down each
    definition: which date, statuses and currency.
11. **Save a snapshot each day from the first day.** The ERP holds today's open orders only. One row
    per open line per day is a periodic snapshot (fact `rc-snapshot`). They exist nowhere else, so
    back them up.
12. **Leave pay out of the copy.** What isn't read can't leak. Actual labor cost divided by hours
    gives someone's rate (fact `edr-act-rate`), so treat job cost as pay data. The ERP's own
    permissions don't travel with the rows. Give each tool its own login, reading only the reporting
    schema, and put costs in a schema of their own.
13. **Pick the store by its limits.** SQLite suits one small page. SQL Server 2025 Express allows 50
    GB a database (2022: 10 GB), with little memory and no Agent, so Task Scheduler runs the load
    (fact `rc-express`). The free Developer edition can't serve reports people work from: it's for
    development and test only (fact `rc-developer`). Azure's free database can stop until next month
    (fact `rc-azure-free`).
14. **Test after each ERP update,** monthly on Kinetic's cloud (fact `ek-cadence`). A missing or
    renamed column must fail the load, not fill it with nulls.
15. **An assistant that writes SQL gets the reporting login only,** and a person checks its figures:
    on real company warehouses one strong model scored 10.8% (fact `rc-ai-sql`).

### Read, check, replace

The logic for one table in SQLite. `control()` returns the ERP's own count and total. Run on a
made-up ERP that changed during the read, `$skip` lost a row while the count still matched; this
code read again. Partial, doubled and empty reads left the old rows in place.

```python
def read_steady(control, page, tries=3):
    """Read every row in key order, and again if the ERP's own totals moved meanwhile."""
    for _ in range(tries):
        before, rows, last = control(), [], 0
        while got := page(last):  # rows with order_id > last, sorted by order_id
            rows += got
            last = got[-1]["order_id"]
        if control() == before:
            return rows, before
    raise RuntimeError("the ERP kept changing during the read; try off hours")


def publish(db, rows, control, read_at):
    """Swap in a new read, or raise and leave the last good one. db: isolation_level=None."""
    good = db.execute("SELECT count(*) FROM open_order").fetchone()[0]
    faults = []
    if len({r["order_id"] for r in rows}) != len(rows):
        faults.append("a key is repeated")
    if (len(rows), sum(r["cents"] for r in rows)) != control:
        faults.append("count or value differs from the ERP")
    if len(rows) < good * 0.8:
        faults.append(f"{len(rows)} rows, {good} last time")
    db.execute("BEGIN IMMEDIATE")
    try:
        if not faults:
            db.execute("DELETE FROM open_order")
            db.executemany("INSERT INTO open_order VALUES (:order_id, :cents)", rows)
        db.execute("INSERT INTO load_log VALUES (?, ?, ?)",
                   (read_at, len(rows), "; ".join(faults) or "ok"))
        db.execute("COMMIT")
    except BaseException:
        db.execute("ROLLBACK")
        raise
    if faults:
        raise RuntimeError("; ".join(faults))
```

Empty and refill the table, as here, or load a new one and swap. A swap has two traps: SQLite's
rename makes views follow the old table (fact `rc-sqlite-rename`), and moving a table between SQL
Server schemas drops its permissions (fact `rc-schema-move`), so grant on the schema.

## Mistakes

- **Many calls at once for speed.** Each takes a license, and users can't log in.
- **Trusting a row count,** or stopping at the first short page.
- **An empty reply treated as "no open orders",** which blanks the board.
- **Bookmarking on a date without a time,** which loses the day's later edits.
- **Row-level security in Power BI, with readers made workspace members.** It binds only Viewers
  (fact `rc-pbi-rls`).
- **Buying a small Fabric capacity to avoid licenses.** Below F64 each viewer needs one (fact
  `rc-viewers`).

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Partial load | The table is emptied before the new rows are checked | `BLOCKER` | Rule 8 |
| Pay and cost | Rates, or labor cost with hours, readable by a general login | `BLOCKER` | Rule 12 |
| Developer edition | It serves reports people work from | `BLOCKER` | Express or a paid edition |
| Job's user | A person's or administrator's login; a write that succeeds | `GAP` | Rule 4 |
| License | Parallel calls; no license kind asked for; sessions left open | `GAP` | Rule 3 |
| Paging | `$skip`, or no unique sort key | `GAP` | Rule 5 |
| Deletes | "Changed since" with no key comparison | `GAP` | Rule 7 |
| Age | No "Data as of", or it shows the page's own time | `GAP` | Rule 9 |
| Totals | Nobody can name the last match with the ERP | `DRIFT` | Rule 10 |
| Size | A warehouse for a few gigabytes | `OVER` | Rule 13 |

## Why

### Reload the whole table

- **The advice:** read everything nightly, check it, then replace.
- **The reason:** deletes, corrections and yesterday's failure all mend themselves.
- **What others do:** load only changes, or capture them in the database.
- **What it costs:** a longer read, and a license held while it runs.
- **When to choose differently:** long history, or reports needed within minutes.

### Keep the old rows when a check fails

- **The advice:** serve yesterday's figures, labeled with their age.
- **The reason:** people see an old date and ask. Nobody sees missing rows: a short load makes the
  backlog look small, and someone promises a date.
- **What others do:** load what arrived.
- **What it costs:** a real drop waits for a person.
- **When to choose differently:** never for figures people act on.

### Own the copy

- **The advice:** keep it on your own server or account, in plain tables.
- **The reason:** an older Epicor agreement gave 30 days after the end to ask for the data (fact
  `rc-exit`); read yours. Your snapshots aren't in that file.
- **What others do:** rely on the vendor's replica, which ends with the contract.
- **What it costs:** a server, backups and someone who understands it.
- **When to choose differently:** nobody can look after it.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `rc-no-sql` | No SQL login; downloads cost extra, 2021 | [Epicor FAQ](https://f.hubspotusercontent10.net/hubfs/4775061/Epicor-ERP-Cloud-Buyer-QA-ENS%20%281%29.pdf) | Checked by hand, 2026-12-26: “Customers are not able to log in to a server in the cloud, open SSMS” and “data downloads, those are available for purchase as well” | 2026-12-26 | 2027-12-26 |
| `rc-replica` | The replica includes 100 GB; more costs extra. In 2020: no views, registered IP address only | [Terms](https://www.epicor.com/en/company/legal/third-party-terms/), [fact sheet](https://encompass-inc.com/wp-content/uploads/2021/02/Epicor-ERPCloud-Production-Environment-Copy-FS-ENS-0920.pdf) | Checked by hand, 2026-12-26: “includes 100GB of storage for the replicated production database” and “accessible only from a registered IP address” | 2026-12-26 | 2027-06-26 |
| `rc-bulk` | REST is slow for bulk reads, says an Epicor employee, 2020 | [Forum](https://www.epiusers.help/t/70880/28) | "rest apis aren't really built for bulk data extract" | 2026-12-26 | 2027-06-26 |
| `rc-claim` | A license is claimed per call, or held by a session; by default a user's | Forum: [2018](https://www.epiusers.help/t/43511), [2019](https://www.epiusers.help/t/62711) | "claimed for the life of the server call" and "by default it consumes a regular license" | 2026-12-26 | 2027-06-26 |
| `rc-license-header` | The `License` header asks for a Web Service license | [Forum](https://www.epiusers.help/t/71583) | "It is called License Header, check REST docs" | 2026-12-26 | 2027-06-26 |
| `rc-shared` | When all are in use, a shared one slows each call. Users differ on when a claim ends | [Forum](https://www.epiusers.help/t/112214), quoting Epicor | "with a 20-second penalty" and "sessions, not calls" | 2026-12-26 | 2027-06-26 |
| `rc-scope` | A v2 session skips the key, so its scope too | [Forum](https://www.epiusers.help/t/138832) | "A REST v2 session bypasses the key entirely." | 2026-12-26 | 2027-03-26 |
| `rc-100` | Business objects return 100 rows by default; BAQs don't | [Forum](https://www.epiusers.help/t/82013) | "There is a 100 row limitation on standard REST API calls" and "That limitation does not apply to the BaqSvc API." | 2026-12-26 | 2027-06-26 |
| `rc-deletes` | `SysRevID` marks changes, not deletes | [Forum](https://www.epiusers.help/t/40990) | "The only thing you will miss are the deleted records." | 2026-12-26 | 2027-12-26 |
| `rc-overlap` | The newest row version can pass over open changes | [Learn](https://learn.microsoft.com/en-us/sql/t-sql/functions/min-active-rowversion-transact-sql) | "it is possible to miss changes that are active when synchronization occurs" | 2026-12-26 | 2027-12-26 |
| `rc-snapshot` | Periodic snapshot is one of three fact tables | [Kimball](https://www.kimballgroup.com/2014/06/design-tip-167-complementary-fact-table-types/) | "three fundamental types of fact tables" | 2026-12-26 | 2027-12-26 |
| `rc-express` | Express: 50 GB and 1,410 MB of buffer in 2025, no Agent; 10 GB in 2022 | [2025](https://learn.microsoft.com/en-us/sql/sql-server/editions-and-components-of-sql-server-2025), [2022](https://learn.microsoft.com/en-us/sql/sql-server/editions-and-components-of-sql-server-2022) | "50 GB" and "1,410 MB" and "SQL Server Agent" and "10 GB" | 2026-12-26 | 2027-06-26 |
| `rc-developer` | Both 2025 Developer editions: no production use | [Learn](https://learn.microsoft.com/en-us/sql/sql-server/editions-and-components-of-sql-server-2025) | "licensed for use as a development and test system, not as a production server" | 2026-12-26 | 2027-06-26 |
| `rc-azure-free` | Azure SQL's free tier can pause until next month; no SLA | [Learn](https://learn.microsoft.com/en-us/azure/azure-sql/database/free-tier) | "the database is inaccessible until the allowance resets" | 2026-12-26 | 2027-06-26 |
| `rc-ai-sql` | BEAVER benchmark, GPT-5.2, May 2026 | [arXiv](https://arxiv.org/abs/2409.02038) | "achieve only 10.8% accuracy" | 2026-12-26 | 2027-06-26 |
| `rc-sqlite-rename` | Since 3.25.0, renaming a table rewrites its views | [SQLite](https://www.sqlite.org/lang_altertable.html) | "references to the table within trigger bodies and view definitions are also renamed" | 2026-12-26 | 2027-12-26 |
| `rc-schema-move` | `ALTER SCHEMA ... TRANSFER` drops grants | [Learn](https://learn.microsoft.com/en-us/sql/t-sql/statements/alter-schema-transact-sql) | "are dropped when it is moved" | 2026-12-26 | 2027-12-26 |
| `rc-pbi-rls` | Power BI's row rules bind Viewers only | [Learn](https://learn.microsoft.com/en-us/fabric/security/service-admin-row-level-security) | "RLS only restricts data access for users with" | 2026-12-26 | 2027-06-26 |
| `rc-viewers` | Viewers need a license below F64 | [Learn](https://learn.microsoft.com/en-us/fabric/enterprise/licenses) | "each user viewing Power BI content must have Pro, PPU, or an individual trial" | 2026-12-26 | 2027-06-26 |
| `rc-exit` | An older Epicor agreement: ask within 30 days | [Epicor](https://splus-dev.epicorsplus.net/site/subscriber_agreement) | "within 30 days following such expiration or termination" | 2026-12-26 | 2027-06-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| [Epicor users' forum](https://www.epiusers.help/) | Licenses, paging, deletes, scopes | Users' posts, quoted briefly |
| Epicor's FAQ, fact sheet and terms | Ways out, replica, exit | All rights reserved, quoted briefly |
| [Microsoft Learn](https://learn.microsoft.com/) | SQL Server, Azure, Power BI | CC BY 4.0 |
| [SQLite](https://www.sqlite.org/), [Kimball Group](https://www.kimballgroup.com/), [arXiv](https://arxiv.org/) | Rename, snapshots, benchmark | Public domain; quoted briefly |
