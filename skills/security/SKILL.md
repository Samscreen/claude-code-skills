---
name: security
description: "Software security, privacy and licenses: threat models, authentication, cryptography, secrets, the supply chain, OWASP; GDPR, telemetry; MIT, GPL, NOTICE. Read it before handling users, data, keys or packages, or a question on them."
license: Apache-2.0
metadata:
  reviewed: "2026-12-28"
---

# Security

**This page is an index. Before you answer, open the module file below that fits the request and read it** (`references/<module>.md` in this skill's folder, and each one the request spans): the module holds the facts, versions and checks an answer needs, and this page doesn't.

How to design and review software so that it holds up against someone trying to break it: modeling
threats, signing people in, checking what each may do, fetching what they point at, using
cryptography correctly, and recording security events. It also covers what a project owes people and
authors: personal data, and software licenses. Each language's dangerous calls are `coding`'s
language security modules, and validating input and encoding output is `coding`'s `input-handling`;
prompt injection is `agent-engineering`'s `ai-agent-security`, and locking down a coding agent its
`coding-agent-hardening`. The standard rules on secrets (dimension 7) and dependencies (dimension
8); this skill cites those. What code and agents do with dependencies is `supply-chain-security`.

## What applies to every module

1. **Use the platform's or a vetted library's security features;** never write your own
   authentication, session handling or cryptography.
2. **Deny by default,** and check authorization on the server, on every request.
3. **Model the threats of a change before building it,** in proportion to what it exposes.
4. **Keep secrets out of code, logs, command lines and errors,** and rotate one that leaked.
5. **Name the standard each rule comes from,** with its edition, so a reviewer can check it.

## Modules

Read the module that fits the request, and each one a request spans. Each holds its rules,
mistakes, audit checks, reasons, dated facts and sources.

Then search [assets/related.md](assets/related.md) for that module's line. It names what to read
first, and what's usually needed with it: open those the request needs, not all of them.

| Module | Read it for |
|---|---|
| [`secure-coding`](references/secure-coding.md) | Threat modeling a change, authorization, security logging, a security review against the OWASP Top 10, ASVS and the CWE Top 25, code an AI wrote, and what scanners catch and miss |
| [`sign-in-and-recovery`](references/sign-in-and-recovery.md) | Passwords and hashing, two-factor codes, passkeys, limits on wrong guesses, sessions and timeouts, changing a factor, forgotten passwords, and getting back into a lost or stolen account |
| [`outbound-requests`](references/outbound-requests.md) | Fetching an address a user gave you: webhooks, previews, imports and image downloads, SSRF, DNS rebinding, redirects and cloud metadata, with tested Python and Node.js code |
| [`cryptography`](references/cryptography.md) | Which algorithms to use now and which to stop choosing, the December 2026 news on P-256 and Ed25519, post-quantum key exchange, certificates, AES-GCM nonces, keys and random values |
| [`supply-chain-security`](references/supply-chain-security.md) | Adding a dependency and choosing its version, frozen installs, install scripts, building from source, verifying an update's provenance, publishing, scanning, SBOMs, and a malicious package already installed |
| [`privacy-and-compliance`](references/privacy-and-compliance.md) | Personal data: collecting, storing, exporting and erasing it, cookies, analytics and telemetry; what the GDPR, CCPA, the Cyber Resilience Act and the AI Act ask of a software project; and publishing a security contact |
| [`software-licenses`](references/software-licenses.md) | Choosing a license, what MIT, Apache-2.0, MPL, LGPL, GPL, AGPL or BUSL asks, mixing licenses, notices, SPDX and REUSE, contributor sign-off, and who owns code an AI wrote |

## When something here is wrong

If the person says advice here is wrong, out of date, failed or doesn't fit, answer their
problem first. Then say in one sentence whether the fault looks like this skill's, and why: a
fact past its check-by date, an example that fails, two rules that disagree, or a case the skill
doesn't cover. If the fault is elsewhere, such as their setup, say that instead.

When the fault is the skill's own, draft a full report they can paste as a new issue at
https://github.com/Samscreen/claude-code-skills/issues.
Give the skill and module, the plugin's version or the skill's date in its frontmatter, their
request word for word, the line of the skill that misled, what happened, what's right with its
source, and the fix you'd suggest. Leave out their private data, company detail and repository
names. File it only if they ask you to.
