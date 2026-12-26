# SQL craftsman

Read this for designing tables, writing or reviewing SQL, migrations, indexes, window functions,
transactions and retries, tenant filters, and connecting safely: SQL Server's T-SQL first,
PostgreSQL second, and SQLite and DuckDB where they differ.

Injection in each language is `coding`'s `python-security`, `csharp-security` and
`javascript-security`; Epicor Kinetic's BAQs and company filters are `business-apps`'
`epicor-kinetic`. **Not covered yet,** for want of a primary source: deadlock diagnosis,
statistics upkeep and the SQL of a zero-downtime migration. Say so; don't improvise. Its steps are
`architecture-and-design`'s expand and contract, or `careful-rollout`'s for a desktop program.

## Rules

1. **Every value is a parameter,** in the application and in dynamic T-SQL; names come from an
   allow-list.
2. **Two logins:** one for the application's data, one for migrations. Neither is `sa`,
   `db_owner` or a superuser.
3. **Migrations are versioned, reviewed, forward-only scripts run at deploy time,** never by the
   application on start-up.
4. **State the window frame** when `OVER` has an `ORDER BY`.
5. **Check the compatibility level,** not only the version, before 2022 or 2025 syntax.
6. **Retry the whole transaction** on a serialization or update conflict, with backoff and a cap.
7. **Tenant filters live in the database,** as row-level security.
8. **Encryption stays on, with the certificate checked.**
9. **One style, held by SQLFluff** with the dialect set.

### Schema design

- **A primary key on every table, and declared foreign keys,** indexed on the referencing side:
  neither SQL Server nor PostgreSQL does that for you.
- **Keys:** `IDENTITY` in T-SQL, `GENERATED ALWAYS AS IDENTITY` in PostgreSQL, not `serial`.
- **Types:** `decimal` for money, not `float`; `datetime2`, `datetimeoffset` or `timestamptz`;
  `jsonb` over `json`; `(max)` types, not the deprecated `text`, `ntext` and `image`.
- **`NOT NULL` by default, and every constraint named:** SQL Server's own names differ in each
  database, breaking a later `DROP CONSTRAINT`.
- **SQLite:** foreign keys are off on each connection until `PRAGMA foreign_keys = ON` (fact
  `sqlite-fk`), and columns take any type unless the table is `STRICT`.

### Parameters, by language

| Where | Placeholder | How |
|---|---|---|
| Python | `?` (pyodbc), `%(name)s` (mssql-python, psycopg) | `cursor.execute(sql, params)` |
| .NET | `@name` | A typed `SqlParameter`; EF Core's `FromSql` (fact `cs-sql-params`) |
| Node, `mssql` | `@name` | `request.input()` or the `sql` tagged template (fact `js-sql-params`) |
| PowerShell | `@name` | `SqlCommand`; `Invoke-Sqlcmd -Variable` pastes text in |
| T-SQL | `@name` | `sp_executesql` with a parameter list |

A procedure running `EXEC(@sql)` on input is as open as the application (fact
`sqlclient-injection`). A name or sort order comes from an allow-list, then `QUOTENAME`:

```sql
IF @sortColumn NOT IN (N'OrderDate', N'Total')
    THROW 50001, N'Unknown sort column.', 1;

DECLARE
    @sql NVARCHAR(MAX) = N'SELECT OrderId, OrderDate, Total FROM Sales.Orders'
    + N' WHERE CustomerId = @customerId ORDER BY ' + QUOTENAME(@sortColumn) + N';';

EXEC sys.sp_executesql @sql, N'@customerId int', @customerId = @customerId;
```

### Migrations

- **Tools:** Flyway is Apache-2.0 (fact `flyway-license`). Liquibase 5.0 and later is
  FSL-1.1-ALv2, source-available and not open source; each release turns Apache-2.0 after two
  years (fact `liquibase-fsl`). EF Core migrations and Alembic are MIT; with EF Core, run a
  script or bundle at deploy (fact `ef-migrate-deploy`).
- **Read every generated migration:** a rename can be a drop and an add.
- **Never edit a migration that has run anywhere shared.** Where the target's state is unknown,
  use an idempotent script (`dotnet ef migrations script --idempotent`).
- **PostgreSQL runs most DDL in a transaction,** but not `CREATE INDEX CONCURRENTLY`: give it a
  migration of its own, outside the tool's transaction.

### Style

Set the dialect: `tsql` (fact `sqlfluff-tsql`), `postgres`, `sqlite` or `duckdb`. Pick a
keyword case and let the linter hold it. End statements with `;`, qualify names with
their schema, list columns in every `SELECT` and `INSERT`, and prefer a CTE to a nested query.

```ini
[sqlfluff]
dialect = tsql
max_line_length = 100

[sqlfluff:rules:capitalisation.keywords]
capitalisation_policy = upper

[sqlfluff:rules:capitalisation.identifiers]
extended_capitalisation_policy = pascal
ignore_words_regex = ^(sys|sp_\w+)$
```

Both examples pass SQLFluff 4.5.0 with it.

### Indexes

- **Keep predicates sargable:** no function on the indexed column (`YEAR(OrderDate) = 2026` is a
  date range), no leading `%`, and parameters of the column's type: `nvarchar` against `varchar`
  converts every row.
- **Cover a hot query with `INCLUDE`;** index a small slice with a filtered or partial index.
  Each slows writes.
- **Read the actual plan** before and after: Query Store, `EXPLAIN (ANALYZE, BUFFERS)`.

### Window frames

| Engine | `ORDER BY` with no frame means | `RANGE` with an offset |
|---|---|---|
| SQL Server | `RANGE UNBOUNDED PRECEDING AND CURRENT ROW` | Rejected: use `ROWS` (fact `tsql-frames`) |
| PostgreSQL | The same | With one `ORDER BY` column only (fact `pg-frames`) |

The default takes in every row that ties: a running total jumps on ties, and `LAST_VALUE` needs
its frame to end `UNBOUNDED FOLLOWING`. So:

```sql
SELECT
    OrderDate,
    SUM(Total) OVER (
        ORDER BY OrderDate ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS RunningTotal
FROM Sales.Orders;
```

### Compatibility levels and support dates

| Feature | Needs |
|---|---|
| `GENERATE_SERIES`, `WINDOW` | 2022 and compatibility level 160 (fact `tsql-compat-160`) |
| `REGEXP_LIKE` | 2025 and level 170 (fact `mssql-2025-gates`) |
| Vector indexes, `VECTOR_SEARCH` | Preview in 2025 (fact `mssql-2025-gates`) |
| Optimized locking | 2025; off by default on-premises; needs accelerated database recovery (fact `mssql-2025-gates`) |

A restored or upgraded database keeps its old level (`sys.databases`). SQL Server 2017's
extended support ends 2027-10-12 (fact `mssql2017-eos`); PostgreSQL 15's on 2027-11-11, and
14's has ended (fact `pg15-eol`).

### Transactions and retries

- **Keep a transaction short,** with no user input or network call inside it.
- **SQL Server:** read committed snapshot stops readers blocking writers. `SNAPSHOT` ends a
  conflicting update with error 3960, retried as a whole transaction (fact
  `mssql-snapshot-retry`). `NOLOCK` reads uncommitted rows and can skip or repeat some.
- **PostgreSQL:** repeatable read and serializable fail with SQLSTATE `40001`; the caller retries
  (fact `pg-serializable-retry`).
- **SQLite** has one writer at a time: set a busy timeout. **DuckDB** lets one process write a
  file (fact `duckdb-one-writer`).

### Tenant filters

- **SQL Server:** a security policy whose predicate reads `SESSION_CONTEXT(N'TenantId')`, set by
  `sp_set_session_context` with `@read_only = 1` on each pooled connection (fact `mssql-rls`).
- **PostgreSQL:** `ENABLE ROW LEVEL SECURITY` and a policy. Superusers and `BYPASSRLS` roles
  skip policies, and so do owners unless `FORCE ROW LEVEL SECURITY` is set (fact
  `pg-rls-owner`): the application's login owns nothing.

### Connecting

ODBC Driver 18 and Microsoft.Data.SqlClient encrypt and check the certificate by default (fact
`mssql-encrypt`); fix a certificate error with a certificate the client trusts. Use
Microsoft.Data.SqlClient, not System.Data.SqlClient: 8.0 is its newest line, with short-term
support, and 6.1 its long-term one (fact `sqlclient-8`).

## Mistakes

People and AI assistants both write these; each fact is the vendor's page on the right way.

- **SQL built from strings,** `EXEC(@sql)` on input, or `FromSqlRaw` with interpolation (fact
  `sqlclient-injection`).
- **No frame on a running total or `LAST_VALUE`,** or `RANGE` with an offset in T-SQL (fact
  `tsql-frames`).
- **2022 or 2025 syntax below its compatibility level** (fact `tsql-compat-160`).
- **`NOLOCK` to stop blocking, and no retry on 3960 or `40001`** (fact `mssql-snapshot-retry`).
- **Start-up migrations under the application's login,** and tenant filters only in `WHERE`.
- **`TrustServerCertificate=true` to make a connection work** (fact `mssql-encrypt`).

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| SQL from strings | Concatenation, `EXEC(@sql)` | `BLOCKER` where input reaches it | Parameters (rule 1) |
| One login | `sa`, `db_owner` or DDL rights for the app | `GAP` | A migration login (rule 2) |
| Start-up migrations | `Database.Migrate()` in start-up code | `GAP` | A deploy step (rule 3) |
| Encryption off | `Encrypt=no`, `TrustServerCertificate=true` | `BLOCKER` on a network | A trusted certificate (rule 8) |
| No frame | A sum or `LAST_VALUE` over `ORDER BY` alone | `GAP` | `ROWS` (rule 4) |
| Syntax above the level | 2022 or 2025 syntax | `GAP` | Raise the level, tested (rule 5) |
| No retry | `SNAPSHOT` or serializable work | `GAP` | A retry loop (rule 6) |
| No row-level security | Shared tenant tables | `GAP` | A policy (rule 7) |

## Why

- **Parameters.** A parameter is data; text is code, and hand-quoting misses a case. Cost: an
  allow-list for identifiers, which a placeholder can't stand for.
- **Two logins.** A login that can't alter the schema can't drop a table when misused (fact
  `ef-migrate-deploy`). Cost: a second secret, held by the pipeline.
- **Deploy-time migrations.** A deploy step is reviewed, runs once and stops on failure; start-up
  runs race and need DDL rights. A down script restores schema, not data. Cost: a pipeline step
  and a backup. A single-instance tool with no review may migrate on start-up.
- **Stated frames.** The default looks right until two rows tie. Cost: one clause.
- **Compatibility levels.** The level gates syntax, and restores keep old ones. Cost: a new
  level changes plans, so test it.
- **Whole-transaction retries.** The engine aborts all of it. Cost: work safe to repeat.
- **Row-level security.** A filter in each query fails open on the one that forgets; a policy
  fails closed. Cost: a session value per connection.
- **Encryption.** Without the check, any server that answers is trusted. Cost: a certificate.
- **A linter.** Review goes to logic, not layout. Cost: one config file.

## Facts

Versions, dates and defaults, each named elsewhere in this module by its ID. Checked 2026-12-03.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `tsql-frames` | T-SQL's default frame; no `RANGE` offsets | [Learn](https://learn.microsoft.com/sql/t-sql/queries/select-over-clause-transact-sql) | "is used as the default for the window frame" and "You can't use RANGE with" | 2026-12-03 | 2027-12-03 |
| `pg-frames` | PostgreSQL's default frame | [Docs](https://www.postgresql.org/docs/current/sql-expressions.html) | "The default framing option is RANGE UNBOUNDED PRECEDING" | 2026-12-03 | 2027-12-03 |
| `tsql-compat-160` | `GENERATE_SERIES` and `WINDOW` need 160 | [Learn](https://learn.microsoft.com/sql/t-sql/functions/generate-series-transact-sql), [Learn](https://learn.microsoft.com/sql/t-sql/queries/select-window-transact-sql) | "to be at least 160" and "clause requires database compatibility level" | 2026-12-03 | 2027-12-03 |
| `mssql-2025-gates` | SQL Server 2025's gated features | [Learn](https://learn.microsoft.com/sql/t-sql/functions/regexp-like-transact-sql), [Learn](https://learn.microsoft.com/sql/sql-server/what-s-new-in-sql-server-2025), [Learn](https://learn.microsoft.com/sql/relational-databases/performance/optimized-locking) | "compatibility level 170 and above" and "Vector index (preview)" and "optimized locking is disabled by default" | 2026-12-03 | 2027-03-03 |
| `mssql-snapshot-retry` | The application retries the whole transaction | [Learn](https://learn.microsoft.com/sql/relational-databases/sql-server-transaction-locking-and-row-versioning-guide), [Learn](https://learn.microsoft.com/sql/connect/ado-net/internal-retry-logic-providers-sqlclient) | "must be handled and retried by the application" and "Retry the whole transaction" | 2026-12-03 | 2027-12-03 |
| `pg-serializable-retry` | Serializable callers retry | [Docs](https://www.postgresql.org/docs/current/transaction-iso.html) | "must be prepared to retry transactions" | 2026-12-03 | 2027-12-03 |
| `mssql-rls` | Row-level security separates tenants | [Learn](https://learn.microsoft.com/sql/relational-databases/security/row-level-security) | "A multitenant application can create a policy" | 2026-12-03 | 2027-12-03 |
| `pg-rls-owner` | Owners bypass policies | [Docs](https://www.postgresql.org/docs/current/ddl-rowsecurity.html) | "Table owners normally bypass row security" | 2026-12-03 | 2027-12-03 |
| `mssql-encrypt` | Microsoft's drivers encrypt by default | [Learn](https://learn.microsoft.com/sql/connect/odbc/major-version-differences), [Learn](https://learn.microsoft.com/sql/connect/ado-net/encryption-and-certificate-validation) | "Driver 18.0.1 and later default to Encrypt=yes" and "defaults to Encrypt=Mandatory and TrustServerCertificate=false" | 2026-12-03 | 2027-12-03 |
| `sqlclient-8` | SqlClient 8.0.0 is current, short-term; 6.1 is supported to 2028-08-14 | [Learn](https://learn.microsoft.com/sql/connect/ado-net/sqlclient-driver-support-lifecycle) | "8.0 November 26, 2026 8.0.0" and "LTS August 14, 2028" | 2026-12-03 | 2027-03-03 |
| `sqlclient-injection` | Procedures don't stop injection | [Learn](https://learn.microsoft.com/sql/connect/ado-net/sql/application-security-scenarios-sql-server) | "Stored procedures don't prevent injection" | 2026-12-03 | 2027-12-03 |
| `ef-migrate-deploy` | Migrate at deploy, under its own identity | [Learn](https://learn.microsoft.com/ef/core/managing-schemas/migrations/applying) | "Use a separate identity for deployment" and "migration deployment step is still preferred" | 2026-12-03 | 2027-12-03 |
| `flyway-license` | Flyway is Apache-2.0 | [LICENSE](https://raw.githubusercontent.com/flyway/flyway/main/LICENSE.txt) | "Licensed under the Apache License, Version 2.0" | 2026-12-03 | 2027-12-03 |
| `liquibase-fsl` | Liquibase is FSL from 5.0 | [Liquibase](https://www.liquibase.com/blog/liquibase-community-for-the-future-fsl) | "Functional Source License (FSL) starting with version 5.0" and "reverts to Apache 2.0" | 2026-12-03 | 2027-12-03 |
| `mssql2017-eos` | SQL Server 2017 extended to 2027-10-12 | [Lifecycle](https://learn.microsoft.com/lifecycle/products/sql-server-2017) | "10/13/2027" | 2026-12-03 | 2027-04-12 |
| `pg15-eol` | PostgreSQL 15 supported to 2027-11-11; 14 ended 2026-11-12 | [Versioning](https://www.postgresql.org/support/versioning/) | "2022 November 11, 2027" and "2021 November 12, 2026" | 2026-12-03 | 2027-05-11 |
| `sqlfluff-tsql` | SQLFluff's T-SQL dialect is `tsql` | [SQLFluff](https://docs.sqlfluff.com/en/stable/reference/dialects.html) | "Microsoft T-SQL" | 2026-12-03 | 2027-12-03 |
| `sqlite-fk` | SQLite's foreign keys are off | [SQLite](https://sqlite.org/foreignkeys.html) | "Foreign key constraints are disabled by default" | 2026-12-03 | 2027-12-03 |
| `duckdb-one-writer` | One DuckDB process writes | [DuckDB](https://duckdb.org/docs/2.0/connect/concurrency.html) | "one process can both read and write" | 2026-12-03 | 2027-06-03 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| Microsoft Learn | T-SQL, drivers, EF Core, dates | CC BY 4.0: short quotes |
| PostgreSQL documentation | Frames, isolation, policies, dates | PostgreSQL License: short quotes |
| SQLite, DuckDB, SQLFluff, Flyway, Liquibase | The rest | Short quotes |
| Research R14 | Leads, each checked again at its source | Our own |
