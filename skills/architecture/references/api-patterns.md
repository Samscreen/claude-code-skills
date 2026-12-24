# API patterns

Read this for designing or reviewing an API: names, idempotency, pagination, versioning,
long-running operations, rate limits, webhooks, OpenAPI, GraphQL, gRPC, OAuth and JWTs, and
changing a contract two programs share.

Error bodies in depth are `coding`'s error-responses; sessions and passwords are
`security`'s sign-in-and-recovery, and authorization checks its secure-coding. Boundaries, decision records, planning and contract
tests are `architecture-and-design`. Epicor's REST API is `business-apps`' epicor-kinetic.

## Rules

1. **Write the contract first,** in OpenAPI, AsyncAPI, GraphQL SDL or Protobuf, and lint it in CI.
2. **Make every operation safe to retry:** idempotent methods, or a key for each POST.
3. **Paginate every list from the first release,** with an opaque cursor.
4. **Choose one versioning scheme per organization,** and never break a published contract.
5. **Answer errors in one machine-readable shape,** with an honest status code.
6. **Sign what you send, verify what you receive,** and deduplicate by ID.
7. **Follow RFC 9700 for OAuth,** keep tokens out of browser storage, and check every JWT.
8. **Label a draft as a draft:** Idempotency-Key, RateLimit and OAuth 2.1 aren't RFCs yet.

### Resources and methods

- **Plural nouns, no verbs, in URLs** (fact `api-zalando`), one case per kind of name.
- **PUT and DELETE are idempotent, like GET** (fact `api-rfc9110`); Azure asks it of every
  method (fact `api-azure`). For POST, the `Idempotency-Key` draft: 400 when a required key is
  missing, 422 when a key returns with another body, 409 while the first runs (fact
  `api-idem-key`).
- **QUERY (RFC 10008) is a safe, idempotent search with a body,** replacing `POST /search`. It
  isn't CORS-safelisted, so browsers send a preflight (fact `api-query`); check proxies first.

### Errors

- **One shape:** RFC 9457 problem details (fact `eh-rfc9457`), as Zalando requires (fact
  `api-zalando`). Azure has its own envelope and an `x-ms-error-code` header (fact `api-azure`).
  Follow your platform's, never both.
- **422 is contested:** Zalando says use 400 (fact `api-zalando`); the Idempotency-Key draft
  uses 422 (fact `api-idem-key`).

### Pagination

- **Opaque cursors, not offsets:** Google's page tokens must not be user-parseable, and Base64
  isn't enough (fact `api-aip158`); Azure omits `nextLink` on the last page (fact `api-azure`);
  Zalando prefers cursors (fact `api-zalando`).
- **From the start:** adding pagination later breaks clients (fact `api-aip158`).

### Versioning and changing a contract

Decide once: Azure requires an `api-version` query parameter and no version in the path (fact
`api-azure`); Zalando uses the media type and forbids URL versions (fact `api-zalando`). Both
reject `/v1/`.

- **Add, never change or remove.** A new field is optional; an old one keeps its meaning.
- **Record each field as used, declined with a reason, or not examined:** formats alone miss a
  change of meaning.
- **The reader ships first:** a consumer that accepts both shapes, then the producer's change.
- **Take a value only from output that carries it,** and know every name a producer may give a
  file; send an optional flag only to versions that declare it, and name the light mode where
  the default action is heavy.
- **Two sides validating one value share one rule, the stricter,** on the same raw bytes, and a
  property test runs one side's code against a port of the other's.

### Long-running operations, concurrency and rate limits

- **A slow operation returns a status monitor:** Azure's `operation-location` header, with a
  `status` of `NotStarted`, `Running`, `Succeeded`, `Failed` or `Canceled` (fact `api-azure`).
- **ETags for concurrency:** `If-Match` on a write, 412 when it fails (fact `api-rfc9110`); dates
  can't tell apart two updates in one second (fact `api-azure`).
- **Rate limits:** 429 and `Retry-After`. The RateLimit draft now defines `RateLimit-Policy`
  and `RateLimit` (fact `api-ratelimit`); `RateLimit-Limit`, `-Remaining` and `-Reset` are gone.

### Webhooks

Standard Webhooks 1.0.0 (fact `api-webhooks`): an HMAC-SHA256 over `id.timestamp.body`, a
timestamp window, a constant-time comparison, and `webhook-id` stored to drop repeats:

```python
import base64
import hashlib
import hmac
import time


def verify(signing_key: str, headers: dict[str, str], body: bytes, window: int = 300) -> bool:
    msg_id, stamp = headers["webhook-id"], headers["webhook-timestamp"]
    if abs(time.time() - int(stamp)) > window:
        return False  # too old or too new: a replay
    key = base64.b64decode(signing_key.removeprefix("whsec_"))
    mac = hmac.new(key, f"{msg_id}.{stamp}.".encode() + body, hashlib.sha256).digest()
    expected = base64.b64encode(mac).decode()
    return any(
        hmac.compare_digest(expected, sig.removeprefix("v1,"))
        for sig in headers["webhook-signature"].split()
        if sig.startswith("v1,")
    )
```

### Specifications and linting

- **OpenAPI 3.2.1** is current; 3.2 adds `query` and `additionalOperations`, and its schemas are
  JSON Schema 2020-12 (facts `api-oas-321`, `api-jsonschema`).
- **AsyncAPI 3.1.0** for events; from 3.0, change the version string (fact `api-asyncapi-31`).
- **Spectral and Redocly CLI** both lint 3.2 (fact `api-lint-32`); pin the version.

### GraphQL and gRPC

- **GraphQL:** the September 2026 edition is current (fact `api-graphql-2026`). Over HTTP, send
  `application/graphql-response+json`, and 4xx or 5xx when only errors return (fact
  `api-graphql-http`). Limit query depth, and turn introspection off in production (fact
  `api-graphql-limits`).
- **Protobuf and gRPC:** edition 2024 is the latest; never reuse a field number; run
  `buf breaking` in CI; give each call a deadline (fact `api-protobuf`).

### Security

- **OWASP API Security Top 10 2023** is current (fact `api-owasp-api`). Its first risk: check
  every object ID a request names.
- **OAuth, RFC 9700:** authorization code with PKCE, which public clients must use; no implicit
  or password grant; refresh tokens rotated or sender-constrained (fact `api-rfc9700`). OAuth
  2.1 is still a draft (fact `api-oauth21`).
- **Browser apps, RFC 10017:** a backend for frontend holds the tokens, strongly recommended for
  business apps; `localStorage` doesn't protect a token from injected script (fact
  `api-rfc10017`).
- **JWTs, RFC 8725:** a fixed set of algorithms, and the issuer and audience checked. Its
  successor waits at the RFC Editor (fact `api-jwt`).

## Mistakes

- **`/v1/` in the path,** a default AI assistants often write; both guidelines reject it.
- **`RateLimit-Limit` headers, OAuth 2.1 or RFC 7807 called the current standard.**
- **Tokens in `localStorage`,** or the implicit grant in a new app.
- **A webhook checked with `==`,** without a timestamp window or deduplication.
- **`nullable: true` in a 3.1 or 3.2 schema;** write `type: [string, "null"]` (fact
  `api-oas-321`).

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Object IDs not authorized | A handler that loads by ID without the caller's scope | `BLOCKER` | Check ownership on every object (rule 7) |
| Tokens reachable by script | `localStorage`, implicit or password grant | `BLOCKER` | BFF, code with PKCE (rule 7) |
| Webhooks unverified | No HMAC, `==`, no timestamp window | `BLOCKER` | Verify as above (rule 6) |
| No contract or no lint | No OpenAPI or schema file, or none in CI | `GAP` | Write it, lint it (rule 1) |
| Unpaginated list | A list endpoint without a cursor | `GAP` | A cursor now (rule 3) |
| Linter behind the document | A pinned linter that doesn't know the file's `openapi` version | `DRIFT` | Upgrade it, pinned (rule 1) |

## Why

- **Contract first:** clients, docs and tests come from it, and a linter finds drift. **Cost:**
  a file kept current.
- **Retries and cursors:** networks retry, so a POST without a key can charge twice; offsets
  skip rows as data moves; a parseable token becomes an API. **Cost:** stored keys, no jumping
  to page 7. **Choose differently:** offsets for a small, static, internal list.
- **Versioning:** Azure routes by a parameter, Zalando keeps URLs stable with media types.
  **Cost:** a parameter on every call, or harder caching and testing.
- **Contracts between programs** (lessons L21, L22, L33, L34): a count changed meaning while
  its format didn't; a reworded line broke its parser; a runner read a version from an error;
  steps naming no mode ran the heavy default; a looser rule passed a value the other side
  flagged. **Cost:** a two-step release, and a port of the other side's check.
- **Signed webhooks, OAuth's rules:** an unsigned endpoint takes anyone's events; a stored
  token is one script away. **Cost:** a secret per endpoint, a backend for a browser app.
- **Drafts named as drafts:** RateLimit's fields and syntax changed between drafts. **Cost:**
  watching the draft, or only `Retry-After` until it's an RFC.

## Facts

Versions, dates and defaults, each named elsewhere in this module by its ID. Checked 2026-12-03.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `api-oas-321` | OpenAPI 3.2.1; QUERY; 2020-12; no `nullable` | [OAS 3.2.1](https://spec.openapis.org/oas/v3.2.1.html), [Upgrading](https://learn.openapis.org/upgrading/v3.0-to-v3.1.html) | "Patch release of the OpenAPI Specification 3.2.1" and "A definition of a QUERY operation" and "superset of the JSON Schema Specification Draft 2020-12" and "Replace nullable with type arrays" | 2026-12-03 | 2027-06-03 |
| `api-jsonschema` | 2020-12 is current | [JSON Schema](https://json-schema.org/specification) | "The current version is 2020-12!" | 2026-12-03 | 2027-03-03 |
| `api-asyncapi-31` | AsyncAPI 3.1.0 breaks nothing | [AsyncAPI](https://www.asyncapi.com/blog/release-notes-3.1.0) | "it doesn't bring any breaking changes" | 2026-12-03 | 2027-06-03 |
| `api-lint-32` | Spectral and Redocly know 3.2 | [Spectral](https://raw.githubusercontent.com/stoplightio/spectral/develop/packages/formats/src/openapi.ts), [Redocly](https://redocly.com/docs/cli/rules/built-in-rules) | "OpenAPI 3.2.x" and "(OpenAPI 3.2)" | 2026-12-03 | 2027-03-03 |
| `api-query` | QUERY is safe; needs a preflight | [RFC 10008](https://www.rfc-editor.org/rfc/rfc10008.html) | "in a safe and idempotent manner" and "does not belong to the set of CORS-safelisted methods" | 2026-12-03 | 2027-12-03 |
| `api-rfc9110` | Idempotent methods; 412 | [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) | "PUT, DELETE, and safe request methods are idempotent" and "412 (Precondition Failed)" | 2026-12-03 | 2027-12-03 |
| `api-idem-key` | Idempotency-Key is a draft | [Datatracker](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/) | "Active Internet-Draft (httpapi WG)" and "reuse an idempotency key with a different request payload" | 2026-12-03 | 2027-03-03 |
| `api-azure` | Azure's conventions | [Azure](https://raw.githubusercontent.com/microsoft/api-guidelines/vNext/azure/Guidelines.md) | "HTTP methods are idempotent" and "return the nextLink field at all when returning the last page" and "URL of the status monitor" and "cannot distinguish updates made less than a second apart" and "response header with a string error code" and "for the client to specify the API version" and "include a version number segment in any operation path" | 2026-12-03 | 2027-06-03 |
| `api-zalando` | Zalando's URLs, versions, pages, errors | [Zalando](https://opensource.zalando.com/restful-api-guidelines/) | "MUST keep URLs verb-free" and "MUST use media type versioning" and "MUST not use URL versioning" and "SHOULD prefer cursor-based pagination" and "MUST support problem JSON" and "400 already covers most use-cases" | 2026-12-03 | 2027-06-03 |
| `api-aip158` | Opaque page tokens, from the start | [AIP-158](https://google.aip.dev/158) | "must not be user-parseable" and "not a sufficient obfuscation mechanism" and "pagination at the outset" | 2026-12-03 | 2027-06-03 |
| `api-ratelimit` | RateLimit is a draft | [Datatracker](https://datatracker.ietf.org/doc/draft-ietf-httpapi-ratelimit-headers/) | "defines the RateLimit-Policy and RateLimit HTTP header" and "Active Internet-Draft" | 2026-12-03 | 2027-03-03 |
| `api-webhooks` | Standard Webhooks 1.0.0 | [Spec](https://raw.githubusercontent.com/standard-webhooks/standard-webhooks/main/spec/standard-webhooks.md) | "Version: 1.0.0" and "msg_id.timestamp.payload" and "use a constant time comparison function" and "often used as an idempotency key" | 2026-12-03 | 2027-06-03 |
| `api-graphql-2026` | GraphQL's latest edition | [GraphQL](https://spec.graphql.org/) | "Latest Release September 2026" | 2026-12-03 | 2027-03-03 |
| `api-graphql-http` | GraphQL over HTTP | [GraphQL](https://graphql.org/blog/2026-11-12-announcing-the-graphql-over-http-spec/) | "application/graphql-response+json" and "returned only errors, return a 4xx or 5xx status code" | 2026-12-03 | 2027-06-03 |
| `api-graphql-limits` | Depth; introspection | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/GraphQL_Cheat_Sheet.html) | "Add depth limiting to incoming queries" and "Disable introspection queries system-wide" | 2026-12-03 | 2027-06-03 |
| `api-protobuf` | Edition 2024; numbers; `buf breaking`; deadlines | [Editions](https://protobuf.dev/editions/overview/), [Practices](https://protobuf.dev/best-practices/dos-donts/), [Buf](https://buf.build/docs/breaking/), [gRPC](https://grpc.io/docs/guides/deadlines/) | "The latest released edition is 2024." and "Never re-use a tag number." and "reports any changes that would break clients, servers" and "a client is unwilling to wait for a response" | 2026-12-03 | 2027-03-03 |
| `api-owasp-api` | API Top 10, 2023 | [OWASP](https://owasp.org/API-Security/) | "OWASP Top 10 API Security Risks – 2023" and "API1:2023 Broken Object Level Authorization" | 2026-12-03 | 2027-03-03 |
| `api-rfc9700` | OAuth practice | [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html) | "Public clients MUST use PKCE" and "SHOULD NOT use the implicit grant" and "credentials grant [RFC6749] MUST NOT be used" and "sender-constrained or use refresh token rotation" | 2026-12-03 | 2027-12-03 |
| `api-oauth21` | OAuth 2.1 is a draft | [Datatracker](https://datatracker.ietf.org/doc/draft-ietf-oauth-v2-1/) | "Active Internet-Draft (oauth WG)" | 2026-12-03 | 2027-03-03 |
| `api-rfc10017` | BFF; `localStorage` | [RFC 10017](https://www.rfc-editor.org/rfc/rfc10017.html) | "strongly recommended for business applications" and "localStorage does not protect against unauthorized access" | 2026-12-03 | 2027-12-03 |
| `api-jwt` | RFC 8725, and its successor | [RFC 8725](https://www.rfc-editor.org/rfc/rfc8725.html), [Datatracker](https://datatracker.ietf.org/doc/draft-ietf-oauth-rfc8725bis/) | "MUST NOT use any other algorithms" and "MUST validate the audience value" and "RFC Ed Queue" and "Obsoletes: 8725 (if approved)" | 2026-12-03 | 2027-03-03 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| IETF RFCs and drafts | HTTP, OAuth, JWTs | IETF Trust: short quotes |
| Specifications' and tools' own pages | Versions, features | Short quotes; OpenAPI is Apache-2.0 |
| Azure REST API Guidelines, Google AIP-158 | Conventions | CC BY 4.0: short quotes |
| Zalando RESTful API Guidelines | Conventions | Contested CC BY or BY-SA: brief quotes |
| Standard Webhooks | Webhooks | Apache-2.0; the example is ours |
| OWASP API Top 10, GraphQL cheat sheet | Security | CC BY-SA 4.0: short quotes |
| R19; lessons L21, L22, L33, L34 | Leads, checked at their sources | Our own |
