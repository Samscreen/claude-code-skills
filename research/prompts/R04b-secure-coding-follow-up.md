# RESEARCH RUN R04b: Secure coding, what R04 didn't reach

For the repository rmccann-hub/claude-code-skills · Prompt version 2 · Updated 24 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professional developers will judge it, so it must be current, precise and sourced. Today is 24 December 2026.

This run informs two existing modules: secure-coding and input-handling. They already cover password hashing, sessions, access checks, security logging and general input validation. OAuth, JWT, CORS, web headers and cookies, package supply chain and software licenses are covered elsewhere, so leave them out.

## Rules

1. Primary sources first: official documentation, specifications, standards bodies, original papers, and each project's own release notes and advisories. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, with its section number where there is one, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. For every study, give the design, sample, effect size and limits, and say whether it's peer-reviewed. Label a vendor's own figures as the vendor's.
7. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
8. Don't use document-sharing sites or unofficial copies of paid standards.
9. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R04b · FORM: research-result v1
Save as: R04b-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Tools: | Tool | Purpose | Current version | Released | Install or run command | License | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI coding assistants make, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- WebAuthn Level 3 is now a W3C Recommendation. Give its date.
- NIST SP 800-63B-4 (July 2025) accepts synced passkeys at AAL2 but not at AAL3, and caps failed sign-in attempts at 100 per account.
- NIST IR 8547 became final in October 2026. Its draft deprecated quantum-vulnerable public-key algorithms after 2030 and disallowed them after 2035. We haven't checked whether the final kept those dates.
- Chrome, Firefox and Safari all negotiate X25519MLKEM768 by default.
- FIPS 206 (FN-DSA) and the HQC standard aren't final yet.
- Semgrep's maintained rules are no longer under an open source license, and Opengrep is a fork of its engine.

## Questions

### Priority

1. Passkeys, multi-factor sign-in and account recovery: what SP 800-63B-4 says of syncable authenticators, SMS and email codes, limits on failed attempts, and account recovery; the current rules of OWASP's Multifactor Authentication and Forgot Password cheat sheets; and the current version of a maintained WebAuthn server library for Python, Node.js, .NET and Java.
2. Server-side requests to a URL a user supplies (SSRF): OWASP's rules on allow-lists, resolving and checking the address, redirects, DNS rebinding, and cloud metadata endpoints (AWS IMDSv2, Azure, Google Cloud). For Python's requests and httpx, Node's fetch and undici, and .NET's HttpClient: whether each follows redirects by default, and how code can check the resolved IP address before connecting.
3. The security of code that AI assistants and agents write, measured: studies published since July 2025, with method, sample and results; and any controlled measurement of what lowers the flaw rate, such as security instructions in the prompt or a context file, static analysis fed back to the model, or a reviewing agent.
4. Algorithms and key sizes beyond TLS: IR 8547's final transition dates; the current revision of SP 800-131A and its dates for SHA-1, 112-bit security, RSA and ECDSA; the status of FIPS 206 and HQC; which browser and server versions turn hybrid ML-KEM on by default; and official guidance on AES-GCM nonce limits against AES-GCM-SIV or XChaCha20-Poly1305. End with a short table a developer can use: purpose, what to choose today, what to avoid.

### Standard

5. Security review tools: current versions, and cost for public and private repositories, of CodeQL with GitHub code scanning, Semgrep Community Edition and Opengrep with each one's rule license, SonarQube Community Build, and Bandit. Include any independent comparison of what each finds, with its date.
6. Threat modeling a change rather than a whole system: OWASP's Threat Modeling Cheat Sheet and A06:2025's text on threat modeling; the current versions of OWASP Threat Dragon and the Microsoft Threat Modeling Tool; and published accounts or measurements of threat modeling per change or per pull request.
