# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

The skill that holds a module is in brackets after it, or before a list of them. If you don't have
that skill, say so and go on.

- `secure-coding` **With:** `input-handling` (coding): validating input as part of a security review; `sign-in-and-recovery`: sign-in and sessions within a security review; `web-security` (coding): script injection found in a security review. **See:** `cryptography`, `outbound-requests`, `supply-chain-security`; agent-engineering: `ai-code-review`; coding: `bash-security`, `c-security`, `csharp-security`, `javascript-security`, `logging-and-observability`, `powershell-security`, `python-security`.
- `sign-in-and-recovery` **With:** `cryptography`: session tokens, password hashes and random values; `http-headers-and-cookies` (coding): session cookies and how long they last; `secure-coding`: sign-in and sessions within a security review. **See:** operations: `active-directory-security`, `microsoft-365-admin`; architecture: `api-patterns`; coding: `python-security`, `python-web-apps`.
- `outbound-requests` **With:** `input-handling` (coding): checking a URL before fetching it; `python-http-clients` (coding): fetching an address safely, with limits and redirects. **See:** `secure-coding`; agent-engineering: `ai-agent-security`; operations: `cloud`, `networking-security`; coding: `python-security`.
- `cryptography` **With:** `sign-in-and-recovery`: session tokens, password hashes and random values. **See:** `secure-coding`, `supply-chain-security`; operations: `networking-security`, `windows-admin`; coding: `python-security`.
- `supply-chain-security` **See:** `cryptography`, `privacy-and-compliance`, `secure-coding`, `software-licenses`; git-workflows: `action-pinning`, `actions-security`, `leaked-data`; coding: `cpp-coding`, `csharp-coding`, `go-coding`, `java-coding`, `kotlin-coding`, `linux-app-shipping`, `php-coding`, `python-coding`, `python-packaging`, `python-security`, `ruby-coding`, `rust-coding`; operations: `infrastructure-as-code`; project-bootstrap-and-audit: `keeping-current`; agent-engineering: `model-choice`.
- `privacy-and-compliance` **See:** `supply-chain-security`; computer-science: `digital-and-embedded-systems`; git-workflows: `leaked-data`; coding: `logging-and-observability`, `telemetry-setup`; agent-engineering: `multimodal-pipelines`; user-experience: `testing-with-people`.
- `software-licenses` **See:** `supply-chain-security`; git-workflows: `keeping-a-fork`; coding: `linux-app-shipping`, `python-packaging`, `windows-and-linux`, `windows-desktop-apps`; visual-design: `type-and-fonts`.
