# Distributed systems

Read this for several programs or servers that share work or data: a call that timed out and may
have happened, a message handled twice, two servers that both think they're in charge, a replica
that lost the last orders, a retry storm, a vendor's "exactly once", what an isolation or
consistency name really means, and whether you need more than one server.

`error-handling` holds the retry loop, `slow-dependencies` timeouts for one slow server,
`api-patterns` idempotency keys and webhooks, `sql-craftsman` transactions, `tool-families` who
owns each record, and `staying-up` with `backup-and-recovery` uptime and restores. It builds on
those, on `operating-systems` for what a flush promises, and on `probability-and-statistics`.

## Rules

1. **Start with one server and one database.** Every step past that needs a measured reason. A small
   company can usually stop here.
2. **A timeout means unknown, never "no".** The request may be done, lost, or still coming. Ask by
   its ID, or send it again with the same ID to something that remembers IDs.
3. **"Exactly once" is a claim about one system's edge.** Find where it ends. Past it, assume twice,
   and make the second one harmless.
4. **Never write to two systems in a row and hope.** Write the change and the message in one
   database transaction (an outbox), then send.
5. **A lock with a timeout isn't a lock.** Its holder can pause and wake up late. The protected
   thing must refuse an old holder.
6. **Name the guarantee you need, then test for it.** Names differ by vendor.
7. **Don't write your own leader election.** Use a proven one (fact `dst-proven`), or a person.

### From the question to the simplest design

| You need | Simplest that works | Where it stops |
|---|---|---|
| A few users, one site | One server, one database, tested restores | You can't wait out a restore |
| One job at a time, one database | A row lock, or a unique row per job | The job writes somewhere else too |
| Work later, in the background | A jobs table there: SQL Server `UPDLOCK, READPAST`, PostgreSQL `SKIP LOCKED` | Thousands a second, or many subscribers |
| Two systems to agree | One owns the fact. Outbox, IDs, and a nightly comparison that names each difference | Both must change it at once |
| One action over several systems | A saga: ordered steps, each with an undo, and its state saved | A step that can't be undone goes last |
| Reports without slowing work | A read copy, showing its age | Someone looks there for their own change |
| To survive a dead server | A managed or built-in failover pair, with a third vote elsewhere | The database itself is wrong: it copies that |
| Exclusive use of an outside thing | A lease plus a fencing token it checks | It can't check: then a person decides |
| More writes than one machine holds | A bigger machine first, then sharding by a key every query has | Queries and rules across shards |

### Names that don't mean what they say

- **Linearizable:** one item, always as if a single copy, in real time. **Serializable:** whole
  transactions, as if one by one, in *some* order, maybe a stale one. **Strict serializable:** both.
- **Snapshot:** each transaction reads one moment. Two can each check a rule, change different rows,
  and break it together (write skew). **Causal:** effects never show before causes. **Eventual:**
  copies agree once writes stop, at no stated time.

| Setting | What you get |
|---|---|
| PostgreSQL "repeatable read" | Snapshot (fact `dst-pg-rr`). Its "serializable" is real |
| Oracle "serializable" | Snapshot, so write skew is possible |
| MySQL "repeatable read" | Less than snapshot: lost updates happen (fact `dst-mysql`) |
| SQL Server "read committed" | Blocks readers by default. Azure SQL Database reads row versions (fact `dst-rcsi`), so code can behave differently after a move |
| PostgreSQL read copies, RDS multi-zone too | Two readers can see two writes in opposite orders (fact `dst-rds`) |

- **Reading and writing a majority isn't linearizable by itself.** A half-finished write can show,
  then vanish.
- **CAP says one thing:** while the network is cut, some copy must refuse or risk being wrong.
  PACELC adds that, uncut, you still trade delay against freshness. "We're CP" isn't an answer: ask
  what each operation does.
- **Clocks don't order events.** "Last write wins" silently drops the write whose clock is behind.
  Use a version number from the database.

### Copies and queues that lose data quietly

| Default | What happens |
|---|---|
| SQL Server synchronous availability group | A secondary silent for 10 seconds is dropped from the promise, and commits carry on alone (fact `dst-ag-drop`). Forced failover loses them. `REQUIRED_SYNCHRONIZED_SECONDARIES_TO_COMMIT` is 0: at 1, writes stop instead |
| PostgreSQL synchronous standby | If the wait is canceled, the commit still stands on this server alone, with only a warning |
| Kafka, `acks=all` | "All" means those in sync now, and one is enough: `min.insync.replicas` is 1 (fact `dst-kafka-isr`). Use 3 copies and 2. It doesn't flush first |
| NATS JetStream 2.12.1 | Confirms at once, flushes every two minutes (fact `dst-nats`). A power cut to several servers lost some |
| RabbitMQ quorum queue | After 20 failed deliveries a message is **dropped**, unless a dead-letter exchange is set (fact `dst-rabbit-drop`). Since 4.3, `basic.nack` with requeue no longer counts, so a bad message can loop forever (fact `dst-rabbit-nack`) |
| Amazon SQS FIFO | Removes duplicates sent within 5 minutes (fact `dst-sqs`). A retry after lunch is a new message |
| Azure Service Bus | Looks back 10 minutes, if on at creation |

Keep the IDs, in the work's transaction, longer than any retry:

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
    create table seen (id text primary key);
    create table stock (part text primary key, qty int, fence int);
    insert into stock values ('A', 10, 0);
""")


def take(msg_id: str, qty: int, fence: int) -> str:
    """Take stock once per message. Refuse fences below the highest seen."""
    with db:  # both or neither; not if autocommit=True
        if not db.execute("insert or ignore into seen values (?)", (msg_id,)).rowcount:
            return "duplicate"
        changed = db.execute(
            "update stock set qty = qty - ?, fence = ? where part = 'A' and fence <= ? and qty >= ?",
            (qty, fence, fence, qty),
        ).rowcount
        if not changed:
            raise RuntimeError("stale: drop. Short of stock: park")  # undoes the ID too
    return "done"


assert take("m1", 3, fence=1) == "done"
assert take("m1", 3, fence=1) == "duplicate"  # delivered twice
assert take("m2", 1, fence=2) == "done"  # a new holder took over
try:
    take("m3", 1, fence=1)  # the old one wakes up
except RuntimeError:
    pass
else:
    raise AssertionError("a stale holder wrote")
assert db.execute("select qty, (select count(*) from seen) from stock").fetchone() == (6, 2)
```

- **The fence only works if storage checks it**, and the number must only go up. A random lock
  value, as in Redis's pattern, doesn't.
- **An outside step,** such as an email or a payment, can't join the transaction. Pass it the ID if
  it takes one. If not, choose: maybe twice, or maybe never.
- **Never send a machine a motion or start command through a retry or a queue.** A late or repeated
  one can hurt somebody. Safety belongs in the machine's own rated controls.

### Overload

- **Retry in one layer,** and cap retries at about 10% of traffic. Limit every queue, and refuse
  early. Work older than the caller's timeout is dead.
- **A metastable failure stays after its cause is gone.** The load feeds itself. Cut traffic well
  below normal, let it drain, then ramp up.

### Worked examples

Each was solved by formula and by counting. The numbers are made up.

- **A server handles 1,000 requests a second and gets 700.** Clients try up to 3 times. If overload
  makes every try fail, it's offered 2,100 and stays down. It recovers by itself only below 333.
  With retries capped at 10%, up to 909. Three layers of 3 tries make **27** calls of one.
- **A page asks 100 servers and waits for all.** Each is slow 1% of the time, independently, so
  **63%** of pages are slow. To get 1%, each server must be slow 1 time in 10,000.
- **A 30-second lease,** clocks that run within 1% of each other, and a write that takes up to 2
  seconds: start none later than **27.7 seconds after you sent** the request, and still fence it.
- **Three servers at 99.9% each, needing two, behind one load balancer at 99.95%:** 99.95%, from
  99.9%. The balancer sets it. That's 4 hours down a year.

### Prove it

Kill the process between every two steps. Drop the reply after the work is done. Deliver twice, late
and out of order. Pause a holder past its lease. Cut one direction of the network only. Restore
yesterday's copy of one system beside today's of the other. Test the catch blocks first: in one
study, 92% of disasters came from errors handled wrongly (fact `dst-errors`).

**Second checks:** Who notices when the two systems disagree, and how soon? Can the undo itself
fail?

## Mistakes

- **Treating replication as a backup.** A bad delete is copied too.
- **Two nodes and automatic failover.** Each sees the other gone, and takes over.
- **An outbox read by highest ID.** A slow transaction commits a lower number later, and it's
  skipped. Mark rows sent instead.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Double effects | A retried or queued action with no ID remembered | `BLOCKER` | IDs in the work's transaction |
| Dual writes | A save to one system, then a call to another | `BLOCKER` | Outbox |
| Split brain | Automatic failover with two votes | `BLOCKER` | A third vote, or a person |
| Locks | A timed lock guarding something that checks no token | `GAP` | Fencing |
| Durable settings | The defaults above, unread | `GAP` | Set, then test |
| Bad messages | No dead-letter queue, or nobody watching it | `GAP` | Alert on the first |
| Names | "Exactly once" or "consistent" in a design, no limit given | `DRIFT` | Name the guarantee |

## Why

### Stay on one database as long as you can

- **The advice:** one server, with restores you've timed.
- **The reason:** inside it, a transaction settles every question on this page. Between two, you
  write and test each answer.
- **What others do, and why:** large firms split, having outgrown one machine.
- **What it costs:** some downtime, and one machine's limit.
- **When to choose differently:** an hour down costs more than running the larger system.

### Let the storage refuse, not the lock

- **The advice:** a rising number, checked at the write.
- **The reason:** a holder can't know it was paused.
- **What others do, and why:** a timed lock alone, because it works in every demo.
- **What it costs:** a column in storage you control.
- **When to choose differently:** if a double run only wastes time, use the timed lock.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `dst-ag-drop` | A slow secondary leaves the promise | [Microsoft](https://learn.microsoft.com/en-us/sql/database-engine/availability-groups/windows/availability-modes-always-on-availability-groups?view=sql-server-ver17) | "exceeds the primary replica's session-timeout period (default is 10 seconds), the primary replica temporarily marks" | 2026-12-29 | 2027-12-29 |
| `dst-pg-rr` | PostgreSQL's repeatable read | [PostgreSQL](https://www.postgresql.org/docs/current/transaction-iso.html) | "known in academic database literature and in some other database products as Snapshot Isolation" | 2026-12-29 | 2028-12-29 |
| `dst-mysql` | MySQL's allows more | [Jepsen, 8.0.34](https://jepsen.io/analyses/mysql-8.0.34) | "MySQL’s Repeatable Read still allows G2-item, G-single, and lost update" | 2026-12-29 | 2027-12-29 |
| `dst-rcsi` | Azure's different default | [Microsoft](https://learn.microsoft.com/en-us/sql/relational-databases/sql-server-transaction-locking-and-row-versioning-guide?view=sql-server-ver17) | "database option is set ON, which is the default setting in Azure SQL Database" | 2026-12-29 | 2027-12-29 |
| `dst-rds` | A managed cluster is weaker | [Jepsen, 17.4](https://jepsen.io/analyses/amazon-rds-for-postgresql-17.4) | "Amazon RDS for PostgreSQL multi-AZ clusters violate Snapshot Isolation" | 2026-12-29 | 2027-12-29 |
| `dst-kafka-isr` | One copy can be "all" | [Kafka 4.2](https://kafka.apache.org/42/configuration/topic-configs/) | "minimum number of in-sync replicas (including the leader) required for a write to succeed" | 2026-12-29 | 2027-12-29 |
| `dst-nats` | Confirmed, not flushed | [Jepsen, 2.12.1](https://jepsen.io/analyses/nats-2.12.1) | "flush writes to disk every two minutes, rather than before acknowledging them" | 2026-12-29 | 2027-12-29 |
| `dst-rabbit-drop` | Messages can be dropped | [RabbitMQ](https://www.rabbitmq.com/docs/quorum-queues) | "the message will be dropped (removed) or dead-lettered (if a DLX is configured)" | 2026-12-29 | 2027-12-29 |
| `dst-rabbit-nack` | 4.3 changed the count | [RabbitMQ](https://www.rabbitmq.com/docs/quorum-queues) | "Before 4.3, a message requeued using basic.nack counted towards the delivery limit. Starting with 4.3, it does not." | 2026-12-29 | 2027-12-29 |
| `dst-sqs` | A five-minute memory | [AWS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues-exactly-once-processing.html) | "within the 5-minute deduplication interval, Amazon SQS doesn't introduce any duplicates into the queue" | 2026-12-29 | 2027-12-29 |
| `dst-proven` | Use a proven one | [Google SRE book](https://sre.google/sre-book/managing-critical-state/) | "we recommend using distributed consensus systems that have been formally proven and tested thoroughly" | 2026-12-29 | 2028-12-29 |
| `dst-errors` | Where disasters start | [Yuan and others, 2014](https://www.usenix.org/system/files/conference/osdi14/osdi14-paper-yuan.pdf) | "almost all (92%) of the catastrophic system failures are the result of incorrect handling of non-fatal errors" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| [Microsoft Learn](https://learn.microsoft.com/) | SQL Server, Service Bus | CC BY 4.0: quoted |
| [PostgreSQL](https://www.postgresql.org/docs/), [Kafka](https://kafka.apache.org/), [RabbitMQ](https://www.rabbitmq.com/docs/), AWS | Defaults | Each project's own: short quotes |
| [Jepsen](https://jepsen.io/analyses) | Tested behavior | Author's: short quotes |
| Google, Yuan; [Kleppmann](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html) | Elections, failures; fencing | Authors': short quotes |

A claim with no fact beside it is general knowledge or from the same pages. No cluster was run for
this. No distributed-systems specialist has reviewed it.
