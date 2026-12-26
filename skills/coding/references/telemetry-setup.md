# Telemetry setup

Read this for choosing how much telemetry a small program needs and setting it up: JSON logs first,
then OpenTelemetry with a viewer (the Aspire dashboard, grafana/otel-lgtm or SigNoz), sampling
traces without losing the ones that failed, a Collector configuration that does it, and putting the
active trace ID into logs from Python's `logging`, Go's `slog`, Monolog and semantic_logger.

What to log, levels, retention, SLOs and alerts are `logging-and-observability`'s. Choosing a
logging library, redaction and severity numbers are `logging-libraries`'. Consent for telemetry from
users' machines is the security skill's `privacy-and-compliance`.

## Rules

1. **Start with JSON logs, and add a stage only for a question the last one can't answer.** One
   program on one machine needs lines in a file or journal, and a way to search them.
2. **Add traces when a request crosses processes,** or when you can't say which part of it was slow.
3. **Put `trace_id` and `span_id` in every log record from the first trace on.** It's what joins the
   two.
4. **Send OTLP, not a vendor's format,** so changing viewers changes an address, not code.
5. **Bind every viewer and receiver to 127.0.0.1** until it has authentication in front. The
   development viewers don't check who sends or reads.
6. **Don't sample until volume or cost forces it.** A small program can keep every trace.
7. **To keep failed traces, decide after the trace ends.** That's tail sampling, in the Collector.
   Head sampling decides before the error happens (fact `tel-head`).
8. **Set `ERROR` status on the span that failed.** A recorded exception alone isn't enough: the
   sampler reads status.
9. **Validate the Collector's configuration with its own binary in CI,** at the version you run.

### The stages

| Stage | Answers | Costs |
|---|---|---|
| JSON logs to stdout or a file | What happened, and when | Nothing to run |
| Logs with trace IDs, and traces to a local viewer | Which step was slow or failed | The SDK, and one container while you work |
| A Collector and a store that keeps data | What happened last week, across services | A server, disk, upgrades and access control |
| Tail sampling | The same, at a volume you can afford | Memory, and one more thing to size |

### The viewers

All three take OTLP on ports 4317 (gRPC) and 4318 (HTTP).

| Viewer | Version and license | Memory | For | Access by default |
|---|---|---|---|---|
| Aspire dashboard | 17, MIT (fact `tel-aspire-version`) | None stated | Development and short looks | The page needs a token; sending telemetry needs nothing (fact `tel-aspire-auth`) |
| grafana/otel-lgtm | 0.44.0, Apache-2.0 (fact `tel-lgtm-version`) | 1 GB is too little; its script asks for 2 GB (fact `tel-lgtm-memory`) | Development, demos and tests (fact `tel-lgtm-use`) | `admin` and `admin` (fact `tel-lgtm-login`) |
| SigNoz | 0.157.2; MIT apart from its `ee/` and `cmd/enterprise/` directories (fact `tel-signoz`) | 4 GB at least, for a test (fact `tel-signoz-memory`) | A store you mean to keep | Not checked |

The Aspire dashboard works for any language, not only .NET. It keeps telemetry in a SQLite database,
not only in memory as is often said. Run on its own, it starts with persistence off, and loses
everything on shutdown (facts `tel-aspire-sqlite`, `tel-aspire-persist`):

```bash
docker run --rm -d --name aspire-dashboard \
  -p 127.0.0.1:18888:18888 -p 127.0.0.1:4317:18889 -p 127.0.0.1:4318:18890 \
  mcr.microsoft.com/aspire/dashboard:17
```

### Sampling that keeps the errors

This validated with the Collector's contrib build, 0.167.0. The processor is in beta (fact
`tel-tail-beta`), and only in builds that include contrib.

```yaml
receivers:
  otlp:
    protocols:
      grpc: { endpoint: 127.0.0.1:4317 }
      http: { endpoint: 127.0.0.1:4318 }
processors:
  memory_limiter: { check_interval: 1s, limit_mib: 1024, spike_limit_mib: 256 }
  tail_sampling:
    decision_wait: 30s # longer than your slowest normal request
    num_traces: 50000 # traces a second x decision_wait, with room to spare
    decision_cache: { sampled_cache_size: 200000, non_sampled_cache_size: 200000 }
    policies:
      - { name: errors, type: status_code, status_code: { status_codes: [ERROR] } }
      - { name: slow, type: latency, latency: { threshold_ms: 1000 } }
      - { name: baseline, type: probabilistic, probabilistic: { sampling_percentage: 10 } }
exporters:
  otlp_http:
    endpoint: https://telemetry.example.com
    sending_queue: { batch: {} }
service:
  pipelines:
    traces: { receivers: [otlp], processors: [memory_limiter, tail_sampling], exporters: [otlp_http] }
    logs: { receivers: [otlp], processors: [memory_limiter], exporters: [otlp_http] }
```

A trace is kept when any policy keeps it. Batching is in the exporter's queue because the `batch`
processor is deprecated (fact `tel-batch`).

We sent it traces, with `decision_wait` cut to 5 seconds:

| Case | Kept |
|---|---|
| Traces with an `ERROR` span | 100 of 100 |
| Healthy traces, at 10% | 47 of 500 |
| Traces with errors, under head sampling at 10% instead | 90 of 1,000 |
| An exception recorded, but status left unset | 27 of 200 |
| The error arrived after the decision | 6 of 50 |

What it needs to be right:

- **Every span of a trace reaches the same Collector** (fact `tel-tail-same`). With more than one,
  put a layer in front that routes by trace ID.
- **Memory for what it holds.** It keeps spans until it decides (fact `tel-tail-memory`). 100,000
  small spans took about 175 MB above the 200 MB it used idle. Measure yours.
- **Room in `num_traces`.** Past it, the oldest traces are dropped early (fact `tel-tail-evict`).
  Alert on `sampling_trace_dropped_too_early`.
- **SDKs that send everything.** A trace the SDK dropped can't be kept later.
- **Logs apart.** Nothing we found ties a log's fate to its trace's. Keep logs by severity, and some
  will name a trace that wasn't kept.

### The trace ID in each log line

**Python.** `opentelemetry-instrumentation-logging` adds the IDs only when asked (fact
`tel-py-inject`): `LoggingInstrumentor().instrument(inject_trace_context=True)`, then
`%(otelTraceID)s` in the format. Call it before the first record, or lines are lost (fact
`tel-py-keyerror`). For JSON, a formatter needs no package but the API:

```python
import json
import logging
from datetime import UTC, datetime

from opentelemetry import trace


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        when = datetime.fromtimestamp(record.created, UTC)
        entry = {
            "timestamp": when.isoformat(timespec="milliseconds").replace("+00:00", "Z"),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }
        ctx = trace.get_current_span().get_span_context()
        if ctx.is_valid:
            entry["trace_id"] = trace.format_trace_id(ctx.trace_id)
            entry["span_id"] = trace.format_span_id(ctx.span_id)
        if record.exc_info:
            entry["exception"] = self.formatException(record.exc_info)
        return json.dumps(entry)
```

It reads the span while formatting, so behind a `QueueHandler`, which formats on another thread, the
IDs were missing in our test. There, read them in a filter on the logger's side.

**Go.** The `otelslog` bridge sends records to OpenTelemetry's log SDK, not to your JSON. To keep
JSON lines, wrap the handler:

```go
package logs

import (
	"context"
	"log/slog"

	"go.opentelemetry.io/otel/trace"
)

type TraceHandler struct{ slog.Handler }

func (h TraceHandler) Handle(ctx context.Context, r slog.Record) error {
	if sc := trace.SpanContextFromContext(ctx); sc.IsValid() {
		r.AddAttrs(slog.String("trace_id", sc.TraceID().String()),
			slog.String("span_id", sc.SpanID().String()))
	}
	return h.Handler.Handle(ctx, r)
}

func (h TraceHandler) WithAttrs(a []slog.Attr) slog.Handler {
	return TraceHandler{h.Handler.WithAttrs(a)}
}

func (h TraceHandler) WithGroup(name string) slog.Handler {
	return TraceHandler{h.Handler.WithGroup(name)}
}
```

Only the calls that take a context carry the IDs: `InfoContext(ctx, ...)`, never `Info`. After
`WithGroup` the IDs land inside the group.

**PHP.** A Monolog processor that copies `Span::getCurrent()->getContext()`'s IDs into
`$record->extra` worked here. With the `opentelemetry` extension, `opentelemetry-auto-psr3` in
`inject` mode adds `trace_id` and `span_id` to the context for you (fact `tel-php-psr3`).

**Ruby.** semantic_logger's JSON output has both fields once `opentelemetry-api` is loaded (fact
`tel-ruby`), as our run of 6.0.0 showed.

## Mistakes

- **A trace sampler at 10% in the SDK, and surprise that failures are missing.** It drops nine in
  ten of them.
- **The `batch` processor copied from an old example,** or placed before `tail_sampling`.
- **`-p 4317:4317` on a server.** Docker publishes it to every address.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| An open receiver or viewer | 4317, 4318, 3000 or 18888 on all addresses with no authentication | `BLOCKER` | Rule 5 |
| Errors sampled away | A ratio sampler in the SDK, and no tail sampling, where failures are investigated by trace | `DRIFT` | Rules 6 and 7 |
| Logs with no trace ID | Traces exported, and log lines without `trace_id` | `GAP` | The section above |
| Status not set | Exceptions recorded with span status unset | `DRIFT` | Rule 8 |
| A development viewer in production | otel-lgtm or a standalone Aspire dashboard as the only store | `DRIFT` | A store that keeps data |
| Deprecated configuration | `batch` under `processors` | `DRIFT` | `sending_queue.batch` |
| More than the program needs | A tracing stack nobody queries | `OVER` | JSON logs |

## Why

- **The advice:** the fewest parts that answer today's questions, over OTLP.
- **The reason:** each stage is something to run, secure and upgrade. Logs with an ID in them cost
  nothing extra and make the next stage useful at once.
- **What others do:** OpenTelemetry's own page says when not to sample, few traces among the cases,
  and that head sampling can't promise to keep every trace with an error (fact `tel-head`).
- **What it costs:** starting small means no history for the week before you add a store. Tail
  sampling costs memory and holds each trace back by `decision_wait`.
- **When to choose differently:** a hosted service, when nobody will look after a server. Check what
  it charges by volume first, and what leaves your network.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `tel-head` | Head sampling can't promise the errors | [OpenTelemetry](https://opentelemetry.io/docs/concepts/sampling/) | "you cannot ensure that all traces with an error within them are sampled with head sampling alone" | 2026-12-26 | 2027-12-26 |
| `tel-tail-beta` | `tail_sampling` is beta for traces | [README](https://raw.githubusercontent.com/open-telemetry/opentelemetry-collector-contrib/main/processor/tailsamplingprocessor/README.md) | "[beta]: traces" | 2026-12-26 | 2027-04-26 |
| `tel-tail-same` | One Collector instance must see the whole trace | [README](https://raw.githubusercontent.com/open-telemetry/opentelemetry-collector-contrib/main/processor/tailsamplingprocessor/README.md) | "MUST be received by the same collector instance" | 2026-12-26 | 2027-06-26 |
| `tel-tail-memory` | It holds spans in memory; 30 s by default | [README](https://raw.githubusercontent.com/open-telemetry/opentelemetry-collector-contrib/main/processor/tailsamplingprocessor/README.md) | "keeps spans in memory while it waits to make a sampling decision" and "(default = 30s)" | 2026-12-26 | 2027-06-26 |
| `tel-tail-evict` | Over `num_traces`, the oldest go | [README](https://raw.githubusercontent.com/open-telemetry/opentelemetry-collector-contrib/main/processor/tailsamplingprocessor/README.md) | "the oldest traces are evicted to make room" | 2026-12-26 | 2027-06-26 |
| `tel-batch` | The `batch` processor is deprecated | [README](https://raw.githubusercontent.com/open-telemetry/opentelemetry-collector/main/processor/batchprocessor/README.md) | "The `batch` processor is deprecated for traces, metrics, and logs." | 2026-12-26 | 2027-06-26 |
| `tel-aspire-version` | The dashboard's image tag is 17 | [README](https://raw.githubusercontent.com/dotnet/dotnet-docker/main/README.aspire-dashboard.md) | "mcr.microsoft.com/aspire/dashboard:17" | 2026-12-26 | 2027-04-26 |
| `tel-aspire-sqlite` | It stores telemetry in SQLite | [Configuration](https://aspire.dev/dashboard/configuration/) | "Telemetry is stored in SQLite." | 2026-12-26 | 2027-06-26 |
| `tel-aspire-persist` | Standalone, it keeps nothing after shutdown | [Standalone](https://aspire.dev/dashboard/standalone/) | "The standalone dashboard defaults to no persistence" | 2026-12-26 | 2027-06-26 |
| `tel-aspire-auth` | Anyone who reaches it can send telemetry | [README](https://raw.githubusercontent.com/dotnet/dotnet-docker/main/README.aspire-dashboard.md) | "Incoming OTLP telemetry is unauthenticated by default in standalone mode" | 2026-12-26 | 2027-06-26 |
| `tel-lgtm-version` | otel-lgtm 0.44.0 | [Docker Hub](https://hub.docker.com/v2/repositories/grafana/otel-lgtm/tags/0.44.0) | "\"name\":\"0.44.0\"" | 2026-12-26 | 2027-04-26 |
| `tel-lgtm-use` | otel-lgtm isn't for production | [README](https://raw.githubusercontent.com/grafana/docker-otel-lgtm/main/README.md) | "intended for development, demo, and testing environments" | 2026-12-26 | 2027-06-26 |
| `tel-lgtm-memory` | 1 GB isn't enough for it | [README](https://raw.githubusercontent.com/grafana/docker-otel-lgtm/main/README.md) | "which is insufficient for the stack; the run script sets 2G by default" | 2026-12-26 | 2027-06-26 |
| `tel-lgtm-login` | Its first login is well known | [Grafana](https://grafana.com/docs/opentelemetry/docker-lgtm/) | "with user admin and password admin" | 2026-12-26 | 2027-06-26 |
| `tel-signoz` | SigNoz is MIT outside two directories | [LICENSE](https://raw.githubusercontent.com/SigNoz/signoz/main/LICENSE) | "MIT Expat" and "cmd/enterprise/" | 2026-12-26 | 2027-06-26 |
| `tel-signoz-memory` | SigNoz wants 4 GB | [Install](https://signoz.io/docs/install/linux/) | "At least 4 GB of memory for a small test installation." | 2026-12-26 | 2027-06-26 |
| `tel-py-inject` | Python: the IDs are opt-in | [Docs](https://opentelemetry-python-contrib.readthedocs.io/en/latest/instrumentation/logging/logging.html) | "Trace context injection is opt-in" | 2026-12-26 | 2027-04-26 |
| `tel-py-keyerror` | Python: a format naming a missing field loses the line | [Docs](https://opentelemetry-python-contrib.readthedocs.io/en/latest/instrumentation/logging/logging.html) | "will result in KeyError exceptions, which the logging module silently swallows" | 2026-12-26 | 2027-04-26 |
| `tel-php-psr3` | PHP: `OTEL_PHP_PSR3_MODE=inject` | [README](https://raw.githubusercontent.com/opentelemetry-php/contrib-auto-psr3/main/README.md) | "Inject `trace_id` and `span_id` of the active trace span into the context of each logged message." | 2026-12-26 | 2027-06-26 |
| `tel-ruby` | semantic_logger 6.0.0 adds the current span's IDs | [Appenders](https://raw.githubusercontent.com/reidmorrison/semantic_logger/master/docs/appenders.md) | "When the `opentelemetry-api` gem is loaded" | 2026-12-26 | 2027-06-26 |

## Sources

Rules are in our own words. The code and the counts are ours, run on 2026-12-26. The containers
weren't run, nor the PSR-3 package.

| Source | Used for | License |
|---|---|---|
| OpenTelemetry docs, Collector and language READMEs | Sampling, the Collector, trace IDs | CC BY 4.0; Apache-2.0: quoted |
| Aspire, dotnet-docker, otel-lgtm, SigNoz and semantic_logger docs | Viewers; Ruby | MIT; Apache-2.0; SigNoz's and Grafana's sites, all rights reserved: short quotes |
