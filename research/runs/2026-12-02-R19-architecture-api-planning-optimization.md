# Verification: R19 (2026-12-02)

Checked by the receiving session on 2026-12-02. R19 changes no shipped file: it is the research
for the planned `api-patterns` and `architecture-and-design`, whose facts are checked again when
they're built. Its primary claims were spot-checked now. It answers the priority questions on
REST design, specifications and API security from primary sources, and reports architecture,
AI-assisted planning, refactoring and contracts as not covered, so `architecture-and-design`
needs a follow-up run before it can be built.

| Claim | Status | Checked against |
|---|---|---|
| OpenAPI 3.2.1 is a patch release of 2026-09-10 | verified | [OAS 3.2.1](https://spec.openapis.org/oas/v3.2.1.html) |
| AsyncAPI 3.1.0 is a minor release with no breaking changes | verified | [AsyncAPI 3.1.0 notes](https://www.asyncapi.com/blog/release-notes-3.1.0) |
| RFC 9700: public clients MUST use PKCE; implicit grant SHOULD NOT; password grant MUST NOT | verified | [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.txt) |
| RFC 10017 (browser-based apps) published August 2026 | verified | [RFC 10017](https://www.rfc-editor.org/rfc/rfc10017.html) |
| draft-ietf-oauth-rfc8725bis-10 obsoletes RFC 8725 | verified | [draft -10](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-rfc8725bis-10) |
| The RateLimit draft defines RateLimit-Policy and RateLimit | verified | [datatracker](https://datatracker.ietf.org/doc/draft-ietf-httpapi-ratelimit-headers/) |
| RFC 10008 defines QUERY | verified | [RFC 10008](https://www.rfc-editor.org/info/rfc10008/) |
| RFC 9457 obsoletes RFC 7807 | verified | [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.txt) |
| Google AIP-158: page tokens must not be user-parseable | verified | [AIP-158](https://google.aip.dev/158) |
| MADR 4.0.0 is the latest release | verified | [MADR](https://adr.github.io/madr/) |
| Everything else | not yet checked | checked when `api-patterns` is built (`research/README.md`) |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R19 · FORM: research-result v1
Save as: R19-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed. If you lack context, the owner will attach a file whose first line starts HANDOFF-FOR: rmccann-hub/claude-code-skills.

## 1. Summary

The API-standards baseline moved under several "What we believe" items in 2026: OpenAPI's current text is 3.2.1 (10 September 2026), AsyncAPI's is 3.1.0 (31 January 2026), the RateLimit draft has been redesigned, the JWT BCP replacement for RFC 8725 is IESG-approved, and HTTP gained a standard QUERY method (RFC 10008, June 2026).\[1\]\[2\]\[3\]\[4\]

**TL;DR**

- Correct the specification versions in the modules: OpenAPI 3.2.1 (patch, 2026-09-10) is the current OAS text and 3.2.0 dates from 19 September 2025 rather than just "September 2025"; AsyncAPI 3.1.0 (2026-01-31) supersedes 3.0; JSON Schema 2020-12 is still the latest published release, with "v1/2026" announced but not shipped.
- Correct the HTTP/security drafts: the Idempotency-Key draft expired in April 2026 and was revived (-08 on 2026-10-22, -09 tagged 21 November); the RateLimit draft is now -12 (November 2026) with three fields (RateLimit-Policy, RateLimit, RateLimit-Partition); OAuth 2.1 is still a draft; RFC 8725 is about to be obsoleted by draft-ietf-oauth-rfc8725bis-10, approved by the IESG on 24 August 2026.
- Priority questions 1–3 are answered from primary sources; questions 4–7 (architecture, AI planning evidence, refactoring, contracts) were only partly sourced in this run and are listed under section 9 for a follow-up run rather than filled with unsourced claims.

Further points:

- RFC 10008 (June 2026) standardises QUERY, a safe and idempotent method with a request body; OpenAPI 3.2 models it, and 3.2.1 now references RFC 10008 instead of the draft.\[5\]\[6\]
- RFC 10017 (BCP 212, August 2026), "OAuth 2.0 for Browser-Based Applications", is now the primary source for SPA token handling;\[7\] RFC 9700 (January 2025) remains the OAuth security BCP.
- RFC 9700 says public clients "MUST use PKCE" and that the password grant "MUST NOT be used"; its wording on the implicit grant is "SHOULD NOT", not "MUST NOT".
- The OWASP API Security Top 10 2023 is still the current edition: the OWASP project page (https://owasp.org/API-Security/) lists only the 2023 and 2019 editions, and the 2023 release notes call it "the second edition of the OWASP API Security Top 10".
- The GraphQL specification's current edition is September 2025, the first since October 2021.\[8\]
- Protobuf Edition 2024 is the latest edition per protobuf.dev; Buf's protobuf.com says an edition 2026 shipped in protobuf 36.x (contested).\[9\]\[10\]
- Protobuf C++ 6.x, Python 6.x and Objective-C 4.x reach end of support on 31 March 2027, inside the 12-month window.\[11\]
- Linting tools now support OpenAPI 3.2: Spectral v6.17.0 (released 1 October) and Redocly CLI (2.82.0 on 2026-11-19); Redoc CE 3.0 (23 October 2026) renders 3.2.\[12\]\[13\]\[14\]
- MADR 4.0.0 (2024-09-17) is still the latest MADR release.\[15\]\[16\]
- GitHub Spec Kit is at 1.4.7 (released 2 December 2026), a mature 1.x tool, no longer an early experiment.\[17\]
- REST guidelines disagree on versioning: Microsoft Azure requires an api-version query parameter, Zalando requires media-type versioning and forbids URL versioning (contested by design; pick one per organisation).\[18\]
- Microsoft, Google and Zalando agree on opaque cursor/next-link pagination over offset pagination.\[18\]\[19\]\[20\]

## 2. Corrections

| # | What we believed | Correct fact | Source |
|---|---|---|---|
| C1 | "OpenAPI 3.2.0 was released in September 2025" | Correct but incomplete: 3.2.0 is dated 2025-09-19, and a 3.2.1 patch followed on 2026-09-10, so the current OAS text is 3.2.1. 3.1.2 (2025-09-19) is the latest 3.1 patch.\[2\]\[21\] | https://spec.openapis.org/oas/v3.2.1.html — "3.2.1 \| 2026-09-10 \| Patch release of the OpenAPI Specification 3.2.1" |
| C2 | "AsyncAPI 3.0 … current" | Out of date: AsyncAPI 3.1.0 was released 2026-01-31; it is a non-breaking minor release that adds ROS 2 bindings.\[1\]\[22\] | https://github.com/asyncapi/spec/releases — "3.1.0 (2026-01-31)"; https://www.asyncapi.com/blog/release-notes-3.1.0 — "This is a minor release, and it doesn't bring any breaking changes." |
| C3 | "JSON Schema 2020-12 … current" | Still the latest published release, but a successor is in progress: the project's process names the next release "v1/2026", and the IETF jsonschema WG has draft-ietf-jsonschema-json-schema-01 (12 June 2026).\[23\]\[24\]\[25\] | https://github.com/json-schema-org/json-schema-spec/blob/main/PROCESS.md — "The JSON Schema specification will aim to publish annually on or about the First of January each year."; https://datatracker.ietf.org/doc/html/draft-ietf-jsonschema-json-schema-01 — "Published: 12 June 2026" |
| C4 | "IETF drafts cover the Idempotency-Key … header" | Nuance: -07 (15 October 2025) expired on 18 April 2026; the draft was revived with -08 on 2026-10-22 under a new editor (Dmitrii Tishkin), and -09 was tagged on 21 November. It is not an RFC.\[26\]\[27\]\[28\] | https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/history/ — "2026-10-22 \| 08 \| Dmitrii Tishkin \| New version available"; https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-07.txt — "Expires: 18 April 2026" |
| C5 | "IETF drafts cover … the RateLimit headers" | The design changed: the old RateLimit-Limit / -Remaining / -Reset fields (draft -06) are gone. Draft -12 (November 2026) defines RateLimit-Policy, RateLimit and RateLimit-Partition, plus quota problem types, and its parameter syntax changed again (e.g. "RateLimit: default;a=50;w=30" in -12 versus "RateLimit: \"default\";r=50;t=30" in -10/-11).\[29\]\[30\] | https://datatracker.ietf.org/doc/draft-ietf-httpapi-ratelimit-headers/ — "This document defines the RateLimit-Policy and RateLimit HTTP header fields … It also defines problem types that servers can use to inform clients about quota-related conditions." |
| C6 | "OAuth 2.1 is a draft" | Confirmed, but the revision matters: -16 was posted on 2026-09-02/03 (datatracker), and oauth.net lists a revision dated 2026-10-31 (-17, per secondary trackers).\[31\]\[32\]\[33\] | https://datatracker.ietf.org/doc/draft-ietf-oauth-v2-1/history/ — "2026-09-02 \| 16 \| Aaron Parecki \| New version available"; https://oauth.net/specs/ — "The OAuth 2.1 Authorization Framework draft-ietf-oauth-v2-1 · 2026-10-31" |
| C7 | "RFC 8725 is the JWT BCP" | Still true today, but about to change: the IESG approved draft-ietf-oauth-rfc8725bis-10 as a BCP on 24 August 2026, and that document "obsoletes RFC 8725". Expect a new RFC number soon.\[3\]\[34\]\[35\] | http://www.mail-archive.com/ietf-announce@ietf.org/msg27021.html — "The IESG has approved the following document: - 'JSON Web Token Best Current Practices' (draft-ietf-oauth-rfc8725bis-10.txt) as Best Current Practice" |
| C8 | (implicit) RFC 9700 is the only browser-client guidance | Add RFC 10017 (BCP 212, August 2026), OAuth 2.0 for Browser-Based Applications.\[7\] | https://www.rfc-editor.org/rfc/rfc10017.html — "BCP: 212 … Category: Best Current Practice … Published: August 2026" |
| C9 | "GitHub Spec Kit, 2025 … emerging" | Spec Kit has shipped many releases and reached 1.4.7 on 2 December 2026.\[17\] Whether "emerging" still fits is a judgement call; the evidence base on outcomes was not found (see section 9). | https://github.com/github/spec-kit/releases — "Spec Kit - 1.4.7 Latest … released this 02 Dec 11:50" |
| C10 | "RFC 9110 renamed status 422 'Unprocessable Content'" | Confirmed (RFC 9110 §15.5.21 anchor "422-unprocessable-content", cited by Zalando). Note that Zalando advises against using 422 at all.\[19\] | http://opensource.zalando.com/restful-api-guidelines/ — "We do not recommend this code to be used as 400 already covers most use-cases and there does not seem to be a clear benefit to differentiating between them." |
| C11 | "RFC 9457 defines problem details" | Confirmed; RFC 9457 (July 2023) obsoletes RFC 7807.\[36\] | https://www.rfc-editor.org/rfc/rfc9457.txt — "This document obsoletes RFC 7807." |
| C12 | "RFC 9700 is the OAuth security BCP" | Confirmed: BCP 240, January 2025, updates RFC 6749, 6750 and 6819.\[37\] | https://www.rfc-editor.org/rfc/rfc9700 — "Updates: 6749, 6750, 6819" |
| C13 | "MADR 4.0 is the current ADR template" | Confirmed: 4.0.0, released 2024-09-17, is still the newest release.\[15\]\[16\] | https://adr.github.io/madr/ — "2024-09-17: Release of MADR 4.0.0." |
| C14 | "the C4 model and arc42 are common" | Not verified in this run (see section 9). | not found |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | OAS 3.2.0 release date | 2025-09-19 | https://spec.openapis.org/oas/v3.2.0.html | "3.2.0 \| 2025-09-19 \| Release of the OpenAPI Specification 3.2.0"\[21\] | 2025-09-19 |
| 2 | OAS current patch | 3.2.1 | https://spec.openapis.org/oas/v3.2.1.html | "3.2.1 \| 2026-09-10 \| Patch release of the OpenAPI Specification 3.2.1" | 2026-09-10 |
| 3 | OAS 3.1 latest patch | 3.1.2 | https://spec.openapis.org/oas/v3.2.0.html | "3.1.2 \| 2025-09-19 \| Patch release of the OpenAPI Specification 3.1.2"\[21\] | 2025-09-19 |
| 4 | OAS 3.2 headline features | QUERY method, additionalOperations, new Tag Object, streaming media types\[38\] | https://openapis.org/blog/2025/09/23/announcing-openapi-v3-2/ | "Our latest minor version brings a host of new features across a number of areas including supported HTTP methods, a new tag structure, support for streaming media types"\[39\] | 2025-09-23 |
| 5 | OAS 3.2 security additions | Device flow, OAuth metadata URL\[38\] | https://www.openapis.org/blog/2025/10/01/openapi-initiative-newsletter-september-2025 | "Security Scheme enhancements, including support for OAuth 2.0 Device Authorization Flow and OAuth 2.0 Server Metadata."\[40\] | 2025-10-01 |
| 6 | OAS 3.2.1 content | Clarifications only\[41\] | https://newreleases.io/project/github/OAI/OpenAPI-Specification/release/3.2.1 (secondary mirror of GitHub release notes) | "This release brings no significant changes, but a valuable selection of updates and improvements in the specification text" | 2026-09-11 |
| 7 | AsyncAPI current | 3.1.0 | https://github.com/asyncapi/spec/releases | "3.1.0 (2026-01-31)" | 2026-01-31 |
| 8 | JSON Schema next release plan | annual, "v1/2026" path\[24\] | https://github.com/json-schema-org/json-schema-spec/blob/main/PROCESS.md | "Releases are identified by the year they are published." | read 2026-12-02 |
| 9 | JSON Schema IETF WG draft | -01 | https://datatracker.ietf.org/doc/html/draft-ietf-jsonschema-json-schema-01 | "Expires: 14 December 2026" | 2026-06-12 |
| 10 | QUERY method | RFC 10008, Proposed Standard\[4\]\[42\] | https://www.infoq.com/news/2026/09/http-query-method/ (secondary; primary is rfc-editor.org RFC 10008) | "In June 2026, the IETF published RFC 10008, introducing the QUERY method to HTTP" | 2026-09 |
| 11 | Idempotency-Key draft | -08 posted\[26\] | https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/history/ | "2026-10-22 \| 08 \| Dmitrii Tishkin \| New version available: draft-ietf-httpapi-idempotency-key-header-08.txt" | 2026-10-22 |
| 12 | Idempotency-Key draft | -09 tagged | https://github.com/ietf-wg-httpapi/idempotency/releases/tag/draft-ietf-httpapi-idempotency-key-header-09 | "Explain the purpose of the idempotency fingerprint" | 21 Nov (2026) |
| 13 | Idempotency-Key error mapping (-08) | 400 missing / 422 reused / 409 in-flight\[43\] | https://testingapis.com/blog/idempotency-key-draft-08/ (secondary) | "Same key, different request body \| 422, titled \"Idempotency-Key is already used\"" | 2026-10/11 |
| 14 | RateLimit draft | -12 | https://datatracker.ietf.org/doc/draft-ietf-httpapi-ratelimit-headers/ | "draft-ietf-httpapi-ratelimit-headers-12 - RateLimit header fields for HTTP"\[29\] | Nov 2026 |
| 15 | RFC 9457 | obsoletes 7807 | https://www.rfc-editor.org/rfc/rfc9457.txt | "This document defines a \"problem detail\" to carry machine-readable details of errors in HTTP response content"\[36\] | July 2023 |
| 16 | RFC 9700 PKCE | public clients MUST | https://www.rfc-editor.org/rfc/rfc9700 | "Public clients MUST use PKCE [RFC7636] to this end"\[37\] | Jan 2025 |
| 17 | RFC 9700 implicit grant | SHOULD NOT | https://www.rfc-editor.org/rfc/rfc9700 | "clients SHOULD NOT use the implicit grant (response type token) or other response types issuing access tokens in the authorization response"\[37\] | Jan 2025 |
| 18 | RFC 9700 refresh tokens | sender-constrained or rotation | https://www.rfc-editor.org/rfc/rfc9700 | "Refresh tokens for public clients MUST be sender-constrained or use refresh token rotation"\[37\] | Jan 2025 |
| 19 | RFC 9700 password grant | forbidden | https://www.rfc-editor.org/rfc/rfc9700 | "The resource owner password credentials grant [RFC6749] MUST NOT be used."\[37\] | Jan 2025 |
| 20 | RFC 10017 | BCP 212 | https://www.rfc-editor.org/info/rfc10017/ | "the current best practice for browser-based applications is to use the OAuth 2.0 Authorization Code grant type with PKCE" | Aug 2026 |
| 21 | OAuth 2.1 | draft -16\[44\] | https://datatracker.ietf.org/doc/html/draft-ietf-oauth-v2-1-16 | "Published: 3 September 2026 … Expires: 7 March 2027" | 2026-09-03 |
| 22 | JWT BCP successor | IESG-approved | http://www.mail-archive.com/ietf-announce@ietf.org/msg27021.html | "This BCP specification furthermore replaces the existing JWT BCP specification RFC 8725" | 2026-08-24 |
| 23 | JWT BCP successor | obsoletes 8725\[34\] | https://datatracker.ietf.org/doc/html/draft-ietf-oauth-rfc8725bis-10 | "This document obsoletes [RFC8725]." | Aug 2026 |
| 24 | OWASP API Top 10 | 2023 edition current\[45\] (project page lists only 2023 and 2019) | https://api-security.owasp.org/editions/2023/en/0x04-release-notes/ | "This is the second edition of the OWASP API Security Top 10 edition, exactly four years after its first release" | 2023; read 2026-12-02 |
| 25 | GraphQL spec edition | September 2025 | https://www.graphql.org/blog/2025-09-08-september-edition/ | "This is the first edition of the specification since October 2021" | 2025-09-08 |
| 26 | Protobuf latest edition | 2024 | https://protobuf.dev/editions/overview/ | "The latest released edition is 2024." | read 2026-12-02 |
| 27 | Protobuf C++ 6.x EOS | 31 Mar 2027 | https://protobuf.dev/support/version-support/ | "6.x \| 4 Mar 2025 \| 31 Mar 2027" | read 2026-12-02 |
| 28 | MADR | 4.0.0 | https://adr.github.io/madr/ | "2024-09-17: Release of MADR 4.0.0." | 2024-09-17 |
| 29 | Spec Kit | 1.4.7 | https://github.com/github/spec-kit/releases | "Spec Kit - 1.4.7 Latest" | 2026-12-02 |
| 30 | Spectral OAS 3.2 | v6.17.0 | https://github.com/stoplightio/spectral/releases/tag/v6.17.0 | "OAS 3.2 support (fix OAS 3.2 schema validation and align with 3.0/3.1)" | 1 Oct (2026) |
| 31 | Redocly CLI | 2.82.0 | https://redocly.com/docs/cli/changelog | "2.82.0 (2026-11-19)" | 2026-11-19 |
| 32 | Azure pagination | nextLink | https://github.com/microsoft/api-guidelines/blob/vNext/azure/Guidelines.md | "DO return a `nextLink` field with an absolute URL that the client can GET in order to retrieve the next page of the collection." | rev. 2025-03-28\[18\] |
| 33 | Google pagination | opaque tokens | https://google.aip.dev/158 | "Page tokens provided by APIs **must** be opaque (but URL-safe) strings, and **must not** be user-parseable." | changelog 2025-07-08\[20\] |
| 34 | Zalando pagination | prefer cursors | http://opensource.zalando.com/restful-api-guidelines/ | "SHOULD prefer cursor-based pagination, avoid offset-based pagination"\[19\] | rule change 2025-10-01\[19\]\[46\] |
| 35 | Standard Webhooks | v1.0.0 | https://github.com/standard-webhooks/standard-webhooks/blob/main/spec/standard-webhooks.md | "The content to be signed is therefore: `msg_id.timestamp.payload`."\[47\]\[48\]\[49\] | read 2026-12-02 |

## 4. Findings

### 4.1 REST API design (Priority)

**Resource naming.** Zalando: "MUST use kebab-case for path segments" (#129), "MUST use snake_case (never camelCase) for query parameters" (#130), and property names "must be snake_case (and never camelCase)" (#118), at http://opensource.zalando.com/restful-api-guidelines/ (read 2026-12-02).\[19\] Google AIP-122 (resource names) was not fetched in this run, so its rules are not quoted here.

**Methods and idempotency.** Microsoft Azure: "DO ensure that *all* HTTP methods are idempotent." and "YOU SHOULD support repeatable requests as defined in OASIS Repeatable Requests Version 1.0 for POST operations to make them retriable." (https://github.com/microsoft/api-guidelines/blob/vNext/azure/Guidelines.md, revision 2025-03-28).\[18\] RFC 10008 adds QUERY: "A QUERY requests that the request target process the enclosed content in a safe and idempotent manner" (RFC 10008, June 2026; quoted via the rfc-editor abstract).\[50\] Practical consequence: replace "POST /search" with QUERY only where clients, proxies and CORS configuration support it, because QUERY is not CORS-safelisted and always triggers a preflight (secondary: https://dev.to/hassann/http-query-method-explained-rfc-10008-query-vs-get-vs-post-1a14). \[51\]

**Status codes under RFC 9110.** 422 is "Unprocessable Content" (RFC 9110 §15.5.21; RFC 9110's own text was not fetched in this run, so the name is confirmed via Zalando's link to that anchor). Contested in practice: Zalando says 422 is "do not use" because "400 already covers most use-cases".\[19\] The Idempotency-Key draft (-08) uses 422 for a reused key with a different body.\[43\] Recommendation: allow 422 for semantic validation failures only where your organisation's guideline permits it, and always return an RFC 9457 body.

**Pagination.** All three guidelines prefer server-issued opaque continuation over offsets:\[18\]\[19\]\[20\]
- Microsoft says "DO NOT return the `nextLink` field at all when returning the last page of the collection."\[18\]
- Google AIP-158 says "If the end of the collection has been reached, the `next_page_token` field **must** be empty." It also warns: "Base-64 encoding an otherwise-transparent page token is **not** a sufficient obfuscation mechanism."\[20\]
- Zalando says "Cursor-based pagination is usually better and more efficient when compared to offset-based pagination."\[19\]

Google also requires pagination "*at the outset*, as it is a backwards-incompatible change to add pagination to an existing method."\[20\]

**Filtering.** Not separately sourced in this run (see section 9).

**Versioning.** Contested between guidelines:
- Microsoft says "DO use a required query parameter named `api-version` on every operation" and "DO NOT include a version number segment in any operation path."\[18\]
- Zalando says "SHOULD avoid versioning" (#113), "MUST use media type versioning" (#114) and "MUST not use URL versioning" (#115).\[19\]\[52\]
- Google AIP-185 was not fetched.

Both Microsoft and Zalando reject URL path versioning, which is the scheme AI assistants most often generate.

**Long-running operations.** Microsoft:
- "DO include an `operation-location` response header with the absolute URL of the status monitor for the operation."\[18\]
- The status monitor's `status` is "NotStarted", "Running", "Succeeded", "Failed" or "Canceled".\[18\]
- "DO include a `retry-after` header in the response if the operation is not complete."\[18\]
- Keep the monitor "at least 24 hours" after completion.\[18\]

Google AIP-151 was not fetched.

**ETags and conditional requests.** Microsoft: "DO support caching and optimistic concurrency by honoring the the `If-Match`, `If-None-Match`, if-modified-since, and if-unmodified-since request headers" (the doubled "the" is in the source). It also says entity tags "are strongly preferred since last modified dates cannot distinguish updates made less than a second apart."\[18\] Google AIP-154 was not fetched.

**Idempotency-Key draft status.** The draft is active again at -09 (see C4).\[53\] -08 updated references "RFC 7231 to RFC 9110, RFC 7807 to RFC 9457, RFC 4122 to RFC 9562 and RFC 8941 to RFC 9651" (https://github.com/ietf-wg-httpapi/idempotency/blob/main/draft-ietf-httpapi-idempotency-key-header.md). \[54\] The value is a Structured Field string, so the quotes are part of the wire format (secondary: testingapis.com).\[43\] Recommendation: implement it as the draft describes, but label it "Internet-Draft, may change".

**RateLimit draft status.** See C5. Do not ship code that emits RateLimit-Limit/-Remaining/-Reset as if they were "the standard"; X-RateLimit-* remains de facto, and the draft has changed syntax across -10, -11 and -12.\[29\]\[55\]\[56\]\[57\]

**Webhooks.** Standard Webhooks spec "Version: 1.0.0", Apache-2.0:\[47\]
- Headers: "webhook-id", "webhook-timestamp: integer unix timestamp (seconds since epoch)" and "webhook-signature".\[47\]\[58\]\[59\]
- "The signature header is a space delimited list of signatures associated with this webhook."\[47\]\[49\]\[60\]
- Symmetric signing uses HMAC-SHA256 with the prefix `v1` and secrets prefixed `whsec_`.\[58\]\[59\]\[61\]\[62\]\[63\]
- The webhook-id "is often used as an idempotency key".\[47\]\[48\]\[64\]
- The asymmetric prefix is contested (`v1a` in the fetched text; one snippet showed `v2a`).\[47\]\[62\]\[65\] Re-check before citing it.

**Error format.** RFC 9457 uses `application/problem+json`. Zalando: "every endpoints must be capable of returning a Problem JSON on client usage errors (4xx status codes) as well as server side processing errors (5xx status codes)".\[19\]\[36\] Microsoft Azure uses its own `{"error": {code, message, target, details, innererror}}` envelope plus an `x-ms-error-code` header, so Azure-style APIs are not RFC 9457.\[18\] Contested; choose per platform.

### 4.2 API specifications and tooling (Priority)

**OpenAPI 3.2 versus 3.1:**
- QUERY method support and `additionalOperations` for other methods.\[38\]\[39\]\[40\]
- A new Tag Object with `summary`, `parent` and `kind`.\[39\]
- Streaming and sequential media types.\[39\]\[66\]
- OAuth 2.0 Device Authorization flow, `oauth2MetadataUrl`, and deprecated security schemes.\[38\]\[40\]
- `dataValue`/`serializedValue` examples (Redocly blog, secondary for this list).\[38\]
- The Schema Object stays on JSON Schema 2020-12.\[67\]\[68\]

The OAI announcement is at https://openapis.org/blog/2025/09/23/announcing-openapi-v3-2/. Redocly says "It's also a fully backward-compatible release" (https://redocly.com/blog/openapi-3-2; vendor, secondary).\[38\] 3.2.1 is editorial; an independent diff "shows no modeling differences (no fields added, removed, renamed, or re-typed)" (https://github.com/Apitomy/apitomy-data-models/pull/1292, secondary, 2026-11-02).\[5\]\[69\]

**Tool support for OpenAPI 3.2:**
- Spectral v6.17.0 added 3.2 support.\[14\]
- Redocly CLI added basic 3.2 support in September 2025 ("We've added basic support for the latest OpenAPI specification", covering the deprecated field, oauth2MetadataUrl and the deviceAuthorization flow, per Redocly's "September 2025 updates" blog at redocly.com/blog/updates-2025-09). It kept adding rules through 2.74.0 (2026-11-04) and 2.78.0 (2026-11-12), and `generate-spec` defaults to OpenAPI 3.2 since CLI 2.65.0 (19 October).
- Redoc CE 3.0 (2026-10-23) adds OpenAPI 3.2 rendering.\[13\]
- Speakeasy says Spectral "silently ignores 3.2-specific constructs" (vendor competitor, secondary; that post predates v6.17.0).\[70\]

**AsyncAPI 3.x.** 3.1.0 is current (C2); the upgrade is a version-string change.\[22\]

**JSON Schema.** 2020-12 is current (C3).\[23\]\[71\]

**Code generation.** Redocly launched `generate-client` (TypeScript, Python, Go, PHP) per its blog (https://redocly.com/blog/category/product-updates, vendor).\[72\] Other generators were not covered.

**Contract testing.** Not covered (see section 9).

**GraphQL.** The September 2025 edition is current. Notable changes include "OneOf input objects" and "Schema coordinates" (https://github.com/graphql-rust/juniper/issues/1347, quoting the official changelog).\[73\]\[74\] Depth and complexity limits were not sourced from a primary in this run (see section 9).

**gRPC and Protobuf editions.** Edition 2024 needs protoc 32.0 or later.\[11\] It adds `import option`, symbol visibility (`export`/`local`), and removes `import weak` and `java_multiple_files` (https://protobuf.dev/news/2025-06-27/). \[75\] An edition 2026 is contested (C-list, section 9).\[76\]

**Buf.** The current Buf CLI is v1.75.0: the bufbuild/buf GitHub repo page shows "v1.75.0 Latest · Oct 22, 2026", and npm lists @bufbuild/buf 1.75.0 (Apache-2.0).

### 4.3 API security (Priority)

**OWASP API Security Top 10.** The 2023 edition is current.\[45\]\[77\] In 2023 the 2019 Excessive Data Exposure and Mass Assignment risks merged into API3:2023 BOPLA, and API6 (Sensitive Business Flows) and API7 (SSRF) were added (secondary: https://safeguard.sh/resources/blog/owasp-api-security-top-10-explained). \[78\] The primary project page, https://owasp.org/API-Security/, lists only the 2023 and 2019 editions. The 2023 release notes say: "This is the second edition of the OWASP API Security Top 10 edition, exactly four years after its first release".

**OAuth 2.1 and RFC 9700 practice.** Use authorization code with PKCE (S256: "Currently, S256 is the only such method."). Do not use the password grant, and avoid the implicit grant. Refresh tokens for public clients must be sender-constrained or rotated.\[37\]

**Token storage in clients.** RFC 10017 describes the BFF, token-mediating backend and browser-only patterns, and has a section titled "8. Token Storage in the Browser".\[7\]\[79\] In the BFF pattern, "all OAuth responsibilities have been moved to the BFF, a server-side component acting as a confidential client" (via https://www.iankduncan.com/projects/rfc-browser/10017, a mirror of RFC 10017).\[80\] oauth.net summarises: tokens "in memory only (not localStorage), or better: a BFF that holds tokens server-side" (https://oauth.net/2/browser-based-apps/). \[81\]

**API keys versus OAuth, and CORS.** No primary source fetched (section 9).

**JWT.** Follow RFC 8725 now, and plan to move to its successor (C7). The successor adds case-sensitive `alg` checks and encryption/signature confusion defences.\[34\]

### 4.4 Architecture (Priority)

Sourced in this run: MADR 4.0.0 (2024-09-17) offers full, minimal, bare and bare-minimal templates.\[82\] 4.0.0-beta renamed "Deciders" to "Decision Maker(s)" and "Validation" to "Confirmation" (https://github.com/adr/madr/releases/tag/4.0.0-beta). \[83\]

Not sourced: modular monolith versus microservices consensus, hexagonal/clean architecture, DDD basics, C4, arc42, fitness functions, and the Well-Architected pillars. See section 9.

### 4.5 Planning and specification with AI agents (Priority)

Sourced: Spec Kit 1.4.7 (2026-12-02).\[17\] The 1.0.13 release notes say "The core /speckit.taskstoissues command is planned to move" to a bundled extension (https://github.com/github/spec-kit/releases/tag/v1.0.13, 29 September).\[84\] Install: `uv tool install specify-cli --from git+https://github.com/github/spec-kit.git@v1.4.7` (pattern from the release notes).\[85\]

Not sourced: other SDD tools, Gherkin, estimation and slicing, and empirical evidence on planning and AI code quality. See section 9.

### 4.6 Refactoring (Standard)

Not covered.

### 4.7 Contracts between programs (Standard)

Not covered beyond the fact that Standard Webhooks and RFC 9457 provide machine-readable formats in place of human-readable messages.

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | Config file | Source |
|---|---|---|---|---|---|---|
| Redocly CLI | OpenAPI/AsyncAPI lint, bundle, docs | 2.82.0 | 2026-11-19\[12\] | `npx @redocly/cli@2.82.0 lint openapi.yaml` | redocly.yaml | https://redocly.com/docs/cli/changelog |
| Spectral | JSON/YAML/OpenAPI linting | 6.17.0 | 1 Oct (2026)\[14\] | `npx @stoplight/spectral-cli@6.17.0 lint openapi.yaml` | .spectral.yaml | https://github.com/stoplightio/spectral/releases/tag/v6.17.0 |
| Redoc CE | API reference rendering | 3.x (3.0 GA) | 2026-10-23 | via `redocly build-docs`\[13\] | redocly.yaml | https://redocly.com/blog/redoc-3-release |
| GitHub Spec Kit (specify CLI) | Spec-driven development scaffolding | 1.4.7 | 2026-12-02\[17\] | `uv tool install specify-cli --from git+https://github.com/github/spec-kit.git@v1.4.7` | .specify/ (not verified) | https://github.com/github/spec-kit/releases |
| MADR | ADR templates | 4.0.0 | 2024-09-17 | `npm i madr@4.0.0` or copy templates | docs/decisions/\[15\]\[86\] | https://adr.github.io/madr/ |
| protoc | Protobuf compiler (Edition 2024 ≥ 32.0) | Protocol Buffers v36.2 | 2026-09-17 | download a release from the protocolbuffers/protobuf GitHub repo | buf.yaml (Buf) | protocolbuffers/protobuf GitHub repo page: "Protocol Buffers v36.2 Latest · Sep 17, 2026" |
| Buf CLI | Protobuf lint/breaking/generate | 1.75.0 | 2026-10-22 | `npm i @bufbuild/buf` | buf.yaml, buf.gen.yaml | bufbuild/buf GitHub repo page: "v1.75.0 Latest · Oct 22, 2026" |

## 6. Changing in the next 12 months

- **⚠ Protobuf end of support within 12 months.** C++ 6.x, Python 6.x and Objective-C 4.x all end support on 31 March 2027 (https://protobuf.dev/support/version-support/). \[11\] The page's support-window rows may lag; re-check.
- **JWT BCP.** draft-ietf-oauth-rfc8725bis-10 has been in the RFC Editor queue since 2026-08-25 (secondary: https://hidekazu-konishi.com/entry/oauth_standards_history_and_timeline.html). \[33\] Publication will obsolete RFC 8725, likely within six months.\[35\] The expected date is not found.
- **OAuth 2.1.** -16 expires on 7 March 2027 unless replaced.\[44\]\[87\] No RFC date has been announced.
- **JSON Schema.** The process targets annual releases "on or about the First of January"; "v1/2026" has not shipped.\[23\]\[24\] A release within six months is possible but unconfirmed. The IETF WG draft -01 expires on 14 December 2026.\[25\]
- **Idempotency-Key and RateLimit drafts.** Both are active WG documents, and further syntax changes are likely, especially for RateLimit.
- **Spec Kit.** `/speckit.taskstoissues` is moving out of core into an extension (announced deprecation).\[84\]
- **Redocly CLI.** 2.70.0 made a breaking change to `build-docs`: "--theme.openapi and --disableGoogleFont are removed" (https://redocly.com/blog/redoc-3-release). \[12\]\[13\]
- **OpenAPI.** No 3.3 or 4.0 release date was found. "Moonwalk" (4.0) has no stable spec (secondary: apiscout.dev).\[88\]

## 7. Common mistakes

| Mistake | Correct practice | Source |
|---|---|---|
| Emitting `RateLimit-Limit`/`-Remaining`/`-Reset` as "the IETF standard" | The current draft uses `RateLimit-Policy` + `RateLimit` (+ `RateLimit-Partition`); it is still a draft\[29\] | https://datatracker.ietf.org/doc/draft-ietf-httpapi-ratelimit-headers/ |
| Calling OAuth 2.1 "the RFC" | It is an Internet-Draft (-16/-17)\[31\]\[89\] | https://datatracker.ietf.org/doc/draft-ietf-oauth-v2-1/history/ |
| Treating the RFC 9700 implicit-grant text as MUST NOT | It is SHOULD NOT (with conditions); the password grant is MUST NOT\[37\]\[90\]\[91\] | https://www.rfc-editor.org/rfc/rfc9700 |
| Storing SPA tokens in localStorage | Prefer a BFF or in-memory storage; see RFC 10017 §8\[81\] | https://oauth.net/2/browser-based-apps/ |
| Base64-encoding offsets and calling them cursors | Tokens must be opaque; Base64 "is **not** a sufficient obfuscation mechanism" | https://google.aip.dev/158 \[20\] |
| Returning `nextLink: null` on the last page (Azure) | Omit the field | https://github.com/microsoft/api-guidelines/blob/vNext/azure/Guidelines.md \[18\]\[92\] |
| Defaulting to `/v1/` URL versioning (common in AI-generated code; not separately sourced) | Azure uses api-version; Zalando uses media-type versioning; both forbid path versions\[18\]\[93\] | Microsoft and Zalando guidelines above |
| Using `nullable: true` in OAS 3.1/3.2 schemas | Use `type: [T, "null"]` (3.1 deprecated `nullable`)\[67\] | https://www.speakeasy.com/openapi/release-notes (secondary) |
| Assuming AsyncAPI 3.0 or OpenAPI 3.2.0 is the latest text | 3.1.0 and 3.2.1 respectively\[2\]\[94\] | sections 2–3 |
| Unquoted Idempotency-Key values | The value is a Structured Field string (quoted)\[43\] | https://testingapis.com/blog/idempotency-key-draft-08/ (secondary) |
| Old tools rejecting 3.2 or 3.1 documents | Upgrade Spectral to ≥6.17.0; Redoc 2 rejected "Unsupported OpenAPI version: 3.2.0"\[14\]\[95\] | https://github.com/Redocly/redoc/issues/2773 |

## 8. Sources and licences

| Source | Licence | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| IETF RFCs and Internet-Drafts (9110, 9457, 9700, 10008, 10017, drafts) | IETF Trust Legal Provisions (BCP 78); code components under Revised BSD (verified in RFC 9457/9700)\[36\]\[37\] | Yes, briefly | Yes | Yes for code components, with the Revised BSD notice | Cite RFC number/draft name and URL; include the BSD text for code |
| OpenAPI Specification (spec.openapis.org) | Not verified in this run (believed Apache-2.0; check the spec's licence section) | Yes, short quotes | Yes | Only after the licence is verified | OAI, version, URL |
| AsyncAPI spec | Not verified | Short quotes | Yes | Not until verified | AsyncAPI Initiative, version, URL |
| JSON Schema spec / PROCESS.md | Not verified | Short quotes | Yes | Not until verified | json-schema.org, URL |
| Google AIP | Content CC BY 4.0; code samples Apache-2.0 (verified, page footer)\[20\] | Yes | Yes | Yes (Apache-2.0) | "Google AIP-158, CC BY 4.0", URL |
| Microsoft api-guidelines | Not verified (believed CC BY 4.0) | Short quotes | Yes | Not until verified | Microsoft, file URL, revision date |
| Zalando RESTful API Guidelines | Contested: README says CC BY 4.0; HTML meta says CC BY-SA 4.0\[19\]\[96\] | Short quotes | Yes | Avoid copying large blocks until resolved (SA would impose share-alike) | Zalando SE, rule number, URL |
| Standard Webhooks spec | Apache-2.0 (verified in spec)\[47\] | Yes | Yes | Yes | Standard Webhooks, URL, NOTICE if present |
| GraphQL spec / graphql.org blog | Not verified | Short quotes | Yes | Not until verified | GraphQL Foundation, URL |
| protobuf.dev | Not verified (Google docs are often CC BY 4.0 / Apache-2.0) | Short quotes | Yes | Not until verified | protobuf.dev URL |
| MADR | Not verified | Short quotes | Yes | Templates: verify the licence first | adr/madr, URL |
| GitHub Spec Kit | Not verified | Short quotes | Yes | Not until verified | github/spec-kit, release |
| Redocly / Spectral docs and changelogs | Not verified (Spectral repo described as Apache-2.0 by a secondary source) | Short quotes | Yes | Not until verified | Vendor, URL |
| OWASP API Security Top 10 | CC BY-SA 4.0 (verified at owasp.org/www-project-api-security: "The OWASP API Security Project is licensed under the Creative Commons Attribution-ShareAlike 4.0 license") | Short quotes | Yes | n/a | OWASP, URL |
| Secondary blogs (InfoQ, Speakeasy, testingapis.com, stingrai.io, safeguard.sh, hidekazu-konishi.com, apiscout.dev, newreleases.io, dev.to, iankduncan.com) | All rights reserved unless stated | Very short quotes only (fair use/quotation) | Yes, with attribution | No | Author/site, URL, "secondary" |

## 9. Not found, contested, not covered

**Contested**
- Protobuf edition 2026: protobuf.com (Buf, secondary) says edition 2026 shipped in protobuf 36.x; protobuf.dev says "The latest released edition is 2024."\[9\]\[10\]
- The latest OAuth 2.1 revision: the datatracker history fetched shows -16 (2026-09-02); oauth.net lists 2026-10-31 (secondary trackers call it -17).\[31\]\[32\]\[33\]
- Versioning strategy: Microsoft (api-version query parameter) versus Zalando (media type).\[18\]
- Error format: RFC 9457 (Zalando) versus the Azure error envelope.
- Using 422: RFC 9110 defines it; Zalando advises against it; the Idempotency-Key draft uses it.
- The Zalando licence: CC BY 4.0 versus CC BY-SA 4.0.\[19\]\[96\]
- The Standard Webhooks asymmetric prefix: `v1a` versus `v2a`.\[47\]\[62\]\[65\]
- Whether Spectral's 3.2 support is complete: Spectral's v6.17.0 notes versus Speakeasy's criticism.\[14\]\[70\]

**Not found / not verified in this run**
- RFC 9110 verbatim text.
- Google AIP-122/151/154/155/185 quotes.
- Microsoft guidelines licence.
- Licences for OAS, AsyncAPI, JSON Schema, GraphQL, MADR and Spec Kit.
- Current gRPC version (Buf CLI is now 1.75.0 and protoc is v36.2; see section 5).
- Expected publication date of the JWT BCP RFC.

**Not covered (queue for a follow-up run)**
- Q1: filtering conventions.
- Q2: code generation beyond Redocly, contract testing tools, GraphQL depth/complexity limits (primary sources), and Buf.
- Q3: API keys versus OAuth, and CORS (Fetch Standard / MDN).
- Q4 in full: modular monolith versus microservices, hexagonal/clean architecture, DDD, the C4 model (c4model.com), arc42 (arc42.org), fitness functions, and AWS/Azure/Google Well-Architected pillars.
- Q5: other SDD tools, plan-then-execute practice, Gherkin (cucumber.io), estimation and slicing, and published evidence on planning and AI code quality.
- Q6: Fowler's refactoring catalogue (refactoring.com), the safe workflow, and per-language tool support.
- Q7: Pact/consumer-driven contracts, tolerant reader, expand-and-contract, and cross-implementation property testing.

## Sources

1. [Releases · asyncapi/spec · GitHub](https://github.com/asyncapi/spec/releases)
2. [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/v3.2.1.html)
3. [Protocol Action: 'JSON Web Token Best Current Practices' to Best Current Practice (draft-ietf-oauth-rfc8725bis-10.txt)](http://www.mail-archive.com/ietf-announce@ietf.org/msg27021.html)
4. [IETF Publishes RFC 10008, Adding the QUERY Method for Safe Requests with a Body - InfoQ](https://www.infoq.com/news/2026/09/http-query-method/)
5. [feat(openapi): add OpenAPI 3.2.1 to the supported 3.2 versions by EricWittmann · Pull Request #1292 · Apitomy/apitomy-data-models · GitHub](https://github.com/Apitomy/apitomy-data-models/pull/1292)
6. [The HTTP QUERY Method (RFC 10008) - API Evangelist Standards](https://standards.apievangelist.com/store/http-query-method/)
7. [RFC 10017: OAuth 2.0 for Browser-Based Applications](https://www.rfc-editor.org/rfc/rfc10017.html)
8. [Announcing the September 2025 Edition of the GraphQL Specification](https://www.graphql.org/blog/2025-09-08-september-edition/)
9. [Protobuf Editions Overview](https://protobuf.dev/editions/overview/)
10. [Protobuf Editions](https://protobuf.com/advanced/editions/)
11. [Version Support](https://protobuf.dev/support/version-support/)
12. [Redocly CLI changelog](https://redocly.com/docs/cli/changelog)
13. [Redoc CE 3.0 is available](https://redocly.com/blog/redoc-3-release)
14. [Release v6.17.0 · stoplightio/spectral · GitHub](https://github.com/stoplightio/spectral/releases/tag/v6.17.0)
15. [About MADR](https://adr.github.io/madr/)
16. [MADR template: Markdown architectural decision records](https://hysenlabs.com/projects/adr-madr)
17. [Releases · github/spec-kit · GitHub](https://github.com/github/spec-kit/releases)
18. [api-guidelines/azure/Guidelines.md at vNext · microsoft/api-guidelines](https://github.com/microsoft/api-guidelines/blob/vNext/azure/Guidelines.md)
19. [Zalando RESTful API and Event Guidelines](http://opensource.zalando.com/restful-api-guidelines/)
20. [AIP-158: Pagination](https://google.aip.dev/158)
21. [OpenAPI Specification v3.2.0](https://spec.openapis.org/oas/v3.2.0.html)
22. [AsyncAPI Spec 3.1.0 Release Notes](https://www.asyncapi.com/blog/release-notes-3.1.0)
23. [\[L01.01.20.08\] Track the next stable JSON Schema release and add its dialect · Issue #1909 · assimalign/cohesion · GitHub](https://github.com/assimalign/cohesion/issues/1909)
24. [json-schema-spec/PROCESS.md at main · json-schema-org/json-schema-spec · GitHub](https://github.com/json-schema-org/json-schema-spec/blob/main/PROCESS.md)
25. [draft-ietf-jsonschema-json-schema-01](https://datatracker.ietf.org/doc/html/draft-ietf-jsonschema-json-schema-01)
26. [History for draft-ietf-httpapi-idempotency-key-header -08](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/history/)
27. [Release draft-ietf-httpapi-idempotency-key-header-09 · ietf-wg-httpapi/idempotency · GitHub](https://github.com/ietf-wg-httpapi/idempotency/releases/tag/draft-ietf-httpapi-idempotency-key-header-09)
28. [draft ietf httpapi idempotency key header 07](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-07.txt)
29. [draft-ietf-httpapi-ratelimit-headers-12 - RateLimit header fields for HTTP](https://datatracker.ietf.org/doc/draft-ietf-httpapi-ratelimit-headers/)
30. [draft-ietf-httpapi-ratelimit-headers-06](https://datatracker.ietf.org/doc/html/draft-ietf-httpapi-ratelimit-headers-06)
31. [History for draft-ietf-oauth-v2-1 -16](https://datatracker.ietf.org/doc/draft-ietf-oauth-v2-1/history/)
32. [Specs — OAuth](https://oauth.net/specs/)
33. [OAuth Standards History and Timeline - What Each RFC and BCP Updated, Obsoleted, or Left Unchanged](https://hidekazu-konishi.com/entry/oauth_standards_history_and_timeline.html)
34. [JSON Web Token Best Current Practices](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-rfc8725bis-10)
35. [JWT and JOSE Standards History and Timeline - JWS, JWE, JWK, JWA, JWT, and How the Algorithm Registry Has Changed](https://hidekazu-konishi.com/entry/jwt_and_jose_standards_history_and_timeline.html)
36. <https://rfc-editor.org/rfc/rfc9457.txt>
37. [Liu](https://pike.lysator.liu.se/docs/ietf/rfc/97/rfc9700.txt)
38. [OpenAPI 3.2 is here: what's new and how Redocly supports it](https://redocly.com/blog/openapi-3-2)
39. [Announcing OpenAPI v3.2](https://openapis.org/blog/2025/09/23/announcing-openapi-v3-2/)
40. [OpenAPI Initiative Newsletter](https://www.openapis.org/blog/2025/10/01/openapi-initiative-newsletter-september-2025)
41. [OAI/OpenAPI-Specification 3.2.1 on GitHub](https://newreleases.io/project/github/OAI/OpenAPI-Specification/release/3.2.1)
42. [RFC 10008: HTTP Finally Gets a QUERY Method // a.s](https://ajitem.com/blog/rfc-10008-http-finally-gets-a-query-method/)
43. [The Idempotency-Key header is back: what draft 08 asks of your API, and six tests to check it](https://testingapis.com/blog/idempotency-key-draft-08/)
44. [draft-ietf-oauth-v2-1-16](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-v2-1-16)
45. [API Vulnerabilities (2026): Common Flaws, Examples and Fixes](https://www.stingrai.io/blog/api-vulnerabilities-2026)
46. [restful-api-guidelines/chapters/changelog.adoc at main · zalando/restful-api-guidelines · GitHub](https://github.com/zalando/restful-api-guidelines/blob/main/chapters/changelog.adoc)
47. [standard-webhooks/spec/standard-webhooks.md at main · standard-webhooks/standard-webhooks](https://github.com/standard-webhooks/standard-webhooks/blob/main/spec/standard-webhooks.md)
48. [Webhook Events](https://docs.linqapp.com/channel/imessage/api/typescript/resources/webhook_events/)
49. [Webhook Setup - Parallel Docs](https://docs.parallel.ai/resources/webhook-setup)
50. [RFC 10008: The HTTP QUERY Method](https://translate.google.com/translate?u=https%3A%2F%2Fwww.rfc-editor.org%2Finfo%2Frfc10008%2F&hl=id&sl=en&tl=id&client=srp)
51. [HTTP QUERY Method Explained: RFC 10008, QUERY vs GET vs POST - DEV Community](https://dev.to/hassann/http-query-method-explained-rfc-10008-query-vs-get-vs-post-1a14)
52. [Zalando RESTful API and Event Guidelines](https://opensource-zalando-com.translate.goog/restful-api-guidelines/?_x_tr_sch=http&_x_tr_sl=en&_x_tr_tl=tr&_x_tr_hl=tr&_x_tr_pto=tc)
53. [Busy States for Async Settings: What an Agent Dashboard Should Do While a Runtime Switch Is in Flight](https://zylos.ai/research/2026-11-27-busy-states-async-settings-agent-dashboards)
54. [idempotency/draft-ietf-httpapi-idempotency-key-header.md at main · ietf-wg-httpapi/idempotency · GitHub](https://github.com/ietf-wg-httpapi/idempotency/blob/main/draft-ietf-httpapi-idempotency-key-header.md)
55. [draft-ietf-httpapi-ratelimit-headers-11](https://datatracker.ietf.org/doc/html/draft-ietf-httpapi-ratelimit-headers-11)
56. [draft-ietf-httpapi-ratelimit-headers-10](https://datatracker.ietf.org/doc/html/draft-ietf-httpapi-ratelimit-headers-10)
57. [draft-ietf-httpapi-ratelimit-headers-00](https://tools.ietf.org/html/draft-ietf-httpapi-ratelimit-headers-00)
58. [What is Standard Webhooks? Headers, signing and examples](https://webhookrelay.com/glossary/standard-webhooks/)
59. [Standard Webhooks Specification Explained — ThunderHooks Blog](https://thunderhooks.com/blog/standard-webhooks-specification-explained)
60. [What is Standard Webhooks? The open spec for signing and verifying webhooks](https://shannon.co.jp/en/insights/standard-webhooks/)
61. [Standardization Efforts - Docs](https://webhooks.fyi/learn-more/standards)
62. [standard-webhooks/spec/standard-webhooks.md at main · standard-webhooks/standard-webhooks · GitHub](https://github-com.translate.goog/standard-webhooks/standard-webhooks/blob/main/spec/standard-webhooks.md?_x_tr_sl=en&_x_tr_tl=id&_x_tr_hl=id&_x_tr_pto=tc)
63. [Webhook Best Practices: Sender & Receiver Checklist](https://webhookrelay.com/blog/webhook-best-practices/)
64. [Standard Webhooks Explained: Headers, Signature Scheme, and Libraries](https://webhookadmin.com/en/blog/standard-webhooks-explained/)
65. [Standard Webhooks](https://www.permdock.com/docs/standards/standard-webhooks)
66. [What's New in OpenAPI 3.2.0 — Complete Summary of Changes - ApiNotes Blog](https://apinotes.io/blog/openapi-3-2-whats-new)
67. [OpenAPI Release Notes](https://www.speakeasy.com/openapi/release-notes)
68. [OpenAPI 3.1 vs 3.0: Differences and Migration Guide](https://scalar.com/learn/openapi/openapi-3-1-vs-3-0)
69. [OpenAPI 3.1 and 3.2 for Analysts: What Changed and What to Check on Upgrade](https://www.analystengineering.com/articles/openapi-3-1-and-3-2-for-analysts)
70. [Why We Built Our Own OpenAPI Linter (And How It Compares)](https://www.speakeasy.com/blog/why-we-built-our-own-openapi-linter)
71. [json-schema-typed - npm](https://www.npmjs.com/package/json-schema-typed)
72. [Product updates](https://redocly.com/blog/category/product-updates)
73. [GraphQL spec September 2025 · Issue #1347 · graphql-rust/juniper · GitHub](https://github.com/graphql-rust/juniper/issues/1347)
74. [GraphQL Development Services: Complete Guide for Businesses](https://www.abbacustechnologies.com/graphql-development-services-complete-guide-for-businesses/)
75. [Changes Announced on June 27, 2025](https://protobuf.dev/news/2025-06-27/)
76. [Protobuf Explained](https://protobuf.com/protobuf-explained.pdf)
77. [OWASP API Security Top 10: Full Guide & Mitigations](https://wso2.com/api-platform/learn/owasp-api-top-10/)
78. [OWASP API Security Top 10 Explained](https://safeguard.sh/resources/blog/owasp-api-security-top-10-explained)
79. [RFC 10017 OAuth 2.0 for Browser-Based Applications Abstract](https://ftp.ripe.net/rfc/rfc10017.pdf)
80. [RFC 10017: OAuth 2.0 for Browser-Based Applications - Ian Duncan - Ian Duncan](https://www.iankduncan.com/projects/rfc-browser/10017)
81. [OAuth 2.0 for Browser-Based Apps — RFC 10017](https://oauth.net/2/browser-based-apps/)
82. [MADR - Markdown Architectural Decision Records - calcipy](https://calcipy.kyleking.me/docs/adr-research/madr/)
83. [Release 4.0.0-beta · adr/madr · GitHub](https://github.com/adr/madr/releases/tag/4.0.0-beta)
84. [Release Spec Kit - 1.0.13 · github/spec-kit · GitHub](https://github.com/github/spec-kit/releases/tag/v1.0.13)
85. [Release Spec Kit - 1.2.5 · github/spec-kit · GitHub](https://github.com/github/spec-kit/releases/tag/v1.2.5)
86. [madr 4.0.0 on npm - Libraries.io - security & maintenance data for open source software](https://libraries.io/npm/madr)
87. [OAuth 2.1 vs OAuth 2.0: What Changed and How to Migrate](https://safeguard.sh/resources/blog/oauth-2-1-vs-oauth-2-0-what-changed-and-how-to-migrate)
88. [OpenAPI 3.2: What's New & Migration Guide 2026](https://apiscout.dev/guides/openapi-4-whats-new-migration-guide-2026)
89. [SAML vs OAuth vs OIDC: 3 Protocols, 1 Draft \[2026\]](https://shattered.io/saml-vs-oauth-vs-oidc-oauth-2-1-draft-17-2026/)
90. [RFC 9700 OAuth Security BCP Guide: What to Fix](https://nhimg.org/oauth-security-bcp-rfc-9700-guide)
91. [OAuth 2.0 Security Best Current Practice (RFC 9700) Reference Guide](https://apiguide.dev/specifications/oauth-security-bcp)
92. [Pagination](https://deepwiki.com/microsoft/api-guidelines/5.3-pagination)
93. [restful-api-guidelines/chapters/compatibility.adoc at main · zalando/restful-api-guidelines · GitHub](https://github.com/zalando/restful-api-guidelines/blob/main/chapters/compatibility.adoc)
94. [GitHub - asyncapi/spec: The AsyncAPI specification allows you to create machine-readable definitions of your asynchronous APIs. · GitHub](https://github.com/asyncapi/spec)
95. [Support OpenAPI 3.2.0 documents (standalone mode) · Issue #2773 · Redocly/redoc · GitHub](https://github.com/Redocly/redoc/issues/2773)
96. [restful api guidelines](https://github.com/zalando/restful-api-guidelines)
