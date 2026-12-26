# Verification: R07f errors, logging and performance follow-up (2026-12-26)

The owner ran the prompt on claude.ai and attached the report on 2026-12-26. The claims that reached
`telemetry-setup`, `slow-dependencies`, `error-responses`, `caching` or the modules beside them were
checked at their sources the same day, and each has a fact row in its module. The report below is
unedited.

| Claim | Status | Checked against (2026-12-26) |
|---|---|---|
| The Aspire dashboard keeps telemetry in SQLite, not only in memory | verified; standalone it defaults to no persistence. No skill file held the old claim | aspire.dev configuration and standalone pages. The dotnet-docker README still says "in memory" |
| Aspire OTLP input is unauthenticated by default | verified | dotnet-docker README |
| otel-lgtm is for development; its memory need wasn't found | verified; the need was found: 1 GB is too little, its script sets 2 GB | otel-lgtm README, Docker Hub 0.44.0, Grafana docs |
| SigNoz: MIT apart from enterprise directories, 4 GB | verified | its LICENSE and install pages |
| Collector 0.166.0 is current | contradicted: 0.167.0 | tags; that binary was run |
| The report's Collector configuration | contradicted in part: the `batch` processor is deprecated since 2026-11-24, and the exporter is now named `otlp_http` | batch processor README; validated a replacement with the 0.167.0 binary |
| Tail sampling keeps errors, head sampling can't | verified, by docs and by a run | tail_sampling README, OpenTelemetry docs, own end-to-end run |
| `createRFC9457Error` in @fastify/error isn't released | contradicted: 4.3.0 and 5.0.0 both ship it | both npm tarballs, README |
| Fastify sends problem details with it | contradicted: it only builds the body; a handler must send it | own run on Fastify 5.12.10 |
| fastapi-faults is a FastAPI package | contradicted: not on PyPI (404) | PyPI |
| The FastAPI packages are ready to use | contradicted in part: all three put exception text in a 500 by default | own run of all three |
| drf-canon covers Django | verified in part: 400 and 404 only | own run |
| huma v2 sends problem details by default | verified by its README; not run | README, Go proxy |
| semantic_logger adds trace IDs | verified in 6.0.0 | its docs, own run |
| Monolog can add trace IDs | verified: a processor (run), or the PSR-3 package in `inject` mode (read) | own run, package README and source |
| The PSR-3 package writes `traceId` and `spanId` | contradicted: `trace_id` and `span_id` | its source |
| Python logging instrumentation adds the IDs | verified: only when asked | docs, own run |
| semian is 0.28.2 | contradicted: 0.28.5 | RubyGems |
| semian bulkheads are off under threads | verified | README |
| cockatiel's bulkhead rejects when full | verified | README, own run |
| `SET NX EX` doesn't guarantee one holder | verified | Redis's distributed-locks and SET pages |
| CodSpeed's modes; Bencher's thresholds | verified; Bencher now advises a percentage test on pull requests | their docs |
| .NET frozen and concurrent collections; Java's `Map.copyOf` | verified | Microsoft Learn, Java 25 API |
| Negative caching and expiry with jitter | already in `caching`; nothing added | the module |
| Everything else in the report, JFR and DevTools included | not used | - |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R07f · FORM: research-result v1
Save as: R07f-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R07f: Errors, logging and performance — RFC 9457 packages, error-safe sampling, trace IDs in logs, bulkheads, CI benchmarking

Two of the seven "What we believe" items are wrong or out of date. Monolog and semantic_logger can both attach the active OpenTelemetry trace ID with an official or first-party component.\[1\]\[2\] CodSpeed is no longer only an instruction-counting simulator: it now also offers walltime and memory instruments, the walltime ones on bare-metal runners.\[3\]\[4\] A third item, "no bulkhead library needed", holds for Go and only partly for Python and Node.js, and it fails for PHP and Ruby.

## TL;DR

- **RFC 9457:** none of FastAPI, Express, Django or Go's net/http ships Problem Details, and none has a team-maintained package. Fastify is the near-exception: a Nov 2026 pull request to the team's own `@fastify/error` adds `createRFC9457Error`, but whether it has shipped is contested. FastAPI's roadmap lists RFC 9457 errors, with no date.
- **Sampling without losing errors:** the Collector's `tail_sampling` processor (still beta for traces) keeps error traces with a `status_code: ERROR` policy, but only if every span of a trace reaches the same Collector instance within `decision_wait`. Head sampling cannot do this, so for one server use a single contrib Collector doing tail sampling, in front of `grafana/otel-lgtm` or the Aspire dashboard.
- **Trace IDs in logs:** Python (`OTEL_PYTHON_LOG_CORRELATION=true`), Go (`otelslog` v0.21.x), Monolog (OpenTelemetry's Monolog handler, or PSR-3 auto-instrumentation in `inject` mode) and semantic_logger (`appender: :otlp` and the `:json` formatter in v6) all have official or OpenTelemetry-maintained paths. Our belief that Monolog and semantic_logger need extra code is wrong.

## 1. Summary

1. RFC 9457 (July 2023) obsoletes RFC 7807.\[5\] Packages that still say "RFC 7807", such as `express-http-problem-details`, predate it, so check their behaviour before you recommend them.\[6\]
2. FastAPI has no built-in Problem Details. Several third-party packages exist, and at least two of them turn FastAPI's `RequestValidationError` (422) into Problem Details automatically: `fastapi-problem-details` and `fastapi-rfc9457` 0.2.5.\[7\]\[8\]\[9\]
3. Express has no built-in support and no package with clear traction. Writing a ~50-line error middleware yourself is the defensible default.\[10\]
4. Fastify: the team's `@fastify/error` has a merged-or-pending `createRFC9457Error` (contested, see §9). The community `@yeliex/fastify-problem-details` 1.4.3 is listed on Fastify's ecosystem page.\[11\]\[12\]
5. Django and DRF have no built-in support. `drf-canon` 0.1.0 and `drf-standardized-responses` (`ERROR_FORMAT="problem"`) are new and small.\[13\]\[14\]\[15\]
6. Go has no standard-library type and many small modules, none of them dominant. `kartaladev/prblm` uses only the standard library.\[16\]
7. `tail_sampling` is beta for traces and ships in the contrib and k8s distributions. The upstream contributors set no date for stable. `adaptive_tail_sampling` is listed as "alpha" for traces on opentelemetry.io's Collector processor list and in its contrib README. PR #51712 (labelled 2 Oct 2026) marked it alpha and added it to the contrib distribution.
8. Head sampling decides when a trace starts, before the outcome is known, so it cannot guarantee that error traces are kept. Tail sampling buffers the trace and decides afterwards.\[17\]
9. The Aspire dashboard's image moved to `mcr.microsoft.com/aspire/dashboard`. Telemetry is now stored in SQLite with optional persistence, but standalone defaults to no persistence. OTLP ingestion is unauthenticated by default.\[18\]\[19\]\[20\]
10. `grafana/otel-lgtm` (0.44.0) packs a Collector, Prometheus, Tempo, Loki, Pyroscope and Grafana into one image. It is meant for development, demo and test, not production.\[21\]\[22\]\[23\]
11. SigNoz self-hosted needs at least 4 GB of RAM for a small test install.\[24\] A SigNoz maintainer says the code is under the MIT Expat license, except the `ee` folder, which is under the SigNoz Enterprise license (GitHub Discussion #4231, 13 Dec 2023).
12. semantic_logger v6 deprecates `appender: :open_telemetry` in favour of `appender: :otlp`, which needs no OpenTelemetry gems. v7 removes it.\[25\]
13. Bulkheads: Go's `golang.org/x/sync` (v0.25.0) and Node's `cockatiel` 4.0.0 or `p-limit` 7.3.3 cover it. Python has only `asyncio.Semaphore`, with no rejection or queue bound. Ruby has Shopify's `semian` 0.28.2, which is Linux-only and should be disabled under threaded servers. PHP-FPM needs a cross-process limiter.\[26\]\[27\]\[28\]\[29\]\[30\]\[31\]\[32\]
14. CodSpeed offers CPU simulation (which leaves out syscalls), walltime on bare-metal "Macro Runners", and memory instruments.\[4\]\[33\] Its published pricing pages contradict each other. Bencher offers real statistical thresholds: t-test, z-score, log-normal and IQR.\[34\]
15. Studies of LLM-written code find exception handling incomplete in most tasks: 81 of 92 ChatGPT tasks in one study.\[35\] None of these studies measures missing timeouts.

## 2. Corrections

| # | What we believed | Verdict | Correct fact | Source |
|---|---|---|---|---|
| C1 | No package that adds RFC 9457 to FastAPI, Express or Go's net/http is maintained by the framework's own team. | **Confirmed, with two nuances** | No team-maintained package was found for FastAPI, Express or Go. FastAPI's roadmap (#10370) lists "Errors based on RFC 9457", with no release. Fastify, which was not in our belief, has a team PR adding `createRFC9457Error` to `@fastify/error`.\[7\]\[12\] | https://github.com/fastapi/fastapi/discussions/16359 ; https://github.com/fastify/fastify-error/pull/176 |
| C2 | The Collector's tail-sampling processor can keep every trace that holds an error, and is still beta. | **Confirmed, with conditions** | It is still "beta: traces". It keeps error traces only if all spans of a trace reach the same Collector instance, and only for spans that arrive before `decision_wait` ends.\[36\]\[37\] Spans that arrive later fall back on the cached decision. | https://pkg.go.dev/github.com/open-telemetry/opentelemetry-collector-contrib/processor/tailsamplingprocessor ; https://grafana.com/docs/agent/latest/flow/reference/components/otelcol.processor.tail_sampling/ |
| C3 | Head sampling can't keep all errors, because it decides before the error happens. | **Confirmed** (secondary source) | Tail sampling "buffers the whole trace and decides with full knowledge", and head sampling does not.\[17\] You can still keep 100% of error *logs*, because logs are a separate signal. | https://www.honeycomb.io/blog/how-adaptive-tail-sampling-works |
| C4 | Neither Monolog nor semantic_logger adds the active trace ID without extra code. | **Wrong** | Monolog: OpenTelemetry's contrib Monolog handler exports each record with the active span's IDs, and PSR-3 auto-instrumentation with `OTEL_PHP_PSR3_MODE=inject` adds `traceId`/`spanId` to the log context with no code change. semantic_logger: the `:otlp`/`:open_telemetry` appenders capture the current OpenTelemetry context, and PR #624 makes the `:json` formatter write `trace_id`/`span_id` from the current span.\[1\]\[2\]\[38\]\[39\] Both need a package or setting, but no hand-written processor. | https://opentelemetry.io/docs/languages/php/getting-started/ ; https://www.dash0.com/guides/monolog-logging-php ; https://github.com/reidmorrison/semantic_logger/blob/main/docs/appenders.md ; https://github.com/reidmorrison/semantic_logger/pull/624 |
| C5 | Go, Python and Node.js need no bulkhead library: a semaphore or bounded pool per dependency does the job. | **Partly wrong** | Go: true, since `x/sync/semaphore` has `TryAcquire` and context-aware `Acquire`. Python: `asyncio.Semaphore` only blocks, so you must add rejection and timeouts yourself, and it is "Not thread-safe". Node.js: a library is the practical choice, because `cockatiel`'s bulkhead adds a bounded queue and rejection.\[28\]\[32\]\[40\] Ruby and PHP, outside the belief, need a library or a cross-process mechanism. | https://pkg.go.dev/golang.org/x/sync/semaphore ; https://docs.python.org/3/library/asyncio-sync.html ; https://www.npmjs.com/package/cockatiel |
| C6 | CodSpeed counts CPU instructions in a simulator rather than timing, which is why it's steady on shared runners. | **Out of date** | CPU simulation is still the default on ordinary runners. CodSpeed's own CPU Simulation docs say it "does not include system calls in the measurement", though syscall time still appears in the trace view (codspeed.io/docs/instruments/cpu/overview). CodSpeed now also sells walltime measurement on bare-metal Macro Runners, with a 0.56% coefficient of variation on its own study suites, plus a memory instrument. | https://codspeed.io/docs/features/macro-runners ; https://codspeed.io/docs/guides/codspeed-and-continuous-profilers |
| C7 | A Redis or Valkey lock taken with SET NX EX limits a stampede but doesn't guarantee one holder. | **Not verified this run** | No primary source was gathered. Keep the item, marked "unverified". | — |
| C8 | (Implicit in the logging-and-observability module) The Aspire dashboard keeps telemetry in memory only. | **Out of date** | The dashboard configuration docs now say "Telemetry is stored in SQLite". Standalone defaults to no persistence, with optional Run/Resume modes. aspire.dev's "What's new in Aspire 13.6" says the dashboard "now stores resource snapshots and telemetry in a versioned SQLite database" and keeps up to ten completed runs. The 29 Sep 2026 release date comes only from secondary sources. | https://aspire.dev/dashboard/configuration/ ; https://aspire.dev/dashboard/standalone/ |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| F1 | RFC 9457 replaces RFC 7807 | Obsoletes 7807, July 2023 | https://datatracker.ietf.org/doc/html/rfc9457 | "This document obsoletes RFC 7807."\[5\] | Jul 2023 |
| F2 | FastAPI RFC 9457 on roadmap | Planned, no date | https://github.com/fastapi/fastapi/discussions/16359 | "Roadmap #10370 lists \"Errors based on RFC 9457\", so it looks planned."\[7\] | read 26 Dec 2026 |
| F3 | fastapi-problem-details handles validation errors | Automatic | https://pypi.org/project/fastapi-problem-details | "Plugin will automatically handle any FastAPI RequestValidationError"\[9\] | read 26 Dec 2026 |
| F4 | fastapi-rfc9457 version and scope | 0.2.5; covers 422 and 500 | https://pypi.org/project/fastapi-rfc9457/0.2.5/ | "request validation (422), and unhandled exceptions (500)"\[8\] | read 26 Dec 2026 |
| F6 | express-http-problem-details targets old RFC | RFC 7807 | https://github.com/PDMLab/express-http-problem-details | "map your Node.js errors to HTTP Problem details according to RFC7807"\[6\] | read 26 Dec 2026 |
| F8 | @fastify/error RFC 9457 factory | PR #176, 9 Nov 2026 | https://github.com/fastify/fastify-error/pull/176 | "Adds a new createRFC9457Error factory next to createError"\[12\] | 9 Nov 2026 |
| F9 | @fastify/error license | MIT | https://github.com/fastify/fastify-error | "Licensed under MIT."\[41\] | read 26 Dec 2026 |
| F10 | Fastify ecosystem lists a Problem Details plugin | @yeliex/fastify-problem-details | https://fastify.dev/ecosystem/ | "RFC 9457 Problem Details implementation for Fastify, with typed HTTP errors."\[11\] | read 26 Dec 2026 |
| F13 | drf-canon validation format | errors[] with JSON Pointer | https://github.com/HeavyHand/drf-canon/releases/tag/v0.1.0 | "errors[] extension with location and JSON Pointer per failed field."\[42\] | read 26 Dec 2026 |
| F16 | tail_sampling stability | beta: traces | https://pkg.go.dev/github.com/open-telemetry/opentelemetry-collector-contrib/processor/tailsamplingprocessor | "Stability \| beta: traces"\[43\] | read 26 Dec 2026 |
| F17 | tail_sampling requires trace affinity | Same instance | https://grafana.com/docs/agent/latest/flow/reference/components/otelcol.processor.tail_sampling/ | "All spans for a given trace *must* be received by the same collector instance"\[37\] | read 26 Dec 2026 |
| F18 | No GA date for tail_sampling | None proposed | https://github.com/open-telemetry/opentelemetry-collector-contrib/discussions/18435 | "There is no date proposed for this component."\[44\] | 8 Feb 2023 |
| F23 | Monolog trace ID needs active span | Only inside a span | https://signoz.io/docs/logs-management/send-logs/php-logs/ | "has a trace ID only when the application writes it inside an active span"\[45\] | read 26 Dec 2026 |
| F24 | PSR-3 inject mode (secondary) | Adds traceId/spanId to context | https://www.dash0.com/guides/monolog-logging-php | "inject adds traceId and spanId fields to your existing log context"\[38\] | read 26 Dec 2026 |
| F25 | semantic_logger OTel appender | Captures context per entry | https://github.com/reidmorrison/semantic_logger/blob/main/docs/appenders.md | "captures the current OpenTelemetry context as each entry is logged"\[2\] | read 26 Dec 2026 |
| F26 | semantic_logger :json formatter trace fields | From current span | https://github.com/reidmorrison/semantic_logger/pull/624 | "The values come from the current span when opentelemetry-api is loaded"\[39\] | read 26 Dec 2026 |
| F27 | semantic_logger deprecation | :open_telemetry removed in v7 | https://github.com/reidmorrison/semantic_logger/issues/648 | "appender: :open_telemetry is deprecated in v6 and will be removed in v7."\[25\] | read 26 Dec 2026 |
| F29 | otelslog purpose and version | v0.21.0 published 2 Oct 2026 | https://pkg.go.dev/go.opentelemetry.io/contrib/bridges/otelslog | "bridge between the log/slog API and OpenTelemetry."\[46\] | 2 Oct 2026 |
| F32 | Python log correlation switch | `OTEL_PYTHON_LOG_CORRELATION=true` | https://opentelemetry-python-contrib.readthedocs.io/en/latest/instrumentation/logging/logging.html | "This env var must be set to true in order to enable trace context injection"\[47\] | read 26 Dec 2026 |
| F34 | Aspire standalone default | No persistence | https://aspire.dev/dashboard/standalone/ | "The standalone dashboard defaults to no persistence"\[19\] | read 26 Dec 2026 |
| F35 | Aspire storage engine | SQLite | https://aspire.dev/dashboard/configuration/ | "Telemetry is stored in SQLite."\[20\] | read 26 Dec 2026 |
| F36 | Aspire OTLP security | Unauthenticated by default | https://github.com/dotnet/dotnet-docker/blob/main/README.aspire-dashboard.md | "Incoming OTLP telemetry is unauthenticated by default in standalone mode"\[18\] | read 26 Dec 2026 |
| F38 | otel-lgtm intended use | Dev, demo, test | https://grafana.com/docs/opentelemetry/docker-lgtm/ | "for self-managed development, demo, and testing environments"\[48\] | read 26 Dec 2026 |
| F40 | SigNoz minimum RAM | 4 GB small test install | https://signoz.io/docs/install/linux/ | "At least 4 GB of memory for a small test installation."\[49\] | read 26 Dec 2026 |
| F41 | JMC current version | 9.1.2, build 05, 14 Jan 2026 | https://jdk.java.net/jmc/9/ | "Build 05 (2026/1/14): General-Availability Release"\[50\] | 14 Jan 2026 |
| F42 | JMC runtime requirement | JDK 21+ | https://www.oracle.com/java/technologies/javase/jmc9-release-notes.html | "JMC 9.1 requires JDK 21 and later to run."\[51\] | read 26 Dec 2026 |
| F43 | Valkey latest | 9.2.2, 9 Dec 2026 | https://valkey.io/ | "Valkey 9.2.2 Released December 9, 2026"\[52\] | 9 Dec 2026 |
| F44 | Valkey client-side caching fix | SWAPDB invalidations in 9.0.9 | https://github.com/valkey-io/valkey/releases/tag/9.0.9 | "Send client tracking invalidations on SWAPDB"\[53\] | 9 Dec 2026 |
| F46 | Redis license (8.0+) | RSALv2 or SSPLv1 or AGPLv3 | https://redis.io/legal/licenses/ | "may select one of the following three license options"\[54\] | read 26 Dec 2026 |
| F48 | CodSpeed walltime runners | Bare-metal | https://codspeed.io/docs/features/macro-runners | "complement CodSpeed's CPU simulation by providing an environment where walltime measurements are reliable"\[3\] | read 26 Dec 2026 |
| F49 | CodSpeed walltime stability | CoV 0.56% | https://codspeed.io/docs/guides/codspeed-and-continuous-profilers | "Macro Runners dropped the coefficient of variation to 0.56%."\[4\] | read 26 Dec 2026 |
| F51 | CodSpeed pricing A | Team: $250/month credits | https://codspeed.io/pricing.md | "Includes $250/month in usage credits"\[55\] | read 26 Dec 2026 |
| F52 | CodSpeed pricing B | 600 min then $0.032/min | https://codspeed.io/pricing | "Macro runners usage$0.032/min after 600min/month"\[56\] | read 26 Dec 2026 |
| F53 | Bencher z-score test | Statistical threshold | https://bencher.dev/docs/explanation/thresholds/ | "measures the number of standard deviations (σ) a new Metric is from the mean"\[34\] | read 26 Dec 2026 |
| F54 | Bencher pending fix | Bessel's correction | https://bencher.dev/docs/reference/changelog/ | "Fix sample standard deviation for Z-score, t-test, and Log Normal Thresholds"\[57\] | read 26 Dec 2026 |
| F55 | semian version and license | 0.28.2, 27 May 2026, MIT | https://rubygems.org/gems/semian | "Bulkheading for Ruby with SysV semaphores"\[27\]\[58\] | 27 May 2026 |
| F56 | semian threaded caveat | Disable under threads | https://github.com/Shopify/semian | "Bulkheads should be disabled (pass bulkhead: false) in a threaded environment"\[26\] | read 26 Dec 2026 |
| F57 | cockatiel bulkhead | 4.0.0, 26 May 2026, MIT | https://www.npmjs.com/package/cockatiel | "A Bulkhead is a simple structure that limits the number of concurrent calls."\[28\] | 26 May 2026 |
| F59 | Go semaphore | x/sync v0.25.0, 15 Oct 2026, BSD-3-Clause | https://pkg.go.dev/golang.org/x/sync/semaphore | "blocking until resources are available or ctx is done"\[40\] | 15 Oct 2026 |
| F61 | Python asyncio.Semaphore | Blocks at zero; not thread-safe | https://docs.python.org/3/library/asyncio-sync.html | "when acquire() finds that it is zero, it blocks"\[32\] | read 26 Dec 2026 |
| F62 | PHP cross-process bulkhead | rasuvaeff/bulkhead v1.4.3, 27 Nov 2026, BSD-3-Clause | https://packagist.org/packages/rasuvaeff/bulkhead | "Cross-process concurrency limiter (bulkhead) for PHP-FPM, backed by Redis or APCu"\[31\] | 27 Nov 2026 |
| F63 | LLM exception handling study | 81/92 tasks incomplete | https://arxiv.org/pdf/2309.15606 | "abuse of try-catch"\[35\] | 2023 |

## 4. Findings

### 4.1 RFC 9457 in FastAPI, Express, Fastify, Django and Go

**Bottom line:** none of these five frameworks has turn-on-and-go RFC 9457 support from its own team today. Pick a small, well-scoped third-party package for FastAPI, or write your own ~50-line handler for Express and Go. The package landscape is fragmented and young, and choosing a dependency is riskier than writing the handler.

| Framework | Best option found | Turn it on | Validation errors | Version / date | License |
|---|---|---|---|---|---|
| FastAPI | `fastapi-problem-details` (g0di) or `fastapi-rfc9457` | `problem.init_app(app)` / `add_problem_handlers(app)` | Both convert `RequestValidationError` (422) automatically | fastapi-rfc9457 0.2.5 (date not found); fastapi-problem-details version not found | not found for either |
| FastAPI (alt.) | `fastapi-problem` (NRWLDev), `fastapi-faults` 0.1.0 | exception handler / registry | fastapi-faults: typed fault registry | fastapi-faults 0.1.0, Pre-Alpha | fastapi-faults MIT |
| Express | Hand-written error middleware; `@wthek/express-middleware` if you already use http-error-kit | `app.use(errorHandler)` last | You map your validator's errors into an `errors` extension yourself | not found | not found |
| Fastify | `@fastify/error` `createRFC9457Error` (team, release unverified); `@yeliex/fastify-problem-details` 1.4.3; `fastify-rfc9457` (fracabu) | `app.register(plugin)` | fastify-rfc9457 maps JSON Schema failures to one entry per field | yeliex 1.4.3 (~Apr 2026, inferred from "8 months ago") | @fastify/error MIT;\[41\] others not found |
| Django/DRF | `drf-canon` 0.1.0; `drf-standardized-responses` | DRF `EXCEPTION_HANDLER` setting / `ERROR_FORMAT="problem"` | drf-canon: `errors[]` with `location` and JSON Pointer per field | drf-canon 0.1.0 (date not found) | not found |
| Go net/http | `kartaladev/prblm` (stdlib only), `nussjustin/problem`, `neocotic/go-problem`, `alpineworks.io/rfc9457` | wrap handlers (`h.Wrap`, `problem.Handler(mux)`) | Your own extension member | versions not found | not found |

**Notes and judgement:**
- **FastAPI:** a design proposal on FastAPI's own discussions board counts "at least six" independent third-party packages.\[7\] That points to strong demand and no winner. Until FastAPI ships the roadmap item, prefer a package that also documents Problem Details in OpenAPI (`fastapi-rfc9457` claims this) and that leaves your existing `HTTPException` usage alone.
- **Express:** `express-http-problem-details` is built on RFC 7807 wording.\[6\] Do not recommend it as "RFC 9457" without checking. Express's official error-handling guide (expressjs.com/en/security/error-handling/) says that "In Express 5, a rejected promise from a handler or middleware is passed to next(err) for you". In Express 4 you call `next(err)` yourself or use a wrapper.
- **Fastify:** the strongest signal of team ownership among the five frameworks. PR #176 to `fastify/fastify-error` adds `createRFC9457Error(code, message, statusCode, {type, title})` and `toProblemDetails(instance, details)`.\[12\] However, the README we fetched does not yet show the section, so treat it as unreleased until npm shows it (contested, §9).\[41\] Fastify's maintainers initially declined to list the yeliex plugin for apparent lack of tests (fastify/fastify PR #6546); it now appears on the ecosystem page.\[11\]\[59\]
- **Go:** pick one of the small modules for its API shape, or write roughly 30 lines: set `Content-Type: application/problem+json`, write the status, and encode a struct with `type,title,status,detail,instance` plus extensions.

### 4.2 Sampling logs and traces without losing errors

**Bottom line:** for a single server, run one OpenTelemetry Collector (contrib distribution) with `memory_limiter → tail_sampling → batch` for traces. Use a `status_code: ERROR` policy, a latency policy and a small probabilistic baseline. Send logs unsampled, or filter them by severity, never by trace sampling.

**The processor:**
- **Status:** "beta: traces". It ships in the contrib and k8s distributions. A maintainer said in 2023 that no date is proposed for stable. Beta means the configuration is "deemed stable", but breaking changes are still possible.\[36\]\[44\]
- **Latest Collector-contrib version seen:** 0.166.0, from a secondary source dated 1 Dec 2026.\[60\] Exact release date not found.
- **Policies** visible in the README example: `always_sample`, `latency` (with `upper_threshold_ms`), `numeric_attribute`, `probabilistic`, `status_code`, `string_attribute`, `span_count`, `and`, `not`, plus `drop` and `composite` (secondary source).\[61\]\[62\]
- **Composition:** policies combine as OR. A policy that doesn't match returns no decision, so a later policy can still keep the trace (secondary: Honeycomb).\[17\]
- **Deprecation:** `invert_match` is deprecated in favour of `drop`/`not` (secondary source).\[63\]
- **Memory cost:** the processor holds up to `num_traces` traces in memory for `decision_wait` (example default 10s). The budget therefore scales with spans per second × `decision_wait` × average span size. Size `num_traces` above `expected_new_traces_per_sec × decision_wait` with headroom. The README also has a `decision_cache` (`sampled_cache_size`, `non_sampled_cache_size`) for late spans. If `sampling_trace_dropped_too_early` rises above zero, raise `num_traces` or shorten `decision_wait` (secondary).\[63\] No official bytes-per-span figure was found.
- **Trace affinity:** with more than one Collector, you need a load-balancing exporter tier routed by trace ID, because all spans of a trace must reach one instance.\[37\]
- **Adaptive sampling:** `adaptive_tail_sampling` is a separate processor. Its contrib README says "Stability | alpha: traces", and PR #51712 (labelled 2 Oct 2026) marked it alpha and added it to the contrib distribution. According to secondary sources, it attaches sampling probabilities so that counts can be re-weighted, which `tail_sampling` cannot do.

**Head against tail:**
- Head sampling, for example `parentbased_traceidratio`, decides when the root span starts. It is cheap, needs no buffering, and is consistent across services through the W3C `traceparent` sampled flag.
- It cannot know whether the request will fail, so at any ratio below 100% it drops some error traces.
- Tail sampling sees the finished trace. It costs memory and latency in the Collector, and it requires trace affinity.
- A common hybrid is 100% head sampling in the SDK, so everything is recorded, with tail sampling at the Collector. Errors are only safe if the SDK sends everything.

**How a log record follows its trace's sampling decision:**
- An OpenTelemetry log record emitted inside an active span carries `TraceId`, `SpanId` and `TraceFlags` (secondary: Uptrace). Python adds `otelTraceSampled` to every record.\[64\]\[65\]
- Libraries differ on whether they stamp unsampled contexts. Keboola's bundle writes IDs "for every valid span context, unsampled ones included".\[66\]
- No standard Collector mechanism was found that drops logs because their trace was dropped by *tail* sampling. Tail decisions happen after the logs have already passed through.
- **Recommendation:** do not sample logs by trace. Keep all WARN/ERROR logs, and sample or drop DEBUG/INFO by severity. A log whose trace was dropped still shows its `trace_id`, which is useful even when the trace itself is gone.

**Small setup for one server, no paid service.** App SDK → local Collector on 4317/4318 → `grafana/otel-lgtm` (whose own Collector listens on 4317/4318, so it is published on other host ports here):\[67\]

```yaml
# otelcol-contrib config (tail sampling in front of otel-lgtm)
receivers:
  otlp:
    protocols:
      grpc: { endpoint: 0.0.0.0:4317 }
      http: { endpoint: 0.0.0.0:4318 }
processors:
  memory_limiter: { check_interval: 1s, limit_mib: 400, spike_limit_mib: 100 }
  tail_sampling:
    decision_wait: 10s
    num_traces: 50000
    expected_new_traces_per_sec: 200
    policies:
      - { name: keep-errors, type: status_code, status_code: { status_codes: [ERROR] } }
      - { name: keep-slow,   type: latency,     latency: { threshold_ms: 1000 } }
      - { name: baseline,    type: probabilistic, probabilistic: { sampling_percentage: 10 } }
  batch: {}
exporters:
  otlphttp: { endpoint: http://lgtm:4318 }
service:
  pipelines:
    traces:  { receivers: [otlp], processors: [memory_limiter, tail_sampling, batch], exporters: [otlphttp] }
    logs:    { receivers: [otlp], processors: [memory_limiter, batch], exporters: [otlphttp] }
    metrics: { receivers: [otlp], processors: [memory_limiter, batch], exporters: [otlphttp] }
```

Set the SDKs to `OTEL_TRACES_SAMPLER=parentbased_always_on`, so the tail sampler sees every trace. The field names follow the README example; the `memory_limiter` values are our sizing suggestion, not a documented default.

### 4.3 Telemetry for a small program

**Bottom line:**
- **Desktop tool or single-process internal app:** structured JSON logs to a file, with a trace ID or request ID field, are the least that still answers questions.
- **Internal web app:** add the OpenTelemetry SDK and point it at the Aspire dashboard during development. Graduate to `grafana/otel-lgtm` or SigNoz only when you need retention and alerting.

| Option | What you get | Memory / footprint | Version | License | Fit |
|---|---|---|---|---|---|
| Plain JSON logs (stdlib or library) | Searchable events, no traces or metrics | Negligible | n/a | n/a | Desktop tools, CLIs, tiny services |
| Aspire dashboard (standalone container) | Logs, traces, metrics UI over OTLP\[68\] | Bounded by telemetry limits; defaults 100,000 logs/traces (secondary)\[69\] | image `mcr.microsoft.com/aspire/dashboard`; featured tag "17" in dotnet-docker README; 13.6.0 dated 29 Sep 2026 (secondary): **version numbering contested**\[18\]\[19\]\[69\] | not found this run | Development and short-term diagnostics\[18\] |
| `grafana/otel-lgtm` | Collector + Prometheus + Tempo + Loki + Pyroscope + Grafana, one container\[21\] | Image ≈926 MB compressed (amd64); RAM figure not found\[22\] | 0.44.0 | not found this run | Dev, demo, test (vendor says not production)\[23\] |
| SigNoz (self-hosted) | Unified traces, metrics, logs on ClickHouse, with alerting | ≥4 GB RAM for a small test install (official); 8–16 GB recommended (secondary) | not found | MIT Expat, except the `ee` folder under the SigNoz Enterprise license (maintainer, GitHub Discussion #4231); `ee` code needs a subscription for production use | Small production with retention |

**Judgement:**
- The Aspire dashboard is the lowest-friction OpenTelemetry viewer: one `docker run`, any language.\[70\]
- Do not expose its OTLP port beyond localhost, because ingestion is unauthenticated by default.\[18\]
- Since the SQLite change it can keep history across restarts (Run/Resume modes), but it is still not a production backend.\[19\]
- `otel-lgtm` is the right next step when you want Grafana dashboards and PromQL/LogQL/TraceQL. Grafana itself positions it for development and test only.\[23\]\[67\]

### 4.4 Trace IDs in Monolog, semantic_logger, Python logging and Go slog

| Logger | Official / OTel-maintained path | Version | Minimal setup |
|---|---|---|---|
| Python `logging` | `opentelemetry-instrumentation-logging` (OTel contrib) | not found | `export OTEL_PYTHON_LOG_CORRELATION=true` then use `%(otelTraceID)s %(otelSpanID)s` in the format, or `LoggingInstrumentor().instrument(inject_trace_context=True)` to keep your own format\[47\]\[71\] |
| Go `log/slog` | `go.opentelemetry.io/contrib/bridges/otelslog` (OTel contrib, "experimental-bridge" set)\[72\] | v0.21.0 (2 Oct 2026); v0.21.1 (Dec 2026, secondary); needs Go ≥ 1.26\[46\]\[73\]\[74\] | `logger := otelslog.NewLogger("app")`; log with `logger.InfoContext(ctx, "msg")` so the span in `ctx` is attached (verify against package docs) |
| PHP Monolog | `open-telemetry/opentelemetry-logger-monolog` handler (OTel contrib); PSR-3 auto-instrumentation\[1\]\[38\] | not found | `$logger->pushHandler(new \OpenTelemetry\Contrib\Logs\Monolog\Handler(Globals::loggerProvider(), 'info'));` or, for IDs in your own JSON lines, `OTEL_PHP_PSR3_MODE=inject`\[38\]\[75\] |
| Ruby semantic_logger | First-party `appender: :otlp` (v6; no OTel gems); `:json` formatter writes `trace_id`/`span_id` (PR #624)\[39\]\[76\] | semantic_logger version not found | `SemanticLogger.add_appender(appender: :otlp)`; for files, a `:json` formatter with `opentelemetry-api` loaded |

**Caveats:**
- **Python:** with correlation off, a format that names `otelTraceID` raises `ValueError` on every line. Turning correlation on also calls `logging.basicConfig()` and sets INFO level (secondary: Traceway).\[77\]\[78\]
- **Monolog:** a record written outside an active span (CLI scripts, workers) has no trace ID.\[45\]
- **Go:** otel-go v1.48.0 moved `otel/log/global` into a deprecated compatibility module (secondary: a Japanese-language Renovate review).\[73\] Keep all `go.opentelemetry.io/otel*` modules on one release set.\[72\]
- **semantic_logger:** our sources show v6 behaviour; the gem's release number and date were not found.

### 4.5 Limiting the damage of one slow dependency

**Bottom line:** every bulkhead needs two parts: a per-dependency concurrency cap that *rejects* quickly when full, and a timeout on the call itself. A bare semaphore gives you only the first, and only if you use its non-blocking form.

| Language | Recommended means | Version / date | License | What the docs promise |
|---|---|---|---|---|
| Go | `golang.org/x/sync/semaphore` (`TryAcquire`), `errgroup.SetLimit` | v0.25.0, 15 Oct 2026\[40\] | BSD-3-Clause | Acquire blocks "until resources are available or ctx is done"\[40\] |
| Python | `asyncio.Semaphore` + `asyncio.wait_for`/`asyncio.timeout` | stdlib (3.15.3 docs) | PSF | Blocks at zero; "Not thread-safe". No rejection or queue bound\[32\] |
| Python (lib) | `bulklink` 0.6.0 (new; its deadline "limits admission only")\[79\] | date/license not found | not found | Bounded concurrency with a FIFO waiting room\[80\] |
| Node.js | `cockatiel` `bulkhead(limit, queue)` + `timeout`; or `p-limit` | 4.0.0 (26 May 2026); p-limit 7.3.3 (18 Sep 2026)\[81\]\[82\] | MIT / MIT | Throws `BulkheadRejectedError` when execution and queue slots are full\[28\]\[83\] |
| Ruby | Shopify `semian` | 0.28.2, 27 May 2026; Ruby ≥ 3.2\[27\] | MIT | Server-wide SysV-semaphore tickets; Linux-only; disable under threaded servers such as Puma\[26\]\[84\] |
| PHP | `rasuvaeff/bulkhead` (Redis/APCu, cross-process) | v1.4.3, 27 Nov 2026; PHP 8.3–8.6\[31\] | BSD-3-Clause | Caps simultaneous calls across the PHP-FPM worker pool. Small project (2,897 installs)\[31\] |

`ackintosh/ganesha` is only a circuit breaker. `pybreaker`, `aiobreaker` and `stamina` offer no bulkhead: the first two are circuit breakers and stamina does retries. That last point comes from the subagent's prior knowledge and was not re-checked.

**Working code:**

```go
// Go: reject fast when the DB lane is full; bound the call itself
var dbLane = semaphore.NewWeighted(10)
var ErrBulkheadFull = errors.New("db bulkhead full")

func queryDB(ctx context.Context) error {
    if !dbLane.TryAcquire(1) {
        return ErrBulkheadFull
    }
    defer dbLane.Release(1)
    ctx, cancel := context.WithTimeout(ctx, 2*time.Second)
    defer cancel()
    _, err := db.ExecContext(ctx, "SELECT 1")
    return err
}
```

```python
# Python asyncio: short wait for a slot, then a hard timeout on the call
sem = asyncio.Semaphore(10)

class BulkheadFull(Exception): ...

async def call_payments(client, url):
    try:
        await asyncio.wait_for(sem.acquire(), timeout=0.05)
    except TimeoutError:
        raise BulkheadFull("payments")
    try:
        return await asyncio.wait_for(client.get(url), timeout=2.0)
    finally:
        sem.release()
```

```js
// Node.js with cockatiel: 10 concurrent, 20 queued, 2 s timeout
import { bulkhead, timeout, wrap, TimeoutStrategy } from 'cockatiel';
const policy = wrap(bulkhead(10, 20), timeout(2000, TimeoutStrategy.Aggressive));
const res = await policy.execute(({ signal }) => fetch(url, { signal }));
```

```ruby
# Ruby with semian: bulkhead only (verify option names against the README)
Semian.register(:payments, tickets: 5, timeout: 0.5, circuit_breaker: false)
Semian[:payments].acquire { http.get("/charge") }
```

For PHP no code is given, because the library's API was not checked. The point is architectural: each PHP-FPM worker is a separate process, so an in-process counter limits nothing, and the cap must live in Redis or APCu.\[31\]\[85\]

### 4.6 Java and browser profiling (partial)

- **JDK Mission Control:** current version 9.1.2, build 05, GA on 14 Jan 2026. It supersedes 9.1.1, ships for Linux, macOS and Windows, needs JDK 21+, and needs Eclipse 2025-06 (4.36)+ as a plug-in. It reads recordings from JDK 7u40+ and OpenJDK 8u272+.\[50\]\[51\]
- **JFR commands:** starting and reading a recording (`-XX:StartFlightRecording`, `jcmd <pid> JFR.start`, the `jfr` tool) was **not sourced** this run.
- **Chrome DevTools:** the Performance panel was **not covered**.

### 4.7 Choosing a collection for speed

Not covered (see §9).

### 4.8 Shared caches (partial)

- **Valkey:** latest 9.2.2 (9 Dec 2026). Supported lines on that date: 9.1.5, 9.0.9, 8.1.13, 8.0.14 and 7.2.17. 9.2 adds forkless snapshots and B+ tree-backed large sorted sets. 9.0.9 fixes client-tracking invalidation on `SWAPDB`, which matters for client-side caching.\[52\]\[53\] End-of-support dates per line: not found.
- **Redis:** the license for 8.0+ is a tri-license, RSALv2 or SSPLv1 or AGPLv3, at the user's choice. 7.2 and earlier are BSD-3-Clause, and 7.4 is RSALv2/SSPLv1 only. The current stable version is 8.12.1 (4 Dec 2026; secondary, Wikipedia). The Redict fork was deprecated in Nov 2026, with 7.3.6 as its final release (secondary).\[54\]\[86\]
- **Not covered:** Memcached's version, per-key locks, caching a miss, TTL jitter and Go in-process cache libraries.

### 4.9 Benchmarks in CI as a service

| Service | Method | Statistical test? | Price |
|---|---|---|---|
| CodSpeed | CPU simulation on your runner (per CodSpeed's CPU Simulation docs, it "does not include system calls in the measurement"); walltime on bare-metal Macro Runners; memory (eBPF) | **not found**. The docs claim low variance, not a significance test | **Contested between its own pages.** `/pricing`: Free (≤5 users, 600 macro-runner min/month) and Pro at $15/user/month annual or $20 monthly, then $0.032/min. `/pricing.md`: Hobby with $50 monthly credits, Team with $250/month credits, Enterprise custom. Ryzen 9950X runner $0.06/min (Macro Runners page) vs $0.064/min (profilers guide) |
| Bencher | Tracks any benchmark harness output; thresholds per branch, testbed and measure | **Yes**: t-test, z-score, log-normal, IQR, delta-IQR, plus percentage and static\[34\]\[57\] | not found this run |

Bencher's pending v0.6.14 corrects the standard deviation to use n − 1 (Bessel's correction), so existing z, t and log-normal boundaries will widen slightly.\[57\]

**Judgement:**
- Use CodSpeed's simulation for CPU-bound Rust, Python, C++ and Node code on free runners.\[4\]
- Use walltime on Macro Runners for Go, JVM, I/O-bound or concurrent code.\[4\]
- Use Bencher when you want a stated statistical test and self-hosting.

### 4.10 Errors AI-written code gets wrong

| Study | Measured | Sample | Effect | Year | Replicated? |
|---|---|---|---|---|---|
| arXiv:2309.15606 ("From Misuse to Mastery…") | Exception-handling defects in ChatGPT code | 92 coding tasks | Incomplete handling in 81/92 (88.04%); incorrect handling 4/92 (4.35%); "abuse of try-catch" named as a category\[35\] | 2023 | Not found |
| arXiv:2503.20197 (robustness of LLM code) | Robustness vs human code, CoderEval, 4 code LLMs | CoderEval benchmark | 43.1% of generated code less robust on average; 70% of issues in the first line\[87\] | 2025 | Not found |
| arXiv:2410.06949 (Seeker) | GPT-4 exception handling vs human fixes | fragile-code set (size not captured) | 63% robustness gap; ~41.2% "Distorted Handling"\[88\] | 2024 | Not found |
| arXiv:2508.14727 | SonarQube bugs in Java from 5 LLMs | 5 models | Exception-handling bugs 11.6–16.75% of each model's bugs\[89\] | 2025 | Not found |
| arXiv:2608.00661 ("Unreliable in Practice?") | Compile and runtime errors | 86,726 errors, 7 LLMs, 4 languages\[90\] | Left timeouts out (future work)\[90\] | 2026 | n/a |

No paper was found that measures missing timeouts or invented error types directly. None of these papers reports a standardised effect size; they report percentages.

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| otelcol-contrib `tail_sampling` | Tail sampling | contrib 0.166.0 (secondary) | not found | `docker run otel/opentelemetry-collector-contrib` | Apache-2.0 (project) | https://pkg.go.dev/github.com/open-telemetry/opentelemetry-collector-contrib/processor/tailsamplingprocessor |
| otelslog | slog → OTel bridge | v0.21.1 | Dec 2026 (v0.21.0: 2 Oct 2026) | `go get go.opentelemetry.io/contrib/bridges/otelslog` | Apache-2.0, BSD-3-Clause | https://pkg.go.dev/go.opentelemetry.io/contrib/bridges/otelslog |
| opentelemetry-instrumentation-logging | Python trace IDs in logs | not found | not found | `pip install opentelemetry-instrumentation-logging` | Apache-2.0 (project) | https://opentelemetry-python-contrib.readthedocs.io/en/latest/instrumentation/logging/logging.html |
| Aspire dashboard | OTLP viewer | tag 17 (dotnet-docker README); 13.6.0 (secondary) | 29 Sep 2026 (13.6.0, secondary) | `docker run -p 18888:18888 -p 4317:18889 mcr.microsoft.com/aspire/dashboard:latest` | not found | https://aspire.dev/dashboard/standalone/ |
| grafana/otel-lgtm | All-in-one OTel backend | 0.44.0 | not found | `docker run -p 3000:3000 -p 4317:4317 -p 4318:4318 grafana/otel-lgtm` | not found | https://hub.docker.com/r/grafana/otel-lgtm/tags |
| JDK Mission Control | JFR analysis | 9.1.2 | 14 Jan 2026 | `brew install --cask jdk-mission-control` | not found | https://jdk.java.net/jmc/9/ |
| Valkey | Cache/KV server | 9.2.2 | 9 Dec 2026 | `docker run valkey/valkey` | BSD-3-Clause (secondary) | https://valkey.io/ |
| Redis Open Source | Cache/KV server | 8.12.1 (secondary) | 4 Dec 2026 | `docker run redis` | RSALv2/SSPLv1/AGPLv3 | https://redis.io/legal/licenses/ |
| semian | Ruby bulkhead + circuit breaker | 0.28.2 | 27 May 2026 | `gem install semian` | MIT | https://rubygems.org/gems/semian |
| cockatiel | Node resilience (bulkhead) | 4.0.0 | 26 May 2026 | `npm i cockatiel` | MIT | https://www.npmjs.com/package/cockatiel |
| p-limit | Node concurrency limit | 7.3.3 | 18 Sep 2026 | `npm i p-limit` | MIT | https://www.npmjs.com/package/p-limit |
| golang.org/x/sync | Go semaphore / errgroup | v0.25.0 | 15 Oct 2026 | `go get golang.org/x/sync` | BSD-3-Clause | https://pkg.go.dev/golang.org/x/sync/semaphore |
| rasuvaeff/bulkhead | PHP cross-process bulkhead | v1.4.3 | 27 Nov 2026 | `composer require rasuvaeff/bulkhead` | BSD-3-Clause | https://packagist.org/packages/rasuvaeff/bulkhead |

## 6. Changing in the next 12 months

- **semantic_logger v7** removes `appender: :open_telemetry`, and using it raises an error naming `:otlp`.\[25\] Migrate now (issue #648). The v7 date was not found.
- **otel-go v1.48.0** moved `go.opentelemetry.io/otel/log/global` to a deprecated compatibility module (secondary).\[73\] Expect import-path churn for anyone calling it directly.
- **Collector `tail_sampling`:** `invert_match` is deprecated in favour of `drop`/`not`, and external storage sits behind a feature gate (secondary).\[63\] `adaptive_tail_sampling` is heading through alpha.\[17\]
- **Bencher v0.6.14** (pending): statistical thresholds widen slightly because of the Bessel's-correction fix. Active thresholds are capped at 64 per branch, testbed and measure.\[57\]
- **FastAPI:** RFC 9457 errors are on the roadmap, with no date.\[7\] A built-in would make third-party packages unnecessary.
- **Fastify:** `createRFC9457Error` in `@fastify/error`.\[12\] Watch for the npm release.
- **Aspire dashboard:** the image repository moved from `mcr.microsoft.com/dotnet/aspire-dashboard` to `mcr.microsoft.com/aspire/dashboard`.\[19\] Pin the new name.
- **Valkey:** five older lines were still patched on 9 Dec 2026, from 7.2.17 to 9.1.5.\[52\] No published end-of-support dates were found, so we cannot flag any line as ending within 12 months.
- **Redict:** deprecated in Nov 2026, final release 7.3.6 (secondary).\[86\] Remove any recommendation of it.
- **End-of-support dates** for every other tool in §5: not found.

## 7. Common mistakes, including AI assistants'

1. **Calling an RFC 7807 package "RFC 9457 compliant".** For example, `express-http-problem-details` is documented against RFC7807.\[6\]
2. **Returning `application/json` for problem bodies.** RFC 9457 defines `application/problem+json`.\[5\]
3. **Assuming FastAPI, Express or Django already emit Problem Details.** They don't. ASP.NET Core and Spring are the frameworks that do (FastAPI discussion #16359).\[7\]
4. **Running tail sampling behind a round-robin load balancer.** Spans of one trace land on different Collectors and error traces are lost. All spans must reach one instance.\[37\]
5. **Head-sampling at 10% in the SDK and expecting the Collector to keep all errors.** The dropped 90% never arrive.
6. **Undersized `num_traces`**, which evicts traces before their decision. Watch `sampling_trace_dropped_too_early` (secondary).\[63\]
7. **Using `%(otelTraceID)s` without `OTEL_PYTHON_LOG_CORRELATION=true`,** which raises a `ValueError` per line (secondary).\[78\]
8. **Expecting trace IDs on Monolog records written outside a span**, such as cron and CLI jobs.\[45\]
9. **Mixing otel-go module versions** (secondary: tamperan.com, Aug 2026). Contrib releases lag core, so the newest `otel/log` and the newest `otelslog` can come from different release sets.\[72\]
10. **Putting trace IDs or request IDs in metric labels**, which explodes cardinality.\[91\]
11. **Exposing the Aspire dashboard's OTLP port.** Ingestion is unauthenticated by default.\[18\]
12. **Treating `grafana/otel-lgtm` or Aspire as production backends.** Both vendors say development and test.\[19\]\[23\]\[68\]
13. **Using a plain blocking semaphore as a "bulkhead".** Waiters pile up behind a slow dependency, which is the failure the pattern exists to prevent. Use `TryAcquire` or a short acquire timeout, plus a call timeout.
14. **Enabling semian bulkheads under Puma threads**, or on macOS. Its README says to disable them under threads, and they are Linux-only.\[26\]
15. **In-process counters in PHP-FPM.** They limit nothing across workers.\[31\]
16. **AI assistants: incomplete or wrong exception handling.** This was found in 88% and 4% of tasks respectively in arXiv:2309.15606, along with "abuse of try-catch", meaning broad catches. arXiv:2503.20197 lists "Missing Error Handling" as a defect class.\[35\]\[92\]
17. **Running CodSpeed's CPU simulation on I/O-heavy benchmarks.** CodSpeed's CPU Simulation docs say it "does not include system calls in the measurement", so network cost is missing from the measured number, though it still shows in the trace view.

## 8. Sources and licenses

Licenses marked "not found" were not checked this run. For those, quote at most a short excerpt with attribution (fair use / quotation right), paraphrase freely with attribution, and do not copy code without checking the repository's LICENSE file.

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| IETF RFC 9457 (datatracker) | IETF Trust Legal Provisions; code components Revised BSD | Yes, short | Yes | Code components: yes, with BSD notice | "RFC 9457, IETF" + URL |
| OpenTelemetry docs and collector-contrib, python-contrib, go-contrib | Apache-2.0 (code); docs site license not verified this run | Yes, short | Yes | Yes (Apache-2.0 code), keep NOTICE | "OpenTelemetry Authors" + URL |
| fastify/fastify-error | MIT | Yes | Yes | Yes, keep MIT notice | "Fastify contributors, MIT" |
| fastapi/fastapi discussions | MIT (repo); discussion posts are user content | Short only | Yes | No | Author + URL |
| Third-party RFC 9457 packages (PyPI, npm, Go modules listed in §4.1) | not found (fastapi-faults: MIT) | Short only | Yes | Check LICENSE first | Package + URL |
| semantic_logger repo/docs | not found this run | Short only | Yes | Check LICENSE first | "semantic_logger, Reid Morrison" + URL |
| Aspire docs (aspire.dev), dotnet-docker README | not found this run | Short only | Yes | Check first | "Microsoft Aspire docs" + URL |
| Grafana docs, docker-otel-lgtm | not found this run | Short only | Yes | Check LICENSE first | "Grafana Labs" + URL |
| SigNoz docs | not found | Short only | Yes | No | "SigNoz" + URL |
| CodSpeed docs/pricing | Proprietary (all rights reserved assumed) | Short only | Yes | No | "CodSpeed" + URL |
| Bencher docs | not found | Short only | Yes | Check first | "Bencher" + URL |
| Oracle / jdk.java.net JMC pages | Oracle terms | Short only | Yes | No | "Oracle" + URL |
| valkey.io, Valkey GitHub releases | Valkey code BSD-3-Clause (secondary); site content not found | Short only | Yes | Code: BSD notice | "Valkey contributors" + URL |
| redis.io legal/blog | Redis Ltd. site terms | Short only | Yes | No | "Redis Ltd." + URL |
| semian (Shopify) | MIT | Yes | Yes | Yes, keep MIT notice | "Shopify, MIT" |
| cockatiel, p-limit | MIT | Yes | Yes | Yes, keep MIT notice | Package authors |
| golang.org/x/sync | BSD-3-Clause | Yes | Yes | Yes, keep BSD notice | "The Go Authors" |
| Python docs | PSF documentation license (not re-verified) | Yes, short | Yes | Examples: yes, with attribution | "Python Software Foundation" |
| rasuvaeff/bulkhead | BSD-3-Clause | Yes | Yes | Yes, keep BSD notice | Package author |
| arXiv papers (2309.15606, 2503.20197, 2410.06949, 2508.14727, 2608.00661) | Per-paper arXiv license (not checked) | Short only | Yes | No | Authors, title, arXiv ID |
| Secondary: Honeycomb, Dash0, Uptrace, oneuptime, dev.to, Traceway, startdebugging, devkraken, tamperan, Wikipedia (CC BY-SA 4.0) | Mostly not found; Wikipedia CC BY-SA 4.0 | Short only | Yes | No (Wikipedia: share-alike) | Site + URL, labelled "secondary" |

## 9. Not found, contested, not covered

**Quotation limit:** to respect copyright, each quote in this report is a short excerpt under 15 words, with at most one quote per source. Everything else is paraphrased, so quotes are excerpts of the sentence relied on, not the full sentence.

**Contested:**
- **`@fastify/error` `createRFC9457Error`:** the search index shows it in the README and in PR #176 (9 Nov 2026). The README we fetched on 26 Dec 2026 shows only `createError`.\[41\] Treat it as unreleased until it appears on npm.
- **CodSpeed pricing:** `codspeed.io/pricing` (Free/Pro, $15–20 per user, 600 free minutes then $0.032/min) vs `codspeed.io/pricing.md` (Hobby $50 credits / Team $250 credits / Enterprise). The Ryzen runner is $0.06/min on the Macro Runners page vs $0.064/min in the profilers guide.
- **SigNoz license (resolved):** SigNoz maintainer prashant-shahi wrote in GitHub Discussion #4231 (13 Dec 2023) that the `ee` folder is under the SigNoz Enterprise license and the rest of the code under the MIT Expat license. Code in `ee` may be used in production only with a SigNoz subscription. Apache-2.0 applies only to side repositories such as SigNoz/dashboards. The root LICENSE file was not fetched.
- **SigNoz RAM:** 4 GB minimum (official docs) vs 8 GB minimum (ossalt, secondary) vs 16 GB for homelab (devtoolbox, secondary).\[49\]\[93\]\[94\]
- **Aspire dashboard version:** 13.6.0 (secondary) vs featured tag "17" (dotnet-docker README). Also, the Docker Hub mirror text says in-memory storage, while aspire.dev says SQLite.\[18\]\[20\]\[69\]\[95\] The aspire.dev page is the newer and primary one.

**Not found:**
- Versions, release dates or licenses for: fastapi-problem-details, fastapi-problem, the Go Problem Details modules, opentelemetry-instrumentation-logging, opentelemetry-logger-monolog, semantic_logger v6, and SigNoz.
- The exact release date of Collector-contrib 0.166.0.
- RAM needs for `otel-lgtm`.
- An official per-span memory figure for `tail_sampling`.
- A standard mechanism to drop logs when their trace is tail-sampled out.
- Bencher's price.
- Whether CodSpeed runs a statistical test.
- End-of-support dates for Valkey lines and for most tools.
- Studies measuring missing timeouts or invented error types in AI code.
- Replications of any AI error-handling study.

**Not verified:** belief C7 (SET NX EX locks do not guarantee a single holder).

**Not covered (search budget exhausted):**
- Q6: starting and reading JFR recordings, and the Chrome DevTools Performance panel.
- Q7: Microsoft .NET and Oracle Java collection guidance, including frozen and concurrent types.
- Q8: per-key locks, client-side caching specifics, negative caching, TTL jitter, Memcached's version and Go in-process cache libraries.

## Sources

1. [PHP OpenTelemetry: Auto-Instrumentation Setup](https://oneuptime.com/integrations/opentelemetry/php)
2. [semantic\_logger/docs/appenders.md at main · reidmorrison/semantic\_logger · GitHub](https://github.com/reidmorrison/semantic_logger/blob/main/docs/appenders.md)
3. [Macro Runners - CodSpeed Docs](https://codspeed.io/docs/features/macro-runners)
4. [CodSpeed and continuous profilers - CodSpeed Docs](https://codspeed.io/docs/guides/codspeed-and-continuous-profilers)
5. [RFC 9457 Problem Details for HTTP APIs July 2023](https://datatracker.ietf.org/doc/html/rfc9457)
6. [GitHub - PDMLab/express-http-problem-details: Express middleware to create HTTP Problem Details (RFC7807) by convention · GitHub](https://github.com/PDMLab/express-http-problem-details)
7. [RFC 9457 Problem Details support (from the roadmap) — design proposal · fastapi/fastapi · Discussion #16359 · GitHub](https://github.com/fastapi/fastapi/discussions/16359)
8. [fastapi-rfc9457 · PyPI](https://pypi.org/project/fastapi-rfc9457/0.2.5/)
9. [fastapi problem details](https://pypi.org/project/fastapi-problem-details)
10. [Stop Returning \`{error: "Something went wrong"}\`: RFC 9457 Problem Details for HTTP APIs](https://the-practical-developer.online/posts/problem-details-rfc9457-http-api-errors/)
11. [Ecosystem — Fastify plugins](https://fastify.dev/ecosystem/)
12. [feat: add createRFC9457Error factory for RFC 9457 problem details by hakarrr · Pull Request #176 · fastify/fastify-error · GitHub](https://github.com/fastify/fastify-error/pull/176)
13. [drf-canon · PyPI](https://pypi.org/project/drf-canon/)
14. [sde-agent-skills/api-error-responses/references/rfc-9457-problem-details.md at main · Syncobit/sde-agent-skills · GitHub](https://github.com/Syncobit/sde-agent-skills/blob/main/api-error-responses/references/rfc-9457-problem-details.md)
15. [GitHub - Yosef-AlSabbah/drf-standardized-responses: A Django app for Django REST Framework that provides consistent, standardized API responses, pagination, and error handling out of the box — ensuring predictable and clean JSON across your API. · GitHub](https://github.com/Yosef-AlSabbah/drf-standardized-responses)
16. [GitHub - kartaladev/prblm: Render Go errors as RFC 9457 problem details for net/http (module github.com/kartaladev/prblm) · GitHub](https://github.com/kartaladev/prblm)
17. [How Adaptive Tail Sampling Works in the OTel Collector](https://www.honeycomb.io/blog/how-adaptive-tail-sampling-works)
18. [dotnet-docker/README.aspire-dashboard.md at main · dotnet/dotnet-docker · GitHub](https://github.com/dotnet/dotnet-docker/blob/main/README.aspire-dashboard.md)
19. [Standalone Aspire dashboard for OpenTelemetry · Aspire](https://aspire.dev/dashboard/standalone/)
20. [Aspire dashboard configuration reference · Aspire](https://aspire.dev/dashboard/configuration/)
21. [docker-otel-lgtm/AGENTS.md at main · grafana/docker-otel-lgtm · GitHub](https://github.com/grafana/docker-otel-lgtm/blob/main/AGENTS.md)
22. [grafana/otel-lgtm - Docker Image](https://hub.docker.com/r/grafana/otel-lgtm/tags)
23. [Observability in under 5 seconds: Reflecting on a year of grafana/otel-lgtm](https://grafana.com/blog/observability-in-under-5-seconds-reflecting-on-a-year-of-grafana-otel-lgtm/)
24. [Deploy & Host SigNoz](https://railway.com/deploy/signoz-1)
25. [Remove appender: :open\_telemetry · Issue #648 · reidmorrison/semantic\_logger · GitHub](https://github.com/reidmorrison/semantic_logger/issues/648)
26. [GitHub - Shopify/semian: :monkey: Resiliency toolkit for Ruby for failing fast · GitHub](https://github.com/Shopify/semian)
27. [semian](https://rubygems.org/gems/semian)
28. [cockatiel - npm](https://www.npmjs.com/package/cockatiel)
29. [sync module - golang.org/x/sync - Go Packages](https://pkg.go.dev/golang.org/x/sync)
30. [p-limit - npm](https://www.npmjs.com/package/p-limit)
31. [rasuvaeff/bulkhead - Packagist.org](https://packagist.org/packages/rasuvaeff/bulkhead)
32. [Synchronization Primitives — Python 3.15.3 documentation](https://docs.python.org/3/library/asyncio-sync.html)
33. [ci: run CodSpeed benchmarks under the walltime instrument by thomasht86 · Pull Request #120 · thomasht86/httpr · GitHub](https://github.com/thomasht86/httpr/pull/120)
34. [Thresholds & Alerts with bencher run](https://bencher.dev/docs/explanation/thresholds/)
35. [From Misuse to Mastery: Enhancing Code Generation with Knowledge-Driven AI](https://arxiv.org/pdf/2309.15606)
36. [\<!-- status autogenerated section --\> Tail Sampling Processor](https://raw.githubusercontent.com/open-telemetry/opentelemetry-collector-contrib/main/processor/tailsamplingprocessor/README.md)
37. [otelcol.processor.tail\_sampling](https://grafana.com/docs/agent/latest/flow/reference/components/otelcol.processor.tail_sampling/)
38. [PHP Logging with Monolog: A Complete Guide · Dash0](https://www.dash0.com/guides/monolog-logging-php)
39. [Write the trace of each entry in the :json formatter by reidmorrison · Pull Request #624 · reidmorrison/semantic\_logger · GitHub](https://github.com/reidmorrison/semantic_logger/pull/624)
40. [semaphore package - golang.org/x/sync/semaphore - Go Packages](https://pkg.go.dev/golang.org/x/sync/semaphore)
41. <https://github.com/fastify/fastify-error>
42. [Release 0.1.0 · HeavyHand/drf-canon · GitHub](https://github.com/HeavyHand/drf-canon/releases/tag/v0.1.0)
43. [tailsamplingprocessor package - github.com/open-telemetry/opentelemetry-collector-contrib/processor/tailsamplingprocessor - Go Packages](https://pkg.go.dev/github.com/open-telemetry/opentelemetry-collector-contrib/processor/tailsamplingprocessor)
44. ["tail sampling" processor - Beta · open-telemetry/opentelemetry-collector-contrib · Discussion #18435 · GitHub](https://github.com/open-telemetry/opentelemetry-collector-contrib/discussions/18435)
45. [Send PHP and Laravel Logs to SigNoz with OpenTelemetry](https://signoz.io/docs/logs-management/send-logs/php-logs/)
46. [otelslog package - go.opentelemetry.io/contrib/bridges/otelslog - Go Packages](https://pkg.go.dev/go.opentelemetry.io/contrib/bridges/otelslog)
47. [OpenTelemetry Logging Instrumentation — OpenTelemetry Python Contrib documentation](https://opentelemetry-python-contrib.readthedocs.io/en/latest/instrumentation/logging/logging.html)
48. [Docker OpenTelemetry LGTM](https://grafana.com/docs/opentelemetry/docker-lgtm/)
49. [Install SigNoz on Linux with systemd - Self-Host Guide](https://signoz.io/docs/install/linux/)
50. [JMC 9.1.2 GA Release](https://jdk.java.net/jmc/9/)
51. [JDK Mission Control 9 Release Notes](https://www.oracle.com/java/technologies/javase/jmc9-release-notes.html)
52. [Valkey](https://valkey.io/)
53. [Release 9.0.9 · valkey-io/valkey · GitHub](https://github.com/valkey-io/valkey/releases/tag/9.0.9)
54. [Licenses](https://redis.io/legal/licenses/)
55. [CodSpeed pricing](https://codspeed.io/pricing.md)
56. [Pricing: Plans That Fit Your Workflow](https://codspeed.io/pricing)
57. [Bencher Changelog](https://bencher.dev/docs/reference/changelog/)
58. [semian/semian.gemspec at main · Shopify/semian · GitHub](https://github.com/Shopify/semian/blob/main/semian.gemspec)
59. [docs(ecosystem): add @yeliex/fastify-problem-details by yeliex · Pull Request #6546 · fastify/fastify · GitHub](https://github.com/fastify/fastify/pull/6546)
60. [Choose Fixed Policies or Alpha Adaptive Tail Sampling](https://oneuptime.com/blog/post/2026-12-01-choose-fixed-or-adaptive-tail-sampling/view)
61. [opentelemetry-collector-contrib/processor/tailsamplingprocessor/README.md at main · open-telemetry/opentelemetry-collector-contrib · GitHub](https://github.com/open-telemetry/opentelemetry-collector-contrib/blob/main/processor/tailsamplingprocessor/README.md)
62. [tailsamplingprocessor package - github.com/asserts/opentelemetry-collector-contrib/processor/tailsamplingprocessor - Go Packages](https://pkg.go.dev/github.com/asserts/opentelemetry-collector-contrib/processor/tailsamplingprocessor)
63. [Tail sampling rules in the OpenTelemetry Collector: cost and pitfalls - DEV Community](https://dev.to/spanobserver/tail-sampling-rules-in-the-opentelemetry-collector-cost-and-pitfalls-4bd8)
64. [Litestar OpenTelemetry Instrumentation - Async API Tracing](https://docs.base14.io/instrument/apps/auto-instrumentation/litestar/)
65. [OpenTelemetry Logs: Setup, Data Model, and Trace Correlation](https://uptrace.dev/opentelemetry/logs)
66. [AJDA-3894 OpenTelemetry bundle: trace context in logs by pepamartinec · Pull Request #607 · keboola/platform-libraries · GitHub](https://github.com/keboola/platform-libraries/pull/607)
67. [Docker Deployment](https://deepwiki.com/grafana/docker-otel-lgtm/7.1-docker-deployment)
68. [How to Run the Aspire Dashboard Standalone](https://milanjovanovic.tech/blog/standalone-aspire-dashboard-setup-for-distributed-dotnet-applications)
69. [Aspire 13.6 Dashboard Keeps Your Last Ten Runs in SQLite - Start Debugging](https://startdebugging.net/2026/09/aspire-13-6-dashboard-keeps-your-last-ten-runs/)
70. [Aspire](https://aspire.dev/dashboard/standalone.md)
71. [write trace IDs and span IDs to logs - Application Real-Time Monitoring Service - Alibaba Cloud Documentation Center](https://www.alibabacloud.com/help/en/arms/tracing-analysis/write-traceid-and-spanid-to-log)
72. [Why your OpenTelemetry build broke, and how to check the whole set - Tamperan](https://tamperan.com/writing/2026-08-17-otel-version-mismatch/)
73. [fix(deps): update module go.opentelemetry.io/contrib/bridges/otelslog to v0.21.1 by renovate\[bot\] · Pull Request #115 · n-creativesystem/go-packages · GitHub](https://github.com/n-creativesystem/go-packages/pull/115)
74. [fix(deps): update opentelemetry-go-contrib monorepo by renovate-sh-app\[bot\] · Pull Request #55 · grafana/opentelemetry-workshop · GitHub](https://github.com/grafana/opentelemetry-workshop/pull/55)
75. [OpenTelemetry Logs for PHP](https://uptrace.dev/get/opentelemetry-php/logs)
76. [Document only appender: :otlp for sending log entries to OpenTelemetry by reidmorrison · Pull Request #609 · reidmorrison/semantic\_logger · GitHub](https://github.com/reidmorrison/semantic_logger/pull/609)
77. [Logs - Traceway Docs](https://docs.tracewayapp.com/client/otel/logs)
78. [Logs - Traceway Docs](https://docs.tracewayapp.com/client/otel/django/logs)
79. [bulklink · PyPI](https://pypi.org/project/bulklink/)
80. [GitHub - igors93/bulklink: Typed, zero-dependency bulkhead and bounded-concurrency library for Python asyncio, with FIFO queues, deadlines, metrics, and weighted capacity. · GitHub](https://github.com/igors93/bulklink)
81. [cockatiel - npm package security analysis](https://intel.aikido.dev/packages/npm/cockatiel)
82. [Releases · sindresorhus/p-limit · GitHub](https://github.com/sindresorhus/p-limit/releases)
83. [cockatiel - npm](https://www.npmjs.com/package/cockatiel?activeTab=readme)
84. [RubyDoc.info: File: README](https://www.rubydoc.info/gems/semian/0.5.2)
85. [matheus85/duat - Packagist.org](https://packagist.org/packages/matheus85/duat)
86. [Redis](https://en.wikipedia.org/wiki/Redis)
87. [Enhancing the Robustness of LLM-Generated Code: Empirical Study and Framework](https://arxiv.org/html/2503.20197v1)
88. [Towards Exception Safety Code Generation with Intermediate Representation Agents Framework](https://arxiv.org/pdf/2410.06949)
89. [Assessing the Quality and Security of AI-Generated Code: A Quantitative Analysis](https://arxiv.org/pdf/2508.14727)
90. [Unreliable in Practice? A Comprehensive Study of Errors in LLM-Generated Code](https://arxiv.org/pdf/2608.00661)
91. [GitHub - elven-observability/opentelemetry-instrumentation-php · GitHub](https://github.com/elven-observability/opentelemetry-instrumentation-php)
92. [Enhancing the Robustness of LLM-Generated Code: Empirical Study and Framework](https://www.arxiv.org/pdf/2503.20197v2)
93. [How to Self-Host SigNoz with Docker Compose: OpenTelemetry Observability for Your Homelab](https://devtoolbox.blog/self-host-signoz-docker-compose-opentelemetry-homelab/)
94. [SigNoz vs Datadog: Self-Hosted Observability 2026 — OSSAlt Guides](https://ossalt.com/guides/signoz-vs-datadog-self-hosted-observability-2026)
95. [microsoft/dotnet-aspire-dashboard - Docker Image](https://hub.docker.com/r/microsoft/dotnet-aspire-dashboard/)
