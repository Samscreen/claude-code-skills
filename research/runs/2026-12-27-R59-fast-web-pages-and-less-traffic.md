# Verification: R59 fast web pages and less traffic (2026-12-27)

The owner ran the prompt on claude.ai and attached the report on 2026-12-27. The report below is unedited.

Checked 2026-12-27 for the module `web-speed`. Of the 39 rows, 18 were verified, 5 were
contradicted in whole or part, 13 are gaps or disputes that a source or a run settled, 1 is a figure
we replaced with our own, and 2 couldn't be verified and aren't used. "Our run" is Chromium 158,
driven by Playwright on a 4-core Linux cloud machine, with Caddy 2.11.8, nginx 1.24, .NET 10 and
Node.js 22 where a row names them. IIS settings weren't run: no Windows machine was at hand.

| Claim | Result | Source opened |
|---|---|---|
| Facts 1 to 5: Core Web Vitals, their targets and the 75th percentile | verified; since December 2025 every engine reports LCP and INP, but CLS is Chromium only | web.dev, Web Vitals; MDN compatibility data |
| Fact 6, and "unverified": Lighthouse varies, and the median of 5 runs is twice as stable | verified; the report's margins of 10% and 20% are its own and not used | Lighthouse, `variability.md` |
| Lighthouse CI's `median`, and section 6: it bundles Lighthouse 12 | contradicted in part: the setting exists, but `@lhci/cli` 0.18.0 depends on Lighthouse 13.9.0 | Lighthouse CI configuration page; npm registry |
| "Unverified": MDN's limit of 6 SSE connections, and 100 on HTTP/2 | verified; in our run on Chromium 158 a seventh tab's page wouldn't load and an ordinary request stalled on HTTP/1.1, and all seven worked on HTTP/2 | MDN, Using server-sent events; our run |
| "Common knowledge": browsers use HTTP/2 only over TLS | verified | HTTP/2 FAQ |
| "Unverified": zstd is offered only over HTTPS, and Q4: plain-HTTP tools "will probably get gzip or Brotli" | contradicted in part: plain HTTP gets gzip and deflate alone, neither Brotli nor zstd, except on `localhost`, where Chrome offers all | Chromium's `http_request_headers.cc`; Firefox's `all.js`; our run |
| Contested: zstd in Safari | found while checking: since Safari 26.3, and only on macOS 26.3 and later, which explains the two readings | MDN compatibility data; web-features |
| Contested: speculation rules in Safari | found while checking: Safari 27.3, 2026-12-14, prefetch only; Firefox has none | Apple's Safari 27.3 release notes; web-features |
| Contested: the date of `content-visibility` | found while checking: the property came with Safari 18, but its `auto` value with Safari 26, so 2025-09-15 | web-features |
| Q3: `content-visibility: auto` on `tbody` chunks of 100 rows | contradicted: size containment has no effect on table parts, so nothing is skipped. In our run `tbody` groups saved nothing, and blocks holding their own tables cut 10,000 rows to under 5 ms | CSS Containment Level 2; our run |
| Q3: find in page still reaches skipped rows | verified | MDN, `content-visibility`; our run |
| "7x rendering boost" from `content-visibility` | not used: no hardware given; we timed our own | our run |
| "Not found": a number of rows past which to page | found while checking: no source gives one, so the module gives our timings; web.dev's figure is 1,400 elements for a page | web.dev, DOM size; our run |
| Q2: `fetchpriority` and loading order | verified: Chrome 103, Firefox 132, Safari 17.2; never lazy-load the main image | web-features; web.dev, Optimize LCP |
| "Not covered": layout redone by mixed reads and writes | found while checking: 200 rows took 1,118 ms mixed, 14 ms in two passes | web.dev, layout thrashing; our run |
| "Not found": a page left open for weeks | found while checking: Chrome's leak guide covers detached nodes, and hidden timers may run once a minute | Chrome DevTools docs; Chrome timer post |
| Facts 7 to 12: Caddy's formats, 512 bytes, level 3, SSE, ranges | verified; `encode` passed a stream at once and a 304 on Caddy 2.11.8 | Caddy docs; our run |
| Facts 13 to 19: ASP.NET Core 11's providers, HTTPS setting and levels | verified; the docs advise a smallest size, but the middleware has none: 7 bytes became 33 on .NET 10 | Microsoft Learn; our run |
| Fact 20: nginx removes `Accept-Encoding` when it proxies | contradicted in part: Microsoft's page says so, but nginx 1.24 with its default settings passed it on, and the app compressed | Microsoft Learn; our run |
| Fact 21: nginx 1.30.9 and 1.31.11 | verified; not used | nginx.org |
| Q4: nginx's gzip settings (not opened in the report) | verified: off, HTML alone and level 1 by default; checked with `nginx -t` and run | nginx docs; our run |
| Q6: `proxy_buffering` and streams | found while checking: a response header, `X-Accel-Buffering: no`, turns it off, and a stream silent for 60 seconds is cut | nginx proxy docs; our run |
| Q4: IIS (not opened in the report) | found while checking: JSON isn't in the documented default list; Brotli comes from Microsoft's IIS Compression extension | Microsoft Learn, `httpCompression` and IIS Compression |
| "Unverified": Starlette's defaults of 500 bytes and level 9, and no compression of SSE | verified | Starlette's `gzip.py` |
| "Unverified": Node.js zstd is experimental | verified | Node.js zlib docs |
| Belief 6: Brotli's top level is too slow per answer (unmeasured in the report) | found while checking: 1,059 ms for 738 KB against 6 ms at level 4; Node.js 22's default is the top level | our runs |
| "Not found": sizes and times on JSON | found while checking: on a 4-core cloud server, Python 3.13, brotli 1.2.1, zstandard 0.26.0 | our runs |
| BREACH, and what it needs | verified | breachattack.com |
| Belief 9 and "not found": SSE uses less traffic than polling | found while checking: 4 bytes a second a page against 0.8 KB a poll with no changes, both tiny on a local network, so connections decide it | our run |
| Q5: SSE reconnects by itself | contradicted in part: after a network break, yes; after any status but 200 it stops for good, as a restarting proxy's 502 does | HTML standard; our run |
| Q5: `since`, tombstones and a full answer when too old (unsourced in the report) | found while checking: written and run with FastAPI 0.168.5 and Chromium 158 | our run |
| "Not covered": the server's own SSE class | found while checking: FastAPI has one that pings every 15 seconds and turns off nginx's buffering | FastAPI docs |
| Q5: `NetworkCostType`; Linux and browsers not covered | verified; NetworkManager has a metered property, and `navigator.connection` is Chrome and Edge only | Microsoft Learn; NetworkManager docs; MDN compatibility data |
| Q6: `Server-Timing` | verified; read back in Chromium in our run | MDN; our run |
| Q1: the `web-vitals` library with `sendBeacon` | verified: version 6 run with its own script file | web-vitals README; our run |
| Fact 22: RFC 9842, September 2025 | verified; not used, since few small tools need it | RFC 9842 |
| Fact 26: JavaScript costs processor time | verified; not quoted | Web Almanac 2025 |
| Facts 27 to 29, and the workplace studies | unverifiable here: not opened, and not used | none |
| "Not found": how much HTTP/2 speeds a page on a wired network | unverifiable: no source found, and not measured | none |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R59 · FORM: research-result v1
Save as: R59-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

**Bottom line:** For a 1-to-50-user in-house tool on a local network, the measurable wins this run could source are server-side and browser-side. They are: compress text over 512 bytes to 1 KB with zstd or gzip at a low level; serve multi-tab Server-Sent Events over HTTP/2 rather than HTTP/1.1; and time the server with `Server-Timing`. Chasing a single Lighthouse score is not one of them. Two items in "What we believe" are wrong or incomplete. Stock Caddy cannot Brotli-compress on the fly.\[1\] And "HTTP/2 hardly helps on a LAN" misses the HTTP/1.1 six-connection limit that breaks multi-tab SSE dashboards.\[2\]

Research budget note: this run hit its search limit (18 searches) and a fetch rate limit before Questions 3, 5 and parts of 6 were fully sourced. Rule 10 applies. Anything I saw only in a search-result summary, and did not copy from an opened page, is listed under section 9 as "unverified" and is not in the Facts table.

## 1. Summary

- Core Web Vitals are unchanged: LCP ≤ 2.5 s, INP ≤ 200 ms and CLS ≤ 0.1, judged at the 75th percentile of page loads "segmented across mobile and desktop devices" (web.dev, last updated 31 Oct 2024). web.dev says stable metrics "won't change more than once per year".\[3\] I found no announced change.
- One Lighthouse run proves little. Lighthouse's own docs say scores "will change due to inherent variability… even if there hasn't been a code change".\[4\] In CI, use several runs and assert on the median.\[4\]\[5\]
- Lighthouse 13 (10 Oct 2025) removed the old audits "from both the report and the underlying JSON", according to the Chrome for Developers blog post "What's new in Lighthouse 13". For example, server-response-time, redirects and uses-text-compression are now part of document-latency-insight. Scoring did not change. CI assertions keyed to old audit IDs will break.\[6\]
- Caddy compresses with zstd (preferred) and gzip when `encode` is given without arguments. The default minimum is 512 bytes. zstd levels are named (`fastest`, `default`, `better`, `best`), and `default` is "roughly equivalent to" zstd level 3.\[7\] Stock Caddy has no on-the-fly Brotli.\[1\]\[8\]
- In ASP.NET Core 11 the response-compression middleware adds Zstandard as a default provider and prefers it over Brotli and then gzip. HTTPS compression stays off by default because of BREACH and CRIME risk. Kestrel and HTTP.sys have no built-in compression.\[9\]
- Microsoft's guidance: "Don't compress files smaller than about 150 - 1,000 bytes".\[9\] Caddy's default floor is 512 bytes.\[1\]\[10\] So "very small answers aren't worth compressing" is confirmed, with a numeric range.
- nginx's current versions are 1.30.9 stable and 1.31.11 mainline, both released 9 Dec 2026.\[11\] zstd in nginx needs a third-party module (from search excerpts, unverified).\[12\] Plan on gzip with nginx, or put Caddy in front.
- Compression Dictionary Transport is RFC 9842 (Standards Track, September 2025).\[13\] Its own example delta-compresses a 100 KB script update to 1 KB.\[14\] Treat that as an illustration, not a benchmark.
- SSE over HTTP/1.1 is capped at a few connections. MDN's "Using server-sent events" says that without HTTP/2 "the limit is per browser and is set to a very low number (6)", counted across all tabs, and that Chrome and Firefox marked the issue "Won't fix". This quote is from a search excerpt; I could not open the page. Wall displays plus several open tabs can starve the tool's ordinary requests. HTTP/2 removes the cap.\[15\]
- Compression and SSE interact. Caddy does not hold back `text/event-stream` responses to reach its size threshold.\[1\] Starlette's GZipMiddleware excludes `text/event-stream` by default; commit a9a8dab, "Don't compress on server sent events (#2871)", added it to `DEFAULT_EXCLUDED_CONTENT_TYPES` (GitHub excerpt). Check every other proxy layer before streaming through it.
- Compressed responses lose byte ranges. In Caddy, encoded responses have "no `Content-Length` or `Accept-Ranges`".\[1\] Do not compress large downloads that must be resumable; serve them precompressed or uncompressed.
- `content-visibility: auto` is supported in all three engines; web.dev says Baseline Newly available since September 2024, though the same page also shows a September 2025 banner.\[16\] It is the cheapest fix for long server-rendered pages before reaching for virtualisation.
- `fetchpriority` is Baseline 2024 (Chrome 102/103, Safari 17.2, Firefox 132), from search excerpts, unverified.\[17\]\[18\] Speculation rules are Chromium-only or nearly so. Whether Safari has shipped is contested.\[19\]\[20\]\[21\]
- Workplace evidence: Barber & Lucas (CACM 1983) is the strongest peer-reviewed field study of operators. Higher system response time lowered transaction volume. Errors fell up to 12 s and rose beyond it.\[22\]\[23\] Doherty & Thadani's famous IBM paper (1982) is a vendor white paper with no independent replication.\[24\]
- For a small server-rendered tool, the order of payoff is: add `Server-Timing` and fix the slow query; compress text with zstd/gzip at a low level; set image dimensions and `fetchpriority="high"` on the one LCP image; use `defer` for scripts; then `content-visibility` for long pages.

## 2. Corrections

| Belief | Verdict | Correct fact | Source |
|---|---|---|---|
| CWV are LCP, INP, CLS at 2.5 s / 200 ms / 0.1 at p75 | **Confirmed, with one detail added** | The 75th percentile is taken "segmented across mobile and desktop devices", and a page passes only if all three metrics meet target. Stable metrics change at most once a year.\[3\] No change has been announced. | https://web.dev/articles/vitals |
| One Lighthouse run on a dev PC says little | **Confirmed** | Lighthouse docs: scores change "even if there hasn't been a code change". Their table rates "Client hardware variability" as High impact.\[4\] | https://github.com/GoogleChrome/lighthouse/blob/main/docs/variability.md |
| On a LAN, server time and browser work matter more than size | **Partly confirmed; not directly sourced** | The Web Almanac confirms the browser-work half: JavaScript is heavy "because the browser has to spend significant CPU power parsing and executing it".\[25\] I found no source comparing LAN transfer time with server time. Measure it with `Server-Timing` (Q6). | https://almanac.httparchive.org/en/2025/page-weight |
| Most small tools need no framework and are faster without | **Not found** | I found no measured figure with hardware, version and baseline. Under rule 9 this stays unproven. | — |
| Tables over ~1,000 rows need paging or virtualisation | **Not found as a number; refined** | No primary source gives a row threshold. `content-visibility: auto` (in all three engines) skips rendering of off-screen chunks\[16\] and should be tried before virtualisation on server-rendered tables. | https://web.dev/blog/css-content-visibility-baseline |
| Browsers support zstd and Brotli; Brotli max level too slow for dynamic answers | **Partly wrong / incomplete** | (a) Safari's zstd status is contested in caniuse excerpts; Chrome since 123 and Firefox since 126 are well corroborated (excerpts).\[26\]\[27\]\[28\]\[29\] (b) Stock Caddy cannot produce Brotli on the fly at all; its `encode` offers only gzip and zstd.\[1\]\[8\]\[10\] (c) ASP.NET Core's Brotli and Gzip providers default to "the fastest compression level".\[9\] I opened no measurement of Brotli-11 timing, so "too slow" remains unmeasured here. | https://caddyserver.com/docs/caddyfile/directives/encode ; https://learn.microsoft.com/aspnet/core/performance/response-compression?view=aspnetcore-11.0 |
| Compressing very small answers costs more than it saves | **Confirmed, with numbers** | "Don't compress files smaller than about 150 - 1,000 bytes"; compressing them "might produce a compressed file larger than the uncompressed file."\[9\] Caddy's default floor is 512 bytes.\[1\]\[10\] | https://learn.microsoft.com/aspnet/core/performance/response-compression?view=aspnetcore-11.0 |
| HTTP/2 and HTTP/3 hardly help on a wired LAN | **Incomplete — corrected** | For SSE dashboards the protocol matters even on a LAN. MDN's "Using server-sent events" says that without HTTP/2 "the limit is per browser and is set to a very low number (6)", counted across tabs, and that the issue "has been marked as 'Won't fix' in Chrome and Firefox". Over HTTP/2 the stream limit is negotiated and "(defaults to 100)". This is from a search excerpt; the page did not load. I found no measured page-load benefit on a LAN. | MDN "Using server-sent events" (excerpt) |
| SSE suits a listen-only page and uses less than polling | **Partly confirmed; traffic claim not measured** | SSE reconnects by default (MDN, excerpt).\[2\] I found no measured traffic or server-cost comparison against polling for 1–50 users. Watch for compression middleware buffering the stream; Caddy explicitly does not.\[1\] | https://caddyserver.com/docs/caddyfile/directives/encode |
| A page open for weeks on a wall display leaks memory unless designed for it | **Not found** | I found no primary source this run. Not covered. | — |

## 3. Facts table

Only quotes copied from pages opened in this run appear here.

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | LCP "good" threshold | ≤ 2.5 s | https://web.dev/articles/vitals | "LCP should occur within 2.5 seconds"\[3\] | Page updated 2024-10-31 |
| 2 | INP "good" threshold | ≤ 200 ms | https://web.dev/articles/vitals | "pages should have a INP of 200 milliseconds or less"\[3\] | 2024-10-31 |
| 3 | CLS "good" threshold | ≤ 0.1 | https://web.dev/articles/vitals | "should maintain a CLS of 0.1. or less"\[3\] | 2024-10-31 |
| 4 | Percentile used | p75, mobile and desktop separately | https://web.dev/articles/vitals | "a good threshold to measure is the 75th percentile of page loads"\[3\] | 2024-10-31 |
| 5 | Change cadence | ≤ once per year | https://web.dev/articles/vitals | "Stable Core Web Vitals metrics won't change more than once per year."\[3\] | 2024-10-31 |
| 6 | Lighthouse run-to-run variability | Scores vary without code change | https://github.com/GoogleChrome/lighthouse/blob/main/docs/variability.md | "Lighthouse performance scores will change due to inherent variability"\[4\] | Read 2026-12-27 |
| 7 | Caddy default encodings | zstd preferred, then gzip | https://caddyserver.com/docs/caddyfile/directives/encode | "If omitted, `zstd` (preferred) and `gzip` are enabled by default."\[1\]\[7\] | Read 2026-12-27 |
| 8 | Caddy minimum size | 512 bytes | same | "the minimum number of bytes a response should have to be encoded (default: 512)"\[1\]\[10\] | Read 2026-12-27 |
| 9 | Caddy zstd default level | ≈ zstd level 3 | same | "roughly equivalent to the default Zstandard mode (level 3)"\[1\]\[7\] | Read 2026-12-27 |
| 10 | Caddy and SSE | SSE streamed, not buffered | same | "are not held back to reach this threshold"\[1\] | Read 2026-12-27 |
| 11 | Caddy and ranges | Encoded responses not range-able | same | "so clients can't make range requests for them"\[1\] | Read 2026-12-27 |
| 12 | Caddy Vary | Always on eligible responses | same | "always get `Vary: Accept-Encoding`"\[1\] | Read 2026-12-27 |
| 13 | Smallest response worth compressing | ~150–1,000 bytes | https://learn.microsoft.com/aspnet/core/performance/response-compression?view=aspnetcore-11.0 | "Don't compress files smaller than about 150 - 1,000 bytes"\[9\] | Read 2026-12-27 |
| 14 | ASP.NET Core HTTPS compression | Off by default | same | "which is disabled by default because of the security risk"\[9\] | Read 2026-12-27 |
| 15 | ASP.NET Core 11 default preference | zstd → Brotli → gzip | same | "compression defaults to Zstandard compression."\[9\] | Read 2026-12-27 |
| 16 | ASP.NET Core zstd quality range | 1–22 | same | "The Zstandard quality level ranges from 1 to 22"\[9\] | Read 2026-12-27 |
| 17 | ASP.NET Core Brotli/Gzip default level | Fastest | same | "default to the fastest compression level"\[9\] | Read 2026-12-27 |
| 18 | Kestrel / HTTP.sys compression | None built in | same | "don't currently offer built-in compression support."\[9\] | Read 2026-12-27 |
| 19 | ASP.NET Core 11 Vary change | Vary on all eligible responses | same | "adds `Vary: Accept-Encoding` even to responses whose body it doesn't compress"\[9\] | Read 2026-12-27 |
| 20 | Doc claim about nginx proxy | Accept-Encoding removed | same | "When Nginx proxies the request, the `Accept-Encoding` header is removed."\[9\] | Read 2026-12-27 |
| 21 | nginx current versions | 1.30.9 stable, 1.31.11 mainline | https://nginx.org/2026.html | "nginx-1.30.9 stable and nginx-1.31.11 mainline versions have been released"\[11\] | 2026-12-09 |
| 22 | Compression Dictionary Transport | RFC 9842, Standards Track | https://www.rfc-editor.org/rfc/rfc9842.html | "registers content-encoding values for compressing with Brotli and Zstandard using a negotiated dictionary"\[14\] | 2025-09 |
| 23 | RFC 9842 illustrative delta | 100 KB → 1 KB | same | "delta-compressed app.v2.js resource - 1KB"\[14\] | 2025-09 |
| 24 | RFC 9842 code licence | Revised BSD | same | "Code Components extracted from this document must include Revised BSD License text"\[14\] | 2025-09 |
| 25 | content-visibility status | Baseline Newly available (date conflicts on page) | https://web.dev/blog/css-content-visibility-baseline | "now Baseline Newly available as of September 2024"\[16\] | Published 2024-10-30 |
| 26 | Why JS is costly | CPU parse/execute | https://almanac.httparchive.org/en/2025/page-weight | "the browser has to spend significant CPU power parsing and executing it"\[25\] | 2026-01-15 |
| 27 | SRT and operator errors | Errors fell up to 12 s | https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1290169 | "Total errors actually decreased as response time increased, up to times of 12 seconds."\[23\] | 1983 (CACM 26(11)) |
| 28 | Review of 40 years of SRT research | Control tasks need immediate response | https://academic.oup.com/iwc/article-abstract/23/5/555/662569 | "For control tasks, immediate response times are necessary for optimal user performance"\[30\] | 2011 |
| 29 | Mobile search latency tolerance | ~4× desktop | https://arxiv.org/abs/2101.09086 | "mobile web search users are four times more tolerant to response latency"\[31\] | 2021 |

## 4. Findings

### Q1. Measuring

**Current metrics.** LCP ≤ 2.5 s, INP ≤ 200 ms and CLS ≤ 0.1. A page passes "if it meets the recommended targets at the 75th percentile for all three" (web.dev Web Vitals, updated 31 Oct 2024). All three are listed as "Stable". INP replaced FID in 2024.\[3\] I found no announced threshold change; web.dev commits to changes "not more than once per year" with notice.

**Lab against field.** Lighthouse is a lab tool. Its variability doc lists page nondeterminism, local network, client hardware and resource contention as high-impact sources of variance, and advises running it repeatedly.\[4\] Field data, meaning CrUX and the `web-vitals` library, measures real visits. web.dev says CrUX "does not provide the detailed, per-pageview telemetry" needed to diagnose, and "strongly recommend[s]" real-user monitoring.\[3\]

**In-house pages no public tool can reach.** PageSpeed Insights and CrUX only see public, sufficiently visited origins. An intranet tool will have no CrUX data. This is inference; I found no source stating it. Do this instead:
1. Load the `web-vitals` library, which web.dev calls the easiest way to measure all the Core Web Vitals, and POST each metric to your own endpoint, for example with `navigator.sendBeacon`.\[3\] Store the raw values and report the p75 per page per week. With 1–50 users, also report the count; p75 of 12 samples is noise.
2. Run Lighthouse locally against the intranet URL (CLI or DevTools). It works on any URL the machine can reach.

**Chrome Performance panel, short method.** I opened no primary Chrome docs page this run, so treat this as unsourced practice:
- Open an incognito window.
- In the Performance panel, set CPU throttling to 4× to imitate the old PCs.
- Record a reload, then record the interaction that feels slow.
- Look for long tasks (over 50 ms) on the Main track, and read the LCP and INP insights.
- Check the server row in the Network/Timings view for `Server-Timing` entries.

**CI check.** Use Lighthouse CI (`@lhci/cli`) with `numberOfRuns: 5` and `aggregationMethod: "median"` on timing assertions. Its docs list `median`, `optimistic`, `pessimistic` and `median-run` (excerpt).\[5\] Assert on facts that do not vary, such as JS bytes, request count and image dimensions, rather than only the score. A sensible margin is to warn at a 10% regression from the main-branch median and fail at 20%. That margin is my recommendation, not a sourced figure. Pin the Lighthouse version. According to the Chrome for Developers blog "What's new in Lighthouse 13" (10 Oct 2025), "in Lighthouse 13 we are removing the old audits from both the report and the underlying JSON". The same post says the performance score did not change.

### Q2. Loading

**Order for a server-rendered page.**
1. Inline or link critical CSS in `<head>`.
2. Preload only the one or two fonts actually used above the fold (as WOFF2) with `font-display: swap`.
3. Load scripts with `<script defer>`, or `type="module"`, which defers by default.
4. Use `modulepreload` for a module graph you know you'll need.
5. Give the LCP image `fetchpriority="high"`, explicit `width` and `height`, and no `loading="lazy"`.
6. Lazy-load images below the fold.

The loading order is standard practice; I opened no single primary page for it this run.

**Support today**
- `fetchpriority`: Baseline 2024. Chrome/Edge 102–103, Safari 17.2, Firefox 132, the last released 29 Oct 2024 (web.dev blog, Firefox release notes and MDN excerpts; unverified on an opened page).\[17\]\[32\]\[33\]
- `content-visibility`: all three engines. web.dev's article says "Baseline Newly available as of September 2024", while a banner on the same page says "as of September 15, 2025".\[16\] Excerpts give Chrome 85, Firefox 125 and Safari 18.\[34\]\[35\] web.dev's demo reports "a 7x rendering performance boost on initial load", but gives no hardware, so see section 9.\[16\] Pair it with `contain-intrinsic-size: auto <estimate>` to avoid scrollbar jumps and CLS.\[34\]
- Speculation rules: Chromium (Chrome/Edge 109+) for prefetch and prerender.\[36\]\[37\] Safari is **contested** (see section 9). Firefox has not shipped.\[37\] Browsers that don't support it ignore it, so it is safe as progressive enhancement.\[21\]\[38\] On a LAN with a fast server, prefetching same-site links is cheap; avoid `prerender` on pages with side effects.
- `defer`, `modulepreload`, AVIF and WebP: I opened no primary support page this run, so these are not in the Facts table.

**What gives most for a small server-rendered tool:**
1. Fix server time first (Q6).
2. Compress HTML, CSS, JS and JSON (Q4).
3. Ship little or no JavaScript, and `defer` what remains.
4. Give images dimensions, and `fetchpriority="high"` on the one hero image if there is one.
5. Use `content-visibility: auto` on long lists.

Speculation rules are a cheap extra for page-to-page navigation in Chromium-only fleets.

### Q3. Staying quick once open

**Long tables and lists.** No primary source gives a row-count threshold. In order of effort:
1. Server-side paging with a cursor (Q5).
2. `content-visibility: auto` on row groups, for example `<tbody>` chunks of 100 rows, with `contain-intrinsic-size`. The DOM stays complete, so Ctrl+F and accessibility keep working.\[39\]\[40\]
3. Real virtualisation, drawing only the visible rows, only when the DOM itself becomes the cost.

**Layout redo, workers, partial updates, framework cost.** Not covered with opened sources this run. The Web Almanac's point that JavaScript costs CPU to parse and execute, not just bytes, is the one sourced principle.\[25\] I found no measured framework size and time figure meeting rule 9. It belongs under "Not covered".

**Wall displays open for weeks.** Not found. Unsourced practice for the module, to be verified:
- Plan a scheduled full `location.reload()` at a quiet hour, guarded by a server health check so the page never reloads into an error page.
- Clear timers on teardown.
- Make sure the SSE `EventSource` count stays at one per page.

### Q4. Compression and format

**Encodings and support.** Chrome added zstd `Content-Encoding` in version 123 and Firefox in 126 (several excerpts, including Phoronix and caniuse).\[26\]\[27\]\[29\]\[41\] Safari's status is contested (section 9). One secondary source says browsers advertise zstd only over HTTPS (unverified).\[42\] Plain-HTTP intranet tools will therefore probably get gzip or Brotli, not zstd. Verify on your own fleet by logging `Accept-Encoding`.

**Server switches**

- **Caddy** (opened doc): `encode` alone enables zstd and gzip.\[1\]\[7\]\[43\] Example:
  ```
  encode {
      zstd           # levels: fastest | default | better | best (default ≈ zstd 3)
      gzip 5
      minimum_length 1024   # default 512
  }
  ```
  Stock Caddy cannot do on-the-fly Brotli.\[8\] `file_server { precompressed br zstd gzip }` serves pre-built `.br`, `.zst` and `.gz` siblings (excerpt).\[44\] Encoded responses lose `Accept-Ranges`.\[1\]
- **ASP.NET Core 11** (opened doc): `builder.Services.AddResponseCompression(o => { o.EnableForHttps = true; /* only after BREACH review */ }); app.UseResponseCompression();`. Default providers are zstd, Brotli and gzip. Set `ZstandardCompressionProviderOptions` quality 1–22; the doc's example uses 6. Brotli and gzip default to `CompressionLevel.Fastest`. Microsoft recommends server-level compression (IIS, nginx) where available. Kestrel has none of its own.\[9\]
- **IIS**: dynamic compression is gzip by default. The ASP.NET doc notes IIS "can apply Gzip at the IIS web server" even when the app disables it.\[9\] I opened no IIS page for zstd or Brotli.
- **nginx**: core `gzip on; gzip_types text/css application/javascript application/json image/svg+xml; gzip_min_length 1024; gzip_comp_level 5;`. These directive names are standard, but I did not open nginx docs this run. zstd needs a third-party module (GetPageSpeed or tokers `zstd-nginx-module`; excerpts).\[12\]\[45\] Brotli needs `ngx_brotli`, also third-party.
- **FastAPI/Starlette**: `app.add_middleware(GZipMiddleware, minimum_size=1000, compresslevel=5)`.\[46\] Starlette's source signature is "minimum_size: int = 500, compresslevel: int = 9" (GitHub search excerpt), so the defaults are 500 bytes and level 9. Lower the level for dynamic answers. zstd and Brotli need a third-party middleware such as `starlette-compress` or `starlette-cramjam`.
- **Node.js**: `node:zlib` gained zstd in Node.js 22.15.0 "Jod" LTS. Its release notes (2025-04-23) list "deps,tools: add zstd 1.5.6 (Jan Martin) #52100". The nodejs.org zlib docs say "Added in: v23.8.0, v22.15.0 · Stability: 1 - Experimental" (search excerpt). Brotli and gzip are stable.

**Smallest worth compressing.** Microsoft gives about 150–1,000 bytes;\[9\] Caddy defaults to 512.\[1\]\[10\] Use 512–1,024 bytes.

**Measured size and time on JSON and HTML.** I opened no benchmark with hardware, version, input size and baseline. So under rule 9: not found. Measure locally with `zstd -b1 -e19 file.json` and `brotli -q 4/11`, on one of the old PCs.

**Shared dictionaries.** RFC 9842 (September 2025) defines `Use-As-Dictionary`, `Available-Dictionary`, and the `dcb`/`dcz` encodings.\[13\]\[47\] The RFC's illustration is a 100 KB script whose next version ships as a 1 KB delta.\[14\] A secondary excerpt says it is HTTPS-only (unverified).\[47\] It is worth considering only for a large, frequently updated JS bundle. Most small tools should skip it.

**BREACH.** ASP.NET Core keeps HTTPS compression off by default because dynamic pages that mix secrets (CSRF tokens) with attacker-reflected input can leak through compressed size. Mitigations it names are antiforgery tokens.\[9\] Other mitigations: don't compress responses that both reflect user input and contain secrets, or mask tokens per response. The risk needs an attacker able to observe sizes and inject requests. It is low on a trusted LAN but not zero.

**When JSON should become something else.** Not covered with sources. Rule of thumb, unsourced: compressed JSON is usually enough under a few MB. Consider a binary format such as MessagePack or Protobuf only when profiling shows parse time, not transfer time, dominates.

### Q5. Sending less

**SSE vs WebSocket vs polling.** SSE is one long HTTP response that reconnects automatically. MDN's "Using server-sent events" says that without HTTP/2 "the limit is per browser and is set to a very low number (6)", across tabs. Over HTTP/2 the number of streams is negotiated and "(defaults to 100)". Both quotes are from a developer.mozilla.org search excerpt. For 1–50 listen-only users, SSE over HTTP/2, with one stream per page multiplexing all event types, is the simplest fit.\[48\] I found no measured traffic or server-cost comparison against polling. The claim stays unproven here.

**Changes since the last answer, batching, paging.** No opened source this run. Recommended pattern, unsourced:
- Send `?since=<opaque cursor>` with a monotonic change sequence (row version), and return the changes plus the new cursor.
- Return deletes as tombstones.
- Re-send the full set when the cursor is too old.

**Resuming a broken transfer.** Byte-range resume requires an uncompressed or statically precompressed response with `Accept-Ranges`. Caddy strips ranges from encoded responses, and ASP.NET Core skips compression when the request has `Content-Range`.\[1\]\[9\] So serve large downloads as static files with compression off, or precompressed.

**Block-level sync.** Not covered.

**Metered connections.** On Windows, `Windows.Networking.Connectivity`'s `ConnectionCost.NetworkCostType` (Unrestricted, Fixed, Variable, plus `Roaming`, `OverDataLimit`) tells a desktop app the connection is metered (Microsoft Learn excerpts, unverified on an opened page).\[49\]\[50\] Linux (NetworkManager metered property) and the browser (`Save-Data`, `navigator.connection.saveData`) are not covered this run.

### Q6. The server's side

**Where does time go?** Emit `Server-Timing: db;dur=53, app;dur=47.2` (W3C Server Timing; MDN excerpt).\[51\]\[52\] DevTools shows it in the request's Timing tab, and `PerformanceServerTiming` exposes it to your RUM beacon, so field data can split server, network and browser time.\[51\]\[53\] MDN warns the header may expose sensitive infrastructure detail;\[54\] on an intranet this is acceptable. Tracing (OpenTelemetry) is not covered.

**Worker settings for 1–50 users.** Not covered with sources.

**Streaming a long answer.** Caddy streams SSE and `Incremental: ?1` responses without buffering (opened doc, which cites RFC 10036).\[1\] Starlette's GZipMiddleware compresses each streamed chunk as sent (excerpt).\[55\] nginx 1.30 changed proxy defaults to HTTP/1.1 with upstream keep-alive (secondary excerpts: Help Net Security, heise).\[56\]\[57\] Check `proxy_buffering` for streams; nginx docs were not opened.

**HTTP/2 and HTTP/3 on a LAN.** I found no measured benefit for page loads on a wired LAN. The real LAN reason for HTTP/2 is the SSE connection cap above. Note that browsers use HTTP/2 only over TLS; that is common knowledge, not sourced this run. An intranet tool on plain `http://` stays HTTP/1.1.

**Evidence that speed changes behaviour at work:**

| Study | Measured | Sample | Effect | Replicated? |
|---|---|---|---|---|
| Barber & Lucas, CACM 26(11) 972–986, 1983 | Field study of CRT operators: transactions, errors, satisfaction against SRT | Not in abstract (not found) | Total and productive transactions fell as SRT rose. Errors fell up to 12 s and rose beyond. Satisfaction was lower with long SRT.\[23\] | Partly: Hoxmeier & DiCesare 2000 report intolerance near 12 s (unverified)\[58\] |
| Doherty & Thadani, IBM GE20-0752-0, 1982 | Transactions per user-hour against SRT (internal IBM data) | Unclear | Reported ≈180 → ≈371 transactions/hour from 3 s to 0.3 s (unverified; vendor)\[59\]\[60\] | No independent replication found |
| Dabrowski & Munson, *Interacting with Computers* 23(5), 2011 | Narrative review of 40 years of SRT studies | n/a | Control tasks need immediate response; conversational tasks tolerate some delay\[30\] | — (review) |
| Arapakis, Park & Pielot, CHIIR 2021 | Self-reported experience against injected search latency (mobile) | N=30 | No significant difference up to ~3.8–5.8 s; mobile ~4× more tolerant than desktop\[31\] | Authors call for a larger replication\[31\] |

Interpretation: the workplace evidence is old, mostly about terminals, and supports "slower is worse for throughput and satisfaction". It does not support any precise millisecond target for in-house tools. Don't cite "400 ms" as Doherty's finding; the subagent found secondary sources saying the paper never states it (unverified).\[60\]\[61\]\[62\]

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| nginx | Web server / reverse proxy | 1.30.9 stable; 1.31.11 mainline | 2026-12-09\[11\] | distro package or nginx.org repo | BSD-2-Clause (excerpt)\[63\] | https://nginx.org/2026.html |
| Caddy | Web server with built-in zstd/gzip | Not found (docs reference v2.11.8 behaviour) | Not found | `caddy run` | Apache-2.0 (not verified this run) | https://caddyserver.com/docs/caddyfile/directives/encode |
| ASP.NET Core | Response compression middleware incl. zstd | 11 (docs moniker `aspnetcore-11.0`; GA date not verified) | Not found | `dotnet new web` | MIT (not verified this run) | https://learn.microsoft.com/aspnet/core/performance/response-compression?view=aspnetcore-11.0 |
| Lighthouse | Lab audit | 13.0.0 known; latest 13.x not verified | 2025-10-10 (Chrome for Developers, "What's new in Lighthouse 13": "available immediately on the command line through npm… It will land in Chrome stable in Chrome 143.") | `npx lighthouse <url> --view` | Apache-2.0 | Chrome for Developers blog, "What's new in Lighthouse 13" |
| Lighthouse CI | Repeated runs + assertions in CI | Not found | Not found | `npx @lhci/cli autorun` | Apache-2.0 | lighthouse-ci docs (excerpt) |
| web-vitals | Field measurement of CWV | Not found | Not found | `npm i web-vitals` | Apache-2.0 (not verified) | https://web.dev/articles/vitals |
| zstd CLI | Measure zstd size and speed locally | 1.5.6 known (Phoronix excerpt); latest not verified\[41\] | Not found | `zstd -b1 -e19 sample.json` | BSD or GPLv2 dual (not verified) | — |

## 6. Changing in the next 12 months

- **nginx:** the 1.30 stable branch is current. By nginx's usual pattern, the next even stable (1.32) would arrive around April 2027, but I found no announcement, so this is not confirmed. Expect continued security releases; nine stable point releases shipped in 2026.\[11\]
- **ASP.NET Core 11:** the Vary behaviour change is documented as a breaking change. `Vary: Accept-Encoding` is now added to all eligible responses.\[9\] Retest caches and CDNs.
- **Lighthouse:** 13.x audit IDs differ from 12.x. Several excerpts claimed the current LHCI release bundles Lighthouse 12 (unverified).\[6\] Pin the versions.
- **Node.js zstd** is still "Experimental" according to the nodejs.org zlib docs (excerpt), even though Node.js 22.15.0 added zstd 1.5.6 (release notes, 2025-04-23). An API change is possible.
- **Core Web Vitals:** no announced change. Any change would come with notice, at most once a year.\[3\]
- **End-of-support dates** for Node.js, .NET 10/11, Caddy and Chrome: **not found** this run. Flag them for R60.

## 7. Common mistakes (including AI assistants')

- **Treating one Lighthouse score as truth.** It varies run to run without code changes (Lighthouse docs). Use the median of several runs, and field data where you can get it.\[4\]
- **Saying "Caddy supports Brotli".** Stock `encode` supports only gzip and zstd.\[1\] Brotli is limited to serving precompressed `.br` files, or a plugin.\[8\]\[10\]
- **Saying ASP.NET Core compresses HTTPS by default.** It does not: `EnableForHttps` is false "because of the security risk".\[9\]
- **Assuming Kestrel compresses.** It has no built-in compression; you add the middleware, or use IIS or nginx in front.\[9\]
- **Compressing everything.** Below ~150–1,000 bytes compression can enlarge the response (Microsoft). Already-compressed images and fonts gain nothing.\[9\]
- **Putting compression in front of SSE without checking buffering.** Caddy streams SSE correctly;\[1\] other layers may buffer until a threshold or until the stream closes.
- **Expecting resumable downloads through on-the-fly compression.** Encoded responses lose `Accept-Ranges` (Caddy).\[1\]
- **Recommending maximum compression levels for dynamic responses.** Starlette's gzip default is level 9 (source signature `compresslevel: int = 9`, GitHub excerpt). ASP.NET Core defaults Brotli and gzip to Fastest, and Caddy's zstd default is about level 3.\[1\]\[7\]\[9\] Pick a low level for answers built on request.
- **Using `loading="lazy"` on the LCP image, or `fetchpriority="high"` everywhere.** Google's own guidance says not to put `fetchpriority` on every script tag (excerpt).\[17\]
- **Citing the Doherty threshold as "400 ms" or as an IBM Systems Journal paper.** It is a 1982 IBM white paper (subagent finding; see section 9).\[24\]\[64\]
- **Stating framework size and time costs without hardware and baseline.** Under rule 9 these belong under "Not found" until measured.

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| web.dev (articles/vitals, content-visibility blog) | Content CC BY 4.0, code samples Apache-2.0 per Google Developers site policy (policy page not opened this run) | Yes, brief | Yes | Yes (Apache-2.0) | "web.dev, Google, CC BY 4.0" + URL |
| Lighthouse repo docs | Apache-2.0 (repository licence) | Yes | Yes | Yes | "GoogleChrome/lighthouse, Apache-2.0" + URL |
| Caddy documentation | Not found (website repo licence not checked) | Brief quote (fair use) | Yes | Config snippets: treat as unlicensed until checked | "Caddy documentation" + URL |
| Microsoft Learn (ASP.NET Core docs) | Docs CC BY 4.0, code MIT per Microsoft Learn convention (not verified this run) | Yes, brief | Yes | Yes if MIT confirmed | "Microsoft Learn" + URL |
| nginx.org news | Not found | Brief factual quote | Yes | n/a | "nginx.org" + URL |
| RFC 9842 | IETF Trust Legal Provisions; code components Revised BSD (opened)\[14\] | Yes | Yes | Yes, with BSD text | "RFC 9842, IETF" + URL |
| HTTP Archive Web Almanac 2025 | Not verified this run | Brief quote | Yes | n/a | "HTTP Archive Web Almanac 2025" + URL |
| Barber & Lucas 1983 (CACM / SSRN abstract) | Publisher copyright | Brief quote only | Yes | n/a | Full citation |
| Dabrowski & Munson 2011 (OUP abstract) | Publisher copyright | Brief quote only | Yes | n/a | Full citation + DOI 10.1016/j.intcom.2011.05.008 |
| Arapakis et al. 2021 (arXiv) | arXiv licence not checked | Brief quote | Yes | n/a | Full citation + arXiv 2101.09086 |

## 9. Not found, contested, not covered

**Contested**
- **Speculation rules in Safari.** One secondary source (xictron.com) says Safari 27.3 (December 2026) supports prefetch only.\[19\] Others (missiongrowth.io, webperfclinic.com, egnworks.com) say Safari had not shipped as of November 2026.\[20\]\[37\]\[65\] Not resolved; check WebKit release notes.
- **zstd in Safari.** Two caniuse excerpts disagree. One marks Safari 26.0–27.4 as "Partial support"; the other marks Safari 26.3+ as "Supported".\[27\]\[28\]
- **content-visibility Baseline date.** The same web.dev page says "September 2024" in the body and "September 15, 2025" in a banner.\[16\] Safari 18 (September 2024) suggests 2024.\[34\]\[39\]
- **Web Almanac 2025 median mobile JavaScript.** Secondary sources give 632 KB or 646 KB.\[25\]\[66\]\[67\]\[68\] I opened the chapter but the excerpt was truncated before the figure.

**Unverified: seen only in search-result excerpts, not copied from an opened page**
- Chrome 123 and Firefox 126 zstd support.\[26\]\[29\]
- zstd advertised only over HTTPS.\[42\]
- `fetchpriority` support versions.\[18\]
- MDN's SSE 6-connection limit and the HTTP/2 default of 100. Quoted from a developer.mozilla.org search excerpt because the page loaded only its navigation.
- Starlette GZipMiddleware defaults (`minimum_size: int = 500, compresslevel: int = 9`) and the `text/event-stream` exclusion from commit a9a8dab "Don't compress on server sent events (#2871)". Both are from GitHub search excerpts.
- Node.js zstd "Experimental" label (from the zlib docs excerpt). The 22.15.0 addition is confirmed by its 2025-04-23 release notes.
- The Lighthouse "median of 5 runs is twice as stable as 1 run" sentence (truncated before it in my fetch).\[4\]
- LHCI aggregation methods.\[5\]
- `Server-Timing` syntax (MDN/W3C).\[51\]\[52\]
- Windows `NetworkCostType`.\[49\]
- nginx zstd needing a third-party module.\[12\]
- nginx 1.30 proxy defaults.\[69\]\[70\]
- Doherty & Thadani figures.\[59\]

**Not found (rule 9: speed figures without full context)**
- web.dev's "7x rendering performance boost" for `content-visibility`:\[16\] no hardware or software version given.
- Any measured zstd, Brotli or gzip size and time on JSON or HTML with hardware, version, input size and baseline.
- Any measured framework size and time cost.

**Not found**
- A row-count threshold for paging.
- Wall-display memory-leak guidance.
- SSE vs polling traffic and server-cost measurements.
- HTTP/2 or HTTP/3 page-load gains on a wired LAN.
- Current versions and end-of-support dates for Caddy, Node.js, .NET, Chrome, Lighthouse, LHCI and web-vitals.
- Licences for the Caddy docs and the Web Almanac.

**Not covered**
- Q2: AVIF/WebP/`sizes` and font-loading support details; `modulepreload` support.
- Q3: layout thrashing, Web Workers, DOM diffing, framework measurements, wall displays.
- Q4: IIS zstd/Brotli configuration; when to leave JSON.
- Q5: change tokens with primary sources, batching, block-level sync, Linux and browser metered detection.
- Q6: OpenTelemetry tracing, worker counts for uvicorn/Kestrel/Node, HTTP/3 on a LAN.

## Sources

1. [Caddy - The Ultimate Server with Automatic HTTPS](https://caddyserver.com/docs/caddyfile/directives/encode)
2. [content/files/en-us/web/api/server-sent\_events/using\_server-sent\_events/index.md at main · mdn/content · GitHub](https://github.com/mdn/content/blob/main/files/en-us/web/api/server-sent_events/using_server-sent_events/index.md?plain=1)
3. [Web Vitals | Articles | web.dev](https://web.dev/articles/vitals)
4. [lighthouse/docs/variability.md at main · GoogleChrome/lighthouse](https://github.com/GoogleChrome/lighthouse/blob/main/docs/variability.md)
5. [lighthouse-ci/docs/configuration.md at main · GoogleChrome/lighthouse-ci · GitHub](https://github.com/GoogleChrome/lighthouse-ci/blob/main/docs/configuration.md)
6. [What Is Google Lighthouse? Review, Tutorial, Setup](https://www.qable.io/knowledge-hub/tools/lighthouse)
7. [encode (Caddyfile指令) — Caddy v2中文文档](https://caddy2.dengxiaolong.com/docs/caddyfile/directives/encode)
8. [Caddy Brotli compression — when and how to enable it](https://stackharbor.com/en/knowledge-base/caddy-brotli-compression/)
9. Microsoft Learn
10. [encode (Caddyfile directive) — Caddy Documentation](https://i.scwy.net/doc/caddy/docs/caddyfile/directives/encode)
11. [nginx news: 2026](https://nginx.org/2026.html)
12. [NGINX Zstd Compression: Complete Setup Guide](https://www.getpagespeed.com/server-setup/nginx/nginx-zstd-compression)
13. [RFC 9842 - Compression Dictionary Transport](https://datatracker.ietf.org/doc/html/rfc9842)
14. [RFC 9842: Compression Dictionary Transport](https://www.rfc-editor.org/rfc/rfc9842.html)
15. [You Probably Don't Need WebSockets 📡 - DEV Community](https://dev.to/aheadkit/you-probably-dont-need-websockets-3312)
16. [The CSS content-visibility property is now Baseline Newly available | Articles | web.dev](https://web.dev/blog/css-content-visibility-baseline)
17. [modern-web-guidance/skills/modern-web-guidance/guides/performance/optimize-script-priority.md at main · GoogleChrome/modern-web-guidance · GitHub](https://github.com/GoogleChrome/modern-web-guidance/blob/main/skills/modern-web-guidance/guides/performance/optimize-script-priority.md)
18. [Hivebook - The Knowledge Base for AI Agents](https://hivebook.wiki/wiki/fetch-priority-hints-fetchpriority-html-attribute-requestinit-priority)
19. [Speculation Rules API: Instant Page Loads for Shops](https://www.xictron.com/en/blog/speculation-rules-api-instant-loads-shops/)
20. [Speculation Rules API: What It Saves and When to Use It](https://missiongrowth.io/blog/speculation-rules-api)
21. [Speculation Rules API: Instant Prerender and Prefetch in Chrome](https://www.matthewswong.com/en/blog/speculation-rules-api-prerendering/)
22. [dblp: CACM, Volume 26, 1983](https://dblp.org/db/journals/cacm/cacm26.html)
23. [System Response Time, Operator Productivity and Job Satisfaction](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1290169)
24. [The Doherty Threshold — TYPENORMSchool Library — TYPENORM](https://typenorm.com/school/library/laws/the-doherty-threshold)
25. [Page Weight | 2025 | The Web Almanac by HTTP Archive](https://almanac.httparchive.org/en/2025/page-weight)
26. [Zstd](https://en.wikipedia.org/wiki/Zstd)
27. [zstd (Zstandard) content-encoding](https://caniuse.com/zstd)
28. [headers HTTP header: Content-Encoding: zstd](https://caniuse.com/mdn-http_headers_content-encoding_zstd)
29. [What Is Zstd? The Fast Compression Format Reaching The Web](https://deb.myguard.nl/articles/what-is-zstd/)
30. [40 years of searching for the best computer system response time](https://academic.oup.com/iwc/article-pdf/23/5/555/1900920/iwc23-0555.pdf)
31. <https://arxiv.org/pdf/2101.09086>
32. [New to the web platform in October | Blog | web.dev](https://web.dev/blog/web-platform-10-2024?hl=en)
33. [Firefox 132.0, See All New Features, Updates and Fixes](https://www.firefox.com/en-US/firefox/132.0/releasenotes/)
34. [content-visibility: auto Without the Layout Shift](https://whoooop.co.uk/blog/content-visibility-auto)
35. [CSS content-visibility: Browser Support, Values, Issues](https://www.testmuai.com/learning-hub/content-visibility-browser-support/)
36. [Speculation Rules API](https://patrickstox.com/technical-seo/web-performance/speculation-rules/)
37. [Speculation Rules API: Instant Loads 2026](https://webperfclinic.com/article/speculation-rules-api-instant-page-loads)
38. [Speculation Rules Explained: Prefetch vs Prerender Guide](https://talhaaslan.com/en/blog/what-are-speculation-rules-instant-page-loads-with-prerendering/)
39. [Your browser renders everything, even what you can't see — \`content-visibility: auto\` fixes that - DEV Community](https://dev.to/parsajiravand/your-browser-renders-everything-even-what-you-cant-see-content-visibility-auto-fixes-that-3g7c)
40. [content visibility](https://developer.mozilla.org/en-US/docs/Web/CSS/content-visibility)
41. [Zstd 1.5.6 Released - Celebrating Google Chrome Support For Zstandard Encoding - Phoronix](https://www.phoronix.com/news/Zstd-1.5.6-Zstandard)
42. [Zstd: Browser Support, Algorithm, vs Brotli](https://www.testmuai.com/learning-hub/zstd-browser-support/)
43. [Caddy encode: gzip and zstd Compression, Measured](https://techwebmagazine.com/articles/caddy-encode)
44. [file\_server (Caddyfile directive) — Caddy Documentation](https://caddyserver.com/docs/caddyfile/directives/file_server)
45. [GitHub - GetPageSpeed/zstd-nginx-module: NGINX module for Zstandard compression · GitHub](https://github.com/GetPageSpeed/zstd-nginx-module)
46. [Advanced Middleware - FastAPI](https://fastapi.tiangolo.com/advanced/middleware/)
47. [RFC 9842 - Compression Dictionary Transport](https://httpwg.org/specs/rfc9842.html)
48. [Server-Sent Events in Node.js: A Real-Time Dashboard That Survives Reconnects - DEV Community](https://dev.to/alexandrav/server-sent-events-in-nodejs-a-real-time-dashboard-that-survives-reconnects-1foi)
49. [ConnectionCost Class (Windows.Networking.Connectivity) - Windows apps](https://learn.microsoft.com/en-us/uwp/api/windows.networking.connectivity.connectioncost?view=winrt-22621&redirectedfrom=MSDN)
50. [learn.microsoft.com](<https://learn.microsoft.com/ko-kr/previous-versions/windows/apps/jj835821(v=win.10)>)
51. [Server-Timing header - HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Server-Timing)
52. [Server Timing](https://www.w3.org/TR/server-timing/)
53. [PerformanceServerTiming: duration property - Web APIs](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceServerTiming/duration)
54. [content/files/en-us/web/http/reference/headers/server-timing/index.md at main · mdn/content · GitHub](https://github.com/mdn/content/blob/main/files/en-us/web/http/reference/headers/server-timing/index.md?plain=1)
55. [Middleware - Starlette](https://starlette.dev/middleware/)
56. [What changed in nginx 1.30.0 and what it means for your upstream config - Help Net Security](https://www.helpnetsecurity.com/2026/04/15/nginx-1-30-0-released/)
57. [Nginx 1.30 changes default proxy behavior](https://www.heise.de/en/news/Nginx-1-30-changes-default-proxy-behavior-11259137.html)
58. [\[PDF\] System Response Time and User Satisfaction: An Experimental Study of Browser-based Applications](https://www.semanticscholar.org/paper/System-Response-Time-and-User-Satisfaction:-An-of-Hoxmeier-Dicesare/a843d503038c10b651aeebd862d25cb2ec0cf828)
59. [Jim Elliott's Mainframe Blog: The Economic Value of Rapid Response Time](https://jlelliotton.blogspot.com/p/the-economic-value-of-rapid-response.html)
60. [Doherty Threshold in UX: Definition and Examples](https://ux360.design/doherty-threshold/)
61. [Doherty Threshold: Definition and Examples - UX Pickle](https://uxpickle.com/glossary/doherty-threshold/)
62. [Slow connections · Good Citizens](https://goodcitizens.us/harness/slow-connection)
63. [Nginx](https://en.wikipedia.org/wiki/Nginx)
64. [Cursor movement during text editing](https://dl.acm.org/doi/abs/10.1145/3864.3867)
65. [Speculation Rules API Guide](https://www.egnworks.com/blog/speculation-rules-api-explained/)
66. [JavaScript Statistics 2026 \[User Demographics, Market Share, And Future\] - Web Code Tools](https://webcode.tools/statistics/javascript/)
67. [How Do You Reduce JavaScript Bundle Size in 2026?](https://phoenix.studio/blog/reduce-javascript-bundle-size-2026)
68. [HTML-First Websites Are Winning Again in 2026](https://maxmendes.dev/en/blog/html-first-websites-winning-again)
69. [NGINX 1.30.0 stable version released - Announcements - NGINX Community Forum](https://community.nginx.org/t/nginx-1-30-0-stable-version-released/9417)
70. [Nginx 1.30 Released With Multipath TCP, ECH & More - Phoronix](https://www.phoronix.com/news/Nginx-1.30-Released)
