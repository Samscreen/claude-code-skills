# Verification: R10b TypeScript and the web follow-up (2026-12-26)

The owner ran prompt version 2 on claude.ai and attached the report on 2026-12-26. The claims that
reached `http-headers-and-cookies`, `web-platform-features`, `javascript-coding` or
`javascript-security` were checked at their sources the same day, and each has a fact row in its
module. The report below is unedited.

| Claim | Status | Checked against (2026-12-26) |
|---|---|---|
| hstspreload.org advises HSTS but not preloading; removal takes 6 to 12 weeks | verified | hstspreload.org and its removal page |
| HSTS covers every port of a host, isn't for IP addresses, removes click-through | verified | MDN; ports also seen in Chromium 158 |
| Internal set should send `Referrer-Policy: no-referrer` | contradicted: same-origin form posts then send `Origin: null`. The module uses `same-origin` | MDN Referrer-Policy; Chromium 158 |
| X-XSS-Protection, Expect-CT, Public-Key-Pins dropped | verified | MDN, OWASP HTTP Headers sheet |
| `frame-ancestors` replaces X-Frame-Options | verified | OWASP; Chromium 158 (it wins over `DENY`) |
| Permissions-Policy is Chromium only | verified | MDN, browser-compat-data |
| COOP, COEP, CORP behavior | verified | MDN; Chromium 158 |
| nginx `add_header` dropped by a lower level's own; `add_header_inherit` in 1.29.3 | verified | nginx docs; nginx 1.24.0 with curl (`add_header_inherit` itself not run) |
| Helmet 9 sends `no-referrer`, no Permissions-Policy | verified | Helmet README; Helmet 9.0.0 run |
| Only Chromium defaults to `SameSite=Lax`, with a two-minute exception for posts | verified | MDN, 6265bis draft; Chromium 158, before and after 125 s |
| `__Host-`, `__Secure-` rules; `__Http-`, `__Host-Http-` in Chrome 140, Firefox 143, not Safari | verified | 6265bis draft, browser-compat-data; Chromium 158 |
| CHIPS versions "not found" | contradicted: Chrome 114, Firefox 141, Safari 26.2 | browser-compat-data |
| RFC 6265bis isn't an RFC yet | verified: "In Final Review" | IETF Datatracker |
| 400-day cap; no isolation by port | verified | 6265bis draft; Chromium 158 |
| CORS: exact origin, `Vary: Origin`, no `null` | verified | MDN; Chromium 158 |
| Popover, dialog, invoker commands, container queries, `:has()`, `field-sizing`, scroll-driven animation, import maps, `Intl` dates | verified | web-features `.yml.dist` files |
| Anchor positioning Baseline since 2026-01-13 | contradicted: that's its core properties; the whole feature is 2026-12-08 | web-features |
| Between-page view transitions not in Firefox | contradicted: Firefox 162, Baseline 2026-12-08 | web-features |
| `@scope` Baseline December 2025 | contradicted: 2026-03-24. Not used | web-features |
| Customizable select is limited | verified: Chrome 135, Safari 27, no Firefox | web-features |
| Temporal and `using` on in Node 26; Temporal not in 24 | verified; `using` runs in 24 too | Node 24.24.0 and 26.15.1 run |
| Temporal and `using` in Safari 27.3, Baseline 2026-12-14 | verified | web-features, proposal-temporal README |
| TypeScript 6.0 has Temporal's types | verified, under `esnext` only | TypeScript 6.0 post; 6.0.3 and 7.1.2 run |
| TypeScript 7.0 is the newest and has no API | contradicted: 7.1 (2026-12-17) has a new API; 7.1.2 on npm | TypeScript 7.1 post, npm |
| typescript-eslint stops below 6.1 | verified: 8.77.0 wants `<6.1.0` | npm |
| Node 22, 24, 26 end 2027-04-30, 2028-04-30, 2029-04-30 | verified | nodejs/Release `schedule.json` |
| Node security releases of 2026-12-09, four rated high | verified | Node advisory |
| CVE-2026-143945: `JSON.parse`, critical, Node 26 before 26.15.1 | verified | Node advisory of 2026-12-17, CVE record |
| Permission model doesn't protect against malicious code | verified | Node permissions docs |
| Hidden-character lint rules for JavaScript (gap) | filled: usual linters miss bidirectional controls | ESLint 10.17.0, Biome 2.6.12, oxlint 1.99.0, two ESLint plugins, run on planted files |
| Tailwind 4 needs Safari 16.4, Chrome 111, Firefox 128 | verified | Tailwind upgrade guide |
| @axe-core/playwright 4.14.0 | contradicted: 4.14.1. Not used | npm |
| Node 27 release date "not found" | contradicted: 2027-04-22 in the schedule. Not used | `schedule.json` |
| The rest of the report | not used: covered already, or outside these modules | not checked further |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R10b · FORM: research-result v1
Save as: R10b-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R10b: TypeScript and the web, what R10 didn't reach

Three of the six "What we believe" items are now wrong or out of date. Temporal belongs to ECMAScript 2027, not 2026.\[1\]\[2\] Every current browser engine now ships Temporal, because Safari 27.3 added it on 14 December 2026.\[3\]\[4\] And RFC 6265bis, though still not an RFC, is IESG-approved and has been in the RFC Editor's final review since August 2026.\[5\] The other three items hold, each with one refinement.

**TL;DR**
- Correct the modules now. Temporal and `using` both reached Stage 4 in 2026 and both carry a 2027 expected publication year.\[6\] Both became Baseline Newly available in December 2026, when Safari 27.3 shipped them.\[4\]\[7\] Node 26 enables Temporal by default and Node 24 does not.\[1\]\[8\] TypeScript has had Temporal types since 6.0 and `using` since 5.2.\[9\]\[10\]
- On headers: keep setting SameSite explicitly, because only Chromium defaults to Lax.\[11\]\[12\] Use HSTS but do not preload: hstspreload.org itself now says "HSTS *preloading* is not recommended".\[13\] Send `X-XSS-Protection: 0` or nothing. Drop Expect-CT. Treat CSP `frame-ancestors` as the real clickjacking control.
- Node's permission model has been stable since v23.5.0/v22.13.0, so it is stable in Node 24 and 26. Its docs say plainly that it "does not protect against malicious code".\[14\] Node shipped three security releases from October to December 2026, plus a critical 26.15.1 fix on 17 December.\[15\]\[16\] Node 22 reaches end of life on 30 April 2027.\[17\]

## 1. Summary

1. **Temporal is ES2027, not ES2026.** TC39 moved it to Stage 4 on 11 March 2026. The finished-proposals list gives 2027 as the expected publication year\[1\] (contested: an early Bloomberg post said ES2026;\[18\] see section 9).
2. **Temporal now ships in every engine:** Chrome/Edge 144, Firefox 139 and Safari 27.3 (14 December 2026).\[3\] MDN labels it "Baseline 2026, Newly available".\[19\]
3. **Explicit resource management (`using`, `await using`, `DisposableStack`) is also slated for ES2027.** It ships in Chrome/Edge 134, Firefox 141 and Safari 27.3,\[7\] and became Baseline Newly available in December 2026.\[20\]
4. **Node 26.0.0 (5 May 2026) enables Temporal by default.**\[8\] Node 24 does not expose `Temporal`.\[1\] TypeScript 6.0 (23 March 2026) added built-in Temporal types under `lib: ["esnext"]` / `esnext.temporal`.\[10\]\[21\] TypeScript 5.2 added `using`.\[9\]
5. **Use `temporal-polyfill` (fullcalendar) 1.0.9 if you need a polyfill.** It is the only polyfill the TC39 README rates "Stable". `@js-temporal/polyfill` is still "Alpha"\[22\]\[23\] and has not been released since 0.5.1 (31 March 2025).\[24\]
6. **Only Chromium treats a cookie without SameSite as Lax** (Chrome 80, Edge 86). In Firefox the Lax default sits behind a preference, and Safari does not implement it.\[11\] Always set SameSite explicitly.\[12\]
7. **RFC 6265bis (draft -22) is approved and in the RFC Editor queue.** It entered the queue on 2 December 2025, and its RFC Editor status reached "In Final Review" on 13 August 2026.\[5\] It is still not a published RFC.
8. **hstspreload.org now advises against preloading:** "While HSTS is recommended, HSTS *preloading* is not recommended."\[13\] Removal "may take 6-12 weeks to reach most Chrome users".\[25\]
9. **OWASP's guidance:** set `X-XSS-Protection: 0` or omit it, mark Expect-CT ❌, and note that CSP `frame-ancestors` "obsoletes X-Frame-Options for supporting browsers".\[26\]\[27\]
10. **Node's permission model** has been "Stability: 2 - Stable" since v23.5.0 and v22.13.0, and Node 26 adds `--allow-ffi`, `--allow-fs-vfs`, `--allow-inspector` and `--permission-audit`. The docs say it "does not protect against malicious code".\[14\]
11. **Node security releases:** 9 December 2026 brought 22.24.0, 24.24.0 and 26.15.0 (17 CVEs).\[17\] 17 December brought 26.15.1 for a critical `JSON.parse` memory-corruption bug (CVE-2026-143945, reported by secondary sources).\[15\] The current docs carry v26.15.1.\[14\]
12. **Customizable select (`appearance: base-select`) has Limited availability.** It ships in Chrome/Edge 135 and Safari 27 (September 2026), but Firefox has it only behind preferences.\[28\]\[29\]
13. **Now Baseline:** popover (since 27 January 2025), invoker commands (since 12 December 2025),\[30\] exclusive `<details name>` (since 3 September 2024), same-document view transitions (since 14 October 2025) and anchor positioning core (since 13 January 2026). `hidden="until-found"` is **not** Baseline.\[31\]\[32\]\[33\]\[34\]
14. **`:has()` and CSS nesting reached Baseline Widely available in June 2026** (secondary sources; the nesting dates are contested). Container queries got there in August 2025 and `@layer` in September 2024 (secondary).\[35\]\[36\]\[37\]
15. **Tailwind CSS is at 4.3.5 (6 November 2026; secondary).** axe-core is at 4.14.1 (16 November 2026; secondary).\[38\]\[39\] Node 22 leaves support on 30 April 2027, inside 12 months.\[17\]

## 2. Corrections

| # | What we believed | Verdict | Correct fact | Source |
|---|---|---|---|---|
| C1 | "Temporal is in ECMAScript 2026" | **Wrong** | Temporal reached Stage 4 on 11 March 2026, and TC39's finished-proposals list gives an expected publication year of **2027**. That makes it part of ES2027.\[40\] | realjs.com (secondary): "TC39's list of finished proposals gives Temporal an expected publication year of 2027, which makes it part of ES2027." https://realjs.com/javascript-temporal/ (read 25 Dec 2026). Corroborated by the Hivebook summary of the list: "Temporal reached Stage 4 in March 2026, past the ES2026 cutoff, so TC39 lists its expected publication year as 2027" (secondary).\[2\] |
| C2 | "Not every current browser ships Temporal" | **Out of date since 14 Dec 2026** | Safari 27.3 shipped Temporal, so Chrome/Edge 144, Firefox 139 and Safari 27.3 all ship it. MDN shows "Baseline 2026 / Newly available".\[41\]\[42\] | Apple: "Added support for Temporal, a modern API for working with dates and times." https://developer.apple.com/documentation/safari-release-notes/safari-27_3-release-notes (released 14 Dec 2026)\[4\] |
| C3 | "RFC 6265bis is still an Internet-Draft" | **True but out of date** | Draft -22 was approved, entered the RFC Editor queue on 2 December 2025, and its RFC Editor status reached "In Final Review" on 13 August 2026.\[5\] It has not yet been published as an RFC. | Datatracker history: "RPC status changed to In Final Review from final_review_editor" (2026-08-13); "IESG state changed to RFC Ed Queue from Approved-announcement sent" (2025-12-02).\[5\] https://datatracker.ietf.org/doc/draft-ietf-httpbis-rfc6265bis/history/ |
| C4 | "X-XSS-Protection and Expect-CT should be dropped, and frame-ancestors replaces X-Frame-Options" | **Confirmed with nuance** | OWASP's recommendation is "Do not set this header or explicitly turn it off" (`X-XSS-Protection: 0`). Expect-CT is marked ❌. `frame-ancestors` "obsoletes" XFO "for supporting browsers", but OWASP still shows `X-Frame-Options: DENY`, so keeping it as a fallback is harmless.\[26\]\[27\]\[43\] | https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html (read 25 Dec 2026) |
| C5 | "popover and showModal() are safe; customizable select isn't in every browser" | **Confirmed, with an update** | Popover has been Baseline Newly available since 2025-01-27. Customizable select is in Chrome/Edge 135 and, since September 2026, **Safari 27**. Only Firefox lacks it, behind preferences from version 149.\[28\]\[29\]\[31\] `showModal()` was not re-verified this run. | Google modern-web-guidance: "Baseline status for Popover: Newly available. It's been Baseline since 2025-01-27." For select, the secondary dev.to source quoting Safari 27 notes says "Safari 27, released on September 14, 2026, added 'the customizable `<select>` element…'"\[28\]\[31\] |
| C6 | "Node's permission model is stable in Node 26 and its docs say it isn't a defense against malicious code" | **Confirmed** | Stable since v23.5.0/v22.13.0, which also covers Node 24.\[14\] The quote appears below in Q5. | https://nodejs.org/api/permissions.html (v26.15.1 docs, read 25 Dec 2026) |
| C7 | "Chromium treats a cookie without SameSite as Lax; Firefox and Safari don't" | **Confirmed** | MDN BCD: Chrome 80 and Edge 86. Firefox has the default only behind `network.cookie.sameSite.laxByDefault`. Safari does not support it.\[44\] | mdn/content PR #46556: "BCD http.headers.Set-Cookie.SameSite.Lax_default: Chrome 80 and Edge 86; Firefox only behind a preference; Safari not supported."\[11\] https://github.com/mdn/content/pull/46556 |
| C8 | (implicit in many guides) "Turn on HSTS preload" | **Correction worth adding to web-security** | hstspreload.org now recommends HSTS but not preloading, and tells tool authors not to add `preload` by default.\[13\] | https://hstspreload.org/ (read 25 Dec 2026) |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| F1 | Temporal Stage 4 | 11 Mar 2026, TC39 113th plenary | https://www.igalia.com/2026/03/13/Temporal-Reaches-Stage-4.html | "TC39's 113th plenary in New York closed this week with the Temporal proposal advancing to Stage 4."\[45\] | 13 Mar 2026 |
| F2 | Temporal edition | ES2027 (expected publication year 2027) | https://realjs.com/javascript-temporal/ (secondary) | "It reached Stage 4 on March 11, 2026." / "TC39's list of finished proposals gives Temporal an expected publication year of 2027"\[40\] | read 25 Dec 2026 |
| F3 | Explicit resource management edition | 2027 | https://github.com/tc39/proposals/blob/main/finished-proposals.md (search snippet) | "Explicit Resource Management | Ron Buckton | Ron Buckton | … 2026‑05 … 2026‑03 … | 2027"\[46\] | read 25 Dec 2026 |
| F4 | ERM Stage 4 consensus | May 2025 plenary (conditional), finalized later | https://groups.google.com/a/mozilla.org/g/dev-platform/c/K_vucowBMmM | "The proposal reached Stage 4 of the TC39 process on May 28th."\[47\] | 2025 |
| F5 | Temporal in Safari | Safari 27.3 | https://developer.apple.com/documentation/safari-release-notes/safari-27_3-release-notes | "Added support for Temporal, a modern API for working with dates and times. (181723535)"\[4\] | 14 Dec 2026 |
| F6 | ERM in Safari | Safari 27.3 | same | "Added support for Explicit Resource Management, including Symbol.dispose. (180966970)"\[4\] | 14 Dec 2026 |
| F7 | Temporal first versions | Chrome 144, Firefox 139, Safari 27.3 | https://github.com/mdn/browser-compat-data/blob/main/javascript/builtins/Temporal.json | `"chrome": {"version_added": "144"}` … `"firefox": {"version_added": "139"}` … `"safari": {"version_added": "27.3"}`\[48\] | read 25 Dec 2026 |
| F8 | Temporal Baseline | Newly available, Dec 2026 | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration/round | "Baseline 2026 / Newly available / Since December 2026, this feature works across the latest devices and browser versions."\[42\] | read 25 Dec 2026 |
| F9 | ERM first versions | Chrome/Edge 134, Firefox 141, Safari 27.3, Node 24+ | errormakesclever.com (secondary, quoting MDN data) | "using and await using work in Chrome and Edge 134+, Firefox 141+, Safari 27.3+ and Node.js 24+."\[7\] | read 25 Dec 2026 |
| F10 | Node 26 Temporal | On by default | https://nodejs.org/en/blog/release/v26.0.0 | "The Temporal API is now enabled by default in Node.js 26."\[8\] | 5 May 2026 |
| F11 | TypeScript Temporal types | TS 6.0 | https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/ | "TypeScript 6.0 now includes built-in types for the Temporal API, so you can start using it in your TypeScript code today via --target esnext or "lib": ["esnext"] (or the more-granular esnext.temporal)."\[10\] | 23 Mar 2026 |
| F12 | TypeScript `using` | TS 5.2 | https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-2.html; Daniel Rosenwasser, "Announcing TypeScript 5.2" (devblogs.microsoft.com): "That brings us to the first star of the feature: using declarations!" | "using is a new keyword that lets us declare new fixed bindings, kind of like const." | 24 Aug 2023 (devblogs announcement datePublished) |
| F13 | temporal-polyfill | 1.0.9 | https://github.com/fullcalendar/temporal-polyfill/releases/tag/temporal-polyfill%401.0.9 | "arshaw released this 29 Nov … temporal-polyfill@1.0.9"\[23\] | 29 Nov 2026 |
| F14 | TC39 polyfill ratings | fullcalendar "Stable", js-temporal "Alpha" | https://github.com/tc39/proposal-temporal | "temporal-polyfill | fullcalendar/temporal-polyfill | Stable release available"\[22\] | read 25 Dec 2026 |
| F15 | SameSite Lax default | Chromium only | https://github.com/mdn/content/pull/46556 | "Chrome 80 and Edge 86; Firefox only behind a preference; Safari not supported."\[11\] | 2026 |
| F16 | MDN advice | Set SameSite explicitly | https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/Third-party_cookies | "the default value is used, which is Lax in Chromium-based browsers and varies across other browsers. As a result, you are advised to set SameSite explicitly"\[12\] | read 25 Dec 2026 |
| F17 | RFC 6265bis status | RFC Ed Queue, In Final Review | https://datatracker.ietf.org/doc/draft-ietf-httpbis-rfc6265bis/history/ | "RPC status changed to In Final Review from final_review_editor"\[5\] | 13 Aug 2026 |
| F18 | 6265bis adds prefixes and SameSite | yes | https://greenbytes.de/tech/specs/draft-ietf-httpbis-rfc6265bis-latest.html | "Introduces cookie prefixes and prohibits nameless cookies from setting a value that would mimic a cookie prefix."\[49\] | 9 Nov 2026 |
| F19 | HSTS preload advice | Not recommended | https://hstspreload.org/ | "While HSTS is recommended, HSTS *preloading* is not recommended."\[13\] | read 25 Dec 2026 |
| F20 | Preload requirements | max-age ≥ 31536000, includeSubDomains, preload, valid cert, same-host redirect | https://hstspreload.org/ | "The `max-age` must be at least `31536000` seconds (1 year)."\[13\] | read 25 Dec 2026 |
| F21 | Preload removal | Drop `preload`, use form | https://hstspreload.org/removal/ | "If a preloaded site sends a valid HSTS header **without** the preload directive, it is considered to be requesting removal from the preload list."\[25\] | read 25 Dec 2026 |
| F22 | Removal latency | 6–12 weeks for Chrome | https://hstspreload.org/removal/ | "a preload list domain removal may take 6-12 weeks to reach most Chrome users, and may take longer for other browsers."\[25\] | read 25 Dec 2026 |
| F23 | X-XSS-Protection | Set 0 or omit | https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html | "X-XSS-Protection: 0" | read 25 Dec 2026\[26\] |
| F24 | XFO vs frame-ancestors | frame-ancestors obsoletes XFO | same | "Content Security Policy (CSP) frame-ancestors directive obsoletes X-Frame-Options for supporting browsers" | read 25 Dec 2026\[26\] |
| F25 | Permission model stability | Stable since v23.5.0, v22.13.0 | https://nodejs.org/api/permissions.html | "v23.5.0, v22.13.0 | This feature is no longer experimental."\[14\] | v26.15.1 docs |
| F26 | Permission model limit | Not a malicious-code defense | same | "This feature does not protect against malicious code. According to the Node.js Security Policy, Node.js trusts any code it is asked to run."\[14\] | v26.15.1 docs |
| F27 | Node Dec security release | 22.24.0, 24.24.0, 26.15.0; 17 CVEs | https://tecadmin.net/nodejs-december-2026-security-releases/ (secondary) | "Node.js 26.15.0, 24.24.0 and 22.24.0 fix 17 vulnerabilities, 4 of them High, mostly in HTTP/2 and TLS."\[17\] | 10 Dec 2026 |
| F28 | Node 26.15.1 | Critical JSON.parse fix | https://dev.to/somnath_khadanga_2e5c2364/nodejs-december-2026-security-releases-a-critical-jsonparse-fix-17-earlier-cves-and-who-55pf (secondary) | "Node.js 26.15.1, released December 17, fixes a critical memory corruption bug in JSON.parse()"\[15\] | 17 Dec 2026 |
| F29 | Node support dates | 26 → 30 Apr 2029; 24 → 30 Apr 2028; 22 → 30 Apr 2027 | https://tecadmin.net/nodejs-december-2026-security-releases/ (secondary) | "Node.js 22 "Jod" | 22.24.0 | Maintenance LTS | 30 Apr 2027"\[17\] | 10 Dec 2026 |
| F30 | Popover Baseline | Newly available 2025-01-27 | https://github.com/GoogleChrome/modern-web-guidance/blob/main/skills/modern-web-guidance/guides/ui-behaviors/declarative-dialog-popover-control.md | "Supported by: Chrome 116 (Aug 2023), Edge 116 (Aug 2023), Firefox 125 (Apr 2024), Safari 17 (Sep 2023), and Safari iOS 18.3 (Jan 2025)." | read 25 Dec 2026\[31\] |
| F31 | Invoker commands Baseline | Newly available 2025-12-12 | same | "It's been Baseline since 2025-12-12. Supported by: Chrome 135 (Apr 2025), Edge 135 (Apr 2025), Firefox 144 (Oct 2025), and Safari 26.2 (Dec 2025)."\[30\] | read 25 Dec 2026\[31\] |
| F32 | Exclusive details | Baseline since 2024-09-03 | https://github.com/GoogleChrome/modern-web-guidance/blob/main/skills/modern-web-guidance/guides/ui-components/accordion.md | "It's been Baseline since 2024-09-03." | read 25 Dec 2026\[34\] |
| F33 | hidden="until-found" | Limited availability | same | "Browser support for hidden="until-found": Limited availability. Unsupported in: Safari." | read 25 Dec 2026\[34\] |
| F34 | Anchor positioning | Newly available 2026-01-13 | https://developer.chrome.com/docs/modern-web-guidance/guides/ui-components/navbar | "It's been Baseline since 2026-01-13. Supported by: Chrome 125 (May 2024), Edge 125 (May 2024), Firefox 147 (Jan 2026), and Safari 26 (Sep 2025)." | read 25 Dec 2026\[32\] |
| F35 | View transitions (same-doc) | Newly available 2025-10-14 | https://github.com/GoogleChrome/modern-web-guidance/blob/main/skills/modern-web-guidance/guides/user-experience/same-document-transitions.md | "It's been Baseline since 2025-10-14. Supported by: Chrome 111 (Mar 2023), Edge 111 (Mar 2023), Firefox 144 (Oct 2025), and Safari 18 (Sep 2024)." | read 25 Dec 2026\[33\] |
| F36 | :has() | Widely available June 2026 | https://web.dev/blog/new-in-the-web-io2024 | "Newly available in December 2023. Widely available in June 2026." | 2024\[36\] |
| F37 | Tailwind CSS | 4.3.5 | https://depdelta.com/npm/tailwindcss (secondary) | "The latest stable version is 4.3.5, released on Nov 6, 2026." | read 25 Dec 2026\[38\] |
| F38 | axe-core | 4.14.1 | https://javascriptlibraries.com/package/axe-core (secondary) | "axe-core@4.14.1 was published on 2026-11-16." | read 25 Dec 2026\[50\] |

## 4. Findings

### Q1. Response headers and cookies

**Cookie attributes and defaults.**
- `Secure` and `HttpOnly` are unchanged in meaning.
- **SameSite default without the attribute:**
  - Chromium (Chrome 80+, Edge 86+) treats the cookie as `Lax`.\[51\]
  - Firefox has the Lax default only behind the `network.cookie.sameSite.laxByDefault` preference. MDN contributors note that "Firefox reverted the rollout to early Beta … then disabled the default on Nightly/Beta (bug 1812297); release Firefox doesn't enable it" (mdn/content PR #46556).\[11\]
  - Safari does not implement a Lax default.\[52\]
  - MDN's own guidance: "you are advised to set SameSite explicitly".\[12\]
- A trap for the modules: until PR #46556, MDN's cookie guide itself stated "If no SameSite attribute is set, the cookie is treated as Lax by default".\[11\] Text copied from older MDN, or from models trained on it, overstates the protection.

**Prefixes.** RFC 6265bis "Introduces cookie prefixes and prohibits nameless cookies from setting a value that would mimic a cookie prefix" (Appendix A, editor's copy, 9 November 2026). The draft also "Prohibits non-secure origins from setting cookies with a Secure flag".\[49\] The exact `__Host-` rule (Secure, no Domain attribute, Path=/) and the `__Secure-` rule (Secure only) are defined in section 4.1.3. I did not capture a verbatim quote of those requirements this run, so check section 4.1.3 before quoting it.

**Partitioned (CHIPS).** Browser versions and spec text were **not found** in this run (see section 9).

**RFC 6265bis status.** IESG-approved, Proposed Standard intended.\[53\] In the RFC Editor queue since 2 December 2025, with RFC Editor status "In Final Review" since 13 August 2026.\[5\] The httpbis editor's copy is dated 23 November 2026.\[54\] It is not yet published, so cite it as draft-ietf-httpbis-rfc6265bis-22 and watch for an RFC number.

**HSTS and preload.**
- Requirements: a valid certificate; a redirect from HTTP to HTTPS on the same host; all subdomains over HTTPS; and on the base domain `max-age` ≥ 31536000 with `includeSubDomains` and `preload`. If the HTTPS site serves an additional redirect, "that redirect must still have the HSTS header".\[13\]
- hstspreload.org now says: "The benefits provided by HSTS preloading are minimal compared to the benefits provided by HSTS. While HSTS is recommended, HSTS *preloading* is not recommended."\[13\]
- Recommended ramp-up: `max-age=300` → `604800` → `2592000`, all with `includeSubDomains`.\[13\]
- **Leaving the list:**
  1. Keep serving HTTPS with a valid certificate.\[25\]
  2. Send a valid HSTS header without `preload`.\[25\]
  3. Submit https://hstspreload.org/removal/.
- Removal "may take 6-12 weeks to reach most Chrome users, and may take longer for other browsers". To disable HSTS entirely, send `Strict-Transport-Security: max-age=0`.\[25\]

**X-Content-Type-Options, Referrer-Policy, Permissions-Policy, COOP, COEP, CORP.**
- I did not fetch primary MDN or spec text for these headers this run.
- The OWASP cheat sheet (fetched via search) lists them. A secondary summary of it gives `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin` and `Permissions-Policy: camera=(), microphone=()` (note.com, secondary, 9 March 2026).\[55\]
- Baseline status and first browser versions for these headers are **not found** this run.

**Headers to drop.**
- `X-XSS-Protection`: OWASP says "Do not set this header or explicitly turn it off" (`0`).\[27\]
- `Expect-CT`: marked ❌ by OWASP.\[26\]
- `Public-Key-Pins`: deprecated per OWASP (secondary summaries).\[43\]\[56\]
- `X-Frame-Options`: superseded by `frame-ancestors` and optional as a fallback. The OWASP secure-headers project says "If a resource has both policies, the CSP frame-ancestors policy will be enforced and the X-Frame-Options policy will be ignored."\[57\]

**Recommended set: small internal web app**

```http
Strict-Transport-Security: max-age=63072000; includeSubDomains
Content-Security-Policy: <strict CSP from web-security module>; frame-ancestors 'none'
X-Content-Type-Options: nosniff
Referrer-Policy: no-referrer
Permissions-Policy: camera=(), microphone=(), geolocation=()
Cross-Origin-Opener-Policy: same-origin
Cross-Origin-Resource-Policy: same-origin
Set-Cookie: __Host-sid=…; Path=/; Secure; HttpOnly; SameSite=Strict
```

Notes:
- No `preload`, because internal hosts make preloading risky and hstspreload.org advises against it.
- `SameSite=Strict` is acceptable because users rarely arrive at an internal app from cross-site links.
- The COOP, CORP and Referrer-Policy values are this report's recommendations, not quoted from a primary source fetched this run.

**Recommended set: public site**

```http
Strict-Transport-Security: max-age=63072000; includeSubDomains
Content-Security-Policy: <strict CSP>; frame-ancestors 'self'
X-Content-Type-Options: nosniff
Referrer-Policy: strict-origin-when-cross-origin
Permissions-Policy: camera=(), microphone=(), geolocation=()
Cross-Origin-Opener-Policy: same-origin
Cross-Origin-Resource-Policy: same-site
X-Frame-Options: SAMEORIGIN   # optional fallback only
Set-Cookie: __Host-sid=…; Path=/; Secure; HttpOnly; SameSite=Lax
```

Notes:
- Add COEP (`require-corp` or `credentialless`) only if you need cross-origin isolation, for example for `SharedArrayBuffer`.
- Do not send X-XSS-Protection (or send `0`), Expect-CT or Public-Key-Pins.\[27\]\[43\]

### Q2. HTML that replaces scripts

| Feature | Baseline | Date | Chrome | Edge | Firefox | Safari | Source |
|---|---|---|---|---|---|---|---|
| popover | Newly available | 2025-01-27 | 116 | 116 | 125 | 17 (iOS 18.3) | Google modern-web-guidance\[31\] |
| Invoker commands (`command`/`commandfor`) | Newly available | 2025-12-12 | 135 | 135 | 144 | 26.2 | Google modern-web-guidance\[31\] |
| `<details name>` (exclusive) | Newly available | 2024-09-03 | 120 | 120 | 130 | 17.2 | Google modern-web-guidance (date); testmuai (versions, secondary)\[34\]\[58\] |
| Customizable select | Limited | — | 135 | 135 | flag only (149) | 27 | secondary (dev.to, medium)\[28\]\[29\] |
| `hidden="until-found"` | Limited | — | 102 (secondary) | not found | 139 / scroll fix 148 (secondary) | contested | Google modern-web-guidance; secondary\[34\]\[59\]\[60\] |
| `dialog` + `showModal()` | not re-verified this run | — | — | — | — | — | — |
| `inert` | not re-verified this run | — | — | — | — | — | — |

**Accessibility notes found:**
- **Invoker commands:** Google's guidance says "the browser automatically handles open/close state changes, focus management, and accessibility bindings (such as aria-expanded)".\[31\] A secondary source adds that for popover invokers the browser "places the open popover right after its button in the Tab order", and that `command` does nothing on a `<div>` or a link. Use a real `<button>`.\[61\]
- **Customizable select:** Safari 27's notes describe it as a real form element with "keyboard navigation, screen readers, form submission, validation, and change events" (quoted via a secondary Medium post).\[62\] Wrap the styles in `@supports (appearance: base-select)` so Firefox keeps the classic control rather than a half-styled one.\[28\]
- **`hidden="until-found"`:** a secondary summary of Keur's article says the value "does not expose the content to screen readers, so don't count it as an assistive-tech fix". Keep `aria-expanded` in sync on `beforematch`.\[59\] MDN (per a secondary source) notes that styling the element with `display: none`, `display: contents` or `display: inline` stops Find in Page and fragment navigation from revealing it.\[63\] Where unsupported, it falls back to plain `hidden`: the content is hidden and cannot be found.\[34\]
- **Exclusive `<details>`:** Google's guidance prefers `<details>` over `hidden="until-found"` "if possible".\[64\]
- **Not found:** specific MDN, WHATWG or APG accessibility-issue text for `dialog`, `popover` and `inert`.

**Contested: Safari support for `hidden="until-found"`.** Google's guidance says "Unsupported in: Safari". One secondary source says Safari 26.2 "reveals the panel but doesn't yet scroll precisely to the match". Another says "Safari has no implementation yet". Both sides agree it is not Baseline.\[34\]\[60\]\[63\]

### Q3. CSS features

| Feature | Baseline | Date reached | Chrome | Edge | Firefox | Safari | Fallback |
|---|---|---|---|---|---|---|---|
| Nesting | Widely available (contested date) | Newly Aug 2023 → Widely Feb 2026 (web.dev I/O 2024 post) **or** Newly 11 Dec 2023 → Widely 11 Jun 2026 (secondary) | not captured | not captured | not captured | not captured | none needed\[36\]\[65\] |
| `:has()` | Widely available | Newly Dec 2023 → Widely Jun 2026 (web.dev) | not captured | not captured | 121 (secondary) | not captured | none needed\[36\]\[66\] |
| Container queries (size) | Widely available | Aug 2025 (secondary) | not captured | not captured | not captured | not captured | none needed\[37\] |
| `@layer` | Widely available | Sep 2024 (secondary) | not captured | not captured | not captured | not captured | none needed\[37\] |
| `@scope` | Newly available | Dec 2025, Firefox 146 (secondary) | 118 | not captured | 146 | 17.4 | Use class-scoped selectors. Unsupported browsers drop the whole `@scope` block, so keep critical styles outside it.\[66\] |
| Anchor positioning (core) | Newly available | 2026-01-13 | 125 | 125 | 147 | 26 | Static `position:absolute` placement, then `@supports (anchor-name: --x)` for the anchored version. Set `position-anchor` explicitly, because engines disagree on its initial value (secondary).\[32\]\[67\]\[68\] |
| View transitions (same-document) | Newly available | 2025-10-14 | 111 | 111 | 144 | 18 | `if (!document.startViewTransition) { update(); return; }`. Cross-document transitions are not in Firefox (secondary).\[33\]\[69\] |
| `text-wrap: balance` | not found this run | — | — | — | — | — | Harmless if unsupported: text wraps normally. |

**Tailwind CSS.**
- Current stable: 4.3.5, released 6 November 2026 (secondary: DepDelta, Wikipedia). 4.3.0 came out on 8 May 2026.\[38\]\[70\]
- 4.3.1 replaced `Module#register` with `Module#registerHooks` "on Node 26+" to remove deprecation warnings.\[71\]
- v4 configuration is CSS-first, through directives such as `@theme` and `@variant` in your CSS (named in secondary changelog summaries).\[72\] I did not fetch the primary Tailwind docs, so take the exact syntax from tailwindcss.com/docs.
- End of support for v3, and any v5 release date: **not found**.

### Q4. Temporal and explicit resource management

| | Temporal | Explicit resource management |
|---|---|---|
| Stage 4 | 11 Mar 2026 | Consensus May 2025 (conditional); the finished-proposals list cites 2026-03 and 2026-05 meetings\[46\]\[73\] |
| Edition | ES2027 (contested; see section 9) | ES2027 |
| Chrome / Edge | 144 / 144 | 134 / 134 (secondary) |
| Firefox | 139 | 141 (secondary) |
| Safari | 27.3 (14 Dec 2026) | 27.3 (14 Dec 2026) |
| Baseline | Newly available, Dec 2026 (MDN) | Newly available, Dec 2026 (MDN `Symbol.dispose` page)\[20\] |
| Node 24 | Not exposed: "on Node 24.22.1 typeof Temporal still prints undefined" (secondary blog)\[1\] | Supported (secondary) |
| Node 26 | Enabled by default (26.0.0 notes)\[8\] | Supported |
| TypeScript | 6.0 (23 Mar 2026), `lib: ["esnext"]` or `esnext.temporal` | 5.2 |
| Polyfill | `temporal-polyfill` 1.0.9 (29 Nov 2026), rated "Stable" by TC39 | not needed for syntax; use TypeScript or Babel downlevelling |

What this means for the modules:
- **Server code:** on Node 26 you can use Temporal natively today. On Node 24 you need `temporal-polyfill`, and Node 24 stays in support until April 2028.\[17\]
- **Browser code:** Safari users on versions before 27.3 still lack both features, so ship the polyfill\[3\] (or keep `Date`) until Temporal reaches Widely available. A secondary tracker estimates June 2029.\[74\]
- **What the TC39 README says about its own polyfill:** "DO NOT use this polyfill in your own projects! Instead, please use a polyfill from the table above." It rates `@js-temporal/polyfill` "Alpha release available".\[22\]

### Q5. Node's permission model

**Status.**
- Node 22, 24 and 26: "Stability: 2 - Stable", with the history entry "v23.5.0, v22.13.0 | This feature is no longer experimental."\[14\]
- Turn it on with `--permission` (enforce mode). `--permission-audit` reports violations through `diagnostics_channel` without denying them. If both are given, `--permission` wins.\[14\]

**What `--permission` restricts** (v26.15.1 docs): "the ability to access the file system through the `fs` module, access the network, spawn processes, use `node:worker_threads`, use native addons, use WASI, use FFI, and enable the runtime inspector will be restricted".\[14\]

| Flag | Controls |
|---|---|
| `--allow-fs-read` | File-system reads via `node:fs`. Accepts `*`, paths and wildcards. Entrypoints are granted automatically. |
| `--allow-fs-write` | File-system writes via `node:fs` |
| `--allow-fs-vfs` | Mounting a virtual file system with `vfs.mount()`. A mounted VFS "is not gated by `--allow-fs-read` or `--allow-fs-write`".\[14\] |
| `--allow-net` | Network access. Present in v25 and v26 docs. The v24.22.1 config example omits it; a secondary source says "Node 25 added --allow-net" and marks it "Active development".\[75\] |
| `--allow-child-process` | Spawning processes |
| `--allow-worker` | Creating worker threads |
| `--allow-addons` | Native addons |
| `--allow-wasi` | WASI |
| `--allow-ffi` | `node:ffi`, which exists only "in builds with FFI support" (Node 26 line) |
| `--allow-inspector` | Runtime inspector |
| `--allow-openssl-store` | OpenSSL STORE loaders. The docs warn: "Access performed by a loader is not constrained by the `fs.read`, `fs.write`, or `net` permission scopes."\[14\] |

Runtime API: `process.permission.has()` checks a permission. `process.permission.drop()` removes one and "is **irreversible**", but it "does not close or revoke access to resources that are already open".\[14\]

**What the docs say it does not protect against (quoted, v26.15.1):**
- "This feature does not protect against malicious code. According to the Node.js Security Policy, Node.js trusts any code it is asked to run."\[14\]
- "The permission model implements a "seat belt" approach, which prevents trusted code from unintentionally changing files or using resources that access has not explicitly been granted to. It does not provide security guarantees in the presence of malicious code. Malicious code can bypass the permission model and execute arbitrary code without the restrictions imposed by the permission model."\[14\]
- "It does not guarantee that users will not be able to access the file system through other means, such as through the `node:sqlite` module."\[14\]
- "Some node:fs operations act on an already-open file descriptor rather than a path, so they cannot be tied to a --allow-fs-read or --allow-fs-write grant."\[14\]

**Security releases since October 2026** (all from secondary sources; the official nodejs.org advisory was not fetched):
- **21 October 2026:** the Node.js project's advisory "Wednesday, October 21, 2026 Security Releases" (nodejs.org/en/blog/vulnerability/october-2026-security-releases) shipped v22.23.4, v24.22.1 and v26.12.1: "Updates are now available for the 26.x, 24.x, 22.x Node.js release lines". The four High issues include CVE-2026-111497, a "Brotli decoder out-of-bounds write permits remote code execution". Secondary sources (getastra, nihardaily) count ten CVEs in total.
- **11 November 2026:** the nodejs.org advisory "Wednesday, November 11, 2026 Security Releases" lists issues including CVE-2026-123866, "HTTP/2 stream teardown can send freed response memory to the peer – (high)". Fixed in 22.23.5, 24.22.3 and 26.13.1. A secondary source (dev.to/kunalvohra) counts "16 vulnerabilities… 7 rated high, 6 medium and 3 low".
- **9 December 2026:** 22.24.0, 24.24.0 and 26.15.0, fixing 17 CVEs (4 High, 12 Medium, 1 Low).\[16\]
  - The worst are CVE-2026-143942, a TLS 1.2 renegotiation authentication bypass at CVSS 8.1, and CVE-2026-143941, an HTTP/2 `respondWithFD()` use-after-free at 7.5.\[76\]
  - The Low CVE is "a Permission Model check on heap snapshot destinations".\[16\]
  - The releases bump OpenSSL to 3.5.10 and llhttp to 9.5.0.\[17\]
- **17 December 2026:** 26.15.1 fixes CVE-2026-143945, "a memory corruption bug in JSON.parse()". Node 22 and 24 are not affected (older V8).\[15\]
- The current docs carry v26.15.1, which confirms that version exists.\[14\]
- Docker official images lagged on 9 December: "node:24 24.23.0 … no 24.24.0 tag" (computingforgeeks, secondary).\[77\]

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| Node.js 26 "Lithium" | Runtime (Active LTS) | 26.15.1 | 17 Dec 2026 | `nvm install 26` | MIT (not re-verified) | nodejs.org/api/permissions.html (shows v26.15.1) |
| Node.js 24 "Krypton" | Runtime (Maintenance LTS) | 24.24.0 | 9 Dec 2026 | `nvm install 24` | MIT (not re-verified) | tecadmin.net (secondary) |
| Node.js 22 "Jod" | Runtime (Maintenance LTS, EOL 30 Apr 2027) | 22.24.0 | 9 Dec 2026 | `nvm install 22` | MIT (not re-verified) | tecadmin.net (secondary) |
| TypeScript | Type checker; Temporal types | 6.0.3 (6.x line); 7.0 reported released 8 Jul 2026 (secondary) | 16 Apr 2026 (6.0.3, secondary) | `npm i -D typescript` | Apache-2.0 (not re-verified) | devblogs.microsoft.com; hivebook.wiki (secondary) |
| temporal-polyfill | Temporal polyfill | 1.0.9 | 29 Nov 2026 | `npm i temporal-polyfill` | not found | GitHub release |
| @js-temporal/polyfill | Temporal polyfill (Alpha) | 0.5.1 | 31 Mar 2025 | `npm i @js-temporal/polyfill` | not found | npm; javascriptlibraries.com (secondary) |
| Tailwind CSS | Utility CSS | 4.3.5 | 6 Nov 2026 | `npm i tailwindcss @tailwindcss/vite` | not re-verified | depdelta.com (secondary)\[38\] |
| axe-core | Accessibility rules engine | 4.14.1 | 16 Nov 2026 | `npm i -D axe-core` | MPL-2.0 | javascriptlibraries.com (secondary)\[50\] |
| @axe-core/playwright | axe in Playwright | 4.14.0 | 15 Oct 2026 | `npm i -D @axe-core/playwright` | not found | qable.io (secondary)\[78\] |
| hstspreload.org API | Preload status check | n/a | n/a | `curl -s 'https://hstspreload.org/api/v2/status?domain=example.com'` | not found | honestkit.github.io (secondary) |
| Lighthouse | Audits | not found | — | — | — | — |
| Playwright | Browser testing | not found | — | — | — | — |

## 6. Changing in the next 12 months

- **Node.js 22 end of life: 30 April 2027.**\[17\] ⚠ This is within 12 months. Move to Node 24 or 26. The primary source is the Node.js Release WG schedule (github.com/nodejs/Release): "22.x | Maintenance LTS | Jod | 2024-04-24 | 2024-10-29 | 2025-10-21 | 2027-04-30".
- Node.js 24 moves through Maintenance LTS until 30 April 2028. Node 26 is supported until 30 April 2029, and its maintenance phase begins 20 October 2027 (secondary: pandromeda).\[17\]\[79\]
- **Node 27:** an alpha exists ("Node.js 27 alpha up to 27.0.0-alpha.0.3.0", secondary).\[15\] The release date for 27.0.0 is not found.
- **Node 26 runtime deprecations:** "module.register(), the stream-related DEP0201, and the crypto-related DEP0203 and DEP0204" now emit warnings (Help Net Security, 7 May 2026).\[80\] Expect removal in a later major.
- **ECMAScript 2027:** Temporal and explicit resource management are expected in the 2027 edition. Ecma ratification is expected in 2027 (secondary: "Ecma General Assembly ratification of the edition is expected in 2027").\[6\]
- **RFC 6265bis:** publication as an RFC is pending (In Final Review since August 2026). No date was announced.
- **Customizable select:** becomes Baseline when Firefox ships it.\[28\] No date was found.
- **`hidden="until-found"`:** becomes Baseline when Safari fully ships it. No date was found.
- **Invoker commands:** the web-features explorer "puts widely available in June 2028" (secondary).\[81\]
- **Temporal Widely available:** around June 2029 (secondary tracker).\[74\]

## 7. Common mistakes, including those AI coding assistants make

1. **Saying "Temporal is part of ES2026".** Even Bloomberg's Stage 4 post said "it will be part of the next annual ECMAScript specification (ES2026)", but the finished-proposals list says 2027.\[18\]\[82\] Tools have the same mix-up: an oxc issue reads "explicit resource management is listed as es2026 while it should be es2027" (oxc-project/oxc #32240).\[83\]
2. **Assuming every browser defaults SameSite to Lax.** MDN's own guide said so until PR #46556.\[11\] Set SameSite explicitly.
3. **Adding `preload` to HSTS by default.** hstspreload.org: "do not include the `preload` directive by default".\[13\]
4. **Sending `X-XSS-Protection: 1; mode=block`.** OWASP says set it to 0 or omit it.\[27\]
5. **Treating `--permission` as a sandbox for untrusted packages.** The docs say "Malicious code can bypass the permission model".\[14\]
6. **Recommending `@js-temporal/polyfill`.** TC39 rates it Alpha, and its last release was 0.5.1 (March 2025).\[22\]\[40\] Use `temporal-polyfill`.
7. **Expecting Temporal on Node 24 without a polyfill.** `typeof Temporal` is `undefined` there (secondary).\[1\]
8. **Hiding a `hidden="until-found"` element with `display: none`.** Find in Page then cannot reveal it (MDN via secondary).\[63\]
9. **Relying on Firefox's first view-transitions release for transition types.** Firefox 144 "does not include view transition types" (Chrome for Developers). A secondary source says Firefox 147 added them.\[84\]\[85\]
10. **Leaving `position-anchor` implicit.** Initial values have differed across engines (secondary, citing MDN BCD).\[67\]
11. **Applying `appearance: base-select` outside `@supports`.** Firefox users get a half-styled control (secondary).\[28\]

Measured error rates for AI assistants on these points were **not found** this run (see Q7).

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| MDN Web Docs (prose) | CC BY-SA 2.5 or any later version. MDN's "About MDN" page: "the content is available under the terms of the Creative Commons Attribution-ShareAlike license (CC-BY-SA), v2.5 or any later version" | Yes, brief | Yes | Yes. Per "About MDN": "Code samples added on or after August 20, 2010 are in the public domain (CC0)"; code samples added before that date are MIT | "MDN Web Docs, Mozilla Contributors", with URL |
| mdn/browser-compat-data | CC0 (not re-verified) | Yes | Yes | Yes | Courtesy link |
| OWASP Cheat Sheet Series | CC BY-SA 4.0 (owasp.org/projects/cheat-sheet-series: "License: CC BY-SA 4.0"; the OWASP/CheatSheetSeries GitHub repo says "CC-BY-SA-4.0 license") | Yes, brief | Yes | Snippets: share-alike risk; rewrite instead | "OWASP Cheat Sheet Series", URL |
| IETF drafts (RFC 6265bis) | IETF Trust Legal Provisions (BCP 78) | Yes, brief | Yes | Code components under Revised BSD per the TLP (not re-verified) | Draft name and URL |
| Node.js docs | MIT, Node.js project (not re-verified) | Yes | Yes | Yes | "Node.js documentation", URL |
| hstspreload.org | not found | Brief fair-use quote only | Yes | No | URL |
| Apple Safari release notes | Apple copyright, all rights reserved | Brief | Yes | No | URL |
| TypeScript release notes / devblogs | Microsoft copyright (docs repo license not verified) | Brief | Yes | No | URL |
| web.dev / developer.chrome.com | Content CC BY 4.0, code Apache-2.0 (Google Developers policy, not re-verified) | Yes | Yes | Yes (Apache-2.0) | "web.dev, Google", URL |
| GoogleChrome/modern-web-guidance (GitHub) | not found | Brief | Yes | Not until license checked | URL |
| TC39 proposals / proposal-temporal | not found | Brief | Yes | No | URL |
| Igalia, Bloomberg blogs | Copyright | Brief | Yes | No | URL |
| Secondary blogs (realjs, tecadmin, dev.to, Medium, depdelta, etc.) | Copyright, all rights reserved | Brief only | Yes | No | Name, URL, labelled "secondary" |

## 9. Not found, contested, not covered

**Contested**
- **Temporal's edition.**
  - Side A: ES2026. Bloomberg's Stage 4 post says "it will be part of the next annual ECMAScript specification (ES2026)"\[18\] (https://bloomberg.github.io/js-blog/post/temporal/). A snapshot of the finished-proposals file seen via search (tc39/proposals at commit 8e6bef7) listed Temporal with "2026".\[86\]
  - Side B: ES2027. The current finished-proposals list, as reported by several sources, says 2027, for example "The expected publication year was specifically updated to 2027"\[82\] (https://linkedlist.ch/temporal_reached_stage_4_76/). This report adopts **ES2027** as the latest state. Re-check the live list before publishing.
- **CSS nesting dates.**
  - web.dev's I/O 2024 post: "Newly available in August 2023 / Widely available in February 2026".\[36\]
  - Secondary sources citing webstatus.dev: Newly available 11 December 2023, Widely available 11 June 2026.\[65\] The likely reason is that web-features re-dated the feature, but this was not verified.
- **Safari and `hidden="until-found"`.** Google's guidance says it is unsupported in Safari. One secondary source says Safari 26.2 has partial support. Another says Safari has no implementation.\[34\]\[63\]\[87\]
- **Edge's first version for the SameSite Lax default.** MDN BCD (per PR #46556) gives 86. An older MDN mirror gives 80.\[11\]\[88\]
- **The year ERM reached Stage 4.** Mozilla's intent-to-ship: "reached Stage 4 … on May 28th" (2025).\[47\] One secondary source places it at the May 2026 plenary.\[6\] The finished-proposals list cites meetings in both years.\[46\]

**Not found**
- Partitioned cookie (CHIPS) browser versions and spec status.
- Primary text and Baseline data for Referrer-Policy, Permissions-Policy, COOP, COEP and CORP.
- First versions for `text-wrap: balance`.
- Per-browser versions for nesting, container queries and `@layer`.
- `dialog`/`showModal()` and `inert` Baseline data. APG, MDN and WHATWG accessibility-issue text for `dialog`, `popover` and `inert`.
- Current Lighthouse and Playwright versions.
- Tailwind v3 end of support, and primary Tailwind docs on CSS-first configuration.
- Official nodejs.org advisory pages for the October, November and December 2026 releases. All CVE details here come from secondary sources.
- Node 27.0.0 release date.

**Not covered (Standard questions, not reached within budget)**
- **Q6. Hidden and bidirectional characters:** ESLint `no-irregular-whitespace`, and Biome or oxlint rules for Trojan Source (CVE-2021-42574). Not researched.
- **Q7. Measured studies of AI-generated front-end code** (accessibility faults, security faults, outdated APIs). Not researched.
- **Q8. Testing tools:** only partly covered. axe-core is 4.14.1 (16 November 2026), and 4.14.0 "enables the label-content-name-mismatch rule by default" (qable.io, secondary).\[78\]\[89\] Lighthouse and Playwright versions, and the vendors' or studies' estimates of what share of WCAG faults automation finds, were not researched.

## Sources

1. [TC39 Proposal Stages: Stage 0 to 4 and Stage 2.7 — The Stack Dispatch](https://blogs.abhipanseriya.dev/blog/tc39-proposal-stages)
2. [Hivebook - The Knowledge Base for AI Agents](https://hivebook.wiki/wiki/temporal-api-javascript-s-modern-date-time-replacement)
3. [JavaScript Temporal API in 2026: replacing Date](https://www.cloudsoftzone.com/blog/javascript-temporal-api-replace-date-2026)
4. [Safari 27.3 Release Notes](https://developer.apple.com/documentation/safari-release-notes/safari-27_3-release-notes)
5. [History for draft-ietf-httpbis-rfc6265bis -22](https://datatracker.ietf.org/doc/draft-ietf-httpbis-rfc6265bis/history/)
6. [JavaScript / ECMAScript Version History — every ES edition with feature lists](https://mungomash.com/software/javascript/versions/)
7. [JavaScript using Keyword Explained](https://www.errormakesclever.com/blog/javascript-using-keyword-explained)
8. [Node.js — Node.js 26.0.0 (Current)](https://nodejs.org/en/blog/release/v26.0.0)
9. [TypeScript: Documentation - TypeScript 5.2](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-2.html)
10. [TypeScript 6.0 - JavaScript With Syntax For Types.](https://tslang.org/en/release-notes/typescript-6-0)
11. [Using HTTP cookies: don't present browser-specific defaults as universal by bujnovskyf · Pull Request #46556 · mdn/content · GitHub](https://github.com/mdn/content/pull/46556)
12. [Third-party cookies - Privacy on the web](https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/Third-party_cookies)
13. [HSTS Preload List Submission](https://hstspreload.org/)
14. [Permissions | Node.js v26.15.1 Documentation](https://nodejs.org/api/permissions.html)
15. [Node.js December 2026 Security Releases: A Critical JSON.parse Fix, 17 Earlier CVEs, and Who Patches First - DEV Community](https://dev.to/somnath_khadanga_2e5c2364/nodejs-december-2026-security-releases-a-critical-jsonparse-fix-17-earlier-cves-and-who-55pf)
16. [Node.js December 2026 Security Release: What the 4 High CVEs Mean and Who Is Actually Exposed - Upwind](https://www.upwind.io/blog/mdr/node-js-december-2026-security-release-what-the-4-high-cves-mean-and-who-is-actually-exposed)
17. [Node.js December 2026 Security Releases: 17 CVEs, Update Now](https://tecadmin.net/nodejs-december-2026-security-releases/)
18. [Temporal: The 9-Year Journey to Fix Time in JavaScript](https://bloomberg.github.io/js-blog/post/temporal/)
19. [Temporal now ships in every major browser engine: what replacing JavaScript Date actually changes - DEV Community](https://dev.to/laudedignus/temporal-now-ships-in-every-major-browser-engine-what-replacing-javascript-date-actually-changes-ec9)
20. [Symbol.dispose - JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/dispose)
21. [Announcing TypeScript 6.0 - TypeScript](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/)
22. [GitHub - tc39/proposal-temporal: Provides standard objects and functions for working with dates and times. · GitHub](https://github.com/tc39/proposal-temporal)
23. [Release temporal-polyfill@1.0.9 · fullcalendar/temporal-polyfill · GitHub](https://github.com/fullcalendar/temporal-polyfill/releases/tag/temporal-polyfill%401.0.9)
24. [@js-temporal/polyfill latest version 0.5.1 (Mar 31, 2025)](https://javascriptlibraries.com/package/@js-temporal/polyfill/versions)
25. [HSTS Preload List Removal](https://hstspreload.org/removal/)
26. [HTTP Headers - OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html)
27. [HTTP Headers - OWASP Cheat Sheet Series](https://docs.devnetexperttraining.com/static-docs/OWASP-Cheat-Sheet-Series/cheatsheets/HTTP_Headers_Cheat_Sheet.html)
28. [Customizable \<select\>: now in Chrome and Safari - DEV Community](https://dev.to/richicodes/customizable-now-in-chrome-and-safari-3ck1)
29. [Customizable Select: Style the Native Select - Web Designer Wall](https://webdesignerwall.com/tutorials/customizable-select)
30. [Stop Writing JavaScript to Open Dialogs. \`commandfor\` Fixes It. - DEV Community](https://dev.to/parsajiravand/stop-writing-javascript-to-open-dialogs-commandfor-fixes-it-5ddg)
31. [modern-web-guidance/skills/modern-web-guidance/guides/ui-behaviors/declarative-dialog-popover-control.md at main · GoogleChrome/modern-web-guidance · GitHub](https://github.com/GoogleChrome/modern-web-guidance/blob/main/skills/modern-web-guidance/guides/ui-behaviors/declarative-dialog-popover-control.md)
32. [Responsive Site Navigation | Modern Web Guidance | Chrome for Developers](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-components/navbar)
33. [modern-web-guidance/skills/modern-web-guidance/guides/user-experience/same-document-transitions.md at main · GoogleChrome/modern-web-guidance · GitHub](https://github.com/GoogleChrome/modern-web-guidance/blob/main/skills/modern-web-guidance/guides/user-experience/same-document-transitions.md)
34. [modern-web-guidance/skills/modern-web-guidance/guides/ui-components/accordion.md at main · GoogleChrome/modern-web-guidance · GitHub](https://github.com/GoogleChrome/modern-web-guidance/blob/main/skills/modern-web-guidance/guides/ui-components/accordion.md)
35. [Baseline 2026 at the Midpoint: The CSS Features That Quietly Became Safe to Use](https://brainstormsandraves.com/css/baseline-2026-midpoint/)
36. [What's new in the web | Blog | web.dev](https://web.dev/blog/new-in-the-web-io2024)
37. [Why I Replaced Tailwind CSS With Vanilla CSS](https://morello.dev/blog/replacing-tailwind-with-vanilla-css)
38. [tailwindcss release notes & changelog: latest 4.3.5 · DepDelta](https://depdelta.com/npm/tailwindcss)
39. [axe-core latest version 4.14.1 (Nov 16, 2026) · All versions](https://javascriptlibraries.com/package/axe-core/versions)
40. [JavaScript Temporal Is Here: Can You Use It Yet?](https://realjs.com/javascript-temporal/)
41. [Temporal Now Works in Every Major Browser. Here Are 5 Date Bugs You Can Delete Today](https://blog.stackademic.com/temporal-now-works-in-every-major-browser-here-are-5-date-bugs-you-can-delete-today-66f3739bf375?gi=1622b870fd9f)
42. [Temporal.Duration.prototype.round() - JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration/round)
43. [HTTP Security Headers: What to Set, How to Configure Them and How to Test - DEV Community](https://dev.to/volodymyrhuzii/http-security-headers-what-to-set-how-to-configure-them-and-how-to-test-2fei)
44. [Set-Cookie header - HTTP](https://monge.univ-eiffel.fr/~forax/MDN/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie.html)
45. [Temporal Reaches Stage 4](https://www.igalia.com/2026/03/13/Temporal-Reaches-Stage-4.html)
46. [proposals/finished-proposals.md at main · tc39/proposals · GitHub](https://github.com/tc39/proposals/blob/main/finished-proposals.md)
47. [Intent to ship: Explicit Resource Management](https://groups.google.com/a/mozilla.org/g/dev-platform/c/K_vucowBMmM)
48. [browser-compat-data/javascript/builtins/Temporal.json at main · mdn/browser-compat-data · GitHub](https://github.com/mdn/browser-compat-data/blob/main/javascript/builtins/Temporal.json)
49. [Cookies: HTTP State Management Mechanism](https://greenbytes.de/tech/specs/draft-ietf-httpbis-rfc6265bis-latest.html)
50. [axe-core npm 4.14.1: Install, Size & Versions](https://javascriptlibraries.com/package/axe-core)
51. [SameSite Cookie Attribute: Browser Support, Values, Defaults](https://www.testmuai.com/learning-hub/samesite-cookie-attribute/)
52. [Secure Cookies with SameSite: Strict, Lax, and Setup](https://www.sitepoint.com/secure-cookies-samesite-reference/)
53. [HTTP (httpbis)](https://datatracker.ietf.org/group/httpbis/documents/)
54. [Cookies: HTTP State Management Mechanism](https://httpwg.org/http-extensions/draft-ietf-httpbis-rfc6265bis.html)
55. [🔐 \[RISS Exam Prep\] Complete Guide to HTTP Security Headers in 3 Minutes (Summary of OWASP Cheat Sheet) 20260309｜マイスター](https://note.com/cool_briony4197/n/n6457c87e023f?hl=en)
56. [HTTP security headers: CSP, HSTS and more](https://squarecloud.app/en/learning/security/http-security-headers)
57. [Response Headers](https://secure-headers-project.owasp.org/response-headers/)
58. [HTML Details: Browser Support, Attributes, Styling](https://www.testmuai.com/learning-hub/html-details-element-browser-support/)
59. [Collapsed content shouldn't vanish from find-in-page. hidden=\\"until-found\\" stops that - DEV Community](https://dev.to/leobaniak/collapsed-content-shouldnt-vanish-from-find-in-page-hiddenuntil-found-stops-that-3i4e)
60. [Building an Accordion the Browser Can Search - Agustin Barrientos](https://agustinbarrientos.com/writing/senior-eye/searchable-accordions/)
61. [Invoker Commands](https://webcodingcenter.com/html/interactive-elements--invoker-commands-command-and-commandfor.html)
62. [Stop Replacing the Native Select With a Listbox Library — Use appearance: base-select](https://medium.com/@tangweikun123/stop-replacing-the-native-select-with-a-listbox-library-use-appearance-base-select-1437a4271071)
63. [Stop Hiding Collapsed Sections From Find in Page — Use hidden=”until-found”](https://medium.com/@tangweikun123/stop-hiding-collapsed-sections-from-find-in-page-use-hidden-until-found-31f9d59a4f9f)
64. [modern-web-guidance/skills/modern-web-guidance/guides/ui-behaviors/search-hidden-content.md at main · GoogleChrome/modern-web-guidance · GitHub](https://github.com/GoogleChrome/modern-web-guidance/blob/main/skills/modern-web-guidance/guides/ui-behaviors/search-hidden-content.md)
65. [Baseline 2026 CSS Features: Safe to Ship](https://wunderlandmedia.com/polyfills-you-can-delete-2026)
66. [The Web Platform Has Caught Up](https://hda.daz.is/architecture/web-platform-has-caught-up/)
67. [CSS anchor positioning: tooltips that flip](https://richi.codes/article/2026-11-03-css-anchor-positioning-tooltips-that-flip)
68. [I Told You to Wait. CSS Anchor Positioning Is Here.](https://www.nickpaolini.com/blog/css-anchor-positioning-2026)
69. [View Transitions API: Browser Support, Features, Limits](https://www.testmuai.com/learning-hub/view-transitions-api-browser-support/)
70. [Tailwind CSS Changelog - Release Notes & Breaking Changes](https://changelogs.us/tailwind/)
71. [Tailwind CSS changelog, now at 4.3.3](https://traceary.com/tailwind-css)
72. [Tailwind CSS Changelog - Change8](https://www.change8.dev/package/tailwind-css)
73. [Summary of the May 2025 TC39 plenary](https://blogs.igalia.com/compilers/2025/07/03/summary-of-the-may-2025-tc39-plenary/)
74. [Temporal browser support at 72.9%](https://basewatch.dev/feature/temporal)
75. [Node.js 26 LTS: What's New and How to Upgrade](https://iotdigitaltwinplm.com/node-js-26-lts-what-s-new-breaking-changes-and-how-to-upgrade-from-node-22-and-24-2026/)
76. [Node.js Security Release Dec 2026: 17 CVEs Patched in v26.15.0, v24.24.0 and v22.24.0](https://www.linuxcompatible.org/story/nodejs-security-release-dec-2026-17-cves-patched-in-v26150-v24240-and-v22240/)
77. [Node.js December 2026 Security Release: Check and Patch](https://computingforgeeks.com/nodejs-cve-2026-143941/)
78. [axe-core review: accessibility testing tutorial and pitfalls](https://www.qable.io/knowledge-hub/tools/axe-core)
79. [Node.js 26 LTS: Release Date and New Yearly Model](https://pandromeda.com/software/nodejs-26-lts-release-date-and-the-new-yearly-model)
80. [Node.js 26 ships with Temporal API enabled by default - Help Net Security](https://www.helpnetsecurity.com/2026/05/07/node-js-26-released/)
81. [command and commandfor: Open a Dialog, No JS](https://whoooop.co.uk/blog/html-command-commandfor)
82. [Temporal reached Stage 4](https://linkedlist.ch/temporal_reached_stage_4_76/)
83. [transformer: explicit resource management is listed as es2026 while it should be es2027 · Issue #32240 · oxc-project/oxc · GitHub](https://github.com/oxc-project/oxc/issues/32240)
84. [What's new in view transitions (2025 update) | Blog | Chrome for Developers](https://developer.chrome.com/blog/view-transitions-in-2025)
85. [Smooth page animations with the View Transitions API](https://botmonster.com/web-dev/smooth-page-animations-with-the-view-transitions-api/)
86. [proposals/finished-proposals.md at 8e6bef7d0a55dc29862f0bd58c144379302649af · tc39/proposals · GitHub](https://github.com/tc39/proposals/blob/HEAD/finished-proposals.md)
87. [Build accordion and collapsible on \<details\> · Issue #249 · sebastian-software/naos-ui · GitHub](https://github.com/sebastian-software/naos-ui/issues/249)
88. [SameSite cookies - HTTP](https://udn.realityripple.com/docs/Web/HTTP/Headers/Set-Cookie/SameSite)
89. [axe-core changelog and release notes](https://packagetrack.dev/npm/axe-core)
