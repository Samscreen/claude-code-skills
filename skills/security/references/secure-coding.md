# Secure coding

Read this for the security of a change as a whole: threat modeling it, checking what each user
may do, logging security events without secrets, reviewing a change for security, code an AI
wrote among it, choosing a scanner, and which editions of the OWASP Top 10, the ASVS and the CWE
Top 25 are current.

Three parts have modules of their own: signing people in, sessions, passkeys and recovery are
`sign-in-and-recovery`'s; algorithms, keys, TLS and random values are `cryptography`'s; and a
server fetching a URL someone gave it is `outbound-requests`'. Which dependencies to trust is
`supply-chain-security`'s. Validating input and encoding output belong to the coding skill's
`input-handling`, and each language's dangerous calls to its security module:
`python-security`, `javascript-security`, `web-security`, `csharp-security`,
`powershell-security`, `bash-security` and `c-security`. Where secrets live and how they reach
code is the project-bootstrap-and-audit standard's dimension 7, *Secrets, security and data
classification*.

## Rules

1. **Cite the current editions, with the edition beside each number:** OWASP Top 10:2025 (fact
   `sec-top10`), ASVS 5.0.0 (fact `sec-asvs`), the 2026 CWE Top 25 (fact `sec-cwe-top25`).
2. **Threat-model each change that moves a trust boundary** with four questions (fact
   `sec-four-questions`), answered in the pull request.
3. **Check authorization on every request, on the server, deny by default,** for the object
   asked for, not only its type (facts `sec-a01`, `sec-authz`).
4. **Use the platform's sign-in, sessions and cryptography,** by `sign-in-and-recovery` and
   `cryptography`, never your own.
5. **Log security events, never the secrets in them** (fact `sec-logging`).
6. **Review each change for security by what it touches,** before it merges.
7. **Treat code an AI wrote as unreviewed, however well it runs.** Passing tests say little about
   its security (fact `sec-susvibes`).
8. **Show an AI the safeguard before asking for the code:** the check, helper or policy the
   change has to go through, by name (fact `sec-context`).

### Threat modeling a change

A change moves a trust boundary when it adds an endpoint, outside input, stored data or a third
party, or changes sign-in, permissions or cryptography.

- **What are we working on?** Who calls it, what it stores, where trusted meets untrusted.
- **What can go wrong?** STRIDE's six categories as prompts at each boundary: spoofing,
  tampering, repudiation, information disclosure, denial of service, elevation of privilege.
- **What are we going to do about it?** For each threat, a control and a test, or an accepted
  risk with who accepted it.
- **Did we do a good enough job?** Review checks that each threat has an answer.

### Authorization

- **One central check.** Scope each lookup to what the caller may reach, such as the owner's ID
  in the query, and test that a second user is refused.
- **A URL the server fetches for a user is access control too:** the 2025 Top 10 puts SSRF in
  A01 (fact `sec-a01`).
- **A service that takes bearer tokens accepts only those issued for it,** by their audience,
  and never forwards a caller's token to the API behind it. The MCP specification requires
  both of an MCP server (fact `sec-mcp-token-audience`), and advises the fewest scopes up
  front, raised when a tool first needs more.
- **Secrets** reach code as the standard's dimension 7 says, and go no further: not into logs,
  errors or URLs.

### Logging and review

Log sign-in successes and failures, authorization and session failures, and administrators'
actions, and alert on repeated failures. Leave out passwords, session IDs (hash one to tie
events together), access tokens, keys and connection strings. Escaping text for a log is
`input-handling`'s; logging in general is the coding skill's `logging-and-observability`.

Review a change by what it touches: a new endpoint, a server-side check and a second-user test;
outside input, `input-handling` and the language's module; sign-in or recovery,
`sign-in-and-recovery`; an algorithm, key or certificate, `cryptography`; a fetched URL,
`outbound-requests`; a dependency, `supply-chain-security`. An operation that fails partway fails
closed, rolling all of it back (fact `sec-a10`).

### Code an AI wrote

- **What was measured:** on 186 tasks from real projects, one leading agent's work was correct 57%
  of the time and secure 11.8% (fact `sec-susvibes`). Hints about the weakness didn't fix it.
- **One reason:** the agent often doesn't look at the safeguard. In another study agents saw it in
  only 27 to 36% of runs, and one insecure example in view made exploitable code more common
  (fact `sec-context`).
- **So, before:** name the function that checks access, the query helper and the sanitizer in the
  request or the agent file, and don't leave bad examples in the tree unmarked. A general "write
  secure code" did almost nothing in that study.
- **And after:** follow each outside value from where it enters to where it's used; look for the
  check that's missing, not only the line that's wrong; write the second-user and hostile-input
  tests yourself or have another session write them; and have a person read sign-in,
  authorization, cryptography and payment code.
- **An AI reviewer adds findings, not assurance.** How far to trust one, and why it mustn't be the
  only approval, is the agent-engineering skill's `ai-code-review`.

### Scanners

Run one in CI on each pull request, and fail on new findings. Scanners see a dangerous call well
and a missing check badly, so they add to a review and don't replace it.

- **CodeQL** suits GitHub repositories: free on public ones, licensed on private ones.
- **Semgrep's Community Edition** has an open-source engine, but its rules are licensed for
  internal use only (fact `sec-semgrep`). **Opengrep** is a fork of the engine, with no rules of
  its own.
- **Bandit** covers Python; each language's module names its own linters.

## Mistakes

- **Citing 2021 numbers,** such as A06 for outdated components or A10 for SSRF. Name the
  category with its edition: A03:2025 Software Supply Chain Failures.
- **Loading any invoice by the ID in the URL** once the user may read invoices. Scope the lookup.
- **Logging the whole request,** `Authorization` header and cookies included.
- **A threat model written once and never again.** Model each change.
- **Reading an AI's change for what it does,** and not for the check it left out.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| A handler with no server-side check, or a lookup by ID not scoped to the caller | Routes against the authorization layer; queries by ID | `BLOCKER` | A central check, deny by default, a second-user test |
| AI-written sign-in, access or payment code merged on passing tests | Who read it, and the hostile tests | `GAP` | A person's review, and a second-user test |
| No security scanner on pull requests | CI jobs | `GAP` | CodeQL, Semgrep or the language's own |
| Secrets in logs | Log calls given headers, bodies or tokens | `BLOCKER` | Log without them; rotate what leaked |
| Sign-in and authorization failures not logged | Those two paths | `GAP` | Log them |

## Why

### Threat modeling each change

- **The reason:** the flaws a model finds sit in what a change adds, and a system-wide model goes
  stale with the next change. The 2025 Top 10 asks for threat modeling in refinement.
- **What others do:** STRIDE workshops on a whole system's data flow diagrams, at hours each.
- **What it costs:** minutes per change, and a reviewer who reads the answers.
- **When to choose differently:** a new system, or one handling payments or health data, earns a
  full model first.

### Authorization on every request

- **The reason:** Broken Access Control is A01:2025, and an attacker needs only one missed check
  (fact `sec-authz`).
- **What others do:** role checks per route, which miss another user's object.
- **What it costs:** a check per request, and a policy that names every route.
- **When to choose differently:** public resources are named public, never open by default.

### Reading AI-written code for what's missing

- **The reason:** the model copies what it sees, and nobody pointed it at the rule. The code runs,
  so tests written from the same request pass too.
- **What others do:** add "make it secure" to the prompt.
- **What it costs:** review time on the parts that guard something, which is where it belongs.
- **When to choose differently:** a throwaway script on made-up data.

### Logging without secrets

Without logs and alerts a breach goes unseen; with secrets in them, anyone who reads the logs
holds the keys. A09:2025 names both. The cost is storage, and a review of each log call.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `sec-top10` | The current Top 10 is 2025's | [OWASP](https://owasp.org/www-project-top-ten/) | "The most current released version is the OWASP Top 10 2025" | 2026-11-11 | 2027-02-11 |
| `sec-asvs` | The latest ASVS is 5.0.0 | [OWASP](https://owasp.org/www-project-application-security-verification-standard/) | "Get the latest stable version of the ASVS (5.0.0)" | 2026-11-11 | 2027-02-11 |
| `sec-cwe-top25` | The current CWE Top 25 is 2026's | [MITRE](https://cwe.mitre.org/top25/) | "Welcome to the 2026 Common Weakness Enumeration" | 2026-12-24 | 2027-03-24 |
| `sec-four-questions` | The four questions | [Manifesto](https://www.threatmodelingmanifesto.org/) | "What are we working on?" and "What can go wrong?" and "What are we going to do about it?" and "Did we do a good enough job?" | 2026-11-11 | 2027-05-11 |
| `sec-a01` | Deny by default; log failures; SSRF in A01 | [A01:2025](https://owasp.org/Top10/2025/A01_2025-Broken_Access_Control/) | "Except for public resources, deny by default." and "Log access control failures" and "CWE-918 Server-Side Request Forgery (SSRF)" | 2026-11-11 | 2027-05-11 |
| `sec-authz` | Check every request | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) | "Validating permissions correctly on just the majority of requests is insufficient." | 2026-11-11 | 2027-05-11 |
| `sec-logging` | What to log, and leave out | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) | "Authentication successes and failures" and "Access tokens" and "Authentication passwords" | 2026-11-11 | 2027-05-11 |
| `sec-mcp-token-audience` | An MCP server accepts only tokens issued for it, and passes none through | [MCP security best practices](https://modelcontextprotocol.io/specification/latest/basic/security_best_practices) | "accept any tokens that were not explicitly issued for the MCP server" and "Token passthrough is explicitly forbidden" | 2026-11-30 | 2027-02-28 |
| `sec-a10` | Fail closed | [A10:2025](https://owasp.org/Top10/2025/A10_2025-Mishandling_of_Exceptional_Conditions/) | "also known as failing closed" | 2026-11-11 | 2027-05-11 |
| `sec-susvibes` | AI-written code: correct far more often than secure | [SusVibes, ICML 2026](https://arxiv.org/abs/2512.03262) | "Although 57% of the solutions from SWE-Agent with Claude 4 Sonnet are functionally correct, only 11.8% are secure." | 2026-12-24 | 2027-06-24 |
| `sec-context` | Agents rarely look at the safeguard | [A.S.E 2.0, a preprint](https://arxiv.org/abs/2611.06294) | "coding agents observe the relevant safeguard in only 27-36% of trajectories" and "one inserted insecure exemplar raises correct-but-exploitable code by 6.3 pp" | 2026-12-24 | 2027-06-24 |
| `sec-semgrep` | Semgrep's rules are for internal use | [Semgrep](https://docs.semgrep.dev/licensing) | "They are available only for internal business use." | 2026-12-24 | 2027-06-24 |

## Sources

| Source | Used for | License |
|---|---|---|
| [OWASP Top 10:2025](https://owasp.org/Top10/2025/) | The edition, six categories | CC BY 3.0: our own words, short quotes with attribution |
| [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) | Most rules | CC BY-SA 4.0: brief quotes with attribution, our own words otherwise |
| [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) | The version | CC BY-SA 4.0: as above |
| [MITRE CWE Top 25](https://cwe.mitre.org/top25/) | The list | CWE Terms of Use, royalty-free with MITRE's notice: short quotes |
| [Threat Modeling Manifesto](https://www.threatmodelingmanifesto.org/) | The four questions | CC BY 4.0: quoted with attribution |
| [MCP specification](https://modelcontextprotocol.io/specification/latest) | Token audience and passthrough | Apache-2.0, MIT and CC BY 4.0: short quotes |
| [SusVibes](https://arxiv.org/abs/2512.03262), [A.S.E 2.0](https://arxiv.org/abs/2611.06294) | AI-written code | arXiv papers: our own words, short quotes |
| [Semgrep](https://docs.semgrep.dev/licensing) | Its licenses | Copyright Semgrep: a short quote |
