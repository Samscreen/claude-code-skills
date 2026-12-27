# Verification: R64 how many people a web tool can serve at once (2026-12-27)

The owner ran the prompt on claude.ai and attached the report on 2026-12-27. The report below is unedited.

Checked 2026-12-27 for the module `load-testing`. Of 27 claims, 19 were verified, 3 were
contradicted in whole or part, 4 couldn't be verified and aren't used, and 1 was already in another
module. 9 more rows are gaps in the report that a source or a run filled. "Our run" is one shared
4-core Linux server (x86-64) with other work going on beside it, Python 3.13.18, FastAPI 0.169.0,
Uvicorn 0.58.0 and k6 2.4.0, each run about 30 seconds or less, with the load sent from the same
computer. Nothing was run on Windows. Each quote the module uses was opened again.

| Claim | Result | Source opened |
|---|---|---|
| F1, F2: k6 2.4.0 and 1.8.3, 12 and 13 November 2026 | verified: both dates carry the year | proxy.golang.org |
| F3: InfluxDB and Prometheus remote-write outputs go in k6 v3 | verified; not used | k6 2.4.0 release notes |
| F5: what early and late dropped iterations mean (secondary in the report) | verified at the primary source | k6 docs, dropped iterations |
| F6: a crossed threshold exits 99 (secondary in the report) | verified: the docs say nonzero, and ours was 99 | k6 docs, thresholds; our run |
| Section 5: `winget install k6 --source winget` (not verified in the report) | verified in k6's docs; not run | k6 docs, install |
| Section 4.3: set a higher `maxVUs` | contradicted: k6 says to avoid it in most cases, since adding users mid-run can overload the sender and skew results | k6 docs, VU allocation |
| B3: a closed loop hides the worst waits | verified, and measured: the same 3-second freeze gave a 99th percentile of 0.01 s closed and 2.78 s open | k6 docs; wrk2 README; our run |
| Summary 1: open executors are the right default, closed only for a fixed pool of screens | contradicted in part: a study of ten real sites found open right for six, closed for two and neither for two. About 10 requests a visit or more behaves as closed, which describes staff in a tool all day. The module uses open to find the limit, then closed as a rehearsal | Schroeder, Wierman and Harchol-Balter, NSDI 2006 |
| Summary 2: open tools can omit too | verified, and measured: with 5 virtual users k6 sent 176 of 201, and its 95th percentile read 0.01 s against 1.97 s | k6 docs; our run |
| F20: wrk2 is accurate to about 1 ms | verified; not used | wrk2 README |
| F7: Locust is closed by design (secondary in the report) | verified in effect: a wait time caps the rate and starts no users to reach it. Its docs now also have a `poisson` wait | Locust docs |
| F8: Locust's `--processes` isn't on Windows (secondary in the report) | verified at the primary source | Locust docs, distributed load |
| F9: Locust 2.48.0, 2 December 2026 (secondary in the report) | verified; not used | PyPI |
| F15: NBomber isn't free at work | verified | NBomber license page |
| B5: response time climbs past 70 to 80% busy | contradicted as a rule: the report is right that no fixed figure holds. The arXiv paper's abstract was opened, not its "myth" quote, so neither is used | arXiv 1106.2380, abstract |
| F22 to F25: WAL has one writer, one computer, slow checkpoints, long reads | verified; one writer is used | SQLite, WAL |
| B6: WAL can still return `SQLITE_BUSY` | verified: SQLite lists the cases. A second writer waiting is the commoner one | SQLite, WAL, section 9 |
| F27, F28 and B7: Gunicorn's 4 to 12 workers, from 2 × cores + 1 | verified | Gunicorn docs, design |
| F31, F32: Uvicorn's `--workers` works on Windows; `uvicorn.workers` is deprecated | verified | Uvicorn docs, deployment |
| F36 to F38, B8: PostgreSQL's pool formula, and no study on SSDs | verified; the page adds that hyperthreads don't count, and that version 9.2 may need another figure | PostgreSQL wiki |
| F40 to F42: SQL Server 2025 Express's limits | already in the module `reporting-copy`; not repeated | not opened again |
| F44, F45: Kestrel's connection limits are off by default | verified for the default; not used | Microsoft Learn, Kestrel options |
| F53: AWS on jitter | verified; the page goes further than the report, to every timer and periodic job, and moved to builder.aws.com | AWS Builders' Library |
| F10 to F14, F16 to F19, F21: Gatling, JMeter, Artillery, oha, Vegeta and Playwright versions and prices | unverifiable here: not opened, not used | none |
| B1: fifty people make fewer than five requests a second | unverifiable: no published figures. The module gives the sum, and says so | none |
| B2: the limit is almost always the database or one slow call | unverifiable: no study. The module doesn't state it as a finding | none |
| "What to fix first, by size" table | unverifiable: the report's own opinion; not used | none |
| "Not found": how long to run each kind of test | found while checking: 5 to 60 minutes at average load, hours for a soak | k6 docs, test types |
| "Not found": the sender's own limits | found while checking: keep 20% of the processor idle; the module says to use a second PC | k6 docs, large tests |
| "Not found": FastAPI's `def` against `async def` | found while checking: `def` runs in a pool of 40 threads. A 0.1 s sleep held 9 a second in `async def` and not 15; `def` held 300 and not 450 | Starlette docs; FastAPI docs; our run |
| Missing: k6's percentiles and limits cover the whole run | found while checking: a ramp against a server with a limit of 40 stopped at 60, and left 73 waiting requests out of its figures. One rate a run stopped after 6 seconds at 60 | our run |
| Missing: whether the script finds a known limit | found while checking: a limit of 40 a second by design; the module's script stopped at 40 in three runs and at 60 in two, where it answered 39.2 and 39.4 | our run |
| Missing: what a small page can take | found while checking: 50 rows from SQLite through FastAPI, one process: 200 a second held. From 250 to 500, results differed between runs, from 157 to 500 answered | our run |
| Missing: does the license matter for running k6 | found while checking: the AGPL needs no acceptance to run a program | k6 `LICENSE.md` |
| Missing: load tests and cloud hosts | found while checking: Microsoft allows load on your own Azure app, and AWS bans volumetric attack tests; the module says to read the host's rules | Microsoft and AWS testing policies |
| Missing: testing until it breaks, then watching it recover | found while checking | Google SRE book, cascading failures |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R64 · FORM: research-result v1
Save as: R64-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R64 — How many people a web tool can serve at once (module: `load-testing`)

For a 5-to-100-person in-house tool, the web framework is rarely what runs out first: the database's write path or connection count, a blocking call, or synchronised clients such as wall screens and the sign-in rush usually give way first. Only an open-model (arrival-rate) load test run from a second machine will show you which one, and the percentiles it reports are honest only if the test keeps sending requests on schedule while the server stalls.

**TL;DR**
- Turn people into requests per second with arithmetic and your own logs (Little's law, page views × requests per page ÷ think time). Average load for 50 people is usually a handful of dynamic requests a second, but synchronised peaks (sign-in at 08:00, wall screens refreshing on the minute) can be ten times that. No published traffic figures for small in-house tools were found.
- Use k6 (AGPL-3.0, v2.4.0, 12 Nov 2026) with `constant-arrival-rate` or `ramping-arrival-rate`, and watch `dropped_iterations`. Default VU loops are closed-model and hide stalls. NBomber is not free for company use. Locust is closed by design.
- Corrections that matter most: there is no universal "70–80% busy" knee (contested). SQLite WAL means one writer at a time, needs all processes on one host and still returns `SQLITE_BUSY`. Gunicorn's own starting point is (2 × cores) + 1 even for sync workers. SQL Server 2025 Express allows 50 GB per database, not 10 GB. `uvicorn.workers` is deprecated.

**How to read sources in this report.** "Opened" means the quote was copied from the page as fetched on 27 December 2026. "Snippet" means it came from the search engine's extract of that exact URL; under Rule 10 that is not a verified source, so every snippet is listed again in section 9 for the receiving session to open. "Secondary" marks non-primary sources (Rule 1).

---

## 1. Summary

1. **Load model first.** Closed-model tests (each virtual user waits for its answer) under-report latency during stalls. That error is coordinated omission. Use arrival-rate (open) executors: k6 `constant-arrival-rate`/`ramping-arrival-rate`, Gatling `injectOpen`, Artillery `arrivalRate`,\[1\]\[2\] wrk2 `-R`, Vegeta `-rate`.\[3\]\[4\]
2. **Open-model tools can still omit.** k6 skips iterations when it runs out of pre-allocated VUs and counts them in `dropped_iterations` rather than as slow responses. Put a threshold on that metric.\[5\]\[6\]
3. **Pick k6 for one developer on both Windows 11 and Linux.** It is a single Go binary with JavaScript/TypeScript scripts, AGPL-3.0, and free for work use. Current release is v2.4.0 (12 Nov 2026); the 1.x line is still patched (v1.8.3, 13 Nov 2026).\[7\]\[8\]
4. **k6 v3 will remove the built-in InfluxDB and Prometheus remote-write outputs** (deprecated in v2.4.0). Move to the `opentelemetry` output now.\[7\]
5. **NBomber (.NET) is not free for organisational use.** Company use, including CI, needs a Business licence.\[9\]\[10\]
6. **Locust is closed by design** and `--processes` does not work on Windows. Fine for Python scenario tests, poor for tail-latency truth.\[8\]
7. **JMeter's current download is still 5.6.3**, with open dependency-CVE reports; 6.0 (Java 17+) is unreleased. Treat it as legacy for new work.\[11\]\[12\]\[13\]
8. **Run the load generator on a different machine from the server, and record the server's USE metrics (utilization, saturation, errors) alongside the test.** Otherwise you cannot tell which side ran out.\[14\]\[15\]
9. **There is no universal utilisation knee.** In the simplest M/M/1 model, mean response time is service time ÷ (1 − utilisation), which is 5× at 80%. Real systems differ, and peer-reviewed work places the knee by service time, not at a fixed percentage.\[16\]\[17\]\[18\] Find the knee with a step test.
10. **SQLite WAL gives many readers and exactly one writer at a time.** It does not work over a network filesystem. A checkpoint makes an occasional COMMIT much slower, and long reads stall checkpoints.\[19\]\[20\]
11. **Keep database pools small.** The PostgreSQL wiki's starting point is about (cores × 2) + effective spindles of *active* connections. Its example: the same 10,000 transactions finish faster 5–20 at a time than 500 at a time.\[21\]
12. **Gunicorn's docs: 4–12 workers handle heavy traffic; start at (2 × cores) + 1.**\[22\] Uvicorn's `--workers` uses spawn and works on Windows. `uvicorn.workers` is deprecated in favour of the `uvicorn-worker` package.\[23\]
13. **Kestrel's `MaxConcurrentConnections` and `MaxConcurrentUpgradedConnections` default to unlimited.** Rejections never reach your middleware, so polite refusal must be done in the app or the proxy.\[24\]
14. **SQL Server 2025 Express:** lesser of 1 socket or 4 cores, 1,410 MB buffer pool, 50 GB per database.\[24\]\[25\]\[26\] On a small tool, the 4-core and 1.4 GB memory caps bite long before the size cap.\[27\]
15. **Support dates inside 12 months:** Node.js 22 reaches end of life on 30 Apr 2027.\[28\] PostgreSQL 15's final release is 11 Nov 2027, per postgresql.org's Versioning Policy page. k6 v3 is expected around mid-2027 under k6's one-major-a-year policy (secondary; date not announced).

---

## 2. Corrections

| # | Belief | Verdict | Correct fact and source |
|---|---|---|---|
| B1 | Fifty people make fewer than five requests a second, which one ordinary PC serves easily. | **Partly wrong / unsourced** | Plausible for the *average* dynamic rate, not for peaks or once assets and polling count. Use Little's law (F55). Our arithmetic: 50 people loading a page every 30 s at 1 dynamic + 9 static requests ≈ 17 req/s total, 1.7 dynamic; all 50 signing in within 10 s ≈ 50 req/s for those seconds. Published small-tool figures: not found. "One PC serves it easily": unverified per app; measure. |
| B2 | The limit of a small tool is almost always the database or one slow call, not the framework. | **Unconfirmed (no primary source)** | No source measured this across small tools. Indirect support: the PostgreSQL wiki's connection "knee" (F36) and SQLite's single writer (F22). Keep as an unsourced heuristic. |
| B3 | A test that sends the next request only after the last one answers hides the worst delays (coordinated omission). | **Confirmed, with a correction** | Origin: wrk2 README (Gil Tene, snippet). Correction: open-model tools reintroduce the omission when they run out of VUs; k6 then counts `dropped_iterations` instead of slow samples (F5). wrk2's own latency is accurate only to about ±1 ms (F20).\[5\]\[29\] |
| B4 | Averages hide what people feel; p95, p99 and the slowest page matter. | **Confirmed, with a caveat** | Percentiles from a closed-model test are themselves biased (B3), and Locust labels its console percentiles as approximated (secondary). Report p50/p95/p99/max per endpoint from an open-model run.\[8\] |
| B5 | Response time climbs steeply once a resource passes about 70–80% busy. | **Contested / over-simplified** | M/M/1 gives W = S/(1−ρ), 5× service time at 80% (secondary teaching sources). González-Horta et al. (arXiv 1106.2380, F54) write that "the traditional 70-90% for the optimal utilization range is a myth, because it depends on the service capacity". They place the knee at "U = 0.5, only if S = 1/4" and cite Millsap (Communications of the ACM 53(10), 2010) for the 50% figure. Their model has not been tested in real applications or simulations. Correct to: latency rises non-linearly; where the knee sits depends on variability and service time; find it with a step test. |
| B6 | SQLite in WAL mode serves many readers and one writer at a time, which is enough for most in-house tools. | **Confirmed, with four corrections** | One writer at a time (F22). (1) Same host only; no network filesystem or SMB share (F23). (2) A checkpoint makes an occasional COMMIT much slower (F24). (3) Long reads block checkpoints, so the WAL grows and reads slow (F25). (4) WAL can still return `SQLITE_BUSY` (sqlite.org §9, opened).\[19\] "Enough for most" is unsourced.\[19\]\[30\] |
| B7 | More workers than cores helps only when they wait on something else. | **Mostly right, but the docs differ** | Gunicorn (F27, F28) starts at (2 × cores) + 1 even for sync workers and warns that too many cut throughput.\[22\] Granian (snippet): match workers to cores.\[31\] Async workers already overlap waits inside one process.\[22\]\[32\] |
| B8 | Connection pools set too large slow a database down. | **Confirmed** | PostgreSQL wiki (F36, F37): throughput falls past saturation. The formula was never analysed for SSDs (F38).\[21\] |
| B9 | A load test run from the same PC as the server measures both. | **Confirmed in principle; no primary quote found** | Locust ties generator capacity to one core per Python process (F8, secondary). A primary source stating the same-PC rule was not found.\[8\] |
| B10 | Pages left open that all refresh on the minute cause a spike, and a random delay fixes it. | **Confirmed in principle; fix is incomplete** | AWS: jitter spreads retries in time (F53). The Google SRE workbook names a "thundering herd" of synchronised clients (snippet).\[33\] Also cache the shared result for the polling interval, or push one update (SSE) instead of N polls.\[34\] |
| B11 | Testing against the live system is acceptable only out of hours, read-only and with the owner's word. | **Not found as a standard; strengthen it** | No primary standard found. Add written approval, a hard rate cap, a kill switch, a named contact, and preferably a copy or sandbox. "Read-only" is not harmless against an ERP: reads take locks and pool slots. |

---

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| F1 | k6 latest release | v2.4.0 | https://github.com/grafana/k6/releases | "k6 `v2.4.0` is here 🎉!" | 12 Nov (page shows no year; 2026 by sequence), opened 27 Dec 2026 |
| F2 | k6 1.x maintenance release | v1.8.3 | https://github.com/grafana/k6/releases | "k6 `v1.8.3` is here! This patch release includes:" | 13 Nov 2026, opened\[7\] |
| F3 | k6 deprecation | InfluxDB and Prometheus remote-write outputs removed in v3 | https://github.com/grafana/k6/releases | "The built-in `influxdb` and `experimental-prometheus-rw` metrics outputs are deprecated and planned for removal in k6 v3." | 12 Nov 2026, opened\[7\] |
| F4 | k6 support policy (secondary) | one major a year; previous major gets security fixes | https://revisit.tech/blog/load-testing-in-2026-revisit-grafana-k6-locust-and-gatling-before-you-run-another-performance-test/ | "k6’s policy is one major a year and a minor about every six weeks, with the previous major getting only critical and security patches" | 15 Oct 2026, opened\[8\] |
| F5 | k6 dropped iterations (secondary) | meaning of drops | same as F4 | "The docs say drops early in a test usually mean too few VUs were allocated, and drops later usually mean the system is degrading." | 15 Oct 2026, opened\[8\] |
| F6 | k6 threshold exit code (secondary, author's drill) | 99 | same as F4 | "If any threshold fails, k6 exits non-zero (exit code 99 in the drill)." | 15 Oct 2026, opened\[8\] |
| F7 | Locust model (secondary) | closed | same as F4 | "Locust users are closed by design." | 15 Oct 2026, opened\[8\] |
| F8 | Locust on Windows (secondary) | `--processes` unsupported | same as F4 | "Because Python uses one core per process, the docs advise one worker per core; `--processes` forks them for you (not on Windows)." | 15 Oct 2026, opened\[8\] |
| F9 | Locust latest stable | 2.48.0 | https://depdelta.com/pypi/locust (secondary) | "The latest stable release is 2.48.0, from Dec 2, 2026" | snippet, read 27 Dec 2026\[35\] |
| F10 | Gatling latest | 3.16.0 | https://github.com/gatling/gatling/releases | "Release 3.16.0" | 29 Sep 2026, snippet (subagent)\[36\] |
| F11 | Gatling runtime (secondary) | JVM 11–25 | same as F4 | "Gatling runs on the JVM (64-bit OpenJDK LTS 11 to 25 per the install docs)." | 15 Oct 2026, opened\[8\] |
| F12 | Gatling report licence (secondary) | not open source | same as F4 | "The default HTML report module uses Highcharts and Highstock, which Gatling’s licence page says are neither open source nor free for this use" | 15 Oct 2026, opened\[8\] |
| F13 | JMeter current download | 5.6.3, Java 8+ | https://jmeter.apache.org/download_jmeter.cgi | "Apache JMeter 5.6.3 (Requires Java 8+)" | snippet (subagent); release date not found\[11\] |
| F14 | JMeter 5.6.3 CVE report | Log4j CVE-2025-68161 issue | https://github.com/apache/jmeter/issues/6853 | "#6653 Log4j issue CVE-2025-68161 in JMeter 5.6.3" | snippet, 2026\[12\] |
| F15 | NBomber licence | not free for organisations | https://nbomber.com/docs/getting-started/license/ | "NBomber is not free for organizational use." | snippet, read 27 Dec 2026\[9\] |
| F16 | NBomber price (secondary, vendor figure) | Business $1,500/year per company | https://checkops.com/tools/nbomber | "**Business**: $1,500 a year, per company not per seat, for commercial use within an organisation." | snippet, read 27 Dec 2026\[37\] |
| F17 | Artillery licence | MPL-2.0; Azure modules BSL | https://github.com/artilleryio/artillery | "You may use Artillery on Azure for evaluation and proof-of-concept purposes, but commercial and/or production usage requires a commercial license."\[38\] | snippet, read 27 Dec 2026 |
| F18 | oha version (secondary) | v1.16.0 | https://cli.masoko.net/tools/oha/ | "**Version**: v1.16.0 (2026-08-23)"\[39\] | snippet |
| F19 | Vegeta latest | v12.13.0 | https://github.com/tsenart/vegeta/releases | "@github-actions github-actions released this 31 Oct 11:34"\[40\] | 31 Oct 2025, snippet (subagent)\[41\]\[42\] |
| F20 | wrk2 accuracy | ±~1 ms | https://github.com/giltene/wrk2 | "measured latencies are [only] accurate to a +/- ~1 msec granularity, due to OS sleep time behavior." | snippet\[29\] |
| F21 | Playwright latest (secondary date) | v1.66.1 | https://github.com/microsoft/playwright/releases | "Playwright is a framework for Web Testing and Automation." | 18 Dec 2026 per third-party tracker; page opened but list truncated\[43\] |
| F22 | SQLite WAL writers | one at a time | https://www.sqlite.org/wal.html | "However, since there is only one WAL file, there can only be one writer at a time."\[19\] | opened 27 Dec 2026 |
| F23 | SQLite WAL network FS | not supported | https://www.sqlite.org/wal.html | "All processes using a database must be on the same host computer; WAL does not work over a network filesystem."\[19\] | opened |
| F24 | SQLite checkpoint stall | occasional slow COMMIT | https://www.sqlite.org/wal.html | "This has the effect of causing most COMMIT operations to be very fast but an occasional COMMIT (those that trigger a checkpoint) to be much slower."\[19\] | opened |
| F25 | SQLite long reads | block checkpoint | https://www.sqlite.org/wal.html | "Thus a long-running read transaction can prevent a checkpointer from making progress."\[19\] | opened |
| F26 | SQLite latest | 3.55.0 | https://ftp.sqlite.org/news.html | "This is a patch release, mostly." | 2026-12-07, snippet (subagent)\[44\]\[45\] |
| F27 | Gunicorn workers | 4–12 workers | https://gunicorn.org/design/ | "Gunicorn typically needs only 4–12 workers to handle heavy traffic."\[22\] | opened\[22\] |
| F28 | Gunicorn over-scaling | reduces throughput | https://gunicorn.org/design/ | "Too many workers waste resources and can reduce throughput."\[22\] | opened\[22\] |
| F29 | Gunicorn sync workers | no indefinite blocking | https://gunicorn.org/design/ | "Synchronous workers assume your app is CPU or network bound and avoids indefinite blocking operations."\[22\] | opened |
| F30 | Gunicorn version (secondary) | 27.0.1 | https://en.wikipedia.org/wiki/Gunicorn | "Stable release: 27.0.1 / 12 November 2026"\[46\] | snippet |
| F31 | Uvicorn on Windows | spawn-based workers | https://uvicorn.dev/deployment/ | "Unlike gunicorn, uvicorn does not use pre-fork, but uses spawn, which allows uvicorn's multiprocess manager to still work well on Windows."\[23\] | snippet |
| F32 | Uvicorn deprecation | `uvicorn.workers` | https://uvicorn.dev/deployment/ | "The uvicorn.workers module is deprecated and will be removed in a future release."\[23\] | snippet |
| F33 | Uvicorn latest | 0.58.0 (date not found) | https://github.com/Kludex/uvicorn/releases | "uvicorn 0.58.0 updates --http auto and --loop auto to prefer zttp and zuvloop whenever they are installed in your environment" | snippet (subagent)\[47\] |
| F34 | Granian backpressure | limits connections | https://github.com/emmett-framework/granian (README via raw.githubusercontent.com) | "since backpressure interacts with the accept loop, it will limit connections, not the single requests."\[48\] | snippet |
| F35 | Granian latest | 2.8.10 | https://github.com/emmett-framework/granian/releases | "Add a 500ms delay on EMFILE/ENFILE accept errors in listeners" (2.8.8 notes) | 03 Dec 2026, snippet (subagent)\[49\] |
| F36 | PostgreSQL pool size | ≈ (cores × 2) + spindles | https://wiki.postgresql.org/wiki/Number_Of_Database_Connections | "A formula which has held up pretty well across a lot of benchmarks for years is that for optimal throughput the number of active connections should be somewhere near ((core_count * 2) + effective_spindle_count)."\[21\] | opened |
| F37 | PostgreSQL batching | fewer at once is faster | same as F36 | "Pg will usually complete the same 10,000 transactions faster by doing them 5, 10 or 20 at a time than by doing them 500 at a time."\[21\] | opened |
| F38 | PostgreSQL formula and SSDs | unanalysed | same as F36 | "There hasn't been any analysis so far regarding how well the formula works with SSDs."\[21\] | opened |
| F40 | SQL Server 2025 Express compute | lesser of 1 socket or 4 cores | https://learn.microsoft.com/sql/sql-server/editions-and-components-of-sql-server-2025 | "Limited to lesser of 1 socket or 4 cores"\[24\] | opened via Microsoft Learn tool\[25\] |
| F41 | SQL Server 2025 Express memory | 1,410 MB buffer pool | same as F40 | "Maximum memory for buffer pool per instance of SQL Server Database Engine … 1,410 MB"\[24\] | opened\[50\] |
| F42 | SQL Server 2025 Express size | 50 GB | same as F40 | "Maximum relational database size | 524 PB | 524 PB | 50 GB"\[24\] | opened\[51\] |
| F43 | SQL Server 2025 release (secondary) | 18 Nov 2025 | https://en.wikipedia.org/wiki/Microsoft_SQL_Server | "The current version is Microsoft SQL Server 2025, released November 18, 2025." | snippet\[52\] |
| F44 | Kestrel connection limits | unlimited by default | https://learn.microsoft.com/aspnet/core/fundamentals/servers/kestrel/options | "Both connection limits default to `null` (unlimited)."\[24\] | opened via Microsoft Learn tool |
| F45 | Kestrel rejections | bypass app | https://learn.microsoft.com/aspnet/core/fundamentals/servers/kestrel/security-considerations | "The request **never reaches application middleware or endpoints**"\[24\] | opened |
| F46 | Kestrel metrics | active/rejected connections | same as F45 | "Use Kestrel's built-in metrics (`kestrel.active_connections`, `kestrel.rejected_connections`, etc.) to detect anomalous traffic patterns and capacity issues."\[24\] | opened |
| F48 | Node.js lines (secondary) | 26 LTS since 28 Oct 2026, EOL 30 Apr 2029; 24 EOL 30 Apr 2028; 22 EOL 30 Apr 2027 | https://www.osseva.io/eol/nodejs | "Node 22 EOL is 30 April 2027, Node.js 24 ends on 30 April 2028 and Node.js 26, an LTS line since 28 October 2026, on 30 April 2029."\[28\] | snippet, read 21 Dec 2026 by source |
| F50 | nginx stable | 1.30.9 | https://nginx.org/2026.html | "2026-12-09 · nginx-1.30.9 stable and nginx-1.31.11 mainline versions have been released" | snippet (subagent)\[53\] |
| F51 | Google SRE: retries | amplify load | https://sre.google/sre-book/service-best-practices/ | "Retries can amplify low error rates into higher levels of traffic, leading to cascading failures"\[54\] | snippet |
| F52 | Google SRE: load shedding | definition | https://sre.google/sre-book/addressing-cascading-failures/ | "*Load shedding* drops some proportion of load by dropping traffic as the server approaches overload conditions."\[55\] | snippet |
| F53 | AWS jitter | spreads retries | https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/ | "Jitter adds some amount of randomness to the backoff to spread the retries around in time." | snippet; Chinese edition opened by subagent\[34\] |
| F54 | Knee location (peer-reviewed preprint) | depends on service time | https://arxiv.org/pdf/1106.2380 | "we claim that the knee location is dependent on the average service time for each arrival (S)."\[18\] | 2011, snippet |
| F55 | Little's law (secondary) | L = λW | same as F4 | "Little’s law says concurrency equals arrival rate multiplied by time in the system." | opened\[8\] |

(F39, F47, F49 dropped: no usable quote copied; content kept in the text.)

---

## 4. Findings

### 4.1 How much load is real

**Method.** Convert people to arrival rate, never to "concurrent users". Little's law says concurrency equals arrival rate multiplied by time in the system (F55). Concurrency *rises* when the server slows, so a test that holds concurrency fixed cannot show the slowdown.\[8\]

**From logs (preferred).** Count requests per second from the access log at the busiest minute, not the busiest hour. Split the count into dynamic requests (hit the app and database), static assets (should be cached) and polling (wall screens, SSE reconnects). Peak-minute rate ÷ average rate is your burst factor. You need *per-second* timestamps to see the 08:00:00 spike; per-minute aggregates hide it.

**By estimate (when no logs exist).** Our arithmetic, not a published figure:

| Source of load | Formula | Example (50 users) |
|---|---|---|
| Interactive use | users × requests per page ÷ seconds between page views | 50 × 1 dynamic ÷ 30 s ≈ 1.7 req/s dynamic; ×10 with uncached assets ≈ 17 req/s |
| Wall screens | screens × calls per refresh ÷ refresh interval | 5 screens × 3 calls ÷ 5 s = 3 req/s, all arriving in the same instant if unjittered |
| Sign-in rush | users ÷ rush window | 50 sign-ins in 10 s = 5 sign-ins/s plus first page loads (≈50 req/s with assets) |
| Background | jobs, health checks | count from config |

**What small in-house tools actually see: not found.** No published, sourced measurements of request rates for 5–100-user internal tools were found. Any figure you see (including B1's "fewer than five a second") is an estimate. Treat B1 as a planning default to be replaced by your own peak-minute log count.

**Interpretation.** Average load for these tools is tiny. The risk is *synchronisation*: everyone starting at the same moment, screens polling on the same tick, retries after a blip. Those turn 2 req/s into 50 req/s for a few seconds, and that is when the database writer queue, the connection pool or a blocking call shows.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Read access logs for per-second peaks | IIS logs or app logs; PowerShell `Import-Csv`/`Group-Object` | `awk`/`cut` on nginx/app logs | Full access | Logs may hold personal data. Check company data rules before copying them off the server |
| Estimate with arithmetic | the same on both | the same on both | the same on both | the same on both |
| Published small-tool traffic figures | not found | not found | — | — |

### 4.2 Tools compared today

Versions, dates and install commands are in section 5.

| Tool | Licence | Scripts in | Load model |
|---|---|---|---|
| **k6** | AGPL-3.0 | JS/TS | Both; open via arrival-rate executors\[8\] |
| **Locust** | MIT | Python | Closed by design; approximate open with pacing\[8\] |
| **Gatling** | Apache-2.0 core; report module under Gatling-Highcharts licence | Java/Kotlin/Scala/JS/TS | Both (`injectOpen`/`injectClosed`)\[8\] |
| **JMeter** | Apache-2.0 | GUI/XML, Groovy | Closed by default; Open Model Thread Group (5.5+, reported experimental)\[6\] |
| **NBomber** | Proprietary; free personal/academic only | C#/F# | not found\[56\] |
| **Artillery** | MPL-2.0 (Azure modules BSL) | YAML + JS/TS | Open (arrival phases)\[38\]\[57\] |
| **oha** | MIT | CLI flags | Rate-limited QPS option; CO correction not found\[58\] |
| **wrk2** | Apache-2.0 (secondary) | Lua | Open, CO-corrected\[29\]\[59\] |
| **Vegeta** | MIT; about 14 months without a release | CLI/Go lib | Open (constant rate)\[41\]\[60\] |
| **Browser-driven** (Playwright; k6 browser; Artillery Playwright engine) | Apache-2.0 (Playwright; not verified) | JS/TS/Python/.NET | Each browser is heavy; use few |

**Pick for one developer: k6.** Reasons: one binary on both systems, open model built in, thresholds that fail CI, TypeScript without a build step, and free for work use under AGPL-3.0 when run internally.\[8\] Secondary: Artillery if you live in Node.js and want YAML arrival phases.\[2\] oha or Vegeta for a 30-second smoke check of one endpoint. Avoid NBomber at work without a licence. Use Locust only if your team must script in Python and you accept a closed model.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| k6 install | `winget install k6 --source winget` (ID not re-verified), or the zip from GitHub releases | Distro package from Grafana's repo, or the static binary. Bazzite/immutable: static binary in `~/bin`, `brew`, or a Podman container | Admin not needed for the zip | winget or unsigned binaries may be blocked by AppLocker/WDAC; ask IT or use a container. AGPL is fine for internal use |
| Locust | `pip install locust` in a venv; no `--processes` | Same; `--processes` works | Free (MIT) | Free (MIT)\[8\] |
| Gatling | Needs a JDK | Needs a JDK | Free core | Real-time dashboards and load sharding are Enterprise (paid) features (secondary)\[8\] |
| NBomber | .NET | .NET | Free | **Licence required**\[9\] |
| wrk2 | WSL2 only (WSL2 runs on Home; not re-verified) | Build with `make` | — | WSL may be disabled by policy |

### 4.3 Running a test that tells the truth

1. **Open model by default.** Use k6 `constant-arrival-rate` for a steady test and `ramping-arrival-rate` for steps. Size `preAllocatedVUs` ≈ rate × median iteration time plus headroom, set a higher `maxVUs`, and add a threshold on `dropped_iterations` (F5). Closed models are right only for genuinely closed systems, such as a fixed pool of N wall screens.\[61\]\[62\]
2. **Coordinated omission.** Closed loops stop sending when the server stalls, so the stall is under-sampled (wrk2 README, F20 page). wrk2 corrects by timing from the *intended* send time. k6 counts drops instead.\[5\]\[63\]
3. **Shape of the run.** None of these durations comes from a primary source; they are our recommendation, labelled as such:
   - **Smoke:** 1–2 req/s for 1 minute, to check the script.
   - **Warm-up:** 2–5 minutes at low rate, discarded from results. JIT (.NET, Node), connection pools and the SQLite/PostgreSQL caches need it.
   - **Step:** hold each step 3–5 minutes, for example 5, 10, 20, 40, 80 req/s, and stop when p95 or errors break your target. This finds the knee.
   - **Spike:** jump from base to 10× for 30–60 s, to mimic the sign-in rush.
   - **Soak:** your expected peak for 2–8 hours, to find leaks, WAL growth, connection exhaustion and file-handle creep (wall screens open all day).
   - **How often:** a short regression check on every merge (see 4.6), and a full step plus soak before releases or after schema changes.
4. **Realistic data and sign-in.** Seed a copy of production-sized data, because an empty database lies. Sign in once per virtual user in `setup()` or per iteration, as your real users do. Reuse sessions, and never put real company credentials in scripts.
5. **Where to run it from.** A second machine on the same network as users. Running on the server PC measures both (B9). If you must, pin the generator to separate cores and report that limitation.
6. **What to record on the server meanwhile.** CPU per core, run queue, memory and swap, disk latency and queue, network, open connections and file handles, DB waits and locks, pool in-use and wait counts, worker busy count. See 4.4.
7. **How to state results.** "At X req/s of mix M for Y min, p95 = …, p99 = …, errors = …, and resource R reached …; the knee was between A and B req/s; tested from machine G against server S with data size D." Say what it does *not* show: other mixes, cold caches, other hardware, a network beyond the LAN.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Open-model k6 scripts | the same on both | the same on both | — | — |
| Second machine as generator | any PC on the LAN | any PC on the LAN | easy | Traffic between PCs may trip network security monitoring. Tell IT first |
| Recording server metrics | perfmon / `Get-Counter` | `vmstat`, `iostat`, `ss` | admin usually available | Perf counters may need membership of "Performance Monitor Users" (not verified this run) |

### 4.4 Finding what gives first

**Reading the knee.** Plot throughput and p95 against offered rate from the step test. Below the knee, throughput tracks offered rate and p95 is flat. At the knee, p95 bends up while throughput flattens. Past it, errors or timeouts appear. The resource whose saturation rises at that step is the bottleneck.\[17\] Queueing theory explains the shape, but not where the bend falls (B5, contested).

**Method: Brendan Gregg's USE.** For every resource, check utilisation, saturation and errors.\[64\] Gregg publishes a Linux checklist and a "Rosetta Stone" across systems (brendangregg.com, snippet).\[65\]

**Short order to look in** (our ordering for small stacks):
1. Errors and timeouts in the app log (5xx, `SQLITE_BUSY`, pool timeouts).
2. Database waits, locks and pool wait time.
3. Worker or thread saturation: all workers busy, or the event loop blocked.
4. CPU per core: one core at 100% means single-threaded work (Node.js, one Python worker).
5. Disk latency (SQLite fsync and checkpoints).
6. File handles and sockets (soak tests, SSE).
7. Network.

| Resource | Linux command | Windows 11 equivalent |
|---|---|---|
| CPU per core, run queue | `mpstat -P ALL 1`, `vmstat 1` (column `r`)\[66\] | `Get-Counter '\Processor(*)\% Processor Time','\System\Processor Queue Length' -Continuous` |
| Memory and swap | `free -m`, `vmstat 1` (`si`/`so`)\[66\] | `Get-Counter '\Memory\Available MBytes','\Memory\Pages/sec'` |
| Disk | `iostat -xz 1` (await, aqu-sz)\[15\] | `Get-Counter '\PhysicalDisk(*)\Avg. Disk sec/Transfer','\PhysicalDisk(*)\Current Disk Queue Length'` |
| Sockets / connections | `ss -s`, `ss -tan state established \| wc -l` | `Get-NetTCPConnection -State Established \| Measure-Object` |
| File handles | `ls /proc/<pid>/fd \| wc -l`, `ulimit -n` | `Get-Process -Id <pid> \| Select Handles` |
| .NET runtime | `dotnet-counters monitor -p <pid>` | same |
| Kestrel | metrics `kestrel.active_connections`, `kestrel.rejected_connections` (F46)\[24\] | same |
| PostgreSQL | `SELECT wait_event_type, wait_event, count(*) FROM pg_stat_activity GROUP BY 1,2;` | same |
| SQL Server | `sys.dm_os_wait_stats`, `sys.dm_exec_requests` | same (SQL Server on Linux too) |
| SQLite | count `SQLITE_BUSY` errors; watch `-wal` file size | same |

These commands come from the author's knowledge and were not re-verified against a page this run.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| USE method | applies | applies | — | — |
| `sysstat` tools (`iostat`, `mpstat`) | n/a; use perf counters | install `sysstat`. Immutable distros: layer it or run it in a toolbox container | admin | Server packages controlled by IT |
| `dotnet-counters` | `dotnet tool install -g dotnet-counters` | same | ok | Global tool installs may be blocked |

### 4.5 Limits and settings of common small stacks

**Python: Uvicorn, Gunicorn, Granian.**
- Gunicorn: start at (2 × cores) + 1, typically 4–12 workers, and more can reduce throughput (F27, F28).\[22\] Sync workers assume no indefinite blocking (F29). Gunicorn is pre-fork.\[22\] A native Windows run was not found in the docs this run; use Linux or WSL2. Latest 27.0.1 (secondary).\[46\]
- Uvicorn: `--workers N` uses spawn and works on Windows (F31). `--reload` and `--workers` are mutually exclusive. Under Gunicorn, use the `uvicorn-worker` package, because `uvicorn.workers` is deprecated (F32).\[23\] Latest 0.58.0 (date not found).\[47\]
- Granian: start with workers = CPU cores (snippet).\[31\] `--backpressure` limits *connections* not requests, so behind a keep-alive proxy, set it above the expected kept-alive connection count (F34).\[67\] Latest 2.8.10 (3 Dec 2026, snippet).\[49\]\[68\]
- **Async code that blocks:** one blocking call (sync DB driver, `requests`, `time.sleep`) inside `async def` stalls every request on that worker. Gunicorn's design page lists "long blocking calls (external APIs, slow databases)" as the reason for async workers (opened).\[22\] FastAPI's guidance on `def` versus `async def` was not opened this run ("not found").

**ASP.NET Core: Kestrel and IIS.** Kestrel's connection limits default to unlimited (F44), and upgraded (WebSocket) connections count separately from `MaxConcurrentConnections`. Rejections bypass your middleware (F45). Microsoft's guidance is "Rate limiting must be handled by the application" when Kestrel is the edge (opened).\[24\] IIS limits (queue length, worker processes): not found this run. ASP.NET Core docs are at version 11.0; the release date and support end were not found.

**Node.js on one core.** One Node process runs JavaScript on one thread, so CPU-heavy handlers block every request on that process. Use `node:cluster` or several processes behind a proxy. Release lines (secondary): 26 is Active LTS (EOL 30 Apr 2029), 24 is Maintenance (EOL 30 Apr 2028), 22 reaches EOL 30 Apr 2027 (**flag: inside 12 months**).\[28\]\[69\] Node 27 (April 2027) starts one major release a year (secondary).\[70\]

**SQLite writers.** One writer at a time (F22), same host only (F23), checkpoint stalls (F24), long reads block checkpoints (F25), and `SQLITE_BUSY` is still possible in WAL.\[19\] Settings to verify in the docs: `PRAGMA journal_mode=WAL;`, a busy timeout (`PRAGMA busy_timeout`), short write transactions, and `BEGIN IMMEDIATE` for write transactions. Only the first is quoted from an opened page this run. Latest SQLite 3.55.0 (2026-12-07, snippet).\[44\]

**PostgreSQL.** Size the pool to about (cores × 2) + effective spindles of active connections (F36). Keep `max_connections` a little above the pool so admins can still connect (wiki, opened). The formula was never analysed for SSDs (F38).\[21\] Versions, per the Versioning Policy page on postgresql.org (opened 27 Dec 2026): 19 was first released 19 Nov 2026, and 15's final release is 11 Nov 2027 (**flag: inside 12 months**). Version 14's end of life on 12 Nov 2026 comes from secondary sources.

**SQL Server and Express.** Express 2025 caps: lesser of 1 socket or 4 cores, 1,410 MB buffer pool, 50 GB per database (F40–F42).\[24\] SQL Server 2022 Express allows 10 GB, per Microsoft Learn's 2022 editions page ("Maximum relational database size | 524 PB | 524 PB | 524 PB | 10 GB | 10 GB"). The same page shows SQL Server 2022 Express has no SQL Server Agent ("SQL Server Agent | Yes | Yes | Yes | No | No"); 2025 was not checked. End-of-support for SQL Server 2025: not found.

**Reverse proxies and live-update connections.** nginx 1.30.9 stable (9 Dec 2026, snippet) fixes CVEs, so update.\[53\] Caddy's current version is contested (2.11.7–2.11.9).\[71\]\[72\] Every open wall screen on SSE or WebSockets holds a connection all day: count them against Kestrel's limits, Granian backpressure, proxy worker connections and file-handle limits. SSE proxy buffering belongs to the server-sent-events module. nginx/Caddy/IIS connection-limit docs: not found this run.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Gunicorn | not supported natively (not verified); use WSL2 or Uvicorn `--workers` | yes | — | WSL2 may be disabled |
| Uvicorn `--workers` | yes (spawn) | yes | — | — |
| Granian | the same on both (not verified for Windows) | yes | — | — |
| Kestrel limits | the same on both | the same on both | — | — |
| IIS | Windows only (Pro/Enterprise/Server for full IIS; not verified this run) | n/a; use nginx/Caddy | Home: IIS feature availability not verified | IIS changes usually need IT |
| SQLite WAL | local disk only; no SMB share | local disk only; no NFS | — | Company "home drive" redirection to a network share breaks WAL |
| SQL Server Express 2025 | yes | yes (Linux editions table lists Express)\[24\] | free | free; check company licensing policy |

### 4.6 Coping when the limit comes

**Refuse politely, early.** Google SRE: load shedding drops some proportion of traffic as the server approaches overload (F52), and retries amplify errors into cascading failure (F51).\[54\]\[55\] For a small tool, that means:
- Cap concurrent requests in the app and return **503 with `Retry-After`**, or 429 per client.
- Kestrel's own rejections send a minimal response you cannot customise (F45), so put the cap in middleware.\[24\]

**Time limits.** Set a timeout on every outbound call and DB query that is shorter than the user's patience and shorter than the proxy timeout.\[73\] Otherwise blocked workers pile up.

**Queues.** Move slow writes (reports, exports, ERP pushes) to a background queue with one worker. For SQLite this also serialises writers on purpose.

**Rate limits.** Per user or IP in the app, or in the proxy. In ASP.NET Core, the `Microsoft.AspNetCore.RateLimiting` middleware (Microsoft Learn) provides fixed window, sliding window, token bucket and concurrency limiters. Its counters are per instance: "The effective limit is the configured limit multiplied by the number of instances."

**Caching.** Cache the wall-screen payload for its refresh interval, so N screens cost one query. Add jitter so screens do not poll on the same tick (F53).\[34\]\[74\]

**A second server.** It only helps if the database is not the limit. SQLite cannot be shared across hosts in WAL mode (F23),\[19\] so a second app server means moving to PostgreSQL or SQL Server first.

**What to fix first, by size** (our recommendation, not sourced):

| Users | Likely first limit | Fix first |
|---|---|---|
| 10 | Nothing at steady state; a slow report or blocking call | Timeouts; move the slow job off the request path |
| 50 | Sign-in rush, wall-screen sync, SQLite writer contention | Jitter, cache the screen payload, WAL plus busy timeout, short transactions |
| 200 | DB connections and pool; CPU on one Node or Python process | Right-size the pool; workers ≈ cores; indexes (see the indexes module); consider PostgreSQL |
| 1,000 | Write throughput, open connections (SSE), single-host limits | PostgreSQL/SQL Server Standard, a proxy with connection limits, load shedding, possibly a second app server |

**A check in CI that notices a tool getting slower.** Run a short k6 arrival-rate test against a fixed dataset on a fixed runner, with thresholds such as `http_req_duration: ['p(95)<300']`, `http_req_failed: ['rate<0.01']` and `dropped_iterations: ['count==0']`. k6 exits non-zero on breach (exit 99 in one drill, F6). Locust exits 1 on any failed request (secondary).\[8\] Shared CI runners are noisy, so compare against a stored baseline with a tolerance band rather than a hard absolute. The benchmarking-statistics module covers the statistics.

**Testing safely when a tool reads a live ERP system.** No primary standard was found. Our recommendation:
- Get written approval from the ERP owner, with a time window and a named contact.
- Cap the rate below a level they agree to.
- Have a kill switch (Ctrl-C plus `abortOnFail` thresholds on error rate).
- Prefer a stub or recorded responses for load, touch the ERP only in a small smoke test, and never write.
- Treat "read-only" as potentially harmful, because reads hold locks and connections.
- Company data rules apply to any data captured.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| App-level 503/429 | the same on both | the same on both | — | — |
| CI load check | GitHub/Azure runners on Windows | Linux runners | — | Self-hosted runners may be required to reach internal tools |
| ERP testing | the same on both | the same on both | n/a | Written approval required by most IT policies (not found as a cited standard) |

---

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
|---|---|---|---|---|---|---|---|
| k6 | Load generator, open/closed | v2.4.0 (1.x: v1.8.3) | 12 Nov 2026 / 13 Nov 2026 | `winget install k6 --source winget` (ID not re-verified) or zip from releases; `k6 run script.js` | Grafana repo package or static binary; immutable: binary or `podman run --rm -i grafana/k6 run - <script.js` (image name not re-verified) | AGPL-3.0; free for work use internally | github.com/grafana/k6/releases (opened)\[7\] |
| Locust | Python scenario tests | 2.48.0 | 2 Dec 2026 (secondary) | `py -m pip install locust` | `python3 -m pip install locust` | MIT; free | depdelta (secondary)\[35\] |
| Gatling | JVM load tests | 3.16.0 | 29 Sep 2026 | JDK + Maven/Gradle or bundle | same | Apache-2.0 core; report module Highcharts licence; Enterprise paid | github.com/gatling/gatling/releases (snippet)\[36\] |
| JMeter | Legacy GUI load tests | 5.6.3 | not found | Java 8+, unzip, `jmeter -n -t plan.jmx` | same | Apache-2.0; free | jmeter.apache.org download page (snippet)\[11\] |
| NBomber | .NET load tests | not found | not found | NuGet `NBomber` | same | Proprietary; **not free at work** | nbomber.com license page (snippet)\[9\] |
| Artillery | Node.js load tests | 2.0.33 / 2.0.34 (contested) | Jun–Aug 2026 (contested)\[75\]\[76\] | `npm i -g artillery` | same | MPL-2.0; Azure modules BSL\[38\] | github.com/artilleryio/artillery (snippet) |
| oha | Quick HTTP blast | v1.16.0 | 2026-08-23 (secondary) | `winget install hatoo.oha` (secondary)\[39\] | `cargo install oha` or binary | MIT; free | cli.masoko.net (secondary) |
| wrk2 | CO-corrected constant rate | no releases found | — | WSL2 only | `git clone` + `make` | Apache-2.0 (secondary); free | github.com/giltene/wrk2 (snippet)\[59\] |
| Vegeta | Constant-rate CLI | v12.13.0 | 31 Oct 2025\[40\] | Go binary from releases | same | MIT; free | github.com/tsenart/vegeta/releases (snippet)\[41\]\[42\] |
| Playwright | Browser-driven tests | v1.66.1 | 18 Dec 2026 (secondary) | `npm init playwright@latest` | same | Apache-2.0 (not verified this run) | github.com/microsoft/playwright/releases (opened, truncated)\[43\] |

---

## 6. Changing in the next 12 months

- **k6 v3:** removes the `influxdb` and `experimental-prometheus-rw` outputs (F3). The date is not announced. A one-major-a-year policy (secondary) points to roughly May 2027, about five months away. Inference, not announced.\[7\]\[8\]
- **k6 1.x:** under the stated policy it keeps only critical and security fixes while v2 is current (secondary).\[8\] Its end date was not found.
- **Node.js 22:** end of life 30 Apr 2027 (**inside 12 months**).\[69\] Node.js 27 (April 2027) begins the one-major-per-year schedule (secondary).\[70\]\[77\]
- **PostgreSQL 15:** final release 11 Nov 2027 (**inside 12 months**), per the Versioning Policy page on postgresql.org. Its table row reads "15.20 | Yes | October 13, 2022 | November 11, 2027". PostgreSQL 14 already reached EOL on 12 Nov 2026.
- **Uvicorn:** `uvicorn.workers` "will be removed in a future release" (F32).\[23\] No date found.
- **JMeter 6.0:** will require Java 17+. Release date not found; it was reportedly near release and pulled (secondary comment).\[13\]
- **Locust:** 2.47.0 (21 Oct 2026) dropped Python 3.10 (secondary).\[35\]
- **.NET / ASP.NET Core and SQL Server 2025:** support end dates not found this run; check Microsoft's lifecycle pages.
- **nginx:** 1.30.9 stable (9 Dec 2026) carries CVE fixes. Update older builds now.\[53\]

---

## 7. Common mistakes

**Across all AI assistants and coding agents** (Claude, ChatGPT/Codex, Gemini, GitHub Copilot, Cursor, local models), from stale training data or generic web text:

1. **Defaulting to closed-model load** (k6 `vus`/`duration`, plain JMeter Thread Groups, wrk) and reporting p99 as true. Correct: arrival-rate executors plus a `dropped_iterations` threshold (F5).\[3\]\[60\]
2. **Treating "concurrent users" as the input.** Correct: arrival rate plus Little's law (F55).
3. **Recommending `gunicorn -k uvicorn.workers.UvicornWorker`.** Deprecated; use `uvicorn-worker` (F32).\[23\]\[78\]
4. **Recommending Gunicorn on Windows.** Use Uvicorn `--workers` (F31) or WSL2.\[23\]
5. **Stating "workers = cores" or "2×cores+1" as a law.** Both are starting points; too many workers cut throughput (F28).\[22\]\[32\]
6. **"SQLite can't handle concurrency" or "WAL allows concurrent writers".** Both wrong: many readers, one writer (F22), same host only (F23).\[19\]\[20\]
7. **Putting SQLite on a network share.** WAL does not work there (F23).\[19\]
8. **Huge DB pools (100+) "for scale".** Correct: small active pools (F36, F37).\[21\]\[79\]
9. **Old k6 commands** such as `k6 login`, removed in v2.0 (revisit.tech, secondary).\[7\]
10. **"SQL Server Express is limited to 10 GB".** Out of date for 2025: 50 GB (F42); the 4-core and 1,410 MB caps bite first.\[24\]\[27\]\[80\]
11. **"Kestrel limits protect against DDoS".** Microsoft says not to treat them so (F45 page).\[24\]
12. **Assuming NBomber is free.** Not for organisations (F15).\[9\]
13. **Quoting "keep utilisation under 70%" as fact.** Contested (B5, F54).\[18\]
14. **Running the generator on the server and reporting capacity** (B9).
15. **Averaging percentiles across runs or machines.** Merge histograms instead (HdrHistogram). Not quoted from an opened page.

**Differences by assistant: not found.** No vendor-specific evidence of different error rates was gathered. Each tool reads repository guidance differently (Claude skills, Codex/ChatGPT AGENTS.md-style files, Copilot repository instructions, Cursor rules, Gemini CLI context files), which is why `load-testing` facts belong in the skill itself, with dates. Local models have fixed cutoffs and no web access by default, so they are likeliest to repeat items 3, 9 and 10 (inference, not measured).

---

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| k6 GitHub releases (grafana/k6) | Code AGPL-3.0; release-note text licence not found | Briefly | Yes | **No** into Apache-2.0; writing your own k6 scripts is fine | Grafana Labs, k6 release notes, URL, date |
| revisit.tech article (secondary) | None stated; assume all rights reserved | Briefly | Yes | No | Manoj Shukla, revisit.tech, 15 Oct 2026, URL |
| sqlite.org docs | Public domain (copyright page not opened this run) | Yes | Yes | Yes | Courtesy credit "sqlite.org", URL |
| Gunicorn docs | Project MIT; docs licence not stated | Yes | Yes | Yes if MIT applies; keep notice | Gunicorn docs, URL |
| PostgreSQL wiki | not found | Briefly | Yes | — | PostgreSQL wiki, page title, URL |
| Microsoft Learn (SQL Server, Kestrel) | Reportedly CC BY 4.0 docs, MIT samples (not verified) | Yes | Yes | Samples with MIT notice (verify) | Microsoft Learn, URL, date |
| Google SRE book / workbook | Reportedly CC BY-NC-ND 4.0 (not verified) | Briefly | Yes, no derivative text | n/a | Beyer et al., Site Reliability Engineering, URL |
| AWS Builders' Library | AWS site terms (not verified) | Briefly | Yes | No | Marc Brooker, AWS Builders' Library, URL |
| wrk2 README (Gil Tene) | Apache-2.0 (secondary) | Yes | Yes | Yes, with NOTICE | Gil Tene, wrk2, URL |
| Granian, Uvicorn docs | BSD-3-Clause (not verified) | Yes | Yes | Yes with notice (verify) | Project name, URL |
| Locust, Vegeta, oha | MIT | Yes | Yes | Yes | MIT notice |
| Gatling | Apache-2.0 core | Yes | Yes | Core only, not the Highcharts report module | NOTICE |
| Artillery | MPL-2.0 | Yes | Yes | Modified MPL files stay MPL; keep separate | MPL notice\[38\]\[75\] |
| NBomber docs | Proprietary | Briefly | Yes | No | NBomber, URL |
| arXiv 1106.2380 | not checked | Briefly | Yes | n/a | González-Horta, Enríquez-Caldera, Ramírez-Cortés, Martínez-Carballido and Buenfil-Alpuche, arXiv:1106.2380 |
| Wikipedia (versions only, secondary) | CC BY-SA 4.0 | Yes, share-alike for adapted text | Yes | n/a | Wikipedia contributors, URL |
| Version trackers (depdelta, osseva, checkops, cli.masoko, latestat; secondary) | not stated | Briefly | Yes | No | Site name, URL, date |

---

## 9. Not found, contested, not covered

**Snippet-only sources (Rule 10: must be opened before relying on them).** F9, F10, F13–F21, F26, F30–F35, F43, F48, F50–F54, plus Gregg's USE pages, NBomber pricing and the Artillery licence. The receiving session should open each URL and replace or drop any quote that does not match. The subagent reported that only the Playwright releases page (truncated) and the Chinese AWS article were opened on its side.

**Not found**
- Published request-rate figures for small (5–100 user) in-house tools; a primary source for the same-PC rule; primary sources for test durations; a standard for load-testing live ERP systems.
- Release dates for JMeter 5.6.3 and Uvicorn 0.58.0; NBomber's version; support end dates for SQL Server 2025, .NET and k6 1.x; the k6 v3 date.
- IIS, nginx and Caddy connection-limit docs; Node.js event-loop and cluster docs; FastAPI's `def` versus `async def` guidance.
- Whether oha corrects for coordinated omission; a native Windows wrk2 build; official confirmation that Gunicorn does not run on Windows.
- Licences of k6 docs, the PostgreSQL wiki and the arXiv paper; verified licences of the SRE book and Microsoft Learn.
- Vendor-specific differences between AI assistants; Windows Home versus Pro details (WSL2/Hyper-V/IIS); Docker Desktop's company licence terms.
- Studies (Rule 8): no measured study of load-generator accuracy was opened. arXiv 1106.2380 is an analytical model; no replication found.

**Contested**
- Utilisation knee: "70–80%" (teaching sources, M/M/1) versus "depends on service time" (arXiv 1106.2380) versus 50% (Millsap, Communications of the ACM 53(10), 2010, as cited there).
- Node.js latest release: 26.15.1 (17 Dec 2026, osseva) versus 26.14.0 (30 Nov 2026, latestat).\[28\]\[81\]
- Artillery latest: 2.0.33 (June or August 2026) versus 2.0.34 (August 2026).\[75\]\[76\]\[82\]
- Caddy latest: 2.11.7 versus 2.11.9.\[71\]\[72\]
- Repository name: the brief says "Samscreen/claude-code-skills"; the required first line says "rmccann-hub/claude-code-skills", kept as specified. Confirm which is meant.

**Not covered (depth over breadth):** IIS in depth; HTTP/2 and HTTP/3 connection effects; Windows TCP tuning (ephemeral ports, TIME_WAIT) for the generator; distributed load generation (k6-operator, Locust master/worker); cloud-hosted load services and prices; memory profiling under load (left to the profiling module).

## Sources

1. [11 Best Load Testing Tools \[2026\]](https://www.testmuai.com/blog/load-testing-tools/)
2. [13 Best Performance Testing Tools Compared in 2027](https://www.testmuai.com/blog/performance-testing-tools/)
3. [ultimate-devops-guide/performance-testing/what-is-coordinated-omission-in-load-testing-and-how-does-it-invalidate-benchmark-results.md at main · mchittineni/ultimate-devops-guide · GitHub](https://github.com/mchittineni/ultimate-devops-guide/blob/main/performance-testing/what-is-coordinated-omission-in-load-testing-and-how-does-it-invalidate-benchmark-results.md)
4. [Open vs Closed Workload Models: k6, Artillery and JMeter Measured](https://www.testmuai.com/blog/performance-testing-tools-benchmark/)
5. [Coordinated Omission: Why Your Load Test Latency Lies](https://loadtester.org/coordinated-omission)
6. [Coordinated omission: what it is and how to avoid it](https://loadtest.app/coordinated-omission/)
7. [Releases · grafana/k6](https://github.com/grafana/k6/releases)
8. [Load testing in 2026: revisit Grafana k6, Locust and Gatling before you run another performance test](https://revisit.tech/blog/load-testing-in-2026-revisit-grafana-k6-locust-and-gatling-before-you-run-another-performance-test/)
9. [License](https://nbomber.com/docs/getting-started/license/)
10. [NBomber: Load Testing in .NET and C#](https://qaskills.sh/blog/nbomber-dotnet-load-testing-guide)
11. [Apache JMeter - Download Apache JMeter](https://jmeter.apache.org/download_jmeter.cgi)
12. [Proposal: ship a Java 8 compatible 5.x release (5.6.4 / 5.7) while 6.0 is in progress · Issue #6853 · apache/jmeter · GitHub](https://github.com/apache/jmeter/issues/6853)
13. [What's new in Apache JMeter 6.0.0? - QAInsights](https://qainsights.com/whats-new-in-apache-jmeter-6-0-0/)
14. [Thinking Methodically about Performance: The USE method addresses shortcomings in other commonly used methodologies.: Queue: Vol 10, No 12](https://queue.acm.org/detail.cfm?id=2413037)
15. [Performance Triage (The USE Method)](https://devopsbeast.com/courses/linux-fundamentals/production-debugging/performance-triage-use-method)
16. [Queueing Theory for SREs: Little's Law and the Utilisation Knee · cloudandsre.com](https://cloudandsre.com/blog/queueing-theory-for-sres/)
17. [Performance Engineering - Lucent Owl](https://lucentowl.com/study-guides/architecture/performance-engineering.html)
18. [Mathematical Model for the Optimal Utilization Percentile in M/M/1 Systems: A Contribution about Knees in Performance Curves](https://arxiv.org/pdf/1106.2380)
19. [Write-Ahead Logging](https://www.sqlite.org/wal.html)
20. [SQLite WAL mode: what changes and when to use it](https://sqlitebuilder.com/guides/sqlite-wal-mode/)
21. [Number Of Database Connections - PostgreSQL wiki](https://wiki.postgresql.org/wiki/Number_Of_Database_Connections)
22. [Design - Gunicorn](https://gunicorn.org/design/)
23. [Deployment - Uvicorn](https://uvicorn.dev/deployment/)
24. Microsoft Learn
25. [SQL Server Express: Limits, Use Cases and When to Upgrade to Standard (SQL Server 2025)](https://aryasoft.com/blog/sql-server-express-limits-when-to-upgrade/)
26. [SQL Server Express vs Standard: 2025 Limits Compared (2026)](https://codewithsql.com/compare/sql-server-express-vs-standard)
27. [SQL Server 2025 Express limitations (50 GB, 4 cores)](https://wholesaleproductkeys.com/guides/sql-server-2025-express-limitations/)
28. [Node.js EOL Dates: 22 Ends Apr 2027, Patches After EOL](https://www.osseva.io/eol/nodejs)
29. [GitHub - giltene/wrk2: A constant throughput, correct latency recording variant of wrk · GitHub](https://github.com/giltene/wrk2)
30. [Write-Ahead Logging](http://jfxpt.com/library/sqlite-doc-3210000/wal.html)
31. [GitHub - matthiask/granian: A Rust HTTP server for Python applications · GitHub](https://github.com/matthiask/granian)
32. [Tips — Omid Raha MyStack 0.1 documentation](https://omidraha.com/en/latest/src/gunicorn/tips.html)
33. [Google SRE - Enhance Reliability With Cloud Load Balancer](https://sre.google/workbook/managing-load/)
34. [Timeouts, retries and backoff with jitter](https://aws.amazon.com/cn/builders-library/timeouts-retries-and-backoff-with-jitter/)
35. [locust release notes & changelog: latest 2.48.0 · DepDelta](https://depdelta.com/pypi/locust)
36. [Releases · gatling/gatling · GitHub](https://github.com/gatling/gatling/releases)
37. [NBomber · CheckOps](https://checkops.com/tools/nbomber)
38. [GitHub - artilleryio/artillery: The complete load testing platform. Everything you need for production-grade load tests. Serverless & distributed. Load test with Playwright. Load test HTTP APIs, GraphQL, WebSocket, and more. Use any Node.js module. · GitHub](https://github.com/artilleryio/artillery)
39. [oha — Ohayou is a HTTP load generator inspired by rakyll/hey with tui…](https://cli.masoko.net/tools/oha/)
40. [Vegeta (software)](<https://en.wikipedia.org/wiki/Vegeta_(software)>)
41. [Releases · tsenart/vegeta · GitHub](https://github.com/tsenart/vegeta/releases)
42. [Vegeta Review: Pricing, Pros/Cons & Alternatives (2026)](https://perf.jmeter.ai/tools/vegeta/)
43. [Playwright v1.66.1 (Latest) Release Notes & Changelog](https://www.gitwatchman.com/track/microsoft/playwright)
44. [Recent SQLite News](https://www2.sqlite.org/draft/news.html)
45. [Recent SQLite News](https://ftp.sqlite.org/news.html)
46. [Gunicorn](https://en.wikipedia.org/wiki/Gunicorn)
47. [Releases · Kludex/uvicorn · GitHub](https://github.com/Kludex/uvicorn/releases)
48. [Githubusercontent](https://raw.githubusercontent.com/emmett-framework/granian/master/README.md)
49. [Releases · emmett-framework/granian · GitHub](https://github.com/emmett-framework/granian/releases)
50. [SQL Server Express 2025: 50 GB limit and database growth](https://www.axeti.com/blog/sql-server-express-2025-50-gb-limit)
51. [SQL Server Express Database Size Limit: What to Do When You Hit 10 GB · Amantia Digital](https://amantiadigital.com/guides/sql-server-express-database-size-limit/)
52. [Microsoft SQL Server](https://en.wikipedia.org/wiki/Microsoft_SQL_Server)
53. [nginx news: 2026](https://nginx.org/2026.html)
54. [Google SRE: Production Services Best Practices](https://sre.google/sre-book/service-best-practices/)
55. [Google SRE - Cascading Failures: Reducing System Outage](https://sre.google/sre-book/addressing-cascading-failures/)
56. [NBomber load testing: a review of the .NET framework](https://loadtest.app/nbomber-load-testing/)
57. [Artillery API Tool Reference](https://apiguide.dev/tools/testing-mocking/artillery)
58. [oha · CheckOps](https://checkops.com/tools/oha)
59. [wrk2](https://www.worldlink.com.cn/en/osdir/wrk2.html)
60. [idle-ti.me • Coordinated Omission: Why Your Latency Numbers Lie](https://idle-ti.me/blog/coordinated-omission/)
61. [Load Testing zyvop.com with k6: Find the Breaking Point Before Your Visitors Do - DEV Community](https://dev.to/sanjay_singh_1/load-testing-zyvopcom-with-k6-find-the-breaking-point-before-your-visitors-do-3b51)
62. [Open vs Closed Workload Model in Load Testing](https://loadtester.org/open-vs-closed-workload-model)
63. [Coordinated Omission in Load Testing](https://insightful-data-lab.com/2024/11/18/coordinated-omission/)
64. [Lessons from Brendan Gregg](https://www.antoinebuteau.com/lessons-from-brendan-gregg/)
65. [Brendan Gregg's Homepage](https://www.brendangregg.com/)
66. [Linux Troubleshooting Methodology · Linux & Command Line](https://buildwithaitoday.com/track/linux/learn/lx-linux_troubleshooting_methodology)
67. [granian 2.6.1 on PyPI - Libraries.io - security & maintenance data for open source software](https://libraries.io/pypi/granian)
68. [granian: A Rust HTTP server for Python applications · Pythie](https://pythie.dev/packages/granian)
69. [Node.js EOL: Node 22 Ends 30 Apr 2027. Upgrade or Extend](https://acemq.com/blogs/nodejs-end-of-life/)
70. [Node.js LTS: Which Version to Use](https://www.masaischool.com/blog/nodejs-release-schedule-explained/)
71. [Caddy (web server)](<https://en.wikipedia.org/wiki/Caddy_(web_server)>)
72. [caddy Releases by caddyserver](https://starstruk.ai/repository/caddyserver/caddy/releases)
73. [LLM Inference Resilience Patterns on AWS - Retries with Backoff and Jitter, Circuit Breakers, and Stream Recovery](https://hidekazu-konishi.com/entry/llm_inference_resilience_patterns_on_aws.html)
74. [Amazon Builders’ Library in focus #1: Timeouts, retries, and backoff with jitter - Lumigo](https://lumigo.io/blog/amazon-builders-library-in-focus-1-timeouts-retries-and-backoff-with-jitter/)
75. [Artillery: Open-Source Distributed Load Testing Platform](https://dev.co/testing/open-source/artillery)
76. [Best JavaScript load testing libraries, with code examples](https://exa.ai/exapedia/javascript-testing-load-libraries)
77. [Node's Annual Release Schedule: What Changes](https://techloghub.com/blog/node-annual-release-schedule)
78. [What Is Uvicorn? The ASGI Server That Runs FastAPI](https://pythonresources.com/guides/what-is-uvicorn/)
79. [Database Connection Pool Size Calculator — jslet](https://www.jslet.com/database-connection-pool-calculator)
80. [SQL Server Express: Free up to 50 GB a Database in 2025, Every Limit by Version (2026)](https://fastero.com/blog/sql-server-express)
81. [Node.js latest version (2026): 26 LTS & end-of-life dates](https://latestat.com/nodejs)
82. [Artillery download](https://sourceforge.net/projects/artillery.mirror/)
