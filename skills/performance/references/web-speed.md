# Web speed

Read this when a web page or in-house web tool is slow, or sends more than it needs: what to
measure, long tables, compression settings, polling or live updates, pages left open for weeks.

Caches kept by the server are `caching`'s; size limits and idle timers, `resource-budgets`';
choosing a grid, `tables-and-grids`'; kiosks and data age, `wall-displays`'; security headers,
`http-headers-and-cookies`'; cursors and `If-Match`, `api-patterns`'; browser support,
`web-platform-features`'.

## Rules

1. **Find which part is slow first.** Send the server's own times in a header,
   `Server-Timing: db;dur=53, app;dur=12`; DevTools shows them under *Timing*. On an office network
   the usual cost is the query or the drawing, not the wire.
2. **Measure on the oldest PC in use,** or with DevTools' processor slowdown at 4×.
3. **Send fewer rows before drawing them faster:** filter or page on the server.
4. **Compress text of about 1,000 bytes or more, at a low level.** Save the top levels for files
   compressed once, at build time.
5. **Test compression at the address people use.** On plain `http://`, browsers offer only gzip and
   deflate, except on `localhost` (facts `ws-chrome`, `ws-firefox`), so your own PC misleads you.
6. **State caching on every response.** Without it, a browser may guess (fact `ws-heuristic`).
7. **Poll for changes by default.** Use server-sent events (SSE) only over HTTPS with HTTP/2.
8. **Change only what changed on the page.** Don't rebuild a table to update a cell.
9. **Stop work when the page is hidden,** and refresh when it's shown.

### What to measure

| Question | Use | Good |
|---|---|---|
| Is it slow for real users? | `web-vitals` on your own endpoint | LCP 2.5 s, INP 200 ms, CLS 0.1, at the 75th percentile (fact `ws-vitals`) |
| Is it the server? | `Server-Timing` | Your own target |
| Did a change slow it? | Lighthouse CI, median of five runs (fact `ws-lighthouse`) | No worse |

LCP is when the main content shows, INP how fast it answers a click, CLS how much it jumps. Public
tools can't see an in-house page, so serve the library's `web-vitals.iife.js` yourself and load this
after it, with `defer` on both:

```js
for (const start of ["onLCP", "onINP", "onCLS", "onTTFB"]) {
  webVitals[start](({ name, value, id }) => {
    const page = location.pathname;
    navigator.sendBeacon("/measure", JSON.stringify({ name, value, id, page }));
  });
}
```

With few users, show the count beside the percentile: 12 visits prove little.

### Loading

- **Scripts:** `defer` or `type="module"`. The fewer the better: old PCs pay to run them.
- **Images:** always `width` and `height`; `loading="lazy"` below the fold. The one main image gets
  `fetchpriority="high"` and is never lazy.
- **Hashed files,** such as `app.3f9c.js`: `Cache-Control: max-age=31536000, immutable`.
- **Links people follow next:** speculation rules can prefetch them. Safari does since 27.3,
  prefetch only (fact `ws-safari-spec`); Firefox ignores them. Never prerender a page that changes
  anything.

### Long tables

We timed style and layout of a plain 8-column table, in Chromium 158 on a 4-core cloud server:

| Rows | Full speed | Slowed 4× | In groups of 100, either |
|---|---|---|---|
| 1,000 | 45 ms | 226 ms | 6 to 31 ms |
| 5,000 | 274 ms | 1.5 s | 6 to 31 ms |
| 10,000 | 783 ms | 2.6 s | 6 to 31 ms |

Past about 1,000 rows, page them. If people need them all, put each group in a block with a table of
its own, split where the work splits, such as by day:

```html
<style>
  .group { content-visibility: auto; contain-intrinsic-size: auto 2400px; }
  .group table { table-layout: fixed; width: 100%; }
</style>
<div class="group"><table><caption>Monday</caption></table></div>
```

The browser skips groups off screen, and find in page still reaches them. **On a `tbody` or `tr` it
does nothing** (fact `ws-contain`; our run agreed). `auto` needs Safari 26 (fact `ws-cv`).

- **Read all sizes, then write all styles.** Reading `offsetHeight` after each write redoes layout
  every time: 200 rows took 1,118 ms mixed and 14 ms in two passes.
- **Move work over 50 ms** to a web worker, or split it.

### Compression

We compressed 738 KB of JSON, 5,000 rows, on the same server:

| Method | Size left | Time |
|---|---|---|
| gzip 1, 6, 9 | 22%, 16%, 16% | 4, 14, 63 ms |
| Brotli 4, 5, 11 | 18%, 17%, 13% | 6, 12, 1,059 ms |
| zstd 3, 9, 19 | 18%, 15%, 13% | 2, 11, 241 ms |

| Server | Setting | Watch for |
|---|---|---|
| Caddy | `encode` | zstd and gzip only; built `.br` files need `precompressed` in `file_server` (fact `ws-caddy`) |
| nginx | `gzip on; gzip_comp_level 5; gzip_min_length 1000; gzip_vary on; gzip_types text/css text/javascript application/javascript application/json image/svg+xml;` | Off, and HTML alone, by default (fact `rb-nginx`) |
| ASP.NET Core | `AddResponseCompression(o => o.EnableForHttps = true)`, then `app.UseResponseCompression()` | Off on HTTPS until set (fact `ws-aspnet`). No minimum: 7 bytes became 33 |
| IIS | Install Dynamic Content Compression, then add `application/json` to `dynamicTypes` | JSON isn't in the default list (fact `ws-iis`) |
| FastAPI, Starlette | `add_middleware(GZipMiddleware, minimum_size=1000, compresslevel=5)` | Level 9 by default (fact `ws-starlette`) |
| Express | `app.use(compression())` | Good defaults; call `res.flush()` after each SSE event |
| Node.js `zlib` | Set `BROTLI_PARAM_QUALITY` to 4 | On 192 KB its default took 236 ms, 4 took 2 |

Compress in one place, the proxy or the app. zstd needs Safari 26.3 on macOS 26.3 (fact `ws-zstd`).

**Leave uncompressed** images, video, zip files and any large download: compressing as you send
loses `Accept-Ranges`, so a broken download can't resume. **Also leave** a page that repeats a
visitor's input beside a secret, which its size on HTTPS can leak (fact `ws-breach`).

### Polling, or server-sent events

Traffic doesn't decide it. We counted a poll with no changes at 0.8 KB, so 50 pages polling every 10
seconds send 4 KB a second. SSE sent 4 bytes a second a page. **Connections decide it:** on HTTP/1.1
a browser opens six per site, across all tabs (fact `ws-sse`). In our run a seventh tab wouldn't
load, and HTTP/2 cured it. Browsers speak HTTP/2 only over TLS (fact `ws-h2`).

| Your tool | Use |
|---|---|
| Plain `http://`, or an answer 10 seconds old is fine | Poll every 5 to 30 seconds |
| HTTPS with HTTP/2, and seconds matter | SSE, one stream a page |

This server answers with only the rows changed since the version the page has:

```python
import time
from typing import Any

from fastapi import FastAPI, Request, Response
from fastapi.middleware.gzip import GZipMiddleware

RELEASE = "1.4.0"
app = FastAPI()
app.add_middleware(GZipMiddleware, minimum_size=1000, compresslevel=5)
jobs: dict[str, dict[str, Any]] = {}  # stands in for a table
version = 0  # and for its change counter


@app.get("/jobs")
def list_jobs(request: Request, response: Response, since: int = 0) -> Any:
    tag = f'W/"{RELEASE}-{version}"'
    headers = {"ETag": tag, "Cache-Control": "private, no-cache"}
    if request.headers.get("if-none-match") == tag:
        return Response(status_code=304, headers=headers)
    started = time.perf_counter()
    full = since == 0 or since > version
    rows = [job for job in jobs.values() if full or job["version"] > since]
    headers["Server-Timing"] = f"db;dur={(time.perf_counter() - started) * 1000:.1f}"
    response.headers.update(headers)
    return {"version": version, "full": full, "jobs": rows}
```

The page asks again 10 seconds after each answer. Write `show` to update cells by job number, remove
rows marked gone and redraw everything only when `full`:

```js
let version = 0;
let timer;

async function refresh() {
  try {
    const signal = AbortSignal.timeout(8_000);
    const reply = await fetch(`/jobs?since=${version}`, { signal });
    if (reply.ok) {
      const answer = await reply.json();
      show(answer);
      version = answer.version;
    }
  } catch {
    // The page's "as of" time stops moving, which is the warning.
  }
  clearTimeout(timer);
  if (!document.hidden) timer = setTimeout(refresh, 10_000);
}

document.addEventListener("visibilitychange", () => {
  clearTimeout(timer);
  if (!document.hidden) refresh();
});
refresh();
```

- **Keep the version in the database,** raised in the same transaction as the change by one counter
  row, so a slower change can't land behind it. Keep deleted rows, marked gone, for a few weeks.
- **The tag names all that shapes the answer:** version, release, and user or role if they see
  different rows.
- **For SSE,** make the event `id` the version, so a browser that reconnects says where it was.
  FastAPI's `EventSourceResponse` pings every 15 seconds, under nginx's 60-second limit, and turns
  off nginx's buffering (facts `ws-fastapi`, `ws-nginx-proxy`). A 502 ends the stream for good (fact
  `ws-sse-spec`), so send an event at least every 30 seconds and reconnect after a silent minute:
  the page can't see pings.

### Pages left open for weeks

- **Look for growth:** in DevTools, take a heap snapshot, wait an hour, take another, and search for
  `Detached` (fact `ws-leak`). Usual causes: arrays that only grow, and a
  timer, stream or chart started again on every redraw.
- **Don't trust a timer in a hidden tab:** Chrome may run it once a minute (fact `ws-timers`).

### Metered connections

A Windows program reads `NetworkCostType`, and Linux's NetworkManager has `Metered`: put off large
downloads. In a page, `navigator.connection` is Chrome and Edge only, so offer a setting.

## Mistakes

- Chasing one Lighthouse score, which moves with no change in the code.
- An `EventSource` for each panel.
- An `ETag` made from the data alone: after a release, browsers keep the old page.
- Streaming through a proxy that holds events back.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Live updates | `EventSource` on an `http://` tool | `GAP` | Poll, or HTTPS with HTTP/2 |
| Compression | A JSON answer over 1,000 bytes with no `Content-Encoding`, asked for at the real address | `GAP` | The table above |
| Level | gzip 9 or Brotli 11 on answers built per request | `OVER` | gzip 5, Brotli 4 |
| Caching | A response without `Cache-Control` | `GAP` | `no-cache` with an `ETag`, or `immutable`; `no-store` for one person's data |
| Long tables | Over 1,000 rows drawn at once | `GAP` | Page them, or group them |
| Timing | No server times on slow pages | `GAP` | `Server-Timing` |

## Why

**Reason:** people wait for the server, the wire or the drawing, and each has its own fix. **What
others do:** public sites work on bytes and distance; an office has fast wires and old PCs. **What
it costs:** a change counter, and groups lose the one table's shared column widths. **When to choose
differently:** chat or live machine readings justify SSE or WebSocket at once.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `ws-vitals` | The three targets, at the 75th percentile | [web.dev](https://web.dev/articles/vitals) | "LCP should occur within 2.5 seconds" and "INP of 200 milliseconds or less" and "maintain a CLS of 0.1. or less" | 2026-12-27 | 2027-06-27 |
| `ws-lighthouse` | Five runs steady the score | [Lighthouse](https://raw.githubusercontent.com/GoogleChrome/lighthouse/main/docs/variability.md) | "The median Lighthouse score of 5 runs is twice as stable as 1 run." | 2026-12-27 | 2027-12-27 |
| `ws-chrome` | Chrome offers Brotli and zstd on HTTPS or localhost | [Chromium](https://raw.githubusercontent.com/chromium/chromium/main/net/http/http_request_headers.cc) | "url.SchemeIsCryptographic()" | 2026-12-27 | 2027-06-27 |
| `ws-firefox` | Firefox on plain HTTP | [Firefox](https://raw.githubusercontent.com/mozilla-firefox/firefox/main/modules/libpref/init/all.js) | "network.http.accept-encoding", "gzip, deflate" | 2026-12-27 | 2027-06-27 |
| `ws-zstd` | Safari's zstd | [MDN data](https://raw.githubusercontent.com/mdn/browser-compat-data/main/http/headers/Content-Encoding.json) | "Before macOS 26.3 Tahoe, Safari cannot decode Zstandard responses." | 2026-12-27 | 2027-06-27 |
| `ws-heuristic` | No header can still mean cached | [MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching) | "all responses should explicitly specify a Cache-Control header" | 2026-12-27 | 2027-12-27 |
| `ws-safari-spec` | Safari 27.3 prefetches by these rules | [Apple](https://developer.apple.com/documentation/safari-release-notes/safari-27_3-release-notes.md) | "action in Speculation Rules" | 2026-12-27 | 2027-06-27 |
| `ws-contain` | Table parts can't be size contained | [CSS Containment 2](https://drafts.csswg.org/css-contain-2/) | "if its principal box is an internal table box" | 2026-12-27 | 2027-12-27 |
| `ws-cv` | `auto` in every engine since September 2025 | [web-features](https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/content-visibility.yml.dist) | "baseline_low_date: 2025-09-15" | 2026-12-27 | 2027-12-27 |
| `ws-caddy` | Caddy's built-in formats | [Caddy](https://caddyserver.com/docs/caddyfile/directives/encode) | "If omitted, zstd (preferred) and gzip are enabled by default." | 2026-12-27 | 2027-06-27 |
| `ws-aspnet` | HTTPS compression is off by default | [Microsoft](https://learn.microsoft.com/en-us/aspnet/core/performance/response-compression?view=aspnetcore-11.0) | "disabled by default because of the security risk" | 2026-12-27 | 2027-06-27 |
| `ws-iis` | IIS's list | [Microsoft](https://learn.microsoft.com/en-us/iis/configuration/system.webserver/httpcompression/) | "mimeType="*/*" enabled="false"" | 2026-12-27 | 2027-12-27 |
| `ws-starlette` | Gzip level 9, over 500 bytes | [Starlette](https://raw.githubusercontent.com/Kludex/starlette/main/starlette/middleware/gzip.py) | "compresslevel: int = 9" | 2026-12-27 | 2027-06-27 |
| `ws-breach` | A secret, repeated input and compression together | [BREACH](https://www.breachattack.com/) | "all the following conditions, you might be vulnerable" | 2026-12-27 | 2027-12-27 |
| `ws-sse` | Six streams without HTTP/2 | [MDN](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events) | "set to a very low number (6)" | 2026-12-27 | 2027-12-27 |
| `ws-h2` | HTTP/2 needs TLS in browsers | [HTTP/2 FAQ](https://http2.github.io/faq/) | "currently no browser supports HTTP/2 unencrypted" | 2026-12-27 | 2027-12-27 |
| `ws-fastapi` | Ping and buffering | [FastAPI](https://raw.githubusercontent.com/fastapi/fastapi/master/docs/en/docs/tutorial/server-sent-events.md) | "every 15 seconds when there hasn't been any message" | 2026-12-27 | 2027-06-27 |
| `ws-nginx-proxy` | nginx drops a silent stream after 60 s | [nginx](https://nginx.org/en/docs/http/ngx_http_proxy_module.html) | "proxy_read_timeout 60s;" | 2026-12-27 | 2027-12-27 |
| `ws-sse-spec` | A status but 200 stops it retrying | [HTML](https://html.spec.whatwg.org/multipage/server-sent-events.html) | "Once the user agent has failed the connection, it does not attempt to reconnect." | 2026-12-27 | 2027-12-27 |
| `ws-timers` | Hidden five minutes and silent | [Chrome](https://developer.chrome.com/blog/timer-throttling-in-chrome-88) | "check timers in this group once per minute" | 2026-12-27 | 2027-12-27 |
| `ws-leak` | Removed parts of a page still held | [Chrome](https://developer.chrome.com/docs/devtools/memory-problems) | "Detached DOM nodes are a common cause of memory leaks." | 2026-12-27 | 2027-12-27 |

## Sources

| Source | Used for | License |
|---|---|---|
| MDN, HTML, CSS, web.dev, Chrome, Microsoft | Browsers, targets, IIS, .NET | CC BY or CC BY-SA, W3C's for CSS: short quotes |
| The others, linked in Facts | Settings, browsers | Not all checked: short quotes |
| Our own runs, 2026-12-27 | Every "we" and "our" | Our own words |
