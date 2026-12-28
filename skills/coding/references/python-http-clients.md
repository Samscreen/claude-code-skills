# Python HTTP clients

Read this for calling an HTTP service from Python: choosing between requests, httpx, httpx2,
urllib3 and `urllib.request`, time limits that work, capping a download, a company's own root
certificate, and what a redirect sends on.

An address a user supplied is `security`'s `outbound-requests`. Retries and backoff are
`error-handling`'s, and errors a client has to read `error-responses`'. Language and tools are
`python-coding`'s.

## Rules

1. **Keep the client the project has, unless it's httpx.** For new code choose requests, or
   httpx2 where the code is async or needs HTTP/2.
2. **Move off httpx.** Every release through 0.29.0 can be made to run out of memory by one
   reply, and none fixes it (fact `http-httpx-cve`). httpx2 is a maintained fork with the same
   interface (fact `http-httpx2-fork`).
3. **Give every requests and urllib call a timeout.** Neither has one by default (facts
   `http-requests-none`, `http-urllib-global`). httpx and httpx2 stop after five seconds without
   data (fact `http-httpx-five`).
4. **Add a deadline of your own where the whole call must end.** A timeout is a limit on silence,
   not on the download (fact `http-timeout-silence`): a server that sends one byte a second
   never trips it.
5. **Cap the size after decompression** on any reply you don't control.
6. **Trust the company's root certificate through the system store,** with truststore, never by
   turning verification off.
7. **Assume a redirect passes on your own headers.** `Authorization` is dropped when the host
   changes. `X-Api-Key` isn't, and `urllib.request` drops neither.
8. **Keep urllib3 at 2.8.1 or later,** under requests too (fact `http-urllib3-281`).

### A download with a limit that works

This one held in every test below. `iter_content(65536)` waits until it has 64 KB, so a deadline
checked in its loop isn't reached, and `iter_content(None)` decompresses the whole reply first.

```python
import time

import requests

MAX_BYTES = 5_000_000
MAX_SECONDS = 60


def download(url: str) -> bytes:
    """Return the body, or raise when it's an error, too big or too slow."""
    stop = time.monotonic() + MAX_SECONDS
    body = bytearray()
    # Connect within 3 s, and never wait more than 10 s for the next byte.
    with requests.get(url, stream=True, timeout=(3.05, 10)) as reply:
        reply.raise_for_status()
        # read1 returns what has arrived, so both limits are checked each time.
        while chunk := reply.raw.read1(65_536, decode_content=True):
            body += chunk
            if len(body) > MAX_BYTES:
                raise ValueError(f"{url}: more than {MAX_BYTES} bytes")
            if time.monotonic() > stop:
                raise TimeoutError(f"{url}: not finished in {MAX_SECONDS} s")
    return bytes(body)
```

Reading `raw` raises urllib3's exceptions, not requests' own, so catch
`urllib3.exceptions.HTTPError` as well. In httpx2, `client.stream("GET", url)` with `iter_bytes()`
and no size does the same job.

### A company certificate

A company that inspects traffic signs it with its own root. Windows trusts that root, and certifi,
the list requests and httpx carry, doesn't. Three ways, best first:

- **In an application,** call truststore before anything else imports `ssl` (fact
  `http-truststore-app`). It covers requests, urllib3 and httpx:

```python
import truststore

truststore.inject_into_ssl()

import requests  # noqa: E402  (after the call, on purpose)
```

- **In a library,** pass a `truststore.SSLContext` to the client you create, and leave the rest of
  the program alone. httpx2 needs nothing: it uses the system's store already (fact
  `http-httpx2-store`).
- **With a file,** set `REQUESTS_CA_BUNDLE` for requests, or `SSL_CERT_FILE` for the others, in the
  machine's own settings, not in code.

### Moving from httpx to httpx2

- Change the dependency and the import; the interface is the same. It needs Python 3.11.
- `httpx2.alias_httpx()` makes a dependency's `import httpx` find httpx2. It's for
  applications, never libraries (fact `http-httpx2-alias`).
- Check two defaults: the system's certificate store replaces certifi's list, and `iter_lines`
  refuses a line over 1,048,576 characters (fact `http-httpx2-lines`).

## Mistakes

- **`requests.get(url)` in a scheduled job.** One stuck server and the job never ends.
- **`timeout=30` read as "done in 30 seconds".** It's 30 seconds of silence.
- **A `Content-Length` check as the size limit.** It counts compressed bytes, and a server can
  leave it out.
- **`verify=False` to get past the company proxy.** It accepts anyone's certificate, everywhere.
- **`truststore.inject_into_ssl()` in a package.** It changes every program that imports it.
- **An API key in a header of your own, with redirects followed.** The next host reads it. Turn
  redirects off for calls that carry one.
- **A new client per request.** Use one `Session` or `Client`, so connections are reused.

## Audit

Severity uses the standard's status words. Ruff's `S113` finds requests and httpx calls with no
timeout, and `S501` finds verification turned off.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Verification off | `verify=False`, `CERT_NONE`, `S501` | `BLOCKER` | The system store, or the root's file |
| httpx reading replies from outside | `httpx` in the lockfile, any version | `GAP` | httpx2, or requests with a cap |
| No timeout | `S113`; `urlopen(` with no `timeout=` | `BLOCKER` in a request handler, else `GAP` | `timeout=(3.05, 10)`, or what the service needs |
| No size limit on a reply from outside | `.content`, `.read()` or `iter_content` with no count | `GAP` | The loop above |
| A deadline that can't fire | A clock checked inside `iter_content(<size>)` | `DRIFT` | `raw.read1`, as above |
| Old urllib3 | Below 2.8.1 in the lockfile, often through requests | `GAP` | Upgrade |
| A key in a custom header, redirects on | `X-Api-Key` and `allow_redirects` at its default | `GAP` | `allow_redirects=False` |

## Why

### Which client

- **The reason:** all four work. What differs is who fixes them. httpx had no release for almost two
  years, and the one it had left this flaw open. requests is steady, and httpx2 is maintained by
  Pydantic.
- **What others do:** many projects moved to httpx for async, and carry it now through a dependency.
- **What it costs:** httpx2 is young, needs Python 3.11, and releases often, so pin it.
- **When to choose differently:** a script with no other dependencies can use `urllib.request`,
  with a timeout, redirects in mind, and the cap. httpx that talks only to your own server isn't
  urgent.

### Limits measured here

Run on 2026-12-26 on Python 3.13 against a local server, with requests 2.34.2, urllib3 2.8.1,
httpx 0.29.0 and httpx2 2.18.2:

| Test | requests | httpx | httpx2 |
|---|---|---|---|
| Extra memory with a 5 MB cap, on 200 MB of zeros gzipped twice | under 1 MB | 584 MB | under 1 MB |
| 40 bytes sent over 10 seconds, timeout of 1 second | 9.8 s, no error | 9.8 s, no error | 9.9 s, no error |
| `Authorization` and `Cookie` after a redirect to another host | dropped | dropped | dropped |
| `X-Api-Key` after the same redirect | sent | sent | sent |

`urllib.request` sent all three headers to the other host, and urllib3 only `X-Api-Key`. urllib3's
`remove_headers_on_redirect` takes more names (fact `http-urllib3-redirect`).

- **What the loop costs:** a few lines, and urllib3's exceptions to catch.
- **When to choose differently:** your own service on your own network needs the timeout, not the
  cap.

### The system's certificate store

- **The reason:** Group Policy already puts the company's root there, and renews it. A copy in a
  file goes stale without a sound.
- **What it costs:** one dependency, on Python 3.10 or later.
- **When to choose differently:** a container has no company store, so mount the file and name it.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `http-requests-none` | requests has no default timeout | [Requests](https://requests.readthedocs.io/en/latest/user/quickstart/) | "If no timeout is specified explicitly, requests do not time out." | 2026-12-26 | 2027-06-26 |
| `http-timeout-silence` | Its timeout limits silence, not the download | [Requests](https://requests.readthedocs.io/en/latest/user/quickstart/) | "timeout is not a time limit on the entire response download" | 2026-12-26 | 2027-12-26 |
| `http-urllib-global` | `urlopen` uses the socket default, which is none | [Python docs](https://docs.python.org/3/library/urllib.request.html) | "if not specified, the global default timeout setting will be used" | 2026-12-26 | 2027-12-26 |
| `http-httpx-five` | httpx stops after five seconds of silence; httpx2 keeps that | [httpx](https://www.python-httpx.org/quickstart/) | "The default timeout for network inactivity is five seconds." | 2026-12-26 | 2027-06-26 |
| `http-httpx-cve` | CVE-2026-142228: httpx through 0.29.0 decompresses without a limit; no fixed version is named | [CVE record](https://cveawg.mitre.org/api/cve/CVE-2026-142228) | "Encode httpx through 0.29.0 contains an unbounded decompression vulnerability" | 2026-12-26 | 2027-02-26 |
| `http-httpx-release` | httpx 0.29.0 is of 2026-11-26, the first since 0.28.1 in December 2024 | [Changelog](https://raw.githubusercontent.com/encode/httpx/master/CHANGELOG.md) | "0.29.0 (26 November, 2026)" and "0.28.1 (6th December, 2024)" | 2026-12-26 | 2027-02-26 |
| `http-httpx2-fork` | httpx2 is a fork of httpx 0.28.1 with the same interface | [Migration guide](https://pydantic.dev/docs/httpx2/get-started/migration/) | "httpx2 is a fork of httpx 0.28.1. It has the same public API." | 2026-12-26 | 2027-06-26 |
| `http-httpx2-alias` | `alias_httpx()` is for applications | [Migration guide](https://pydantic.dev/docs/httpx2/get-started/migration/) | "Applications only, never libraries." | 2026-12-26 | 2027-06-26 |
| `http-httpx2-store` | httpx2 uses the system's certificate store | [httpx2](https://pydantic.dev/docs/httpx2/advanced/ssl/) | "By default the operating system's trust store is used for SSL verification" | 2026-12-26 | 2027-06-26 |
| `http-httpx2-lines` | httpx2 caps a line in `iter_lines` | [Changelog](https://raw.githubusercontent.com/pydantic/httpx2/main/src/httpx2/CHANGELOG.md) | "1,048,576 characters by default, raising" | 2026-12-26 | 2027-06-26 |
| `http-urllib3-281` | urllib3 2.8.1 fixes four security faults, proxy headers leaking through a redirect among them | [Changelog](https://raw.githubusercontent.com/urllib3/urllib3/main/CHANGES.rst) | "2.8.1 (2026-12-15)" and "Sensitive proxy headers disclosed through tunnels in low-level redirects." | 2026-12-26 | 2027-03-26 |
| `http-urllib3-redirect` | urllib3 drops three headers when a redirect changes host | [urllib3](https://urllib3.readthedocs.io/en/stable/reference/urllib3.util.html) | "remove_headers_on_redirect=frozenset({'Authorization', 'Cookie', 'Proxy-Authorization'})" | 2026-12-26 | 2027-06-26 |
| `http-truststore-app` | `inject_into_ssl()` is for applications, called first | [truststore](https://truststore.readthedocs.io/en/latest/) | "must not be used by libraries or packages" and "should be called as early as possible in your program" | 2026-12-26 | 2027-06-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| [Requests](https://requests.readthedocs.io/), [httpx](https://www.python-httpx.org/), [httpx2](https://pydantic.dev/docs/httpx2/), [urllib3](https://urllib3.readthedocs.io/), [truststore](https://truststore.readthedocs.io/) | Defaults, limits, changes | Apache-2.0; BSD-3-Clause; BSD-3-Clause; MIT; MIT: short quotes, attributed |
| [Python docs](https://docs.python.org/3/) | `urllib.request` | PSF-2.0: short quotes, attributed |
| [CVE Program](https://www.cve.org/) | The httpx flaw | CVE terms of use: a short quote, attributed |
