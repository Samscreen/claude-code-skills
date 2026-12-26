# HTTP headers and cookies

Read this for the response headers and cookies a web app sends, on an internal or a public site:
HSTS, `nosniff`, Referrer-Policy, Permissions-Policy, COOP, COEP, CORP, framing, caching private
pages, cookie attributes and prefixes, CORS, and checking what a live site sends.

The Content Security Policy itself, Trusted Types and Subresource Integrity are the web-security
module's. Sessions, tokens and sign-in are the security skill's sign-in-and-recovery module's,
consent for cookies its privacy-and-compliance module's, and which TLS to use its cryptography module's.

## Rules

1. **Send one small set from one place,** the proxy or one middleware, on every response, errors
   and files included.
2. **Turn on HSTS in steps, and leave out `preload`.** The preload list's own site now advises
   against it (fact `hdr-hsts-preload`).
3. **Name the session cookie `__Host-…`,** with `Secure`, `HttpOnly`, `Path=/` and a written
   `SameSite`. Only Chromium treats a missing one as `Lax` (fact `hdr-samesite-default`).
4. **Send `Cache-Control: no-store` on every reply holding one person's data** (fact
   `hdr-owasp`).
5. **Allow other origins from an exact list,** or send no CORS headers at all.
6. **Read the live headers back.** A setting in a file isn't what the browser gets.

### The two sets

| Header | Internal site | Public site |
|---|---|---|
| `Strict-Transport-Security` | `max-age=31536000` | The same, plus `includeSubDomains` once every subdomain has HTTPS |
| `Content-Security-Policy` | `frame-ancestors 'none'`, plus the page's policy | The same |
| `X-Content-Type-Options` | `nosniff` | `nosniff` |
| `Referrer-Policy` | `same-origin` | `strict-origin-when-cross-origin` |
| `Permissions-Policy` | `camera=(), geolocation=(), microphone=()` | The same |
| `Cross-Origin-Opener-Policy` | `same-origin` | `same-origin`, or `same-origin-allow-popups` where sign-in or payment opens a popup |
| `Cross-Origin-Resource-Policy` | `same-origin` | `same-site`, and `cross-origin` on files others embed |

- **HSTS covers every port of the host name,** and lets nobody click past a bad certificate
  (fact `hdr-hsts-ports`). Where several tools share a server's name, one tool's header breaks
  each neighbor still on plain HTTP: give each its own name first. Start at `max-age=300`, then a
  week, a month and a year.
- **`Referrer-Policy: no-referrer` breaks forms.** The browser then sends `Origin: null` on the
  site's own form posts (fact `hdr-referrer-null`), which a CSRF check on `Origin` refuses.
  `same-origin` tells other sites as little.
- **`nosniff` blocks a script or style sheet with the wrong type** (fact `hdr-nosniff`).
- **`Permissions-Policy` works in Chromium alone** (fact `hdr-permissions`). An empty list is
  `camera=()`. The older `camera 'none'` doesn't parse, and leaves the camera allowed.
- **COOP cuts the link between a page and the window that opened it** (fact `hdr-coop`), so a
  sign-in popup can't report back under `same-origin`.
- **CORP stops other sites embedding a file** (fact `hdr-corp`), but not a CORS request.
- **Send COEP only for cross-origin isolation** (fact `hdr-isolation`), which `SharedArrayBuffer`
  needs. It blocks each cross-origin file that hasn't opted in.

**Leave these out:** `X-XSS-Protection`, which can add holes, `Expect-CT` and `Public-Key-Pins`
(fact `hdr-retired`); `Feature-Policy`, now `Permissions-Policy`; and versions in `Server` and
`X-Powered-By`. `X-Frame-Options` adds nothing where `frame-ancestors` is sent (fact
`hdr-owasp`).

### Setting them

In nginx, put the set in one file:

```nginx
# /etc/nginx/snippets/security-headers.conf
add_header Strict-Transport-Security "max-age=31536000" always;
add_header Content-Security-Policy "frame-ancestors 'none'" always;
add_header X-Content-Type-Options "nosniff" always;
add_header Referrer-Policy "same-origin" always;
add_header Permissions-Policy "camera=(), geolocation=(), microphone=()" always;
add_header Cross-Origin-Opener-Policy "same-origin" always;
add_header Cross-Origin-Resource-Policy "same-origin" always;
```

`include` it in the `server` block, **and again in every `location` that has an `add_header` of
its own,** since one there drops all those above it (fact `hdr-nginx`). `always` covers error
pages. Where the app sends a header too, set it in one of the two.

In an app server, set the same names in the first middleware. Helmet, for Express, sends
`no-referrer` and no `Permissions-Policy` by default (fact `hdr-helmet`), so set both. The cookie
and CORS headers, in Node.js:

```typescript
import type { ServerResponse } from "node:http";

const attributes = "Path=/; Secure; HttpOnly; SameSite=Lax";

export function startSession(res: ServerResponse, id: string): void {
  res.setHeader("Cache-Control", "no-store");
  res.appendHeader("Set-Cookie", `__Host-sid=${id}; Max-Age=28800; ${attributes}`);
}

// Deleting needs the same attributes, or the browser keeps the cookie.
export function endSession(res: ServerResponse): void {
  res.appendHeader("Set-Cookie", `__Host-sid=; Max-Age=0; ${attributes}`);
}

const allowedOrigins = new Set(["https://app.example.com"]);

export function setCors(res: ServerResponse, origin: string | undefined): void {
  res.appendHeader("Vary", "Origin");
  if (origin !== undefined && allowedOrigins.has(origin)) {
    res.setHeader("Access-Control-Allow-Origin", origin);
    res.setHeader("Access-Control-Allow-Credentials", "true");
  }
}
```

### Cookies

What Chromium 158 sent from another site, tested 2026-12-26:

| Request from another site | `Strict` | `Lax` | Not set | `None` |
|---|---|---|---|---|
| A link clicked | No | Yes | Yes | Yes |
| A form posted | No | No | For two minutes after it's set | Yes |
| An image, frame or `fetch` | No | No | No | Yes |

- **`Lax` suits a session.** With `Strict`, a person who follows a link from their mail arrives
  signed out.
- **`SameSite` doesn't replace a CSRF token.** Another subdomain counts as the same site, and its
  form posts carried even the `Strict` cookie.
- **`__Host-` makes the browser refuse** a cookie without `Secure` and `Path=/`, or with `Domain`
  (fact `hdr-6265bis`), so another subdomain can't plant one. `__Secure-` asks for `Secure` alone,
  for a cookie that subdomains share. `__Http-` and `__Host-Http-` add `HttpOnly`, but Safari
  doesn't enforce them (fact `hdr-prefix-http`).
- **Cookies ignore the port:** tools on one server name read and overwrite each other's,
  `__Host-` or not.
- **`SameSite=None; Secure; Partitioned`** is for a widget embedded in other sites, with a
  separate cookie under each (fact `hdr-chips`). Chromium refuses either without `Secure`.
- **Chromium caps a lifetime at 400 days.** End sessions on the server too: deleting a cookie
  doesn't end one.

RFC 6265bis defines `SameSite` and the first two prefixes, and isn't an RFC yet (fact
`hdr-6265bis`).

### Sharing with other origins

- **Compare the whole `Origin` with a list.** A prefix match on `https://example.com` lets in
  `https://example.com.example.net`. Never allow `null`, which any sandboxed frame sends (fact
  `hdr-cors`).
- **Send back one origin, with `Vary: Origin` on every reply,** refused ones too, so that a cache
  doesn't hand one site's answer to another (fact `hdr-cors`).
- **`*` is for data anyone may read.** Browsers refuse it with cookies.
- **CORS protects no server.** The request still arrives; it says which pages may read the reply.

### Checking the live site

Read a page, a file, a missing page and an error, from where users sit:

```sh
curl -s -o /dev/null -D - https://app.example.com/account
curl -s -o /dev/null -D - https://app.example.com/no-such-page
curl -s -o /dev/null -D - -H 'Origin: https://evil.example.net' https://app.example.com/api/orders
```

The last must print no `Access-Control-Allow-Origin`. The browser's developer tools say why a
cookie was refused.

## Mistakes

- **`preload` copied from a guide,** OWASP's sheet among them on 2026-12-26. It covers internal
  names too, and leaving takes 6 to 12 weeks or more (fact `hdr-hsts-preload`).
- **One `add_header` in a `location`,** which removed all seven headers in a test on nginx 1.24.
- **Echoing the request's `Origin` with credentials.** Any site the cookie goes to can then read
  as the signed-in user.
- **Deleting a `__Host-` cookie without `Secure` and `Path=/`.** The browser ignores it, and the
  person stays signed in.
- **`no-cache` to keep a page out of caches.** It stores the page, then checks back.
- **`Clear-Site-Data: "cookies"` at sign-out,** which clears every subdomain's cookies (fact
  `hdr-clear`).

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Session cookie | No `Secure` or `HttpOnly`, or a token script can read | `BLOCKER` | Rule 3 |
| CORS | `Origin` echoed, `null` allowed, or a pattern match, with credentials | `BLOCKER` | An exact list |
| `SameSite` and prefix | Not written, or no `__Host-` | `GAP` | Rule 3 |
| Private replies | Personal data with no `no-store` | `GAP` | Rule 4 |
| Framing, types, HSTS | Any missing on HTTPS; `preload` nobody chose | `GAP`, or `DRIFT` | The set above |
| Errors and files | Headers missing on a 404, 500 or static file | `DRIFT` | `always`, and the repeated `include` |
| Retired headers | Those listed above | `OVER` | Remove them |
| Set outside the repository | A proxy or host adds them | `MIRROR`, or `UNVERIFIABLE-HERE` | Read them live |

## Why

- **One small set.** Each header closes one hole for a line of configuration. Others paste a
  longer list to please a scanner. The cost is a test of popups, embeds and forms. Choose
  differently for an API that only programs call: HSTS, `nosniff` and `no-store` do.
- **HSTS without preload.** HSTS stops a hostile network holding a person on HTTP. Preload adds
  only the first visit, and is slow to undo. The cost: a lapsed certificate locks everyone out.
  Choose preload for a new domain that will never serve HTTP.
- **`__Host-` and `Lax`.** The browser enforces the attributes even when a later change drops
  one. Others share a cookie across subdomains, and trust the weakest. The cost is a sign-in per
  host. Choose `Strict` for an admin tool nobody reaches by a link.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `hdr-hsts-preload` | The list's site advises HSTS, not preloading, and leaving is slow | [hstspreload.org](https://hstspreload.org/), [removal](https://hstspreload.org/removal/) | "HSTS preloading is not recommended" and "may take 6-12 weeks to reach most Chrome users" | 2026-12-26 | 2027-06-26 |
| `hdr-hsts-ports` | Every port | [MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Strict-Transport-Security) | "HSTS applies to all ports of the host" | 2026-12-26 | 2027-12-26 |
| `hdr-nosniff` | Blocks wrong types | [MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Content-Type-Options) | "the browser blocks the response if the MIME type doesn't match" | 2026-12-26 | 2027-12-26 |
| `hdr-referrer-null` | `no-referrer` nulls `Origin` on forms | [MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Referrer-Policy) | "the user agent sets Origin to null" | 2026-12-26 | 2027-12-26 |
| `hdr-permissions` | Chrome and Edge only | [MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy) | "Limited availability" | 2026-12-26 | 2027-06-26 |
| `hdr-coop` | Severs the opener | [MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cross-Origin-Opener-Policy) | "any references between the new document and its opener are severed" | 2026-12-26 | 2027-12-26 |
| `hdr-corp` | Blocks `no-cors` requests | [MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cross-Origin-Resource-Policy) | "should block no-cors cross-origin or cross-site requests" | 2026-12-26 | 2027-12-26 |
| `hdr-isolation` | COEP is one condition of isolation | [MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cross-Origin-Embedder-Policy) | "This is one of the conditions needed for a document to be cross-origin isolated" | 2026-12-26 | 2027-12-26 |
| `hdr-retired` | Three headers to drop | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html), [MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-XSS-Protection) | "Do not set this header or explicitly turn it off" and "Remove any Public-Key-Pins" and "can create XSS vulnerabilities in otherwise safe websites" | 2026-12-26 | 2027-12-26 |
| `hdr-nginx` | Inherited only with none on the level; 1.29.3 adds `add_header_inherit` | [nginx](https://nginx.org/en/docs/http/ngx_http_headers_module.html) | "directives defined on the current level" and "add_header_inherit directive (1.29.3)" | 2026-12-26 | 2027-12-26 |
| `hdr-helmet` | Helmet 9's defaults | [Helmet](https://raw.githubusercontent.com/helmetjs/helmet/main/README.md) | "Referrer-Policy: no-referrer" | 2026-12-26 | 2027-06-26 |
| `hdr-samesite-default` | `Lax` by default in Chromium only | [MDN](https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/Third-party_cookies) | "which is Lax in Chromium-based browsers and varies across other browsers" | 2026-12-26 | 2027-06-26 |
| `hdr-owasp` | Framing, and private replies | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html) | "frame-ancestors directive obsoletes X-Frame-Options for supporting browsers" and "Use no-store for sensitive responses" | 2026-12-26 | 2027-12-26 |
| `hdr-6265bis` | A draft in final review: `__Host-`, ports, the 400-day cap, the two minutes | [Draft](https://httpwg.org/http-extensions/draft-ietf-httpbis-rfc6265bis.html), [Datatracker](https://datatracker.ietf.org/doc/draft-ietf-httpbis-rfc6265bis/) | "Path attribute with a value of /, and no Domain attribute" and "Cookies do not provide isolation by port" and "limit is 400 days in the future" and "a cookie age of 2 minutes or less" and "In Final Review" | 2026-12-26 | 2027-03-26 |
| `hdr-prefix-http` | Chrome 140, Firefox 143, not Safari | [BCD](https://raw.githubusercontent.com/mdn/browser-compat-data/main/http/headers/Set-Cookie.json) | "__Host-Http-" and "\"version_added\": \"140\"" and "\"version_added\": \"143\"" | 2026-12-26 | 2027-06-26 |
| `hdr-chips` | Needs `Secure`; Chrome 114, Firefox 141, Safari 26.2 | [MDN](https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/Third-party_cookies/Partitioned_cookies), [BCD](https://raw.githubusercontent.com/mdn/browser-compat-data/main/http/headers/Set-Cookie.json) | "Partitioned cookies must be set with Secure" and "\"version_added\": \"26.2\"" | 2026-12-26 | 2027-06-26 |
| `hdr-cors` | No `null`; `Vary` with one origin | [MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Origin) | "any origin can create a hostile document with a null origin" and "should also include a Vary response header" | 2026-12-26 | 2027-12-26 |
| `hdr-clear` | Clears the whole domain | [MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Clear-Site-Data) | "This affects the entire registered domain, including subdomains" | 2026-12-26 | 2027-12-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| [MDN](https://developer.mozilla.org/) by Mozilla Contributors, and its compatibility data | Headers, support | CC BY-SA 2.5+; data CC0 |
| [OWASP Cheat Sheets](https://cheatsheetseries.owasp.org/) | What to send and drop | CC BY-SA 4.0 |
| [RFC 6265bis draft](https://httpwg.org/http-extensions/draft-ietf-httpbis-rfc6265bis.html) | Cookies | IETF Trust terms |
| [hstspreload.org](https://hstspreload.org/) | Preloading | Not stated |
| [nginx](https://nginx.org/en/docs/), [Helmet](https://github.com/helmetjs/helmet) | Setting them | BSD-2-Clause; MIT |
