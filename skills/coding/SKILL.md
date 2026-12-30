---
name: coding
description: "Code in Python, TypeScript, HTML/CSS, C#, PowerShell, Bash, C, Go, Rust, PHP, Ruby, VBA, COBOL; web apps, errors, logging, shipping, time zones. Read it before writing, reviewing or debugging code, and before any code question, even a quick one."
license: Apache-2.0
metadata:
  reviewed: "2026-12-28"
---

# Coding

**This page is an index. Before you answer, open the module file below that fits the request and read it** (`references/<module>.md` in this skill's folder, and each one the request spans): the module holds the facts, versions and checks an answer needs, and this page doesn't.

How to write, review and fix code so that it does what it says, fails loudly when it can't, and
can be read and changed by the next person. Every change meets the contract below, whatever the
language; then read the module for the language at hand. With a shell, run the project's own
checks; in a chat without one, give the person the commands to run.

The project-bootstrap-and-audit standard rules on configuration and process: versions to pin
(its *Language toolchains*), layouts (*Project shapes and layout*), dependencies (dimension 8),
secrets (dimension 7) and CI (dimension 6). This skill cites those rather than restating them,
and covers the code itself.

## What applies to every module

The contract every change meets:

1. **Read before you write.** Read the code around the change, its tests and the project's
   context file (`AGENTS.md` or `CLAUDE.md`), and match what's there: naming, structure, error
   style, comment density.
2. **Make the smallest change that does the job.** An unrelated refactor, rename or reformat goes
   in a change of its own.
3. **Treat text from outside as untrusted.** Input from a user, a file, a network, a device or
   another program is checked at the boundary before it's used. Output is escaped for where it
   lands: a shell, SQL, HTML, a log line or a terminal. Never build a command or a query by
   pasting strings together.
4. **Fail loudly and specifically.** Never swallow an error, and never report success for work
   that didn't happen. Say what failed, with what input, and what to do.
5. **Keep secrets out of code, logs, command lines and examples.** Read them from the
   environment or a secret store. Examples use `CHANGEME`, `example.com` and the RFC 5737
   addresses.
6. **Don't add a dependency for what the platform or the project already does.** Each package is
   code you now run, with all of its own dependencies.
7. **Never write a version, a default or a date from memory.** Take it from the module's Facts,
   the standard's *Language toolchains*, or the project's own pins, and check the source when a
   fact is past its check-by date.
8. **Prove it before you say it's done.** Run the project's own lint, format, type check and tests,
   as its context file lists them. After a bug fix, search for the same mistake elsewhere and say
   what you searched (the `testing` skill's `bug-families`). Report what failed, with the output,
   and never skip, disable or loosen a check to get to green. There are two exceptions. A single
   finding you've checked by hand can be suppressed on its own line, with a comment saying what was
   checked. A rule that flags calls even when they're safe, such as Ruff's `S607`, can be ignored
   for a directory no outside input reaches, with a dated comment in the linter's config saying what
   was checked, and each new call there gets the same review. Rules that catch a shell, `eval` or
   unsafe deserialization stay on.
9. **Show a destructive command before running it,** with its dry run or a confirmation: deleting
   files, dropping data, force-pushing, or anything a typo turns into a disaster.
10. **Say which system, and whose PC, a command or a path is for.** Where Windows 11 and Linux
    differ, or a home PC and a company's, give each, labeled. A `sh` example here runs on Windows in
    Git Bash, which comes with Git for Windows (`windows-and-linux`).
11. **No hidden or bidirectional characters in source.** They make a reviewer read one thing
    while the compiler runs another. Write each as an escape, such as `\u202e`.

## Modules

Read the module for the language at hand. Read its security module too when the code takes
input from outside, runs commands, deletes or overwrites files, or handles secrets, and each
other module a request spans. Each holds its rules,
mistakes, audit checks, reasons, dated facts and sources. A module names a fact by its ID, and
the fact's row is in whichever module holds it.

**Speed, memory, and code that runs at once are the `performance` skill's:** slow code, asyncio
tasks and Go contexts, threads and processes, caches, and helper programs left running. Open it as
well.

Then search [assets/related.md](assets/related.md) for that module's line. It names what to read
first, and what's usually needed with it: open those the request needs, not all of them.

| Module | Read it for |
|---|---|
| [`python-coding`](references/python-coding.md) | Python 3: `pyproject.toml`, uv, Ruff and a strict type checker, type hints and idioms, explicit encodings and Windows console output, time zones with `zoneinfo`, and `requires-python` |
| [`python-security`](references/python-security.md) | Python code that takes outside input: `subprocess` and shells, `eval`, `pickle` and `yaml.load`, SQL placeholders, archive extraction, temporary files, confining paths, `assert`, `secrets` |
| [`python-versions`](references/python-versions.md) | Moving to a newer Python, and what 3.15 added: `lazy import`, `frozendict`, `sentinel`, closed `TypedDict`, the profilers, and which of ty, mypy, Pyrefly, pyright and Ruff know them |
| [`python-packaging`](references/python-packaging.md) | Building and publishing a Python library or tool: `uv_build`, hatchling or setuptools, license fields, dependency groups, and publishing to PyPI from CI with no stored token |
| [`python-web-apps`](references/python-web-apps.md) | A small in-house web app: Flask, FastAPI or Django, SQLite and changing its tables, forms that keep what was typed, two people saving, jobs that survive a restart, sign-in, tests |
| [`python-http-clients`](references/python-http-clients.md) | Calling an HTTP service from Python: requests, httpx, httpx2, urllib3 or `urllib.request`, time limits that work, capping a download, a company's root certificate, and what a redirect passes on |
| [`javascript-coding`](references/javascript-coding.md) | TypeScript and JavaScript on Node.js: `tsconfig`, ES modules, Node versions and built-ins that replace packages, type stripping, Temporal and `using`, promise mistakes, lint setup |
| [`javascript-security`](references/javascript-security.md) | Untrusted input in Node.js: `eval`, `exec` and `shell: true`, prototype pollution, path traversal, ReDoS, SQL placeholders, Node's permission model, hidden characters |
| [`html-coding`](references/html-coding.md) | HTML and CSS: semantic markup and ARIA, the WCAG 2.2 basics, forms, their bounds and CSRF protection, focus kept through a re-render, sticky headers, dark mode and reduced motion |
| [`web-security`](references/web-security.md) | Browser-side security: untrusted data in pages, attributes and URLs, `innerHTML` against `setHTML()` and DOMPurify, Trusted Types, Content Security Policy, Subresource Integrity, and `noopener` |
| [`http-headers-and-cookies`](references/http-headers-and-cookies.md) | Response headers and cookies: HSTS, `nosniff`, COOP, CORP, Referrer-Policy, framing, `no-store`, `SameSite`, `__Host-`, CORS |
| [`web-platform-features`](references/web-platform-features.md) | Browser features that replace a library: popover, `<dialog>`, anchor positioning, view transitions, `:has()`, Temporal, import maps; Baseline and fallbacks |
| [`csharp-coding`](references/csharp-coding.md) | C# on modern .NET: the target framework and its support dates, nullable, central packages, analyzers, async and disposal, `HttpClient`, System.Text.Json, NativeAOT and P/Invoke |
| [`csharp-security`](references/csharp-security.md) | C# handling outside data: `BinaryFormatter` and `TypeNameHandling`, SQL parameters, processes without a shell, paths from input, DLL search paths, security analyzers |
| [`windows-desktop-apps`](references/windows-desktop-apps.md) | How a Windows desktop program behaves, in C# or Python: WinForms, WPF, WinUI 3, Avalonia or Qt, high DPI, dark mode, where settings and logs live, one copy at a time, notifications, crashes |
| [`windows-app-shipping`](references/windows-app-shipping.md) | Making a Windows program installable: PyInstaller, Nuitka, .NET single file, code signing, SmartScreen and antivirus warnings, Inno Setup, WiX, MSIX, Velopack, updates |
| [`linux-app-shipping`](references/linux-app-shipping.md) | Giving people a Linux desktop program: Flatpak and Flathub's rules, AppImage and FUSE, `.deb`, `.rpm`, Snap, desktop files, a generic icon on Wayland, updates, signing, codecs, udev rules, calling a host tool |
| [`powershell-scripts`](references/powershell-scripts.md) | PowerShell 7 or Windows PowerShell 5.1 and writing for both: encoding, advanced functions, `-WhatIf`, exit codes, strict mode, prompts in jobs, modules, PSScriptAnalyzer, Pester 6 |
| [`powershell-security`](references/powershell-security.md) | PowerShell credentials and untrusted input: SecretManagement, plain-text passwords, `Invoke-Expression`, arguments to batch files, `-LiteralPath`, execution policy, signing |
| [`bash-coding`](references/bash-coding.md) | Bash and POSIX `sh`: `set -euo pipefail` and its traps, quoting, globs, arrays, reading lines and file names, `mktemp` and cleanup, macOS and dash, ShellCheck, shfmt, bats |
| [`bash-security`](references/bash-security.md) | Shell scripts that delete, run code or take input: guarding `rm -rf`, `eval` and piped downloads, arithmetic on input, secrets off the command line |
| [`c-coding`](references/c-coding.md) | C: the standard to target, compiler defaults, undefined behavior, ownership, `realloc`, bounds and checked writes, replacing files safely, porting to C17 or C23 |
| [`c-build`](references/c-build.md) | Building and checking C with Meson: options, what 1.12 and 1.13 changed, the CI warning gate, hardening flags and what distributions add, sanitizers and Valgrind, static analyzers, pinned wraps |
| [`c-testing`](references/c-testing.md) | Testing and fuzzing C with Meson: cmocka, Unity, Criterion or Check, TAP, tests that skip or pass untested, golden output, failing `malloc`, coverage and mutants, libFuzzer and AFL++, corpora |
| [`c-msvc`](references/c-msvc.md) | C on Windows with `cl` or `clang-cl`: `/W4`, `/sdl`, `/guard:cf`, `/Qspectre`, sanitizers, `/analyze`, what Meson passes, `/MT` or `/MD`, C17 and C23, porting from GCC |
| [`c-security`](references/c-security.md) | C handling outside data: `strncpy`, `snprintf` and `strlcpy`, format strings, `strtol` not `atoi`, `ckd_*`, file names and `O_NOFOLLOW`, `posix_spawn` not `system`, `mkstemp`, logs, wiping secrets, HTTPS |
| [`go-coding`](references/go-coding.md) | Go: supported releases and the `go` line, layout, `go vet` and `go fix`, staticcheck, golangci-lint, govulncheck, `encoding/json` on v2, `synctest`, fuzzing, and old idioms assistants write |
| [`rust-coding`](references/rust-coding.md) | Rust: the toolchain and `rust-version`, edition 2024, rustfmt, Clippy levels, `unsafe` with Miri, `Cargo.lock` and the dependency cooldown, nextest and doctests, Tokio's LTS lines |
| [`cpp-coding`](references/cpp-coding.md) | C++: the standard in force and C++26's status, compiler defaults, CMake and `import std`, vcpkg and Conan, clang-tidy, hardened libraries, CFI, GoogleTest, memory safety |
| [`code-style`](references/code-style.md) | Naming, Booleans and units, formatting by the formatter, comments that say why, doc comments per ecosystem and what checks them, and matching the code around a change |
| [`complexity-and-duplication`](references/complexity-and-duplication.md) | How long, nested or complex a function may be, what complexity scores are worth, limits in CI, duplicated and unused code, needless layers, old TODOs |
| [`types`](references/types.md) | Adding types to untyped code behind a ratchet, whether types prevent bugs, strict modes, escape hatches such as any and casts and counting them, and parsing outside data at the boundary |
| [`input-handling`](references/input-handling.md) | Validating input at the trust boundary, allow-lists, parsing into types, canonicalizing paths, Unicode and URLs, size limits, and encoding output for HTML, SQL, shells, logs, terminals and CSV |
| [`configuration`](references/configuration.md) | How a program takes its settings: precedence, one name per setting, validation at startup, typed config, environment variables, secrets from a store, feature flags |
| [`windows-and-linux`](references/windows-and-linux.md) | One program or script for Windows 11 and Linux, or for a home PC and a company's: paths, per-user folders, line endings, secret stores, scheduled runs, no administrator rights, personal-use licenses |
| [`config-formats`](references/config-formats.md) | YAML, JSON, TOML and XML: choosing a format, YAML's implicit types and safe loading, duplicate keys, large JSON numbers, schemas in CI, TOML versions, and parsing untrusted XML safely |
| [`error-handling`](references/error-handling.md) | What to catch and where, "not found" against "couldn't look", exit codes and a child's exit status, causes in each language, retries with backoff, and timeouts |
| [`slow-dependencies`](references/slow-dependencies.md) | One slow or failing service taking a program down: deadlines, bulkheads that reject, load shedding and circuit breakers |
| [`logging-and-observability`](references/logging-and-observability.md) | What a program writes to logs and metrics: structured records, levels, trace IDs, keeping secrets out, retention, RED and USE, SLOs and alerts, Prometheus |
| [`telemetry-setup`](references/telemetry-setup.md) | Setting up OpenTelemetry for a small program: logs first, a viewer (Aspire dashboard, otel-lgtm, SigNoz), sampling that keeps errors, trace IDs in logs |
| [`logging-libraries`](references/logging-libraries.md) | Choosing and configuring a logging library: structlog, pino, Serilog, Logback, Log4j 2, Monolog, semantic_logger, Rust's tracing; trace IDs, redaction and severity numbers |
| [`error-responses`](references/error-responses.md) | Errors that reach a client or a person: RFC 9457 problem details and the packages that add it, honest status codes, framework defaults, and messages that say what to do |
| [`vba-coding`](references/vba-coding.md) | VBA macros in Excel, Word, Access and Outlook: `Option Explicit`, `On Error` and cleanup, arrays over cell loops, late binding, 64-bit `PtrSafe`, `RegExp`, blocked macros, and alternatives |
| [`php-coding`](references/php-coding.md) | PHP 8: supported branches, Composer and PSR-4, `strict_types`, PHPStan, Psalm and Rector, PHPUnit and Pest, prepared statements, `unserialize()`, `password_hash()`, Laravel and Symfony |
| [`ruby-coding`](references/ruby-coding.md) | Ruby 3.3 to 4.0: branches, Bundler, frozen strings, RuboCop and Standard, RBS and Sorbet, YJIT against ZJIT, `Marshal.load` and safe YAML, commands without a shell, Rails 8.1 and Brakeman |
| [`java-coding`](references/java-coding.md) | Java: LTS releases and support dates, Oracle's JDK license, Maven and Gradle, Error Prone, NullAway, JUnit 6, deserialization, XML, SQL, Spring Boot, `jakarta.*`, OpenRewrite |
| [`kotlin-coding`](references/kotlin-coding.md) | Kotlin on the JVM: release lines, K2, `jvmToolchain`, explicit API mode, ktlint and detekt, coroutine scopes and swallowed cancellation, nulls from Java, SQL in templates, Spring's plugin, Kotlin/Wasm |
| [`legacy-languages`](references/legacy-languages.md) | VB6, VBScript, classic ASP, .NET Framework, batch files, Python 2, Perl, AngularJS, old jQuery, COBOL, RPG, FoxPro and ColdFusion: what still has support, and traps that change a result |
| [`internationalization`](references/internationalization.md) | Text in any script, sorting, names, numbers, dates and currencies per locale, time zones and future events, translated messages and plurals, right-to-left layouts |

## Check before you act

| Question | Where to look |
|---|---|
| How does this project lint, format, type-check and test? | Its `AGENTS.md` or `CLAUDE.md` Commands section, then its CI workflow, then its manifest (`pyproject.toml`, `package.json`, `*.csproj`) |
| Which version of the language does it target? | The manifest or a version file (`.python-version`, `.nvmrc`, `global.json`, `#Requires`, `meson.build`'s `c_std`), never the one installed on this machine |
| What does the code around the change do with errors, names and comments? | The same file, then its neighbors |
| Is there already a function or a dependency for this? | A search of the project for the task's verbs and nouns, before writing a new one |
| What changed, and what did the checks say? | `git diff`, and each check's own output, read whole |

## Reviewing code

Each module's Audit section checks code in its language. For a repository's configuration, CI
and dependencies, use project-bootstrap-and-audit, whose rating wins where the two differ. The
status words are the standard's:

- **`BLOCKER`:** a live exposure, or a check reporting success while measuring nothing, such
  as a test helper that can't run its probe, prints `UNPROBED` and exits 0, in any language.
  The fix is to fail, or, only where another environment runs the check, to skip so the test
  runner counts it.
- **`DRIFT`:** configured, but no longer doing what it says.
- **`GAP`:** missing something the project needs.
- **`OVER`:** heavier than the project needs.
- **`MIRROR`:** the truth is outside the repository, such as a platform setting you've read
  rather than a file.
- **`UNVERIFIABLE-HERE`:** can't be established from this session.
- **`OK`**, and **`N/A`**.

## What this doesn't cover

- **Repository setup, CI, dependency policy and secrets handling:** project-bootstrap-and-audit,
  by the sections named above.
- **Git, pull requests, workflows and releases:** git-workflows.
- **Dependencies as a supply chain:** lockfiles, provenance, invented package names and install
  scripts belong to the `security` skill's `supply-chain-security` module.
- **Designing tests:** the `testing` skill. Each module here names its language's test runner
  and leaves test design there.
- **Prose and Markdown:** house-style.

## Where this came from

- The owner's earlier language skills, as lists of topics, checks and lessons. Nothing was
  copied from them. What each kept, dropped and why is in this skill's repository, in the
  research results of 2026-10-26.
- Research runs R03, R03b, R04, R04b, R07 to R07f, R09, R09b, R10, R10b, R11, R11b, R12, R12b, R13,
  R15 to R18, R25, R30c, R41 and R65, filed in this skill's repository. They were leads until each
  claim was checked at its source.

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
