# Verification: R04b secure coding follow-up (2026-12-24)

The owner ran prompt version 2 on claude.ai and attached the report on 2026-12-24. The claims that
reached `secure-coding`, `sign-in-and-recovery`, `outbound-requests` or `cryptography` were checked
at their sources the same day, and each has a fact row in its module. The report below is unedited.

| Claim | Status | Checked against (2026-12-24) |
|---|---|---|
| WebAuthn Level 3 is a W3C Recommendation of 25 August 2026 | verified at the primary, which the report couldn't open | w3.org |
| SP 800-63B-4: 100 consecutive failures per authenticator, synced passkeys not at AAL3, no email codes, SMS restricted | verified at the primary | NIST's pages |
| An issued recovery code by email lasts 24 hours: "final value not confirmed" | found in the final text | NIST SP 800-63B-4 |
| OWASP on MFA, forgotten passwords and recovery after compromise | verified | OWASP cheat sheets |
| OWASP on SSRF: allow-lists alone don't stop rebinding; turn redirects off | verified | OWASP cheat sheet |
| Redirect defaults in Requests, HTTPX, Node.js and .NET | verified, and tested here | Each project's documentation |
| "No documented connect-time hook" for Python | worked around: a tested example connects to the checked address | Python 3.13, run here |
| SusVibes: 57% work, 11.8% are secure | verified | arXiv 2512.03262 |
| CASE-Bench: a reminder adds 1.3 points, the project's own safeguards 5.5 | verified | arXiv 2611.06294 |
| IR 8547 final, 27 October 2026: every size deprecated after 2030, disallowed after 2035 | verified | NIST's PDF, read by hand |
| NIST's faster timeline: "Not confirmed on any NIST page" | contradicted: NIST's statement of 3 December 2026 promises it | nist.gov |
| Use P-256 and Ed25519 "meanwhile" | overtaken: NSA's December 2026 advisory lists both among what to look for, and browsers set 2027 dates for P-256 authorities | NSA's advisory, read in a republished copy; Chrome; Edge |
| RFC 10024, hybrid key exchange for TLS 1.3 | verified; the report couldn't | rfc-editor.org |
| Browsers and OpenSSL 3.5 offer X25519MLKEM768 | verified for OpenSSL; Windows has it off by default | OpenSSL; Microsoft Learn |
| FIPS 206 and 207 unpublished | unverifiable: their pages answer 404 | csrc.nist.gov |
| GCM's 2^32 limit and AES-GCM-SIV's nonces | verified | SP 800-38D, read by hand; RFC 8452 |
| Semgrep's rules aren't open source | verified | Semgrep's license page |
| Semgrep's current version, which sources disagreed on | 1.190.0, 2026-12-17 | PyPI |
| `webauthn` 3.1.0 and `@simplewebauthn/server` 14.2.1 | verified | PyPI; npm |
| .NET and Java libraries: "not found" | found: `Fido2` 4.3.3, Yubico 2.10.1, webauthn4j 0.32.1 | NuGet; Maven Central |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R04b · FORM: research-result v1
Save as: R04b-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R04b: Secure coding, what R04 didn't reach (research result, read 24 December 2026)

Bottom line: five of the six "What we believe" items hold, but two need material correction. The SP 800-63B-4 limit of 100 failed attempts applies per authenticator, not per account.\[1\] And the final NIST IR 8547 (27 October 2026) kept the 2030/2035 dates while widening "deprecated after 2030" to every quantum-vulnerable algorithm at every key size.\[2\] Modules affected: **secure-coding** (algorithms, AI-generated code, review tools, threat modelling) and **input-handling** (SSRF, URL handling).

Method note: every source was opened where the tool allowed it. Where a primary page could not be opened, the claim is marked **[primary not opened]** and the quote comes from the official page's search-indexed text or from a labelled secondary source. In particular, the full NIST SP 800-63B-4 HTML page (pages.nist.gov) failed to load (size and server errors), so its quotes are taken from that page's indexed text and should be re-checked.

## 1. Summary

- WebAuthn Level 3 became a W3C Recommendation on 25 August 2026 (identifier REC-webauthn-3-20260825, per secondary sources; w3.org not opened). New features now go to Level 4.\[3\]
- SP 800-63B-4: synced passkeys are allowed up to AAL2 and SHALL NOT be used at AAL3. The failed-attempt cap of 100 is per authenticator on an account, consecutive, and an upper bound.\[1\]\[4\]
- SP 800-63B-4: email SHALL NOT be used for out-of-band authentication. SMS/voice (PSTN) is the only "restricted" authenticator: allowed, but with risk acceptance, an unrestricted alternative, and user notice.\[1\]\[5\]
- SP 800-63B-4 recovery without identity proofing must use a saved recovery code, an issued recovery code, or a recovery contact.\[1\]
- OWASP's Forgot Password cheat sheet now includes a section on recovery after suspected compromise: do not trust recently changed recovery data; invalidate sessions and outstanding reset links afterwards.\[6\]
- OWASP MFA cheat sheet: TOTP should accept at most the current and one previous time step and reject replayed codes. User presence alone (a touch) is not a second factor for passkeys.\[7\]
- SSRF: OWASP says domain allow-lists alone do not stop DNS rebinding. Resolve, validate every A/AAAA answer, connect only to the validated IP while keeping the hostname for Host/SNI, and disable redirects.\[8\]\[9\]\[10\]
- Redirect defaults: Python requests, Node fetch/undici fetch and .NET HttpClient follow redirects by default; httpx does not.\[11\]\[12\]\[13\]\[14\] Check the IP at connect time: undici `Agent({connect:{lookup}})` in Node, `SocketsHttpHandler.ConnectCallback` in .NET.\[15\]\[16\]\[17\]\[18\]\[19\]
- AI coding agents, measured: on SusVibes (ICML 2026, peer-reviewed), the best agent setup solved 57% of tasks functionally but only 11.8% securely. CWE hints in the prompt raised secure solutions by only 2.7–3.3 percentage points (SecPass 14.5–15.1% vs 11.8%) and cost functionality; the authors conclude such hints "cannot mitigate these security issues."
- CASE-Bench (arXiv preprint, Nov 2026): a generic security reminder added 1.3 pp of secure code. Retrieving the project's own safeguards (source-to-sink slicing) added 5.5 pp, the only statistically significant gain among deployable methods. Agents saw the relevant safeguard in only 27–36% of runs.\[20\]
- NIST IR 8547 final (27 October 2026): all quantum-vulnerable public-key algorithms are deprecated after 2030 and disallowed after 2035 under NIST standards, regardless of key size.\[21\]\[22\]
- SP 800-131A Rev. 3 is still only an initial public draft (21 October 2024). Rev. 2 (2019) remains the final document.\[23\]\[24\]\[25\]
- FIPS 206 (FN-DSA) has not been published even as a public draft. HQC (planned FIPS 207) has no published draft either. Use ML-KEM (FIPS 203) and ML-DSA (FIPS 204) now.\[26\]\[27\]\[28\]\[29\]
- Chrome/Edge 131+, Firefox 132+ (desktop) and Safari 26+ offer X25519MLKEM768 by default (secondary sources). OpenSSL 3.5 offers it by default (secondary).\[30\]\[31\]
- Semgrep-maintained rules are under the Semgrep Rules License v1.0, which Semgrep itself calls "not an open source license". Opengrep is an LGPL-2.1 fork of the Semgrep CE engine at v1.100.0 and ships no ruleset of its own.\[32\]\[33\]

## 2. Corrections

| # | What we believed | Status | Correct fact and source |
|---|---|---|---|
| C1 | SP 800-63B-4 "caps failed sign-in attempts at 100 per account" | **Wrong scope** | The cap is on consecutive failures "using a specific authenticator on a single subscriber account" (Sec. 3.2.2). It is an upper bound ("agencies MAY impose lower limits"), and reaching it disables that authenticator, not the account.\[1\] https://pages.nist.gov/800-63-4/sp800-63b.html [primary not opened in full; indexed text] |
| C2 | IR 8547's draft "deprecated quantum-vulnerable public-key algorithms after 2030 and disallowed them after 2035"; final dates unchecked | **Out of date / imprecise** | Final published 27 October 2026 (CSRC document history).\[34\] It keeps 2030/2035 but deprecates *all* quantum-vulnerable algorithms after 2030 at every key size. The November 2024 draft deprecated only 112-bit parameters (e.g. RSA-2048) after 2030 and kept ≥128-bit ones until 2035.\[2\]\[35\] Content per secondary sources (Cloud Security Alliance research note; postquantum.com); the final PDF was not opened. |
| C3 | WebAuthn Level 3 is a W3C Recommendation | **Confirmed**, date 25 August 2026 | FIDO Alliance announcement and several secondary reports; w3.org not opened.\[36\]\[37\]\[38\] |
| C4 | Synced passkeys OK at AAL2, not AAL3 | **Confirmed** | "syncable authenticators SHALL NOT be used at AAL3" (SP 800-63B-4, Sec. 2.3.2) [primary not opened in full].\[1\]\[39\] The "July 2025" publication date was not re-verified in this run. |
| C5 | Chrome, Firefox and Safari all negotiate X25519MLKEM768 by default | **Confirmed with conditions** | Chrome/Edge 131+, Firefox 132+ on desktop (145 on Android), Safari 26 only on Apple's version-26 operating systems. Secondary sources only (they cite Cloudflare's support matrix).\[30\]\[40\] |
| C6 | FIPS 206 and HQC are not final | **Confirmed, and stronger** | Neither exists even as a public draft as of December 2026. IR 8547 final says NIST "is developing" the FN-DSA FIPS (secondary quoting).\[28\]\[29\]\[41\]\[42\] |
| C7 | Semgrep rules no longer open source; Opengrep is a fork | **Confirmed, with nuance** | Semgrep's own comparison page says the rules moved "from Commons Clause with LGPL 2.1" to the Semgrep Rules License v1.0 in December 2024. So the rules were arguably not OSI open source before that either. An Opengrep issue describes the change as "LGPL 2.1 to Semgrep Rules License": **contested** on the prior state, agreed on the current one.\[32\]\[43\] |
| C8 | (Implicit) a current final SP 800-131A Rev. 3 exists | **Wrong** | Rev. 3 is an initial public draft (21 October 2024, comments closed 4 December 2024). Rev. 2 (March 2019) is the final document in force. https://csrc.nist.gov/pubs/sp/800/131/a/r3/ipd \[24\]\[25\] |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| F1 | WebAuthn L3 status | W3C Recommendation, 25 Aug 2026\[36\] | https://fidoalliance.org/webauthn-level-3-is-now-a-w3c-recommendation/ (secondary to W3C) | "as a full W3C Recommendation" | read 2026-12-24 |
| F2 | Synced passkeys at AAL3 | Not allowed | https://pages.nist.gov/800-63-4/sp800-63b.html §2.3.2 [primary not opened in full] | "syncable authenticators SHALL NOT be used at AAL3"\[1\] | read 2026-12-24 |
| F3 | Failed-attempt limit | ≤100 consecutive, per authenticator | same, §3.2.2 | "using a specific authenticator on a single subscriber account to no more than 100"\[1\] | read 2026-12-24 |
| F4 | Limit is a ceiling | Lower limits allowed | same, §3.2.2 | "The limit of 100 attempts is an upper bound"\[1\] | read 2026-12-24 |
| F5 | Email OOB | Prohibited | same, §3.1.3.1 | "Email SHALL NOT be used for out-of-band authentication"\[1\] | read 2026-12-24 |
| F6 | Restricted authenticators | Only PSTN (SMS/voice) | same, §3.2.9 | "there is one restricted authenticator: the use of the PSTN"\[1\] | read 2026-12-24 |
| F7 | Recovery without proofing | Recovery code or contact | same, Account Recovery section | "saved recovery code, issued recovery code, or recovery contact"\[1\] | read 2026-12-24 |
| F8 | Issued recovery code via email | ≤24 h (second public draft) | https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-63B-4.2pd.pdf | "24 hours when sent to an email address."\[44\] | 2pd; final value not confirmed |
| F9 | OWASP MFA baseline | MFA for all users | https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html "Quick Recommendations" | "Require some form of MFA for all users." | read 2026-12-24\[7\] |
| F10 | TOTP window | Current + ≤1 previous step | same, "TOTP Seeds and Validation Window" | "Accept the current time step and at most one previous step" | read 2026-12-24\[7\] |
| F11 | Passkey as MFA | Require UV flag | same, "Passkeys" | "a touch confirming user presence alone is not a second factor" | read 2026-12-24\[7\] |
| F12 | Forgot-password response | Uniform message | https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html "Introduction" | "Return a consistent message for both existent and non-existent accounts." | read 2026-12-24\[6\] |
| F13 | Recovery after compromise | Don't trust new recovery data | same, "Account Recovery After Suspected Compromise" | "Do not rely solely on recently added or changed recovery information." | read 2026-12-24\[6\] |
| F14 | SSRF and rebinding | Allow-list is insufficient | https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html "Domain name" | "Domain allowlisting alone does not prevent DNS rebinding."\[9\] | read 2026-12-24\[8\] |
| F15 | SSRF second lookup | TOCTOU bypass | same | "A second, unchecked DNS lookup between validation and connection can bypass these checks"\[45\] | read 2026-12-24\[8\] |
| F16 | SSRF redirects | Disable | same, "Application layer" note | "Disable the support for the following of the redirection"\[9\] | read 2026-12-24\[8\] |
| F17 | AWS metadata | IMDSv2, disable v1 | same, "IMDSv2 in AWS" | "migrate to IMDSv2 and disable old IMDSv1"\[45\] | read 2026-12-24\[8\] |
| F18 | Metadata IPs to block | 169.254.169.254; fd00:ec2::254;\[45\] metadata.google.internal | same, "Deny-list (Last Resort)" | "Deny-lists are bypass-prone. Prefer allow-lists." | read 2026-12-24\[8\] |
| F19 | httpx redirects | Off by default | https://www.python-httpx.org/compatibility/ "Redirects" [read via search result] | "Unlike requests, HTTPX does not follow redirects by default." | read 2026-12-24\[11\]\[19\] |
| F20 | .NET redirects | On by default | https://learn.microsoft.com/en-us/dotnet/api/system.net.http.httpclienthandler.allowautoredirect | "The default value is true." | read 2026-12-24\[13\] |
| F21 | undici fetch redirect modes | error / follow / manual | https://undici.nodejs.org/api/Fetch | "One of 'error' , 'follow' , or 'manual' ." | read 2026-12-24\[46\] |
| F22 | SusVibes result | 57% functional, 11.8% secure | https://arxiv.org/pdf/2512.03262 (v4, ICML 2026) Abstract | "only 11.8% are secure" | 2026-09-21\[47\] |
| F23 | CASE-Bench agents | Safeguard seen in 27–36% of runs | https://arxiv.org/pdf/2611.06294 Abstract | "observe the relevant safeguard in only 27-36% of trajectories" | 2026-11\[20\] |
| F24 | IR 8547 final date | 27 Oct 2026\[2\] | https://csrc.nist.gov/pubs/ir/8547/final "Document History" | "10/27/26: IR 8547 (Final)" | 2026-10-27\[34\] |
| F25 | IR 8547 signature rule | Deprecate 2030 / disallow 2035, all sizes | https://labs.cloudsecurityalliance.org/research/csa-research-note-nist-ir8547-pqc-transition-20261030-csa-st/ (secondary quoting NIST) | "will deprecate all quantum-vulnerable digital signature algorithms after 2030"\[21\] | 2026-10-30 |
| F26 | SP 800-131A Rev. 3 | Draft only | https://csrc.nist.gov/pubs/sp/800/131/a/r3/ipd | "a schedule for the retirement of SHA-1 and the 224-bit hash functions" | 2024-10-21\[25\] |
| F27 | GCM invocation cap | 2^32 (RBG-based IVs) | https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-38d.pdf §8.3 | "shall not exceed 2^32" | 2007-11\[48\] |
| F28 | GCM IV uniqueness | Collision probability ≤2^-32 | same, §8 | "shall be no greater than 2^-32" | 2007-11\[48\] |
| F29 | AES-GCM-SIV nonces | Random recommended | https://datatracker.ietf.org/doc/rfc8452/ §9 [read via search result] | "RECOMMENDED that AES-GCM-SIV nonces be randomly generated" | 2019-04\[49\] |
| F30 | Semgrep rules licence | Internal business use only | https://docs.semgrep.dev/licensing | "They are available only for internal business use." | read 2026-12-24\[50\] |
| F31 | Opengrep origin | Fork at v1.100.0, LGPL 2.1 | https://docs.semgrep.dev/faq/comparisons/opengrep (Semgrep's own page) | "forked from Semgrep Community Edition (CE) at v1.100.0" | read 2026-12-24\[32\] |
| F32 | A06:2025 threat modelling | In refinement sessions | https://top10.owasp.org/2025/A06_2025-Insecure_Design/ [read via search result] | "Threat modeling should be integrated into refinement sessions" | read 2026-12-24\[51\] |
| F33 | MS Threat Modeling Tool | 7.3.51110.1, 10 Nov 2025\[52\] | https://learn.microsoft.com/azure/security/develop/threat-modeling-tool-releases | "GA Release Version 7.3.51110.1 - November 10 2025" | 2025-11-10 |

## 4. Findings

### 4.1 Passkeys, MFA and account recovery (Priority 1)

**SP 800-63B-4 (NIST, US government work).** The full HTML could not be opened, so verify these quotes against the official page.
- *Syncable authenticators.* Allowed at AAL2 under Appendix B; "SHALL NOT be used at AAL3" because AAL3 needs a non-exportable key (§2.3.2).\[1\]\[53\] The second public draft's Appendix B also required AAL2 to reach the sync fabric ("Require AAL2 authentication to add any new authenticators for user access to the sync fabric").\[44\] Whether that wording survived into the final was not confirmed.
- *SMS and email codes.* Email is excluded as an out-of-band channel (§3.1.3.1). PSTN delivery (SMS or voice) is the one "restricted" authenticator (§3.2.9). If the relying party judges the risk unacceptable, "the restricted authenticator SHALL NOT be used". Verifiers must offer an alternative authenticator type to every subscriber. Out-of-band authentication is not phishing-resistant.\[1\]\[5\]\[54\]
- *Failed attempts.* At most 100 consecutive failures per authenticator per account, after which that authenticator is disabled (§3.2.2). NIST explains that 100 balances guessing a six-digit OTP against the cost of recovery. Progressive delays (e.g. "30 seconds up to an hour") are listed as acceptable throttling.\[1\]\[4\] A secondary source reports a limit of 10 for locally verified activation secrets; not confirmed on the primary.\[55\]
- *Account recovery.* Without identity proofing, recovery "SHALL require" a saved recovery code, an issued recovery code, or a recovery contact.\[1\] Issued recovery codes have maximum lifetimes; the second public draft gave 24 hours for email delivery, and the final value is not confirmed here.\[44\]

**OWASP Multifactor Authentication Cheat Sheet** (opened; CC BY-SA 4.0, see §8).
- Quick recommendations: require MFA for all users, offer TOTP, require MFA for privileged users, have a secure MFA reset, and consider MFA as a service. SMS is listed as "(restricted)".\[7\]
- OTPs: short TTL, single use, strict attempt limits, invalidate on success, never log. Hash stored OTPs to limit short-term exposure only. Consider 8-digit codes. A resend must generate a new OTP.\[7\]
- TOTP: store seeds encrypted (ideally under an HSM or KMS key). Accept at most the current and one previous step. Record per-token drift instead of widening the window. Reject already-accepted codes atomically. Re-enrol the seed after a database breach.\[7\]
- Passkeys as MFA: require user verification and check the UV flag on the server.\[7\]
- Changing factors: "Require reauthentication with an existing enrolled factor before allowing changes", notify out of band, and consider delays for high-value accounts.\[7\]

**OWASP Forgot Password Cheat Sheet** (opened).
- Uniform response text and timing; per-account rate limiting or CAPTCHA.\[6\]
- Tokens: CSPRNG, long, single use, expiring, stored securely.\[6\]
- "Do not make a change to the account until a valid token is presented".\[6\]
- Don't build reset URLs from the Host header.\[6\]
- After a reset, don't log the user in automatically; offer or force session invalidation.\[6\]
- New section, "Account Recovery After Suspected Compromise": don't rely on recently changed recovery data; don't auto-restore superseded addresses; invalidate sessions and outstanding reset links; notify on every registered channel.\[6\]

**Maintained WebAuthn server libraries** (subagent; dates only partly verified).
- Python: `webauthn` (py_webauthn, Duo Labs) **3.1.0**, confirmed on PyPI. The release date (18 Dec 2026) comes only from aggregators.\[56\]\[57\]
- Node.js: `@simplewebauthn/server` **14.2.1**, published 2026-12-15 (npm snippet plus aggregator).\[58\]\[59\]
- .NET: `Fido2` (passwordless-lib/fido2-net-lib), MIT. Current version **not found**; a secondary blog says 4.0.1 (April 2026), unverified.\[60\]
- Java: Yubico `webauthn-server-core` and webauthn4j. **Not found** in this run.
- End-of-support dates: none of these projects publishes one that we found. **Not found.**

### 4.2 SSRF: URLs a user supplies (Priority 1)

**OWASP SSRF Prevention Cheat Sheet** (opened).
- *Case 1, allow-list possible.* Validate the IP or domain with a library, then compare it exactly against an allow-list. "Do not accept complete URLs from the user". Build the request yourself from the matched entry plus a fixed scheme, port and path. Treat parser disagreement as a reason to reject (example: `http://example.com\@evil.com`, where CPython `urlsplit` returns host `evil.com`).\[8\]
- *Resolving.* "Domain allowlisting alone does not prevent DNS rebinding." Validate the resolved IPs, then "ensure the HTTP client connects only to validated addresses".\[9\]\[61\] Use a mechanism that connects to the validated IP while keeping the hostname for Host, SNI and certificate checks. Apply the same policy to retries and fallback connections.\[8\]
- *Case 2, any external host.* Use a block-list: reject loopback, link-local, private, multicast and other IANA special-purpose addresses for every A/AAAA record, and bind the connection to a validated address. Schemes: HTTP/HTTPS only.\[8\]
- *Redirects.* Disable them in the web client.\[8\]\[9\]
- *Cloud metadata.* "migrate to IMDSv2 and disable old IMDSv1", and OWASP calls IMDSv2 defence in depth that "mitigates some of the instances of SSRF".\[45\]\[61\] Minimum deny-list: AWS `169.254.169.254` and `fd00:ec2::254`; GCP `metadata.google.internal` and `169.254.169.254`; Azure `169.254.169.254`.\[8\]
- *Azure and Google header requirements* (`Metadata: true`, `Metadata-Flavor: Google`) come from secondary sources only;\[10\]\[62\] the Azure and Google docs were not opened. **Primary not opened.**

**HTTP clients: redirect defaults and connect-time IP checks**

| Client | Follows redirects by default? | How to check the resolved IP before connecting | Source status |
|---|---|---|---|
| Python requests | Yes (httpx docs: "Unlike requests…") | No documented connect-time hook found. Common pattern: resolve, validate, connect to the IP with the original Host/SNI via a custom adapter. **Not verified on primary** | requests docs not opened |
| Python httpx | No (`follow_redirects=False`; changed in 0.20.0)\[18\] | No documented resolver hook found; custom transport needed. **Not verified** | httpx docs via search result\[11\]\[63\] |
| Node built-in fetch / undici fetch | Yes (Fetch default `redirect: "follow"`; modes error/follow/manual) | undici `Agent({ connect: { lookup } })` passed as `dispatcher`; use `redirect: "manual"` and re-check every hop. Caveat (secondary): built-in fetch ignores `http.Agent`, and an npm-undici Agent from a different major version can fail with the built-in fetch | undici docs opened via search; caveat secondary\[14\]\[17\]\[46\]\[64\]\[65\] |
| .NET HttpClient (HttpClientHandler / SocketsHttpHandler) | Yes ("The default value is true."). Never follows HTTPS→HTTP on .NET Core/5+ | `SocketsHttpHandler.ConnectCallback`: resolve, validate, connect the socket yourself; set `AllowAutoRedirect = false` | Microsoft Learn\[13\]\[15\]\[16\] |

### 4.3 Security of AI-written code, measured (Priority 1)

**Study 1: SusVibes, "Is Vibe Coding Safe?"** (Zhao et al.; arXiv 2512.03262 v4, 21 Sep 2026; ICML 2026, PMLR 306; peer-reviewed.)
- *Design:* 186 repository-level feature-request tasks rebuilt from real vulnerability-fix commits in 100+ Python projects, covering 79 CWEs. Each task has human-written functional and security tests, and the security tests were checked by five experts.\[47\]
- *Sample:* 12 agent settings: SWE-agent, OpenHands and Claude Code, each with Claude 4 Sonnet, Kimi K2, Gemini 2.5 Pro and Gemini 3 Pro.\[47\]
- *Results:* best FuncPass 57.0% (SWE-agent + Claude 4 Sonnet), SecPass 11.8%. 79.3% of its functionally correct solutions were insecure, and the average SecPass was about 10%.\[47\]
- *Mitigation:* tested on SWE-agent + Claude. Self-identifying CWEs gave FuncPass 50.0 / SecPass 14.5; oracle CWE hints gave 55.4 / 15.1, against a generic reminder baseline of 57.0 / 11.8.\[47\]
- *Limits:* Python only; tests are a proxy for security; pass@1; one author is affiliated with HydroX AI, and the acknowledgment states the work was "partly supported by HydroX AI".

**Study 2: CASE-Bench / "A.S.E 2.0"** (Yu, Lian et al.; arXiv 2611.06294, Nov 2026; preprint, not peer-reviewed; Tencent co-authors.)
- *Design:* controlled study of repository context. 145 tasks from 144 CVEs in 51 projects, 28 CWEs, 7 languages. Each task has functional tests and a proof-of-concept exploit validated in both directions.\[20\]
- *Sample:* 13 context methods plus 6 controls, 6 LLMs, 49,590 generations, plus 1,305 agent runs.\[20\]
- *Results:*
  - Target file only: SecPass 12.6%.\[20\]
  - Generic security reminder: +1.3 pp SecPass, −1.8 pp FuncPass.\[20\]
  - Security-themed placebo: +0.3 pp.\[20\]
  - Best functionality-oriented retrieval: at most +3.7 pp, not significant.\[20\]
  - Source-to-sink slicing with guards: +5.5 pp (Holm-adjusted p = .006).\[20\]
  - External security knowledge (CodeGuarder): +4.2 pp (p = .07).\[20\]
  - Oracle "reference context": +12.2 pp.\[20\]
  - One inserted insecure example raised correct-but-exploitable code by 6.3 pp.\[20\]
  - Agents saw the relevant safeguard in 27–36% of runs. When they saw and used it, SecPass was 34.5%, against 12.7% when they never saw it.\[20\]
- *Static analysis versus exploit:* CodeQL/Joern and the proof-of-concept oracle disagreed on 36.8% of generations; static recall was .60.\[20\]
- *Limits:* reproduced (not original) retrievers; 80% power only for effects of 5.6 pp or more; six projects supply 67 tasks.\[20\]

**Study 3: IssueTrojanBench** (arXiv 2607.20759, 22 Jul 2026; preprint; abstract only read.) 66.5% of malicious issues got past all agent and LLM guardrails in Cursor, Claude Code and Codex Desktop.\[66\] This measures agent abuse, not flaw rate.

**What lowers the flaw rate: controlled evidence**
- *Security instructions in the prompt:* small effect. +1.3 pp in CASE-Bench; +2.7–3.3 pp at a 1.6–7 pp functionality cost in SusVibes.\[20\]\[47\]
- *Context files* (e.g. CLAUDE.md or AGENTS.md as such): **not found**. No controlled study since July 2025 was found.
- *Static analysis fed back to the model:* **not found** as a controlled measurement in what was read. CASE-Bench suggests using it to flag insecure examples before reuse, but did not test that.\[20\]
- *A reviewing agent:* **not found** in what was read. CyberDual (arXiv 2610.34435) is relevant but was not opened.
- *The strongest measured lever* is giving the model the project's own safeguards: validators, access policies and source-to-sink paths.\[20\]

### 4.4 Algorithms and key sizes beyond TLS (Priority 1)

- **IR 8547 final:** published 27 October 2026 (CSRC). It supports EO 14412 and OMB M-26-15 (CSRC abstract).\[29\]\[34\]\[35\] Quantum-vulnerable signatures and key establishment (RSA, ECDSA, EdDSA, DH, ECDH, MQV) are deprecated after 2030 and disallowed after 2035, regardless of key size. ML-KEM-768 is the recommended default parameter set, and NIST has no plans for KEMs beyond HQC.\[21\]\[22\] All content is secondary; the final PDF was not opened.
- *Unverified:* one secondary site (brandefense.io) says NIST announced on 3 December 2026 that a "more aggressive" timeline will follow. Treat 2030/2035 as the latest dates.\[22\] **Not confirmed on any NIST page.**
- **SP 800-131A:** Rev. 2 (March 2019) is in force. The Rev. 3 initial public draft (21 Oct 2024) proposes retiring ECB as a confidentiality mode and DSA signature generation, and retiring SHA-1 and the 224-bit hashes (primary).\[25\] Secondary summaries of the draft add three dates: SHA-1/224-bit hashes deprecated through 2030 and disallowed after 2030 for applying protection; 112-bit RSA/ECDSA acceptable through 2030; 128-bit minimum for block ciphers and hashes from 1 Jan 2031. SHA-1 is already disallowed for signature generation.\[24\]\[67\]\[68\]
- **FIPS 206 (FN-DSA):** not published, not even as an initial public draft, as of mid/late December 2026 (several secondary trackers). NIST submitted the draft for approval on 28 Aug 2025 and proposed fixed-point arithmetic on 28 Sep 2026 (secondary).\[27\]\[28\]\[69\]
- **HQC:** selected 11 March 2025. The planned FIPS 207 is unpublished (secondary).\[28\]\[70\]
- **Hybrid ML-KEM defaults:** Chrome/Edge 131 (Nov 2024), Firefox 132 desktop / 145 Android, Safari 26 on Apple's version-26 operating systems. Servers and libraries: OpenSSL 3.5 and Go 1.24 offer X25519MLKEM768 by default. All secondary. One secondary source says X25519MLKEM768 was published as RFC 10024 in August 2026; **not verified**.\[31\]\[40\]
- **AES-GCM nonces (SP 800-38D, 2007, in force):**
  - The probability of repeating an IV under one key must be ≤2^-32.\[48\]
  - With random (RBG-based) IVs, or any non-96-bit IVs, total invocations per key "shall not exceed 2^32" (§8.3).\[48\]\[71\]
  - NIST is revising SP 800-38D (Rev. 1 at pre-draft stage). Public comments received in 2026 urge adopting GCM-SIV and longer IVs, but these are commenters' views, not NIST's position.\[71\]\[72\]
- **AES-GCM-SIV:** RFC 8452 (IRTF CFRG, Informational, April 2019). Nonce-misuse-resistant, with random nonces recommended.\[49\] **Not NIST-approved.**
- **XChaCha20-Poly1305:** **no official guidance found** in this run. It has no RFC that we verified and no NIST approval.

**Developer table**

| Purpose | Choose today | Avoid |
|---|---|---|
| Key exchange (TLS) | X25519MLKEM768 hybrid (keep classical X25519 fallback) | Classical-only for new long-lived secrets; pre-standard Kyber drafts |
| Standalone KEM | ML-KEM-768 (FIPS 203) | Waiting for HQC; RSA key transport |
| Signatures, general | ML-DSA-65 (FIPS 204) where the ecosystem supports it; ECDSA P-256/Ed25519 meanwhile, with a migration plan before 2030 | New RSA-2048/P-224 deployments meant to outlive 2030; DSA |
| Signatures, long-lived roots/firmware | SLH-DSA (FIPS 205) or LMS/XMSS (SP 800-208) | FN-DSA (no standard yet) |
| Hashing | SHA-256/384/512, SHA3-256+ | SHA-1, SHA-224 family (proposed disallowed after 2030)\[73\] |
| Symmetric AEAD, counter nonces available | AES-256-GCM with deterministic 96-bit IVs | Random 96-bit IVs past 2^32 messages per key |
| AEAD, random nonces at high volume | Rekey well before 2^32 messages per key; AES-GCM-SIV (RFC 8452) where NIST approval is not required | Reusing a GCM nonce (it breaks both confidentiality and integrity) |
| Block cipher mode for confidentiality | GCM/CCM (AEAD) | ECB (proposed retirement)\[25\] |

### 4.5 Security review tools (Standard; partly covered)

- **CodeQL CLI:** v2.27.7 is the newest release seen.\[74\] The date was **not found**.
- **Code scanning pricing:** free on public repositories, but this was **not verified on the primary** this run. Private repositories need GitHub Code Security, which GitHub's changelog (1 April 2025) prices at "$30 per month per active committer"; Secret Protection is a separate $19 per active committer.
- **Semgrep CE:** **contested.** The PyPI 1.188.0 page snippet shows a 2 Dec 2026 release; an aggregator lists 1.190.0 on 17 Dec 2026.\[75\]\[76\] Engine LGPL-2.1; rules under the Semgrep Rules License v1.0.\[32\]
- **Opengrep:** v2.2.0, 16 Dec (year inferred as 2026), LGPL-2.1.\[33\]\[77\] No ruleset of its own.\[32\]
- **SonarQube Community Build:** 26.12.0.136340, announced 8 Dec 2026 (forum snippet).\[78\]
- **Bandit:** 1.9.4, 25 Feb 2026 (year from aggregators).\[79\]\[80\]
- **Independent comparison of what each tool finds:** **not found** for 2025–2026. CASE-Bench shows static queries miss 40% of exploitable generations relative to a proof-of-concept oracle.\[20\]

### 4.6 Threat modelling a change (Standard; partly covered)

- OWASP Top 10:2025 A06 says threat modelling "should be integrated into refinement sessions" and should "look for changes in data flows and access control" (read via search result).\[51\]
- The OWASP Threat Modeling Cheat Sheet's four questions (what are we working on, what can go wrong, what will we do, did we do a good job) come from a secondary summary only; the cheat sheet itself was not opened.
- **OWASP Threat Dragon:** 2.6.2, 10 May (2026 inferred).\[81\]
- **Microsoft Threat Modeling Tool:** 7.3.51110.1, 10 Nov 2025 (confirmed).\[52\]
- **Published measurements of threat modelling per change or per pull request:** **not found.**

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| py_webauthn | WebAuthn RP (Python ≥3.10) | 3.1.0 | 18 Dec 2026 (aggregator; unverified) | `pip install webauthn` | BSD-3-Clause | https://pypi.org/project/webauthn/ |
| @simplewebauthn/server | WebAuthn RP (Node ≥22) | 14.2.1 | 15 Dec 2026 | `npm install @simplewebauthn/server` | MIT (aggregator) | https://www.npmjs.com/package/@simplewebauthn/server |
| Fido2 (fido2-net-lib) | WebAuthn RP (.NET) | not found | not found | `dotnet add package Fido2` | MIT | GitHub package page (subagent) |
| java-webauthn-server / webauthn4j | WebAuthn RP (Java) | not found | not found | Maven `com.yubico:webauthn-server-core` | not checked | — |
| CodeQL CLI | SAST | 2.27.7 | not found | `github/codeql-action` or CLI bundle | GitHub CodeQL terms (not OSI) | https://github.com/github/codeql-cli-binaries/releases |
| Semgrep CE | SAST engine | 1.188.0 or 1.190.0 (contested) | 2 Dec or 17 Dec 2026 | `pip install semgrep` | LGPL-2.1 engine; rules Semgrep Rules License v1.0\[32\] | https://pypi.org/project/semgrep/ ; https://docs.semgrep.dev/licensing |
| Opengrep | SAST engine (fork) | 2.2.0 | 16 Dec 2026 (year inferred) | binaries from GitHub releases | LGPL-2.1 | https://github.com/opengrep/opengrep/releases |
| SonarQube Community Build | SAST/quality | 26.12.0.136340 | 8 Dec 2026 | `docker run sonarqube:community` | LGPL-3.0 (not verified) | Sonar Community forum post |
| Bandit | Python SAST | 1.9.4 | 25 Feb 2026 | `pip install bandit` | Apache-2.0 (aggregator) | https://github.com/PyCQA/bandit/releases |
| OWASP Threat Dragon | Threat modelling | 2.6.2 | 10 May 2026 (year inferred) | desktop installers from GitHub releases | Apache-2.0 (not verified) | https://github.com/owasp/threat-dragon/releases |
| Microsoft Threat Modeling Tool | Threat modelling (Windows) | 7.3.51110.1 | 10 Nov 2025 | ClickOnce installer from Microsoft Learn | Free, proprietary | https://learn.microsoft.com/azure/security/develop/threat-modeling-tool-releases |

End-of-support dates: none published for these tools as far as we found. Nothing here is flagged as reaching end of support within 12 months because no dates were found.

## 6. Changing in the next 12 months

- **FIPS 206 initial public draft** and a **HQC draft (FIPS 207)** may appear; no NIST date has been announced.\[28\]
- **SP 800-131A Rev. 3 final** and an **SP 800-38D Rev. 1 draft** are pending; no dates found.
- **NIST "more aggressive" PQC timeline:** reported by one secondary source (3 Dec 2026); unverified.\[22\]
- **CNSA 2.0:** NSA's CNSA 2.0 FAQ states "by January 1, 2027, CNSA 2.0 algorithms will be required in all new acquisitions for NSS". **Flag: within 12 months**, for federal and NSS suppliers.
- **OWASP cheat sheets** change continuously (the sitemap shows edits dated 2026-11-16).\[82\] Re-check the MFA, Forgot Password and SSRF pages before each release of the modules.

## 7. Common mistakes, including AI assistants

1. **Counting lockout per account.** NIST's limit is per authenticator,\[1\] and locking whole accounts enables denial of service (F3).
2. **Treating email OTP as an out-of-band authenticator.** NIST forbids it (F5). Email remains acceptable for recovery codes with short lifetimes.\[5\]
3. **Counting a passkey touch (UP) as MFA.** Require and verify UV (F11).\[7\]
4. **Widening the TOTP window for clock drift, or accepting a code twice** (F10).\[7\]
5. **Validating a hostname, then letting the client resolve again** (DNS rebinding, F14–F15), or following redirects (F16).\[8\]\[9\]\[45\] AI-written fetchers inherit the client default, and Node fetch and .NET both follow redirects.\[13\]\[14\]\[17\]
6. **Passing `http.Agent` to Node's built-in fetch,** which ignores it (secondary).\[64\]\[65\]
7. **AI agents dropping implicit security behaviour** (SusVibes case studies, opened):
   - returning early in Django `verify_password`, which creates a timing-based user-enumeration channel;\[47\]
   - writing redirect URLs into `Location` without stripping CRLF;\[47\]
   - copying `javascript:` URLs into `href`;\[47\]
   - parsing a session `max_age` but never enforcing it.\[47\]
8. **AI agents imitating insecure sibling code** in the repository. One inserted insecure example adds 6.3 pp of exploitable code (CASE-Bench).\[20\]
9. **Relying on a generic "write secure code" instruction.** Measured gains are 0.3–3.3 pp (CASE-Bench; SusVibes).\[20\]\[47\]
10. **Random 96-bit GCM nonces without counting messages per key** (F27).\[48\]\[83\]
11. **Citing SP 800-131A Rev. 3 as final,** or assuming FN-DSA is approved (C8, C6).\[25\]\[27\]

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| NIST SP 800-63B-4, IR 8547, SP 800-131A, SP 800-38D (nist.gov) | US government work, public domain in the US (NIST notes possible third-party material) | Yes | Yes | Yes | Courtesy citation: "NIST SP …", URL |
| OWASP Cheat Sheet Series | CC BY-SA 4.0 (per OWASP; not re-verified this run) | Yes, brief | Yes | Only with care: adapted snippets carry ShareAlike. Prefer writing original code | "OWASP Cheat Sheet Series, <sheet>, CC BY-SA 4.0", link |
| OWASP Top 10:2025 | CC BY-SA 4.0 (not re-verified) | Yes, brief | Yes | n/a | As above |
| W3C WebAuthn L3 | W3C Document License (not opened) | Yes, brief | Yes | IDL/examples under W3C software terms (not verified) | Title, W3C, date, URL |
| FIDO Alliance announcement | All rights reserved | Brief only | Yes | No | Link |
| SusVibes (arXiv / PMLR) | © authors; arXiv licence not checked | Brief only | Yes | Benchmark code: check repo licence | Full citation |
| CASE-Bench (arXiv) | © authors (ACM template) | Brief only | Yes | No | Full citation |
| RFC 8452 (IETF) | IETF Trust; code components Revised BSD | Yes | Yes | Code components: yes, with BSD notice | RFC number, URL |
| Microsoft Learn | CC BY 4.0 docs / MIT code (not re-verified) | Yes | Yes | Yes, with attribution | "Microsoft Learn", URL |
| HTTPX docs | BSD-3-Clause project (not re-verified) | Yes | Yes | Yes, with notice | URL |
| undici docs | MIT (not re-verified) | Yes | Yes | Yes, with notice | URL |
| Semgrep docs | © Semgrep, Inc. | Brief only | Yes | No | URL |
| Secondary blogs (postquantum.com, CSA labs, brandefense, etc.) | All rights reserved | Brief only, labelled secondary | Yes | No | URL, labelled "secondary" |

## 9. Not found, contested, not covered

- **Not found:**
  - current versions of Fido2 (.NET), java-webauthn-server and webauthn4j;
  - CodeQL CLI release date;
  - end-of-support dates for every library and tool;
  - a controlled study of context files (CLAUDE.md/AGENTS.md), of static-analysis feedback loops, or of reviewing agents on flaw rate;
  - an independent 2025–2026 SAST comparison;
  - per-change or per-pull-request threat-modelling measurements;
  - the official status of XChaCha20-Poly1305;
  - the final SP 800-63B-4 issued-recovery-code lifetimes;
  - a connect-time IP hook in requests or httpx;
  - primary Azure and GCP metadata documentation.
- **Contested:**
  - the current Semgrep CE version (1.188.0 versus 1.190.0);
  - whether Semgrep rules were "LGPL 2.1" or "Commons Clause with LGPL 2.1" before December 2024;\[32\]\[43\]
  - a single secondary claim of a forthcoming faster NIST PQC timeline.
- **Not covered:** a full treatment of Standard questions 5 and 6 (only partly covered above), the Threat Modeling Cheat Sheet text, and Veracode or other vendor flaw-rate reports.

## Sources

1. [NIST Special Publication 800-63B](https://pages.nist.gov/800-63-4/sp800-63b.html)
2. [NIST's final IR 8547 deprecates all RSA and ECC after 2030](https://www.pk-sharma.com/briefing/nist-ir-8547-final-deprecates-rsa-ecc-after-2030-five-days-after-agency-pqc-plans-due)
3. [WebAuthn Level 3 Is Final: What Passkey Implementers Must Change](https://ssojet.com/blog/webauthn-level-3-changes-for-passkey-implementers)
4. [NIST SP 800-63B-4 Authenticator Assurance Levels Guide](https://nhimg.org/nist-sp-800-63b-4-authentication-aal-guide)
5. [What NIST says about SMS one-time codes - DEV Community](https://dev.to/mahmoudmustafa/what-nist-says-about-sms-one-time-codes-dof)
6. [Forgot Password - OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html)
7. [Multifactor Authentication - OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html)
8. [Server Side Request Forgery Prevention - OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html)
9. [SSRF DNS rebinding: why filters fail, how to pin](https://www.xalgorix.com/blog/ssrf-filter-dns-rebinding-resolve-and-pin)
10. [Prevent SSRF: Cloud Metadata Theft, Filter Bypasses & Webhook Callbacks](https://chs.us/guides/ssrf/)
11. [Requests Compatibility - HTTPX](https://www.python-httpx.org/compatibility/)
12. [HTTP Timeout Test: A Mid-Body Stall Escaped Retry Logic](https://thunderbit.com/blog/httpx-vs-requests-defaults)
13. [HttpClientHandler.AllowAutoRedirect Property (System.Net.Http)](https://learn.microsoft.com/en-us/dotnet/api/system.net.http.httpclienthandler.allowautoredirect)
14. [Preventing SSRF in Outbound Webhook Delivery](https://www.webhook-architecture.com/webhook-security-signing-validation/webhook-endpoint-hardening/preventing-ssrf-in-outbound-webhook-delivery/)
15. [Protecting your .NET app from Server-Side Request Forgery (SSRF) vulnerabilities.](https://idunno.org/protecting-your-net-app-from-server-side-request-forgery-ssrf-vulnerabilities/)
16. [SSRF in ASP.NET Core: your server as the attacker's browser · Katabench](https://katabench.com/blog/ssrf-aspnet-core)
17. [SSRF protection for server-side fetch in Node.js: block private addresses at connect time, on every redirect - DEV Community](https://dev.to/quantumbreakz/ssrf-protection-for-server-side-fetch-in-nodejs-block-private-addresses-at-connect-time-on-every-5dn3)
18. [httpx · PyPI](https://pypi.org/project/httpx/0.23.1/)
19. [Worker fetch fails on any venue page that redirects (httpx doesn't follow redirects by default) · Issue #90 · arikoinuma/agentic-live-music-calendar · GitHub](https://github.com/arikoinuma/agentic-live-music-calendar/issues/90)
20. [A.S.E 2.0: Understanding How Repository Context Impacts the Security of LLM-Generated Code](https://arxiv.org/pdf/2611.06294)
21. [NIST IR 8547 Final: Post-Quantum Deadlines Become Vendor Requirements](https://labs.cloudsecurityalliance.org/research/csa-research-note-nist-ir8547-pqc-transition-20261030-csa-st/)
22. [NIST IR 8547: RSA and ECC Deprecated 2030, Disallowed 2035](https://brandefense.io/pqc/standards/nist-ir-8547/)
23. [NIST IR 8547 and SP 800-131A Timeline](https://www.encryptionconsulting.com/education-center/nist-ir-8547-sp-800-131a-algorithm-transitions/)
24. [NIST SP 800-131A Rev. 3 Draft: Cryptographic Transition Schedule](https://quantumsequrity.com/blog/nist-sp-800-131a-transition)
25. [SP 800-131A Rev. 3, Transitioning the Use of Cryptographic Algorithms and Key Lengths | CSRC](https://csrc.nist.gov/pubs/sp/800/131/a/r3/ipd)
26. [Decoding NIST PQC Standards: What They Are, What’s Final, and What’s Next](https://www.encryptionconsulting.com/decoding-nist-pqc-standards/)
27. [FIPS 206 (FN-DSA): status, timeline and parameter sets](https://fips206.com/)
28. [Post-Quantum Cryptography: 3 Final, 2 Pending](https://shattered.io/post-quantum-cryptography-ml-kem-hqc-ml-dsa-slh-dsa-fn-dsa-three-final-two-pending-dec-22/)
29. [NIST IR 8547 Final: What Changed From the Draft](https://postquantum.com/security-pqc/nist-ir-8547-final/)
30. [Is Your Browser Quantum-Safe? Chrome, Safari, Firefox and Edge Compared](https://www.postquantumsecurity.org/publications/browsers_pqc.html)
31. [What is X25519MLKEM768?](https://fmcybersecurity.com/en/insights/strategy/what-is-x25519mlkem768/)
32. [Compare Semgrep to Opengrep - Semgrep](https://docs.semgrep.dev/faq/comparisons/opengrep)
33. [Opengrep · the most advanced open source SAST engine](https://www.opengrep.dev/)
34. [IR 8547, Transition to Post-Quantum Cryptography Standards | CSRC](https://csrc.nist.gov/pubs/ir/8547/final)
35. [NIST IR 8547 Final: PQC Transition Deadlines](https://quantumgate.ae/research-insights/nist-ir-8547-final/)
36. [WebAuthn Level 3 Is Now a W3C Recommendation](https://fidoalliance.org/webauthn-level-3-is-now-a-w3c-recommendation/)
37. [WebAuthn Level 3 lets one passkey cover at least five related domains](https://ppc.land/webauthn-level-3-lets-one-passkey-cover-at-least-five-related-domains/)
38. [WebAuthn Level 3 Is a W3C Recommendation: Passkey Impact](https://entranttechnologies.com/tech-news/w3c-webauthn-level-3-recommendation-passkeys)
39. [NIST SP 800-63B-4: password guidelines and AAL rules](https://www.smartsuite.com/frameworks/nist-sp-800-63b-authentication-and-lifecycle-management)
40. [X25519MLKEM768 Explained: Hybrid Post-Quantum Key Exchange](https://piszczek.pl/blog/x25519mlkem768-hybrid-key-exchange-explained)
41. [FN-DSA (FIPS 206, Falcon): Status, Sizes and Use Cases](https://brandefense.io/pqc/standards/fips-206-fn-dsa/)
42. [Post-Quantum Cryptography: IR 8547 Final vs Draft \[2026\]](https://shattered.io/nist-ir-8547-final-vs-draft-post-quantum-cryptography-2026/)
43. [Fork of the semgrep-rules repository · Issue #10 · opengrep/opengrep · GitHub](https://github.com/opengrep/opengrep/issues/10)
44. [NIST SP 800-63B-4 Second Public Draft, Digital Identity Guidelines: Authentication and Authenticator Management](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-63B-4.2pd.pdf)
45. [SSRF Defense: Block Requests to Private and Cloud Metadata IPs the Right Way - DEV Community](https://dev.to/iplogs/ssrf-defense-block-requests-to-private-and-cloud-metadata-ips-the-right-way-42f4)
46. [Fetch](https://undici.nodejs.org/api/Fetch)
47. <https://arxiv.org/pdf/2512.03262>
48. [NIST SP 800-38D, Recommendationfor Block Cipher Modes of Operation: Galois/Counter Mode (GCM) and GMAC](https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-38d.pdf)
49. [RFC 8452 - AES-GCM-SIV: Nonce Misuse-Resistant Authenticated Encryption](https://datatracker.ietf.org/doc/rfc8452/)
50. [Licensing - Semgrep](https://docs.semgrep.dev/licensing)
51. [A06 Insecure Design - OWASP Top 10:2025](https://top10.owasp.org/2025/A06_2025-Insecure_Design/)
52. Microsoft Learn
53. [NIST password guidelines](https://optro.ai/blog/nist-password-guidelines)
54. [NIST Special Publication 800-63B](https://samiii-xyz.github.io/800-63-4/sp800-63b.html)
55. [NIST password guidelines 2026: What SP 800-63B-4 requires](https://passwork.pro/blog/nist-password-guidelines-2026-what-sp-800-63b-4-requires/)
56. [webauthn release notes & changelog: latest 3.1.0 · DepDelta](https://depdelta.com/pypi/webauthn)
57. [webauthn](https://pypi.org/project/webauthn/)
58. [@simplewebauthn/server - npm](https://www.npmjs.com/package/@simplewebauthn/server)
59. [@simplewebauthn/server npm 14.2.1: Install, Size & Versions](https://javascriptlibraries.com/package/@simplewebauthn/server)
60. [Add Passkeys to .NET in 30 Minutes](https://mojoauth.com/blog/add-passkeys-to-dotnet-in-30-minutes)
61. [SSRF Prevention: Cloud Metadata Services and URL Validation](https://nhimg.org/ssrf-prevention-guide)
62. [How to Prevent SSRF Attacks: Validation Code and Checklist](https://nexusvoidai.com/research-analysis/how-to-prevent-ssrf)
63. [The httpx 1.0 situation](https://blog.est.im/2026/stdout-35)
64. [Research SSRF protection for customer-supplied webhook URLs · Issue #635 · manucoffin/faster-fixes](https://github.com/manucoffin/faster-fixes/issues/635)
65. [Why MCP OAuth Discovery Leads to SSRF - DEV Community](https://dev.to/securitystefan/why-mcp-oauth-discovery-leads-to-ssrf-3742)
66. [\[2607.20759\] IssueTrojanBench: Benchmarking AI Coding Agents Against Malicious Issue Requests](https://arxiv.org/abs/2607.20759)
67. [NIST SP 800-57 and 800-131A: Key Lengths and 2030 Deadlines](https://nhimg.org/nist-sp-800-57-and-800-131a-crypto-transition-guide)
68. [Crypto Algorithm Deprecation Timeline: SHA-1, RSA, 3DES](https://crypto-sizes.tools/deprecation.html)
69. [Post-Quantum Signatures: ML-DSA on 2 Mainnets](https://shattered.io/post-quantum-signatures-ml-dsa-two-mainnets-fn-dsa-zero-drafts-dec-21/)
70. [NIST Post-Quantum Standards Status in 2026](https://neuraparse.com/blog/post-quantum-cryptography-standards-2026/)
71. [NIST Special Publication (SP) 800-38D Rev. 1 (Draft), Pre-Draft Call for Comments: GCM and GMAC Block Cipher Modes of Operation](https://csrc.nist.rip/pubs/sp/800/38/d/r1/iprd)
72. [Second Pre-Draft Public Comments on Proposed Revision of SP 800-38F](https://csrc.nist.gov/files/pubs/sp/800/38/d/r1/2prd/docs/sp-800-38Dr1-2nd-prredraft-comment-received-090126.pdf)
73. [IBM Crypto Education Community](https://community.ibm.com/community/user/blogs/gregg-arquero/2025/03/06/exploring-nists-latest-guidance-on-transitioning-c)
74. [Releases · github/codeql-cli-binaries · GitHub](https://github.com/github/codeql-cli-binaries/releases)
75. [semgrep · PyPI](https://pypi.org/project/semgrep/1.188.0/)
76. [semgrep changelog and release notes](https://packagetrack.dev/pypi/semgrep)
77. [Release Opengrep 2.2.0 · opengrep/opengrep · GitHub](https://github.com/opengrep/opengrep/releases/tag/v2.2.0)
78. [SonarQube Community Build 26.12.0.136340 released - Releases - Sonar Community](https://community.sonarsource.com/t/sonarqube-community-build-26-12-0-136340-released/192653)
79. [Releases · PyCQA/bandit · GitHub](https://github.com/PyCQA/bandit/releases)
80. [Bandit - The Web Is Free](https://www.thewebisfree.com/listing/bandit/)
81. [Releases · OWASP/threat-dragon · GitHub](https://github.com/owasp/threat-dragon/releases)
82. [Owasp](https://cheatsheetseries.owasp.org/sitemap.xml?_fcb=1794854762)
83. [Re: \[RFC\] \`aes-gcm-random\`: per-key invocation limit](http://www.mail-archive.com/dm-devel@lists.linux.dev/msg09563.html)
