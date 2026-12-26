# Slow dependencies

Read this for stopping one slow or failing service, database or device from taking the whole program
down: a deadline on each call, a bounded pool or bulkhead for each dependency, rejecting instead of
queuing, shedding load, and circuit breakers, in Python, Go, Node.js, PHP and Ruby, with a line on
.NET.

Whether to retry, backoff and jitter are `error-handling`'s. The time limits of Python's HTTP
clients are `python-http-clients`', serving an old value while a source is down is `caching`'s, and
the status and body a rejected caller gets are `error-responses`'.

**Contents:** Rules (steps, languages, shedding), Mistakes, Audit, Why, Facts, Sources.

## Rules

1. **Give every outside call a deadline shorter than your own caller's.** Go's `http.Client` (fact
   `slow-go-client`) and libcurl, so PHP's curl too (fact `slow-curl`), have none by default.
2. **Know what the time limit measures.** Many limit silence, not the whole call, so a reply that
   drips in never trips them.
3. **Cap the calls in flight to each dependency,** separately (fact `eh-bulkhead`), well below your
   number of workers, so some stay free for requests that don't need it.
4. **When the cap is reached, reject at once.** Don't wait for a slot in the worker you're trying to
   save. If you must queue, keep the queue short and its wait inside the deadline.
5. **Decide what a rejected call becomes** before you ship the cap: a stored value, a page without
   that part, or an honest 503 with `Retry-After`. Never an empty result.
6. **Know the limit's scope.** An in-process cap is per process, so eight workers with a cap of 10
   send 80. In PHP-FPM it caps nothing, where each process serves one request.
7. **Limit your own front door too,** so excess requests get a quick 503 instead of a long wait.
8. **Add a circuit breaker last,** if calls still cost too much with a deadline and a cap.
9. **Count calls in flight, rejections and timeouts for each dependency,** and alert on rejections.
   A cap set too low turns good requests away silently.

### What each step buys

We gave 20 Python worker threads 100 requests a second for six seconds. Half needed a dependency
that had hung (a sleep). The table shows the other half, which needed only 10 ms of work.

| Set-up | Answered in time, of 296 | Median wait |
|---|---|---|
| No limit | 19 | The rest never started |
| A 1-second deadline alone | 119 | 1.8 s |
| The deadline, and 5 slots that callers wait for | 44 | 0.6 s, with some over 4 s |
| The deadline, and 5 slots that reject when full | 296 | 10 ms |

Waiting for a slot was worse than no slots at all: the waiting callers held the threads.

### Python

With asyncio, a semaphore and `asyncio.timeout`. Don't share it between threads (fact
`slow-asyncio`).

```python
import asyncio
import contextlib
from collections.abc import AsyncIterator


class Overloaded(Exception):
    """Every slot for this dependency is in use."""


class Bulkhead:
    def __init__(self, name: str, limit: int, seconds: float) -> None:
        self.name = name
        self.seconds = seconds
        self._slots = asyncio.Semaphore(limit)

    @contextlib.asynccontextmanager
    async def slot(self) -> AsyncIterator[None]:
        if self._slots.locked():  # full: reject, don't queue
            raise Overloaded(self.name)
        async with self._slots, asyncio.timeout(self.seconds):
            yield


payments = Bulkhead("payments", limit=10, seconds=2)
```

Use it as `async with payments.slot():` around the call. With threads, use one
`threading.BoundedSemaphore` for each dependency and `acquire(blocking=False)`, and put the deadline
in the client: a call already running in a thread can't be canceled (fact `slow-py-cancel`).

### Go

```go
package bulkhead

import (
	"context"
	"errors"
	"time"
)

var ErrOverloaded = errors.New("no free slot")

type Bulkhead struct {
	slots   chan struct{}
	timeout time.Duration
}

func New(limit int, timeout time.Duration) *Bulkhead {
	return &Bulkhead{slots: make(chan struct{}, limit), timeout: timeout}
}

func (b *Bulkhead) Do(ctx context.Context, call func(context.Context) error) error {
	select {
	case b.slots <- struct{}{}:
	default:
		return ErrOverloaded // full: reject, don't queue
	}
	defer func() { <-b.slots }()
	ctx, cancel := context.WithTimeout(ctx, b.timeout)
	defer cancel()
	return call(ctx)
}
```

Read the response body inside `call`, before the deadline is canceled. `MaxConnsPerHost` isn't this:
past the limit it waits (fact `slow-go-conns`).

### Node.js

No thread is held here, but each waiting request holds memory, a socket and its caller. `fetch`
waits five minutes for headers (fact `slow-undici`).

```js
class Overloaded extends Error {}

const LIMIT = 10;
let active = 0;

export async function charge(url) {
  if (active >= LIMIT) throw new Overloaded("payments");
  active++;
  try {
    const reply = await fetch(url, { signal: AbortSignal.timeout(2000) });
    return await reply.text();
  } finally {
    active--;
  }
}
```

cockatiel does the same as `wrap(bulkhead(10), timeout(2000, TimeoutStrategy.Aggressive))`, and
rejects when full unless you give it a queue (fact `slow-cockatiel`). Pass its `signal` to `fetch`,
or the request runs on. p-limit is no bulkhead: it queues without a limit.

### Ruby

`read_timeout` limits each read, not the call (fact `slow-ruby-read`): in our test a reply took 3.2
seconds under a limit of 0.5. In a threaded server such as Puma, a `SizedQueue` works as slots:

```ruby
class Overloaded < StandardError; end

class Bulkhead
  def initialize(limit)
    @slots = SizedQueue.new(limit)
  end

  def call
    begin
      @slots.push(true, true) # raises ThreadError when full
    rescue ThreadError
      raise Overloaded
    end
    begin
      yield
    ensure
      @slots.pop
    end
  end
end
```

semian caps calls across processes with Linux semaphores. Its README says to turn its bulkheads off
under threads, Puma and Sidekiq included (fact `slow-semian`).

### PHP

Under PHP-FPM, `pm.max_children` is the pool every dependency shares, so the count has to live
outside the process. On one Linux host the `sysvsem` extension does it:

```php
<?php

final class Overloaded extends RuntimeException {}

function withSlot(int $key, int $limit, callable $call): mixed
{
    $slots = sem_get($key, $limit);
    if (!sem_acquire($slots, true)) {
        throw new Overloaded();
    }
    try {
        return $call();
    } finally {
        sem_release($slots);
    }
}
```

With a limit of 3 and six processes, three got in, three were turned away, and killing a holder with
SIGKILL gave its slot back. Across hosts, count in Redis with a lease, as rasuvaeff/bulkhead does
(fact `slow-php-bulkhead`). Set `CURLOPT_TIMEOUT` on every handle. PHP's `max_execution_time`
doesn't count time spent waiting (fact `slow-php-time`), so it won't end a hung call.

### .NET

`AddStandardResilienceHandler` puts a concurrency limit, a deadline, retries and a circuit breaker
on an `HttpClient`. Its default of 1,000 calls (fact `slow-dotnet`) is too many to protect a small
service: set your own. Not run here.

### Shedding load at the door

Reject early and cheaply near the server's limit (fact `slow-sre-shed`), before parsing the body.
Uvicorn's `--limit-concurrency` answers 503 at once (fact `slow-uvicorn`). A health check caught by
the limit gets a busy server restarted.

### Circuit breakers

A breaker stops calling after a number of failures, waits, then lets a few calls through to see
whether the dependency is back (fact `slow-half-open`). It saves waiting out the deadline on each
call.

- **Give each dependency its own,** and count timeouts and 5xx, never the caller's own 4xx.
- **Treat "open" as the rejection in rule 5,** and log each change of state.
- **Libraries:** purgatory or pybreaker in Python, sony/gobreaker in Go, cockatiel or opossum in
  Node.js, semian in Ruby (fact `slow-breakers`).

## Mistakes

- **A pool as the bulkhead when the pool waits.** Callers queue for a full pool and hold their
  threads. Set its wait near zero, or put a cap in front.
- **A timeout around a thread's result.** The caller gives up, and the thread runs on and keeps its
  slot (fact `slow-py-cancel`).
- **Retrying `Overloaded` in the same request.** Each retry asks a full dependency again.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| No deadline | An outside call with no time limit, or one that limits only silence on a call that can drip | `BLOCKER` in a request handler, else `GAP` | Rules 1 and 2 |
| A shared pool | One client, executor or worker pool for several dependencies with no cap on each | `GAP` | Rule 3 |
| Waiting for a slot | A blocking `acquire`, or a pool with a long wait, inside a request | `DRIFT` | Rule 4 |
| A cap that can't work | A counter in PHP-FPM memory; a cap at or above the worker count; semian bulkheads under Puma | `DRIFT` | Rules 3 and 6 |
| A rejection hidden | `Overloaded` turned into an empty list or a 200 | `BLOCKER` where someone acts on it, else `DRIFT` | Rule 5 |
| Nothing counted | No metric for rejections and timeouts by dependency | `GAP` | Rule 9 |
| Machinery for its own sake | Breakers and bulkheads in a script | `OVER` | Keep the deadline |

## Why

### A cap that rejects

- **The advice:** a deadline, then a cap for each dependency that rejects when full.
- **The reason:** a slow dependency holds a thread, process or connection for the whole deadline, so
  requests that never touch it wait too. In our test a deadline alone saved 119 of 296.
- **What others do:** Azure's bulkhead pattern gives each service its own pool (fact `eh-bulkhead`),
  and .NET's handler defaults to no queue.
- **What it costs:** a number to keep right, and idle capacity. Start from calls a second times the
  usual seconds each takes, doubled.
- **When to choose differently:** a program with one dependency it can't work without gains nothing
  from a cap. A batch job should wait for a slot.

### Circuit breakers last

- **The reason:** AWS is wary of breakers: they give a system a second way of behaving that's hard
  to test, and can slow recovery (fact `slow-aws-breaker`). It limits retries with a token bucket.
  We try the deadline and the cap first: they're easier to test.
- **When to choose differently:** calls that cost money, or a dependency that recovers only when
  it's left alone.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `eh-bulkhead` | Azure: a pool for each service; use the platform's own controls where it has them | [Bulkhead pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/bulkhead) | "might be assigned a connection pool for each service" and "Don't re-create these throttling and isolation mechanisms in your application code." | 2026-12-26 | 2027-12-26 |
| `slow-go-client` | Go's client has no time limit unless set | [net/http](https://pkg.go.dev/net/http) | "A Timeout of zero means no timeout." | 2026-12-26 | 2027-12-26 |
| `slow-go-conns` | `MaxConnsPerHost` waits when full | [net/http](https://pkg.go.dev/net/http) | "On limit violation, dials will block." | 2026-12-26 | 2027-12-26 |
| `slow-curl` | libcurl has no time limit unless set | [CURLOPT_TIMEOUT](https://curl.se/libcurl/c/CURLOPT_TIMEOUT.html) | "Default 0 (zero) which means it never times out during transfer." | 2026-12-26 | 2027-12-26 |
| `slow-asyncio` | asyncio's locks aren't for threads | [asyncio](https://docs.python.org/3/library/asyncio-sync.html) | "asyncio primitives are not thread-safe" | 2026-12-26 | 2027-12-26 |
| `slow-py-cancel` | A running future can't be canceled | [concurrent.futures](https://docs.python.org/3/library/concurrent.futures.html) | "If the call is currently being executed or finished running" and "then the method will return False" | 2026-12-26 | 2027-12-26 |
| `slow-undici` | undici, behind Node's `fetch`: 300 s for headers | [undici](https://raw.githubusercontent.com/nodejs/undici/main/docs/docs/api/Client.md) | "waits to receive the complete HTTP headers before the request times out" | 2026-12-26 | 2027-06-26 |
| `slow-cockatiel` | cockatiel 4.0.0 (2026-05-26) rejects when full; a queue is optional | [README](https://raw.githubusercontent.com/connor4312/cockatiel/master/readme.md), [npm](https://registry.npmjs.org/cockatiel) | "Attempting to exceed the capacity will cause `execute()` to throw a `BulkheadRejectedError`" and "\"latest\":\"4.0.0\"" | 2026-12-26 | 2027-06-26 |
| `slow-ruby-read` | Net::HTTP's `read_timeout` is for one read | [Net::HTTP](https://docs.ruby-lang.org/en/3.4/Net/HTTP.html) | "seconds to wait for one block to be read" | 2026-12-26 | 2027-12-26 |
| `slow-semian` | semian 0.28.5 (2026-11-13): no bulkheads under threads | [README](https://raw.githubusercontent.com/Shopify/semian/main/README.md), [RubyGems](https://rubygems.org/api/v1/versions/semian/latest.json) | "Bulkheads should be disabled (pass `bulkhead: false`) in a threaded environment" and "\"version\":\"0.28.5\"" | 2026-12-26 | 2027-06-26 |
| `slow-php-time` | PHP's time limit leaves out waiting | [set_time_limit](https://www.php.net/manual/en/function.set-time-limit.php) | "Time spent waiting does not count" | 2026-12-26 | 2027-12-26 |
| `slow-php-bulkhead` | rasuvaeff/bulkhead 1.4.3 (2026-11-27), PHP 8.3 or later, counts in Redis or APCu | [README](https://raw.githubusercontent.com/rasuvaeff/bulkhead/v1.4.3/README.md) | "in shared-nothing FPM the limit has to live outside the process" | 2026-12-26 | 2027-06-26 |
| `slow-dotnet` | .NET's standard handler: 1,000 at once, no queue | [HTTP resilience](https://learn.microsoft.com/en-us/dotnet/core/resilience/http-resilience) | "limits the maximum number of concurrent requests being sent to the dependency" and "Permit: 1_000" | 2026-12-26 | 2027-06-26 |
| `slow-sre-shed` | Google: fail early and cheaply | [SRE book](https://sre.google/sre-book/addressing-cascading-failures/) | "fail early and cheaply" | 2026-12-26 | 2027-12-26 |
| `slow-uvicorn` | Uvicorn can answer 503 past a limit | [Settings](https://uvicorn.dev/settings/) | "excess requests receive an immediate 503, they are not queued" | 2026-12-26 | 2027-06-26 |
| `slow-half-open` | A half-open breaker lets a few calls through | [Circuit Breaker pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker) | "helps prevent a recovering service from suddenly being flooded with requests" | 2026-12-26 | 2027-12-26 |
| `slow-aws-breaker` | AWS is wary of breakers | [AWS](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) | "circuit breakers introduce modal behavior into systems that can be difficult to test" | 2026-12-26 | 2027-12-26 |
| `slow-breakers` | purgatory 3.0.2 (2026-11-11), pybreaker 1.4.1 (2025-09-21), opossum 10.0.0 (2026-06-24), gobreaker 2.4.0 (2026-01-01) | [purgatory](https://pypi.org/pypi/purgatory/json), [pybreaker](https://pypi.org/pypi/pybreaker/json), [opossum](https://registry.npmjs.org/opossum), [gobreaker](https://proxy.golang.org/github.com/sony/gobreaker/v2/@latest) | "\"version\":\"3.0.2\"" and "\"version\":\"1.4.1\"" and "\"latest\":\"10.0.0\"" and "v2.4.0" | 2026-12-26 | 2027-06-26 |

## Sources

The code is ours, and its numbers are from runs on 2026-12-26 with
Python 3.13, Go 1.26, Node.js 22, PHP 8.3 and Ruby 3.3.

| Source | Used for | License |
|---|---|---|
| Microsoft Learn | The patterns; .NET defaults | CC BY 4.0: quoted with attribution |
| AWS Builders' Library; Google's SRE book | Shedding, breakers | All rights reserved; CC BY-NC-ND 4.0: short quotes, cited |
| Python, Go, PHP, Ruby, Uvicorn, libcurl and undici docs | Time limits and locks | PSF 2.0; BSD-3-Clause; CC BY 3.0; Ruby's; BSD-3-Clause; curl's; MIT: short quotes |
| cockatiel, semian, rasuvaeff/bulkhead and the breakers above | Libraries | MIT, BSD-3-Clause and Apache-2.0: quoted |
