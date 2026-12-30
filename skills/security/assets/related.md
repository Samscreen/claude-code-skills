# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

A name in brackets is the skill that holds it. If you don't have that skill, say so and go on.

- `secure-coding` **With:** `input-handling` (coding): validating input as part of a security
  review; `sign-in-and-recovery`: sign-in and sessions within a security review; `web-security`
  (coding): script injection found in a security review. **See:** `ai-code-review`
  (agent-engineering), `bash-security` (coding), `c-security` (coding), `cryptography`,
  `csharp-security` (coding), `javascript-security` (coding), `logging-and-observability` (coding),
  `outbound-requests`, `powershell-security` (coding), `python-security` (coding),
  `supply-chain-security`.
- `sign-in-and-recovery` **With:** `cryptography`: session tokens, password hashes and random
  values; `http-headers-and-cookies` (coding): session cookies and how long they last;
  `secure-coding`: sign-in and sessions within a security review. **See:**
  `active-directory-security` (operations), `api-patterns` (architecture), `microsoft-365-admin`
  (operations), `python-security` (coding), `python-web-apps` (coding).
- `outbound-requests` **With:** `input-handling` (coding): checking a URL before fetching it;
  `python-http-clients` (coding): fetching an address safely, with limits and redirects. **See:**
  `ai-agent-security` (agent-engineering), `cloud` (operations), `networking-security` (operations),
  `python-security` (coding), `secure-coding`.
- `cryptography` **With:** `sign-in-and-recovery`: session tokens, password hashes and random
  values. **See:** `networking-security` (operations), `python-security` (coding), `secure-coding`,
  `supply-chain-security`, `windows-admin` (operations).
- `supply-chain-security` **See:** `action-pinning` (git-workflows), `actions-security`
  (git-workflows), `cpp-coding` (coding), `cryptography`, `csharp-coding` (coding), `go-coding`
  (coding), `infrastructure-as-code` (operations), `java-coding` (coding), `keeping-current`
  (project-bootstrap-and-audit), `kotlin-coding` (coding), `leaked-data` (git-workflows),
  `linux-app-shipping` (coding), `model-choice` (agent-engineering), `php-coding` (coding),
  `privacy-and-compliance`, `python-coding` (coding), `python-packaging` (coding), `python-security`
  (coding), `ruby-coding` (coding), `rust-coding` (coding), `secure-coding`, `software-licenses`.
- `privacy-and-compliance` **See:** `digital-and-embedded-systems` (computer-science), `leaked-data`
  (git-workflows), `logging-and-observability` (coding), `multimodal-pipelines` (agent-engineering),
  `supply-chain-security`, `telemetry-setup` (coding), `testing-with-people` (user-experience).
- `software-licenses` **See:** `keeping-a-fork` (git-workflows), `linux-app-shipping` (coding),
  `python-packaging` (coding), `supply-chain-security`, `type-and-fonts` (visual-design),
  `windows-and-linux` (coding), `windows-desktop-apps` (coding).
