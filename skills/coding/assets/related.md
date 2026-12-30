# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

A name in brackets is the skill that holds it. If you don't have that skill, say so and go on.

- `python-coding` **With:** `python-security`: Python programs that take input from outside;
  `python-versions`: Python code that moves to a newer version. **See:** `code-style`,
  `error-handling`, `excel-master` (business-apps), `internationalization`,
  `performance-and-concurrency` (performance), `python-http-clients`, `repo-structure`
  (architecture), `supply-chain-security` (security), `testing-patterns` (testing), `types`,
  `windows-and-linux`, `word-documents` (business-apps). **Leads to:** `python-packaging`,
  `python-web-apps`.
- `python-security` **With:** `python-coding`: Python programs that take input from outside.
  **See:** `config-formats`, `cryptography` (security), `data-intake` (data), `input-handling`,
  `outbound-requests` (security), `secure-coding` (security), `sign-in-and-recovery` (security),
  `sql-craftsman` (data), `supply-chain-security` (security), `web-security`.
- `python-versions` **With:** `python-coding`: Python code that moves to a newer version. **See:**
  `legacy-languages`, `performance-and-concurrency` (performance), `python-packaging`,
  `resource-budgets` (performance).
- `python-packaging` **First:** `python-coding`: pyproject.toml, uv and the src layout. **With:**
  `releases-and-versions` (git-workflows): version numbers and tags for a published package.
  **See:** `linux-app-shipping`, `python-versions`, `software-licenses` (security),
  `supply-chain-security` (security), `windows-app-shipping`.
- `python-web-apps` **First:** `python-coding`: project setup, types, encodings and time zones.
  **With:** `from-request-to-tool` (architecture): building the web app that replaces a spreadsheet;
  `internal-tools-on-windows` (operations): writing an in-house web app and running it on Windows;
  `web-security`: attacks on a small web app's pages and forms. **See:** `configuration`,
  `error-responses`, `load-testing` (testing), `sign-in-and-recovery` (security), `staying-up`
  (operations), `web-speed` (performance).
- `python-http-clients` **With:** `error-handling`: retries and time limits on HTTP calls;
  `outbound-requests` (security): fetching an address safely, with limits and redirects. **See:**
  `data-intake` (data), `error-responses`, `microsoft-365-automation` (business-apps),
  `python-coding`, `slow-dependencies`.
- `javascript-coding` **With:** `javascript-security`: Node.js programs that take input from
  outside. **See:** `code-style`, `google-sheets-and-apps-script` (business-apps), `html-coding`,
  `types`, `web-security`. **Leads to:** `office-scripts-and-add-ins` (business-apps).
- `javascript-security` **With:** `javascript-coding`: Node.js programs that take input from
  outside. **See:** `input-handling`, `secure-coding` (security), `sql-craftsman` (data),
  `web-security`.
- `html-coding` **With:** `forms` (user-experience): a web form's markup, bounds and CSRF
  protection; `web-security`: pages and forms that show what people typed. **See:**
  `internationalization`, `javascript-coding`, `tables-and-grids` (user-experience), `visual-theme`
  (visual-design). **Leads to:** `accessibility` (visual-design), `web-platform-features`.
- `web-security` **With:** `html-coding`: pages and forms that show what people typed;
  `http-headers-and-cookies`: the content policy and other headers, set together; `input-handling`:
  escaping or cleaning text shown in a page; `python-web-apps`: attacks on a small web app's pages
  and forms; `secure-coding` (security): script injection found in a security review. **See:**
  `javascript-coding`, `javascript-security`, `php-coding`, `python-security`, `ruby-coding`.
- `http-headers-and-cookies` **With:** `sign-in-and-recovery` (security): session cookies and how
  long they last; `web-security`: the content policy and other headers, set together. **See:**
  `web-speed` (performance).
- `web-platform-features` **First:** `html-coding`: semantic markup and the floor every page needs.
  **See:** `web-speed` (performance).
- `csharp-coding` **With:** `csharp-security`: C# projects that handle data from outside;
  `epicor-kinetic` (business-apps): C# in BPM directives and Epicor Functions;
  `windows-desktop-apps`: the C# side of a Windows desktop program. **See:** `code-style`,
  `solidworks-automation` (business-apps), `supply-chain-security` (security), `types`,
  `windows-app-shipping`.
- `csharp-security` **With:** `csharp-coding`: C# projects that handle data from outside. **See:**
  `input-handling`, `secure-coding` (security), `sql-craftsman` (data).
- `windows-desktop-apps` **With:** `csharp-coding`: the C# side of a Windows desktop program;
  `windows-and-dialogs` (user-experience): how a desktop program's windows and dialogs behave;
  `windows-app-shipping`: a Windows program: how it installs and how it behaves. **See:**
  `dark-mode` (visual-design), `interface-patterns` (user-experience), `software-licenses`
  (security), `windows-and-linux`, `windows-program-cost` (performance).
- `windows-app-shipping` **With:** `windows-desktop-apps`: a Windows program: how it installs and
  how it behaves. **See:** `c-msvc`, `careful-rollout` (git-workflows), `crash-reporting`
  (user-experience), `csharp-coding`, `linux-app-shipping`, `python-packaging`,
  `releases-and-versions` (git-workflows), `resource-budgets` (performance), `windows-and-linux`,
  `windows-program-cost` (performance).
- `linux-app-shipping` **See:** `linux` (operations), `python-packaging`, `release-notes`
  (user-experience), `software-licenses` (security), `supply-chain-security` (security),
  `windows-and-linux`, `windows-app-shipping`.
- `powershell-scripts` **With:** `powershell-security`: PowerShell scripts that hold credentials or
  take input; `windows-admin` (operations): scripts that change Windows servers and accounts.
  **See:** `code-style`, `command-line-interfaces` (user-experience), `error-handling`,
  `legacy-languages`, `microsoft-365-automation` (business-apps), `windows-and-linux`.
- `powershell-security` **With:** `powershell-scripts`: PowerShell scripts that hold credentials or
  take input. **See:** `input-handling`, `secure-coding` (security), `windows-admin` (operations).
- `bash-coding` **See:** `code-style`, `docker-containers` (operations), `windows-and-linux`.
  **Leads to:** `bash-security`.
- `bash-security` **First:** `bash-coding`: quoting, globs and exit handling in shell scripts.
  **See:** `command-line-interfaces` (user-experience), `input-handling`, `secure-coding`
  (security).
- `c-coding` **With:** `c-build`: warnings, sanitizers and the C mistakes they catch. **See:**
  `c-testing`. **Leads to:** `c-msvc`, `c-security`, `digital-and-embedded-systems`
  (computer-science).
- `c-build` **With:** `c-coding`: warnings, sanitizers and the C mistakes they catch. **See:**
  `performance-and-concurrency` (performance). **Leads to:** `c-msvc`, `c-testing`.
- `c-testing` **First:** `c-build`: Meson, sanitizers and coverage builds the tests run on. **See:**
  `c-coding`, `c-msvc`, `testing-patterns` (testing).
- `c-msvc` **First:** `c-build`: Meson, warning gates and hardening flags in general; `c-coding`:
  the C standard and undefined behavior before porting. **See:** `c-security`, `c-testing`,
  `windows-app-shipping`.
- `c-security` **First:** `c-coding`: undefined behavior, ownership and bounds in C. **See:**
  `c-msvc`, `digital-and-embedded-systems` (computer-science), `input-handling`, `secure-coding`
  (security).
- `go-coding` **With:** `performance-and-concurrency` (performance): goroutines, contexts and the
  race detector. **See:** `error-handling`, `supply-chain-security` (security).
- `rust-coding` **See:** `error-handling`, `performance-and-concurrency` (performance),
  `supply-chain-security` (security).
- `cpp-coding` **See:** `error-handling`, `performance-and-concurrency` (performance),
  `supply-chain-security` (security).
- `code-style` **See:** `bash-coding`, `complexity-and-duplication`, `csharp-coding`,
  `javascript-coding`, `powershell-scripts`, `python-coding`, `repo-structure` (architecture),
  `types`, `vba-coding`.
- `complexity-and-duplication` **See:** `code-style`.
- `types` **With:** `input-handling`: turning outside data into types you can trust. **See:**
  `code-style`, `config-formats`, `csharp-coding`, `javascript-coding`, `languages-and-parsers`
  (computer-science), `python-coding`.
- `input-handling` **With:** `outbound-requests` (security): checking a URL before fetching it;
  `secure-coding` (security): validating input as part of a security review; `types`: turning
  outside data into types you can trust; `web-security`: escaping or cleaning text shown in a page.
  **See:** `ai-agent-security` (agent-engineering), `bash-security`, `c-security`,
  `command-line-interfaces` (user-experience), `config-formats`, `csharp-security`, `data-intake`
  (data), `error-handling`, `internationalization`, `javascript-security`, `languages-and-parsers`
  (computer-science), `logging-and-observability`, `php-coding`, `powershell-security`,
  `python-security`, `ruby-coding`.
- `configuration` **With:** `careful-rollout` (git-workflows): feature flags: reading, switching and
  removing them; `command-line-interfaces` (user-experience): flags, environment and files, and
  which one wins; `config-formats`: settings files: their format and how they're loaded. **See:**
  `error-handling`, `python-web-apps`, `windows-and-linux`.
- `windows-and-linux` **See:** `bash-coding`, `configuration`, `linux-app-shipping`, `linux`
  (operations), `mixed-windows-linux` (operations), `operating-systems` (computer-science),
  `powershell-scripts`, `python-coding`, `software-licenses` (security), `windows-app-shipping`,
  `windows-desktop-apps`.
- `config-formats` **With:** `configuration`: settings files: their format and how they're loaded.
  **See:** `input-handling`, `java-coding`, `languages-and-parsers` (computer-science),
  `python-security`, `ruby-coding`, `types`.
- `error-handling` **With:** `command-line-interfaces` (user-experience): exit codes and messages a
  script can rely on; `error-responses`: what the program does, and what the person is told;
  `logging-and-observability`: what to catch, and what to record about it; `python-http-clients`:
  retries and time limits on HTTP calls. **See:** `caching` (performance), `configuration`,
  `cpp-coding`, `go-coding`, `input-handling`, `java-coding`, `kotlin-coding`, `operating-systems`
  (computer-science), `performance-and-concurrency` (performance), `php-coding`,
  `powershell-scripts`, `python-coding`, `ruby-coding`, `rust-coding`. **Leads to:**
  `distributed-systems` (computer-science), `slow-dependencies`.
- `slow-dependencies` **First:** `error-handling`: retries, backoff and timeouts that breakers build
  on. **With:** `caching` (performance): serving an old value while its source is down. **See:**
  `distributed-systems` (computer-science), `error-responses`, `keeping-current`
  (project-bootstrap-and-audit), `load-testing` (testing), `python-http-clients`.
- `logging-and-observability` **With:** `error-handling`: what to catch, and what to record about
  it. **See:** `caching` (performance), `feedback-loop` (user-experience), `input-handling`,
  `log-analysis` (operations), `privacy-and-compliance` (security), `secure-coding` (security).
  **Leads to:** `logging-libraries`, `telemetry-setup`.
- `telemetry-setup` **First:** `logging-and-observability`: what to log, levels, sampling and
  alerts. **See:** `logging-libraries`, `privacy-and-compliance` (security).
- `logging-libraries` **First:** `logging-and-observability`: what to log, at which level, and what
  to keep out. **See:** `java-coding`, `php-coding`, `ruby-coding`, `telemetry-setup`.
- `error-responses` **With:** `api-patterns` (architecture): status codes and error bodies an API's
  clients can use; `error-handling`: what the program does, and what the person is told; `forms`
  (user-experience): the message shown when an answer is refused. **See:** `interface-text`
  (user-experience), `java-coding`, `python-http-clients`, `python-web-apps`, `slow-dependencies`,
  `user-help` (user-experience).
- `vba-coding` **With:** `office-scripts-and-add-ins` (business-apps): keeping a macro or moving it
  to a script; `solidworks-automation` (business-apps): SOLIDWORKS macros and the VBA they're
  written in. **See:** `code-style`, `excel-master` (business-apps), `excel-modeling`
  (business-apps), `google-sheets-and-apps-script` (business-apps), `legacy-languages`,
  `word-documents` (business-apps).
- `php-coding` **See:** `error-handling`, `input-handling`, `logging-libraries`,
  `supply-chain-security` (security), `web-security`.
- `ruby-coding` **See:** `config-formats`, `error-handling`, `input-handling`, `logging-libraries`,
  `supply-chain-security` (security), `web-security`.
- `java-coding` **See:** `config-formats`, `error-handling`, `error-responses`, `kotlin-coding`,
  `logging-libraries`, `performance-and-concurrency` (performance), `supply-chain-security`
  (security).
- `kotlin-coding` **See:** `error-handling`, `java-coding`, `performance-and-concurrency`
  (performance), `supply-chain-security` (security), `testing-patterns` (testing).
- `legacy-languages` **With:** `legacy-modernization` (architecture): what old code does, and how to
  move off it. **See:** `powershell-scripts`, `python-versions`, `vba-coding`.
- `internationalization` **See:** `accessibility` (visual-design), `html-coding`, `input-handling`,
  `interface-text` (user-experience), `python-coding`.
