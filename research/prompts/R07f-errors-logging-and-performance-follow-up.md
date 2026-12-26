# RESEARCH RUN R07f: Errors, logging and performance, what R07d and R07e didn't reach

For the repository rmccann-hub/claude-code-skills · Prompt version 2 · Updated 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professional developers will judge it, so it must be current, precise and sourced. Today is 26 December 2026.

This run informs these modules: error-responses, error-handling, logging-libraries, logging-and-observability, benchmarking, caching, performance-and-concurrency. They already hold RFC 9457 itself, what FastAPI, Express, Go's net/http, ASP.NET Core and Spring do by default, the logging libraries' versions, OpenTelemetry's severity numbers and the logs signal's status per language, SLOs and burn-rate alerts, retries with backoff, benchstat, BenchmarkDotNet, criterion and JMH, cache libraries, HybridCache, and profilers for Python, Node.js, .NET, Go and Rust, so leave those out.

## Rules

1. Primary sources first: each project's own documentation, release notes, repository and advisories, IETF RFCs, OpenTelemetry's specification, and published papers. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
7. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
8. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R07f · FORM: research-result v1
Save as: R07f-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Tools: | Tool | Purpose | Current version | Released | Install or run command | License | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI coding assistants make, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- No package that adds RFC 9457 problem details to FastAPI, Express or Go's net/http is maintained by the framework's own team.
- The OpenTelemetry Collector's tail-sampling processor can keep every trace that holds an error, and is still beta.
- Head sampling can't keep all errors, because it decides before the error happens.
- Neither Monolog nor semantic_logger adds the active OpenTelemetry trace ID to a record without extra code.
- Go, Python and Node.js need no bulkhead library: a semaphore or a bounded pool per dependency does the job.
- CodSpeed counts CPU instructions in a simulator rather than timing, which is why it's steady on shared runners.
- A Redis or Valkey lock taken with SET NX EX limits a stampede but doesn't guarantee one holder.

## Questions

### Priority

1. RFC 9457 in FastAPI, Express, Fastify, Django and Go: the best-kept package or built-in support for each, how to turn it on, how it treats validation errors, versions with release dates, and its license.
2. Sampling logs and traces without losing errors: the Collector's tail-sampling processor, its policies, memory cost, status and version; head against tail sampling; how a log record follows its trace's sampling decision; and a small setup for one server with no paid service.
3. Telemetry for a small program: the least that gives useful answers for an internal web app or desktop tool, comparing plain JSON logs, OpenTelemetry with Grafana's or SigNoz's open-source stack, and the Aspire dashboard, with memory needs, versions and licenses.
4. Trace IDs in Monolog and semantic_logger, and in Python's own logging and Go's slog: official or OpenTelemetry-maintained support, with versions and the few lines each needs.
5. Limiting the damage of one slow dependency in Python, Go, Node.js, PHP and Ruby: maintained libraries or the language's own means, with working code, and what each project's docs promise.

### Standard

6. Java and browser profiling: starting and reading a Java Flight Recorder recording, JDK Mission Control's current version, and Chrome DevTools' Performance panel, from their own documentation.
7. Choosing a collection for speed: Microsoft's .NET guidance and Oracle's Java guidance, with the frozen and concurrent types.
8. Shared caches: Redis, Valkey and Memcached on per-key locks, client-side caching, caching a miss, and expiry with jitter; each project's current version, license and what changed since Redis's license changes; and Go's in-process cache libraries.
9. Benchmarks in CI as a service: CodSpeed's method and price, Bencher's, and whether each runs a statistical test.
10. Errors AI-written code gets wrong: studies or measurements of swallowed exceptions, broad catches, invented error types and missing timeouts.
