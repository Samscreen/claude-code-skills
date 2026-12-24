# Sign-in and recovery

Read this for how people get into an account and back into it: storing passwords and choosing
password rules, limiting guesses, one-time codes and authenticator apps, passkeys and WebAuthn,
sessions, password reset, recovery codes, and taking an account back after it was stolen.

What each user may do once signed in, and the review of a change as a whole, are
`secure-coding`'s. Generating keys, tokens and random values is `cryptography`'s. OAuth and
tokens between services are the architecture skill's `api-patterns`.

## Rules

1. **Use the framework's sign-in or an identity provider's,** never your own (fact
   `sec-premade-auth`), with no default credentials shipped.
2. **Hash passwords with Argon2id at OWASP's minimums or above** (fact `sec-pw-hash`), and set
   password rules by NIST SP 800-63B-4 (fact `sec-nist-passwords`).
3. **Limit guesses per account, on every route in:** sign-in, code entry, reset and recovery
   (fact `signin-limit`).
4. **Offer passkeys first, and require MFA of everyone who can use it,** administrators before
   anyone (fact `sec-mfa`).
5. **Ask for user verification when a passkey stands alone, and check the flag that comes back**
   (fact `signin-passkey-uv`).
6. **Never fall back quietly to a weaker method.** Each fallback is a decision, written down and
   logged (fact `signin-fallback`).
7. **Keep sessions on the server,** with a new ID at sign-in and every privilege change, and
   timeouts the server enforces (fact `sec-sessions`).
8. **Treat recovery as a second front door.** An account is only as strong as its weakest way
   back in.
9. **Ask for an existing factor again before changing a password, factor or recovery address,**
   and tell the person through an address that was there before (fact `signin-change-factor`).
10. **Answer the same way, in the same time, whether or not the account exists** (fact
    `signin-same-answer`).

### Passwords

- **Hash:** Argon2id; else scrypt; bcrypt for legacy systems, with its 72-byte input limit
  enforced; PBKDF2 only where FIPS-140 is required. Store the parameters with each hash, and
  re-hash at the next sign-in when they rise.
- **Rules:** at least 15 characters where the password is the only factor, no composition rules,
  no forced periodic change, and a blocklist check that says why a password was refused.

### Limiting guesses

- **Count failures against the account, not only the address they came from,** since an attacker
  has many addresses. NIST's ceiling is 100 in a row for one authenticator; go lower.
- **Slow down before locking out:** growing delays, a bot check, then a lock with a way back.
  A hard lock after a few tries lets a stranger lock anyone out.
- **Count every route together.** A limit on the web form means nothing if the API has none.

### One-time codes and apps

- **Codes sent out:** from a CSPRNG, short-lived, usable once, never logged, and replaced when a
  new one is sent. Email isn't an out-of-band factor to NIST, and text messages are its one
  restricted kind (facts `signin-email`, `signin-sms`).
- **Authenticator apps (TOTP):** encrypt the seed, accept the current step and at most the one
  before, and refuse a code already used, in one atomic step.
- **A code can be phished; a passkey can't.** Don't count codes as phishing-resistant.

### Passkeys

- **Use a maintained server library** for the ceremony. Current ones include
  `@simplewebauthn/server` for Node.js, `webauthn` for Python, `webauthn-server-core` for Java,
  and `Fido2` for .NET. Read the version from the registry on the day.
- **The library doesn't do these; your code does:**
  - a random challenge of at least 16 bytes, stored on the server, used once, expiring, and tied
    to the session, the account and whether it's registration or sign-in;
  - the relying-party ID and an exact list of origins, from configuration, never from a header;
  - the account from the server's own record of the ceremony, never from the client;
  - `userVerification: "required"` where the passkey replaces a password, and a refusal when the
    result says the user wasn't verified. A touch alone isn't a second factor.
- **Let people register two or more, name them, and remove them,** and refuse to remove the last
  way in. A counter that goes backwards is a warning to record, not a reason to lock someone out.
- **Synced passkeys suit the public.** They can't meet NIST's highest level, AAL3 (fact
  `signin-synced`); use device-bound keys there.
- **Plan the algorithm's replacement.** Store each credential's algorithm. ES256
  passkeys use P-256, which `cryptography` says to move off; changing one means registering anew.

### Reset and recovery

- **Reset links:** a long random token, stored hashed, used once, expiring, tied to one account,
  sent over HTTPS to a page that sends no referrer. Build the link from configuration, never the
  `Host` header.
- **A reset changes the password and nothing else.** Don't sign the person in, still ask for
  their second factor, end other sessions or offer to, and send a notice without the password.
- **Recovery codes:** give them at setup, 64 bits or more (fact `signin-recovery-code`), used
  once, stored hashed, guesses limited, replaceable.
- **Losing a second factor takes more than an email link.** For an account with MFA, NIST asks for
  two codes from different methods, one code and another factor, or proof of identity again
  (fact `signin-recovery-aal2`).
- **Security questions never stand alone.**
- **Taking back a stolen account:** don't trust recovery details added lately (fact
  `signin-compromise`). End every session and outstanding link, review factors, tokens and
  connected apps, and notify every address on file, old ones included.

## Mistakes

- **MFA on the web page and not on the API** or the old mobile sign-in.
- **A passkey accepted with user presence alone** as if it were two factors.
- **A failed passkey that offers "email me a code",** which is what a phishing page is after.
- **Support staff who reset MFA on a phone call.** That's a recovery route: give it a written
  check, a delay and a notice.
- **Work factors from an old copy of the cheat sheet.** They rise; use fact `sec-pw-hash`.
- **"No account with that email"** on the reset page, or a reply that comes back faster.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Passwords in plain text or a fast hash | The call that stores one: none, MD5, SHA-1, SHA-256 | `BLOCKER` | Argon2id, re-hashed at next sign-in |
| Hand-written sign-in, session tokens or reset links | Token and cookie code of its own | `GAP`; `BLOCKER` where a flaw is found | The framework's or an identity provider's |
| No MFA for administrators | Admin sign-in, every route | `GAP` | Require it |
| No limit on guesses | Sign-in, code, reset and recovery handlers | `GAP`; `BLOCKER` for a six-digit code | A per-account limit |
| Passkey user verification not checked | The verify call's options, and the flag's use | `GAP` | Require it, refuse without it |
| Challenge or origin from the client | Where the expected values come from | `BLOCKER` | The server's record and configuration |
| Reset token stored plain, reusable or unexpiring | The reset table | `BLOCKER` | Hash, single use, expiry |
| Session ID kept across sign-in, or timeouts only in the client | Session setup and expiry | `GAP` | Renew the ID; time out on the server |
| Factor or recovery address changed on the session alone | The settings handlers | `GAP` | Ask for an existing factor; notify the old address |

## Why

### The platform's sign-in, and Argon2id

- **The reason:** Authentication Failures stay at A07:2025, with session fixation and
  hard-coded credentials among its causes. A fast hash lets a stolen table be guessed at GPU
  speed; a memory-hard one makes each guess costly.
- **What others do:** NIST asks for a salted, approved one-way function, not a memory-hard one,
  so PBKDF2 meets it; OWASP prefers Argon2id.
- **What it costs:** a provider is a dependency, and Argon2id spends memory per sign-in.
- **When to choose differently:** PBKDF2 where FIPS-140 rules.

### Passkeys first

- **The reason:** the browser signs only for the site it's on, so a copied page gets nothing.
- **What others do:** text messages, which reach everyone, and which NIST restricts.
- **What it costs:** recovery has to be built well, because people lose devices.
- **When to choose differently:** shared kiosks and older hardware keep another factor.

### Strong recovery

- **The reason:** an attacker takes the easiest route, and that's usually the forgotten-password
  link or the help desk.
- **What it costs:** some people wait longer to get back in.
- **When to choose differently:** an account with nothing to lose can recover by email.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `sec-premade-auth` | Use a premade authentication system | [A07:2025](https://owasp.org/Top10/2025/A07_2025-Authentication_Failures/) | "Ideally, use a premade, well-trusted system to handle authentication, identity, and session management." | 2026-11-11 | 2027-05-11 |
| `sec-pw-hash` | Argon2id: 19 MiB, t=2, p=1; PBKDF2: 600,000 | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) | "Use Argon2id with a minimum configuration of 19 MiB of memory, an iteration count of 2, and 1 degree of parallelism." and "use PBKDF2 with a work factor of 600,000 or more" | 2026-11-11 | 2027-05-11 |
| `sec-nist-passwords` | 15 characters alone; no composition rules or periodic change | [NIST](https://pages.nist.gov/800-63-4/sp800-63b/authenticators/) | "to be a minimum of 15 characters in length" and "Other composition requirements for passwords SHALL NOT be imposed." and "SHALL NOT require subscribers to change passwords periodically" | 2026-12-24 | 2027-06-24 |
| `sec-mfa` | MFA for everyone, OWASP's rule | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html) | "Require some form of MFA for all users." | 2026-12-24 | 2027-06-24 |
| `sec-sessions` | New ID at privilege changes; server-side timeouts | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) | "after any privilege level change" and "Session timeout management and expiration must be enforced server-side." | 2026-11-11 | 2027-05-11 |
| `signin-limit` | At most 100 failures in a row per authenticator | [NIST](https://pages.nist.gov/800-63-4/sp800-63b/authenticators/) | "The limit of 100 attempts is an upper bound" | 2026-12-24 | 2027-06-24 |
| `signin-email` | Email isn't an out-of-band factor | [NIST](https://pages.nist.gov/800-63-4/sp800-63b/authenticators/) | "Email SHALL NOT be used for out-of-band authentication" | 2026-12-24 | 2027-06-24 |
| `signin-sms` | Codes by phone network are restricted | [NIST](https://pages.nist.gov/800-63-4/sp800-63b/authenticators/) | "Use of the PSTN for out-of-band verification is restricted" | 2026-12-24 | 2027-06-24 |
| `signin-synced` | No synced passkeys at AAL3 | [NIST](https://pages.nist.gov/800-63-4/sp800-63b/aal/) | "syncable authenticators SHALL NOT be used at AAL3" | 2026-12-24 | 2027-06-24 |
| `signin-webauthn` | WebAuthn Level 3 is the current Recommendation | [W3C](https://www.w3.org/TR/webauthn-3/) | "W3C Recommendation, 25 August 2026" | 2026-12-24 | 2027-06-24 |
| `signin-passkey-uv` | Verification is asked for and checked | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Passkey_Security_Cheat_Sheet.html) | "the RP must request UV and verify the returned UV flag" and "at least 16 random bytes" | 2026-12-24 | 2027-06-24 |
| `signin-fallback` | No quiet fallback | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Passkey_Security_Cheat_Sheet.html) | "A failed passkey ceremony must not silently fall back to a weaker method." | 2026-12-24 | 2027-06-24 |
| `signin-change-factor` | An existing factor before changing one | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html) | "reauthentication with an existing enrolled factor" | 2026-12-24 | 2027-06-24 |
| `signin-same-answer` | A generic reply | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html) | "an application must respond with a generic error message regardless of whether" | 2026-12-24 | 2027-06-24 |
| `signin-recovery-code` | 64 bits, stored hashed | [NIST](https://pages.nist.gov/800-63-4/sp800-63b/events/) | "SHALL include at least 64 bits from an approved random bit generator" | 2026-12-24 | 2027-06-24 |
| `signin-code-life` | How long a sent recovery code lasts, at most | [NIST](https://pages.nist.gov/800-63-4/sp800-63b/events/) | "10 minutes when sent via text message or voice" and "24 hours when sent to an email address" | 2026-12-24 | 2027-06-24 |
| `signin-recovery-aal2` | Recovery for an account with MFA | [NIST](https://pages.nist.gov/800-63-4/sp800-63b/events/) | "Two recovery codes obtained using different methods from the set" | 2026-12-24 | 2027-06-24 |
| `signin-compromise` | Recent recovery details aren't proof | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html) | "Do not rely solely on recently added or changed recovery information." | 2026-12-24 | 2027-06-24 |

## Sources

| Source | Used for | License |
|---|---|---|
| [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b/) | Passwords, limits, codes, recovery | NIST publication: our own words, short quotes |
| [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) | MFA, passkeys, sessions, reset and recovery | CC BY-SA 4.0: brief quotes with attribution, our own words otherwise |
| [OWASP Top 10:2025](https://owasp.org/Top10/2025/) | Authentication Failures | CC BY 3.0: short quotes with attribution |
| [W3C WebAuthn Level 3](https://www.w3.org/TR/webauthn-3/) | Its status | W3C Document License: a short quote |
