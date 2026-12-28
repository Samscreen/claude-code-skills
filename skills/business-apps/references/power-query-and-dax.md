# Power Query and DAX

Read this for Power Query M and the data model behind Power BI and Excel: sources, query
folding, privacy levels and `Formula.Firewall` errors, refresh limits and gateways, incremental
refresh, measures against calculated columns, `CALCULATE`, and time intelligence.

SQL itself is `data`'s `sql-craftsman`; an Epicor BAQ's URL and API key are `epicor-kinetic`'s;
`.xlsx` from code is `excel-master`'s, typed formulas `excel-modeling`'s, Office Scripts
`office-scripts-and-add-ins`'. **Not covered,** for want of research: Power Query parameters
beyond incremental refresh's two, and how Excel refreshes on the desktop and the web. Say so;
don't improvise. The M and DAX below haven't run on a named Desktop release; whoever runs them
records it here.

## Rules

1. **Shape the model as a star:** fact tables of keys and numbers, dimension tables that describe
   them, one-to-many relationships filtering one way. Turn on two-way filtering inside a measure
   with `CROSSFILTER`, not on the relationship (fact `dax-bidi`).
2. **Push work to the source.** Filter rows and remove columns first, against a source that
   folds (fact `pq-fold-sources`). Where a step won't fold, move the work into a view.
3. **Check folding where you are.** Power Query Online shows indicators, and so does Desktop's new
   editor, a preview (fact `pq-fold-desktop`); their state isn't sequential (fact
   `pq-fold-state`). In Desktop's older editor or Excel, use **View Native Query** where offered
   (fact `pq-fold-sources`), Query Diagnostics, or a trace (fact `pbi-incremental`).
4. **A DirectQuery or Dual table must fold;** an Import table should (fact `pq-guidance`).
5. **Pass values to a native query as parameters** through `Value.NativeQuery`, as an account
   that can only read: a native query runs any statement (fact `pq-guidance`). Set
   `EnableFolding` where the connector supports it (fact `pq-native-fold`).
6. **Set each source's privacy level; never ignore levels to clear an error.** Fix
   `Formula.Firewall` by splitting the query (fact `pq-firewall`). Ignoring levels can expose
   data, and a published model doesn't keep the setting (fact `pq-privacy`).
7. **Design refresh for the service, not Desktop:** its schedule and time limits, a gateway for
   on-premises sources, and a renamed source column failing refresh (fact `pbi-refresh`). Leave
   failure email on.
8. **Write measures, not calculated columns, for what a report aggregates.** Columns are computed
   at refresh and stored; measures at query time (fact `dax-calc-options`). Use explicit
   measures; calculation groups ignore implicit ones (fact `dax-calc-groups`).
9. **Name intermediate results with `VAR`, and divide with `DIVIDE`** wherever the denominator
   can be zero or blank (facts `dax-variables`, `dax-divide`).
10. **Use a dedicated date table, and turn auto date/time off** (fact `dax-auto-date`). Say which
    time intelligence a measure uses: calendar-based is Microsoft's recommendation but a preview;
    classic needs a date table with no gaps (fact `dax-time`).
11. **Keep the model as text in git:** save as a Power BI project (fact `pbi-pbip`).
12. **Look the Desktop version up; never write one from memory** (fact `pbi-desktop-version`).

### Folding

Folding turns steps into one query the source runs. A CSV or a workbook has no engine and never
folds; SQL Server and OData feeds commonly do (fact `pq-fold-sources`).

- **Not "until the first step that can't fold":** the engine may reorder steps, and a later step
  can fold again, say once the column a non-folding step touched is removed (fact
  `pq-fold-state`). Up to the last folding step folds.
- **Put non-folding steps last.** `Text.Proper`, the **Capitalize Each Word** button, never folds.

```powerquery
let
    Source = Sql.Database("sql.example.com", "Sales"),
    Orders = Value.NativeQuery(
        Source,
        "SELECT OrderID, OrderDate, CustomerName, Amount FROM dbo.Orders WHERE Region = @Region",
        [Region = "West"],
        [EnableFolding = true]
    ),
    Recent = Table.SelectRows(Orders, each [OrderDate] >= #date(2026, 1, 1)),
    Proper = Table.TransformColumns(Recent, {{"CustomerName", Text.Proper, type text}})
in
    Proper
```

`Recent` can fold into the native query; `Proper` runs in the engine, after the rows are cut.

### Privacy levels and the firewall

- **Levels:** None, Private, Organizational, Public. Private data folds into no other source, not
  even another private one; Excel for Mac has no levels (fact `pq-privacy`).
- **The firewall:** a partition, roughly a step, may reach sources or reference other queries,
  not both, though some products have relaxed this (fact `pq-firewall`). Give each source its
  own query, then merge in a query that only references them.

### Refresh

| Capacity | Scheduled refreshes | Each must finish within |
|---|---|---|
| Shared (Pro) | 8 a day | 2 hours |
| Premium, PPU, Fabric | 48 a day | 5 hours |

Two months with no one opening a report pauses the schedule (fact `pbi-refresh`).

- **Incremental refresh** filters on date/time parameters named `RangeStart` and `RangeEnd`,
  and the filter must fold (fact `pbi-incremental`). Microsoft's pages disagree on whether a
  native SQL query can carry it (fact `pbi-incremental-native`): put the range in the SQL, and
  confirm in a trace that only the range is read.
- **An Epicor BAQ** is an OData feed over REST v2: `epicor-kinetic` has its URL and key. Trace
  that a filter reaches the server, and keep keys out of the M, which travels with the file.

### Measures

```dax
-- each block is its own measure
Sales = SUM ( Sales[Amount] )

Sales PY = CALCULATE ( [Sales], SAMEPERIODLASTYEAR ( 'Date'[Date] ) )

Sales YoY % =
VAR PriorYear = [Sales PY]
RETURN DIVIDE ( [Sales] - PriorYear, PriorYear )

Sales YTD Fiscal = TOTALYTD ( [Sales], 'Fiscal Calendar' )
```

`Sales PY` is classic, over a marked date table; `Sales YTD Fiscal` names a calendar, the
preview. `CALCULATE` with no filter turns row context into filter context; a measure does it
by itself (fact `dax-calculate`). A `VAR` is evaluated outside the filters its
`RETURN` applies (fact `dax-variables`). DAX user-defined functions are generally available
since June 2026 (fact `dax-udf`).

### What's changing

- **Power BI Desktop** 2.161.851.0 was published 2026-12-17 (fact `pbi-desktop-version`).
- **Copilot:** standalone and app-scoped Copilot in Power BI end in January 2027; Copilot inside
  reports stays (fact `pbi-copilot`).

## Mistakes

- **Pointing Excel users at folding indicators,** or treating one non-folding step as
  the end of folding.
- **SQL built by joining text into a native query,** or run as an account that can write.
- **A calculated column for a ratio,** which sums wrongly and swells the model.
- **`[A] / [B]` where `B` can be zero or blank,** or `IFERROR` around it.
- **`SAMEPERIODLASTYEAR` over dates with gaps,** or auto date/time left on in a large model.
- **Calling calendar-based time intelligence generally available,** or giving it a date: none
  was found.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Privacy levels ignored | Fast Combine on, or None on business data | `BLOCKER` | Set levels; split the query (rule 6) |
| Native query built from text | `&` joining values into SQL; a writable account | `BLOCKER` | Parameters, read-only account (rule 5) |
| Folding unchecked | Early non-folding steps; DirectQuery that doesn't fold | `GAP` | Reorder, a view, a trace (rules 2 to 4) |
| Aggregates as columns | Calculated columns that sum, divide or rank | `GAP` | Measures (rule 8) |
| No date table | Auto date/time on; time functions on a fact's date | `GAP` | A date table or a calendar (rule 10) |
| Refresh past its limits | Schedules, duration, gateway, failure email | `GAP` | Fit the plan or capacity (rule 7) |
| Division without `DIVIDE` | `/` with a measure below it | `DRIFT` | `DIVIDE` (rule 9) |
| Model only in a `.pbix` | No `.pbip` folder in git | `DRIFT` | Save as a project (rule 11) |

## Why

### The star, and work at the source

- **The reason:** Microsoft's guidance assumes a star, and one-way filters stay predictable. Work
  the source does, the refresh doesn't. **Cost:** a view.
- **When to choose differently:** a small model from files, where nothing folds.

### Checking folding where you are

- **The reason:** steps may be reordered, so a rule about "the first step" misleads.
  **Cost:** a trace.

### Privacy levels kept on

- **The reason:** the firewall stops one source's data reaching another while folding; ignoring
  it can leak data. **Cost:** some buffering, and queries split by source.

### Measures, `VAR` and `DIVIDE`

- **The reason:** measures follow the report's filters and take no storage. `VAR` evaluates once;
  `DIVIDE` returns blank, which visuals hide.
- **When to choose differently:** a column you slice by, ideally computed in the source.

### Saying which time intelligence

- **The reason:** classic functions fail on gaps; calendar-based ones handle fiscal and week
  calendars but are a preview, which can change. **Cost:** a date table, and a preview switch in
  each Desktop.

## Facts

Versions, dates and defaults, each named elsewhere in this module by its ID.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `pq-fold-sources` | Files don't fold; steps reorder; View Native Query | [Folding](https://learn.microsoft.com/en-us/power-query/query-folding-basics) | "CSV and Excel files, don't support query folding" and "might reorder query steps" and "use View Native Query or View data source query" | 2026-12-03 | 2027-06-03 |
| `pq-fold-state` | Indicators aren't sequential; Learn still says Online only | [Indicators](https://learn.microsoft.com/en-us/power-query/step-folding-indicators) | "The diagnostic state isn't sequential." and "available only for Power Query Online" | 2026-12-03 | 2027-06-03 |
| `pq-fold-desktop` | Desktop's new editor, a preview, shows them | [September 2026](https://community.fabric.microsoft.com/blog/fbc_pbiupdatesblog/power-bi-september-2026-feature-summary/5325831) | "Step folding indicators mark each step as folding or not" | 2026-12-24 | 2027-03-24 |
| `pq-guidance` | DirectQuery must fold; native SQL can write | [Guidance](https://learn.microsoft.com/en-us/power-bi/guidance/power-query-folding) | "must achieve query folding" and "can potentially do more than retrieve data" | 2026-12-03 | 2027-06-03 |
| `pbi-incremental-native` | No native SQL for incremental refresh | [Guidance](https://learn.microsoft.com/en-us/power-bi/guidance/power-query-folding) | "Incremental refresh can't use a native SQL query." | 2026-12-03 | 2027-06-03 |
| `pq-native-fold` | `EnableFolding` keeps later steps folding | [Native queries](https://learn.microsoft.com/en-us/power-query/native-query-folding) | "EnableFolding record field set to true" | 2026-12-03 | 2027-06-03 |
| `pq-privacy` | Private never folds; Fast Combine not in models; no Mac | [Privacy](https://learn.microsoft.com/en-us/power-query/privacy-levels) | "including other private data sources" and "doesn't work for semantic models" and "Excel on the Mac doesn't currently support privacy levels." | 2026-12-03 | 2027-06-03 |
| `pq-firewall` | Sources or references, not both; relaxed in places | [Firewall](https://learn.microsoft.com/en-us/power-query/data-privacy-firewall) | "or reference other partitions, but not both" and "now relaxed in certain products" | 2026-12-03 | 2027-06-03 |
| `pbi-refresh` | Refresh limits | [Refresh](https://learn.microsoft.com/en-us/power-bi/connect-data/refresh-data) | "eight scheduled daily semantic model refreshes" and "up to 48 refreshes per day" and "less than two hours on shared capacity" and "the maximum refresh duration is five hours" and "considers the semantic model inactive" and "a gateway is required" and "when the source column or table is renamed" | 2026-12-03 | 2027-06-03 |
| `pbi-incremental` | The range must fold; native SQL shown | [Incremental](https://learn.microsoft.com/en-us/power-bi/connect-data/incremental-refresh-overview) | "query folding combines the initial query step" and "we use a nonfolding NativeQuery" and "use the Power Query Diagnostics feature" | 2026-12-03 | 2027-06-03 |
| `dax-calc-options` | Measures aren't stored; columns grow the model | [Calculations](https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-calculations-options) | "aren't precalculated or stored on disk" and "they increase the size of the model" | 2026-12-03 | 2027-06-03 |
| `dax-calc-groups` | Calculation groups skip implicit measures | [Groups](https://learn.microsoft.com/en-us/power-bi/transform-model/calculation-groups) | "calculation items don't apply to implicit measures" | 2026-12-03 | 2027-06-03 |
| `dax-calculate` | Context transition | [CALCULATE](https://learn.microsoft.com/en-us/dax/calculate-function-dax) | "It transitions row context to filter context." and "context transition is automatic" | 2026-12-03 | 2027-06-03 |
| `dax-variables` | Variables sit outside `RETURN`'s filters | [Variables](https://learn.microsoft.com/en-us/dax/best-practices/dax-variables) | "evaluated outside the filters your RETURN expression applies" | 2026-12-03 | 2027-06-03 |
| `dax-divide` | `DIVIDE` where the denominator can be zero | [DIVIDE](https://learn.microsoft.com/en-us/dax/best-practices/dax-divide-function-operator) | "whenever the denominator is an expression that could return zero or BLANK" | 2026-12-03 | 2027-06-03 |
| `dax-auto-date` | Turn auto date/time off where unused | [Auto date/time](https://learn.microsoft.com/en-us/power-bi/guidance/auto-date-time) | "disable the global Auto date/time option" | 2026-12-03 | 2027-06-03 |
| `dax-time` | Calendar-based recommended, a preview; classic fails on gaps | [Time intelligence](https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-time-intelligence) | "We recommend using calendar-based time intelligence (preview)" and "If there are any missing dates between the first and last dates" | 2026-12-03 | 2027-03-03 |
| `dax-udf` | DAX UDFs GA from June 2026 | [UDFs](https://learn.microsoft.com/en-us/dax/best-practices/dax-user-defined-functions) | "generally available in Power BI Desktop and Power BI Service as of the June 2026 release" | 2026-12-03 | 2027-06-03 |
| `dax-bidi` | Minimize two-way relationships; use `CROSSFILTER` | [Bi-directional](https://learn.microsoft.com/en-us/power-bi/guidance/relationships-bidirectional-filtering) | "minimize the use of bi-directional relationships" and "by using the CROSSFILTER DAX function instead" | 2026-12-03 | 2027-06-03 |
| `pbi-pbip` | A project saves the model as text files | [Projects](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview) | "saved as individual plain text files" | 2026-12-03 | 2027-06-03 |
| `pbi-desktop-version` | Desktop 2.161.851.0, 2026-12-17 | [Download](https://www.microsoft.com/en-us/download/details.aspx?id=58494) | "Version: 2.161.851.0" and "Date Published: 12/17/2026" | 2026-12-24 | 2027-03-24 |
| `pbi-copilot` | Standalone Copilot ends 2027-01-31; app-scoped removed in 2027-01 | [November 2026](https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-latest-update) | "planned to end by the end of January 2027" and "scheduled for removal in January 2027" | 2026-12-03 | 2027-03-03 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| Microsoft Learn: Power Query, Power BI and DAX | Folding, privacy, refresh, modeling, DAX | Not confirmed: brief quotes, our own words |
| Microsoft Download Center | Power BI Desktop's version | Microsoft Terms of Use: brief quotes |
| Research R16 and R16c | Leads, each checked again at its source | Our own |
