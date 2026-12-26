# Cryptography

Read this before choosing or reviewing an algorithm, a key size, a certificate or key type, a TLS
setting, a nonce or a random value, and for moving to post-quantum cryptography: what to use now,
what to move off, and by when.

Storing passwords is `sign-in-and-recovery`'s. Where keys and secrets live is the standard's
dimension 7, *Secrets, security and data classification*. Signing what you ship is
`supply-chain-security`'s, and a certificate from Windows' own authority is `operations`'
`windows-admin`. Getting and renewing a public server certificate isn't covered yet.

## Rules

1. **Use a vetted library's high-level cryptography; never design or assemble your own** (fact
   `sec-crypto`).
2. **Take every security value from a CSPRNG:** tokens, keys, nonces, session IDs, reset links
   (fact `sec-csprng`).
3. **Encrypt with authenticated encryption,** AES-256-GCM or ChaCha20-Poly1305, and never use a
   nonce twice with one key (facts `sec-a04`, `crypto-reuse`).
4. **Use TLS 1.3 with the hybrid key exchange X25519MLKEM768, and check it's what you got.** It's
   the one post-quantum step nearly everyone can take today.
5. **Start nothing new on 256-bit elliptic curves alone:** P-256, X25519, Ed25519. NSA told its
   own systems' owners in December 2026 to look for them and move (fact `crypto-nsa`).
6. **Where post-quantum isn't available yet, use P-384 or RSA-3072 as a stopgap,** and write down
   what would replace it.
7. **Know where your cryptography is:** certificates, SSH and signing keys, tokens, stored data's
   key wrapping. List the algorithm, the owner and how it gets replaced.
8. **Make the algorithm a setting with a version beside the data,** so changing it isn't a
   rewrite.
9. **Keep keys apart from what they protect,** in a key manager, and be able to rotate them.

### What to use

| Job | Use | Stopgap | Move off |
|---|---|---|---|
| TLS key exchange | X25519MLKEM768, or SecP384r1MLKEM1024 | P-384 | X25519, P-256 or RSA alone |
| Signatures and certificates | ML-DSA-65 where every verifier has it | P-384, RSA-3072 or more | P-256, Ed25519, RSA-2048 |
| SSH host and user keys | `ssh-mldsa44-ed25519`, from OpenSSH 10.6 | RSA-3072 or more | ECDSA P-256; Ed25519 next |
| Encrypting data | AES-256-GCM, ChaCha20-Poly1305 | AES-128-GCM | ECB, CBC without a MAC, 3DES |
| Wrapping a data key | A symmetric key in a key manager | RSA-3072 with OAEP | P-256, RSA-2048 |
| Hashing | SHA-256 or longer, SHA-3 | none | MD5, SHA-1 |
| Tokens you issue and check yourself | HMAC-SHA-256 | none | ES256, `none` |
| Tokens others verify | ES384, or RSA with 3072 bits | none | ES256, EdDSA |

A hybrid holds as long as either half does, so X25519 and Ed25519 are fine inside one.

### What happened in December 2026, and what isn't known

- **2 December:** NSA told national security systems to speed up, and listed curves other than
  P-384 and P-521, and EdDSA, among what to look for. NSA, CISA and the White House's cyber office
  said AI companies had found weaknesses in "some cryptography currently in use", with no
  "immediate and widespread threat" (fact `crypto-joint`).
- **3 December:** NIST said its post-quantum standards stand, and that it "will soon release a
  revised and more aggressive deprecation timeline" (fact `crypto-nist-dec`). Its dates today are
  deprecated after 2030 and disallowed after 2035 (fact `crypto-ir8547`): treat them as the latest.
- **5 December:** Anthropic and OpenAI said they had each found weaknesses "in the underlying
  mathematics", not in the post-quantum standards, and gave no method (fact `crypto-labs`).
- **Nobody official has said that P-256 is broken,** or named a cost to break it. OWASP's cheat
  sheets treat it as broken, and a well-known cryptography engineer reads the NSA list that way
  (fact `crypto-owasp-p256`). Say it as that: a strong signal, not a published attack.
- **Browsers acted.** From 15 March 2027 Chrome stops trusting P-256 keys in the certificate
  authorities behind public sites, and Edge by the same day (facts `crypto-chrome`,
  `crypto-edge`). It's the authority's key, root included, not the site's own. Chrome says private
  authorities on your own network aren't affected; Edge's post doesn't say.

### Turning on hybrid TLS

- **Leave key exchange groups at the platform's default** where it includes the hybrid. A list
  written into code or a config file is what keeps it out.
- **OpenSSL 3.5 and later** offer it by default, as do Go 1.24 and later, unless a curve list is
  set (facts `crypto-openssl`, `sec-go-mlkem`).
- **Windows doesn't.** Windows 11 24H2 and later and Windows Server 2025 have it, off by default
  (fact `crypto-windows`). Group Policy or `Enable-TlsEccCurve` turns it on; keep the classical
  groups after it. Server 2022 has TLS 1.3 without it.
- **Test every hop:** `openssl s_client -connect host:443 -tls1_3 -groups X25519MLKEM768`, from
  OpenSSL 3.5. A proxy or load balancer ends one connection and starts another.
- **The first message grows past one packet,** so test old firewalls and inspection devices.

### Nonces and AES-GCM

- **A repeated nonce breaks GCM badly:** it can expose data and let messages be forged.
- **Random 96-bit nonces are good for 2³² messages under one key** (fact `crypto-gcm-limit`), about
  four billion. Rotate the key well before.
- **Several machines sharing one key** are where counters collide, and so are restored virtual
  machines. Give each its own key, or use AES-GCM-SIV, where a repeat shows only that two messages
  were equal (fact `crypto-siv`).
- **Bind the context:** pass the record's ID, tenant and version as additional data, so
  ciphertext can't be moved to another record.

### Random values

`secrets` in Python (fact `py-secrets`), `crypto.randomBytes()` in Node.js,
`crypto.getRandomValues()` in browsers, `RandomNumberGenerator` in .NET, `SecureRandom` in Java,
`crypto/rand` in Go. Trust a UUID's randomness only where its library documents a CSPRNG.

## Mistakes

- **Waiting for 2030.** What's recorded today can be read once the key exchange falls. Data that
  must stay secret for years comes first.
- **Re-encrypting old files and calling them safe.** A copy already taken keeps its old key wrap.
- **Calling a site post-quantum because of its key exchange.** Its certificate is still classical.
- **Replacing a site's own key and not checking the chain.** The browsers' deadline is about the
  authority's.
- **Dropping every classical group at once,** and locking out older clients.
- **Encrypting with RSA and no OAEP,** or with a raw mode someone wired together.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| A non-cryptographic generator for security values | `Math.random`, `random.`, `System.Random`, `math/rand` near a token or key | `BLOCKER` | The CSPRNG |
| Hand-assembled or deprecated cryptography | ECB, MD5 or SHA-1 for integrity, a constant nonce | `BLOCKER` | The library's authenticated encryption |
| TLS groups or cipher suites hard-coded | `CurvePreferences`, `ssl_ecdh_curve`, cipher lists | `DRIFT` | The platform's defaults |
| No hybrid key exchange on a public site | The `openssl` test above | `GAP` | Upgrade or turn it on |
| A public certificate whose chain has a P-256 authority | Each certificate in the chain | `BLOCKER` for a public site | A new certificate from another chain |
| New keys on P-256 or Ed25519 | Key generation, ACME settings, JWT algorithms | `GAP` | The table above |
| No list of where cryptography is used | Any inventory, with owners | `GAP` | Start with certificates and signing keys |
| One GCM key across many machines with random nonces | Key use and message counts | `GAP` | A key each, or GCM-SIV |

## Why

### Vetted cryptography and a CSPRNG

- **The reason:** OWASP's whole advice on custom algorithms is "Don't do this.", and weak random
  generators are among A04:2025's most common CWEs. Libraries choose modes and nonces, and
  improve their defaults.
- **What it costs:** the library's choices, and keeping up with its releases.
- **When to choose differently:** never for the algorithm. A protocol no library offers needs a
  cryptographer's review.

### Off 256-bit curves before anyone proves why

- **The reason:** an agency that knows more than it says left them off its list, and the
  replacement for key exchange is already in browsers and servers.
- **What others do:** wait for NIST's new dates.
- **What it costs:** larger keys and handshakes, some old clients, and work that has to be done
  before 2030 anyway.
- **When to choose differently:** a short-lived key inside one network can come last. Don't tear
  out working P-256 in a panic: exposed and long-lived uses go first.

### Hybrid, not post-quantum alone

- **The reason:** ML-KEM is young; if it fails, X25519 or P-384 still stands.
- **What others do:** NSA asks its own systems for ML-KEM-1024, and points to the hybrid RFC where
  one is needed.
- **What it costs:** a little more data at each connection.
- **When to choose differently:** a contract or CNSA 2.0 that names the algorithms.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `sec-crypto` | No custom algorithms; authenticated modes | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html) | "Don't do this." and "Where available, authenticated modes should always be used." | 2026-12-24 | 2027-03-24 |
| `sec-a04` | Weak generators; no MD5 or SHA1; no IV reuse | [A04:2025](https://owasp.org/Top10/2025/A04_2025-Cryptographic_Failures/) | "the use of a weak pseudo-random number generator" and "such as MD5, SHA1" and "the IV should never be used twice for a fixed key" | 2026-11-11 | 2027-05-11 |
| `sec-csprng` | A PRNG is never for security | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html) | "they must not be used for anything security critical" | 2026-12-24 | 2027-06-24 |
| `sec-go-mlkem` | Go's hybrid TLS default needs no curve list | [Go 1.24](https://go.dev/doc/go1.24) | "enabled by default when Config.CurvePreferences is nil." | 2026-11-11 | 2027-02-11 |
| `crypto-nsa` | NSA's list of what to look for, PP-26-4956 | [NSA, a hospital association's copy](https://www.aha.org/system/files/media/file/2026/12/national-security-agency-cybersecurity-advisory-immediate-actions-to-push-toward-post-quantum-december-2026.pdf) | "elliptic curves other than P-384 or P-521 for ECDH or ECDSA, EdDSA" | 2026-12-24 | 2027-02-24 |
| `crypto-joint` | The agencies' statement of 2 December 2026 | [Quoted by Covington](https://www.insideprivacy.com/cybersecurity-2/u-s-government-cybersecurity-agencies-urge-accelerated-transition-to-post-quantum-cryptography-amid-advances-in-artificial-intelligence/) | "do not present an immediate and widespread threat to" | 2026-12-24 | 2027-02-24 |
| `crypto-nist-dec` | NIST will bring its dates forward | [NIST](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security) | "will soon release a revised and more aggressive deprecation timeline that emphasizes PQC deployment" | 2026-12-24 | 2027-01-24 |
| `crypto-labs` | The companies' statement | [Anthropic and OpenAI](https://www.anthropic.com/news/joint-statement-cryptography) | "These findings do not affect NIST’s post-quantum standards" | 2026-12-24 | 2027-02-24 |
| `crypto-owasp-p256` | OWASP's own reading | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.html) | "this series treats P-256 as broken today and deprecates standalone X25519, X448 and EdDSA" | 2026-12-24 | 2027-02-24 |
| `crypto-ir8547` | Deprecated after 2030, disallowed after 2035; ML-KEM-768 the default | [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) | "Deprecated after 2030" and "Disallowed after 2035" and "NIST recommends using ML-KEM-768 as the default parameter set" | 2026-12-24 | 2027-01-24 |
| `crypto-chrome` | Chrome's date for P-256 authorities | [Google](https://blog.google/security/keeping-https-connections-safe-in-chrome/) | "As of March 15, 2027, Chrome intends to stop trusting Certification Authority (CA) keys using ECDSA P-256" and "Chrome will not block P-256 root or intermediate CAs in locally trusted private PKIs" | 2026-12-24 | 2027-02-24 |
| `crypto-edge` | Edge's | [Microsoft](https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/) | "By March 15, 2027, Edge will stop trusting any site certificate that chains to a CA with an ECDSA P-256 key." | 2026-12-24 | 2027-02-24 |
| `crypto-windows` | Windows has hybrid groups, off by default | [Microsoft Learn](https://learn.microsoft.com/en-us/security/saf/foundations/tls-1-3) | "but they are disabled by default" and "Windows Server 2022 supports TLS 1.3 but doesn't offer the hybrid groups." | 2026-12-24 | 2027-02-24 |
| `crypto-openssl` | OpenSSL 3.5's default groups | [OpenSSL](https://raw.githubusercontent.com/openssl/openssl/openssl-3.5/NEWS.md) | "prefer hybrid PQC KEM groups" | 2026-12-24 | 2027-06-24 |
| `crypto-rfc10024` | The hybrid groups for TLS 1.3 | [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.txt) | "X25519MLKEM768" | 2026-12-24 | 2027-06-24 |
| `crypto-openssh` | A hybrid signature key | [OpenSSH 10.6](https://www.openssh.org/releasenotes.html) | "enable hybrid post-quantum ssh-mldsa44-ed25519 signature" | 2026-12-24 | 2027-06-24 |
| `crypto-reuse` | What nonce reuse does | [RFC 8452](https://www.rfc-editor.org/rfc/rfc8452.txt) | "suffer catastrophic failures" | 2026-12-24 | 2027-12-24 |
| `crypto-siv` | What GCM-SIV leaks on a repeat | [RFC 8452](https://www.rfc-editor.org/rfc/rfc8452.txt) | "discloses whether the messages were equal or not" | 2026-12-24 | 2027-12-24 |
| `crypto-gcm-limit` | 2³² messages per key with random nonces | [SP 800-38D](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf) | "The total number of invocations of the authenticated encryption function shall not exceed" | 2026-12-24 | 2027-06-24 |

## Sources

| Source | Used for | License |
|---|---|---|
| [NIST](https://csrc.nist.gov/projects/post-quantum-cryptography) and [NSA](https://www.nsa.gov/) | Timelines, algorithms, limits | US government works: our own words, short quotes |
| [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) | Storage, randomness, post-quantum | CC BY-SA 4.0: brief quotes with attribution, our own words otherwise |
| [OWASP Top 10:2025](https://owasp.org/Top10/2025/) | Cryptographic Failures | CC BY 3.0: short quotes with attribution |
| [IETF RFCs](https://www.rfc-editor.org/) | GCM-SIV, hybrid groups | IETF Trust: short quotes |
| [Microsoft Learn](https://learn.microsoft.com/en-us/security/) | Windows defaults | CC BY 4.0: short quotes |
| [Google](https://blog.google/security/), [Microsoft](https://blogs.windows.com/), [Anthropic](https://www.anthropic.com/news), [Go](https://go.dev/doc/go1.24), [OpenSSL](https://www.openssl.org/), [OpenSSH](https://www.openssh.org/) | Dates and defaults | Copyright their owners, or the project's license: short quotes |
