# Rust coding

Read this for writing, reviewing or fixing Rust: the toolchain and `rust-version`, edition 2024,
rustfmt and Clippy, `unsafe` and Miri, `Cargo.lock`, Cargo's dependency cooldown, tests with
nextest, Tokio's LTS lines, and the stale facts assistants repeat.

`Result`, `?`, thiserror and anyhow are `error-handling`'s; threads, `Send` and blocking in async
code `performance-and-concurrency`'s; `--locked`, scanning and provenance the `security` skill's
`supply-chain-security`; test design the testing skill's; the version to pin and CI the
project-bootstrap-and-audit standard's *Language toolchains*.

## Rules

1. **Build on the current stable, pinned in `rust-toolchain.toml`,** and declare `rust-version`
   as the oldest Rust your CI tests.
2. **Use edition 2024,** migrating an old crate with `cargo fix --edition` in its own commit.
3. **Format with `cargo fmt`, `style_edition` set in `rustfmt.toml`** (fact `rs-style-edition`).
4. **Run Clippy with warnings denied, its levels in Cargo.toml's `[lints]`;** take
   `restriction` lints one at a time, never the group.
5. **Return `Result` for failure a caller can expect;** thiserror for a library's errors and
   anyhow for an application's, by `error-handling` (facts `eh-rust-result`, `eh-rust-crates`).
6. **Keep `unsafe` small, say why each block is sound, and run its tests under Miri;** forbid
   it in crates that don't need it.
7. **Commit `Cargo.lock` unless the project has a reason not to,** and test the latest
   dependencies too.
8. **Hold back brand-new dependency versions with Cargo's cooldown.**
9. **Run doctests with `cargo test --doc` beside nextest,** which skips them.

### Toolchain, edition and MSRV

- **Current:** 1.100.1, of 2026-11-27 (fact `rs-current`). A new stable comes every six weeks
  (fact `rs-cadence`), so a pin a few releases old already lacks fixes.
- **`rust-toolchain.toml`** in the repository picks the toolchain for everyone who builds it
  (fact `rs-toolchain-file`).
- **`rust-version`** is the MSRV. Cargo calls always the latest the simplest policy, and edition
  2024's resolver prefers dependencies that build on it (fact `rs-msrv`).
- **Edition 2024 is the newest edition:** `cargo new` defaults to it, and lists 2015, 2018, 2021
  and 2024 as the editions (fact `rs-edition`). Let chains need it (fact `rs-let-chains`).
  `cargo fix --edition` does the mechanical part; read its diff and run the tests.

```toml
# Cargo.toml
[package]
name = "inventory"
version = "0.1.0"
edition = "2024"
rust-version = "1.100"

[lints.rust]
unsafe_code = "forbid"

[lints.clippy]
all = { level = "deny", priority = -1 }
unwrap_used = "warn"
```

`priority = -1` lets a single lint override its group. `unwrap_used` is one `restriction` lint,
taken on its own; `pedantic` is optional, "rather strict" by Clippy's account. `rustfmt.toml`
holds `style_edition = "2024"`.

### Edition 2024 and `unsafe`

Edition 2024 makes a reference to a `static mut` an error by default, marks `std::env::set_var`
and `remove_var` unsafe, requires `unsafe extern` blocks, and warns on an unsafe operation in an
`unsafe fn` without its own `unsafe` block (fact `rs-2024-unsafe`). Instead of a `static
mut`, use an atomic, a `Mutex` or a `OnceLock`; instead of `set_var`, pass the value, or set it
on a `Command` you spawn.

Write the reason each `unsafe` block is sound in a `// SAFETY:` comment above it, and run the
tests that reach it under Miri, which detects undefined behavior in unsafe code (fact
`rs-miri`): `cargo +nightly miri test`. Miri needs nightly; the build itself doesn't.

### Errors without panics

Checked with rustc 1.97, edition 2024:

```rust
use std::fmt;
use std::num::ParseIntError;

#[derive(Debug)]
pub enum PortError {
    Missing,
    NotANumber(ParseIntError),
    Reserved(u16),
}

impl fmt::Display for PortError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            Self::Missing => write!(f, "no port given"),
            Self::NotANumber(_) => write!(f, "port is not a number"),
            Self::Reserved(port) => write!(f, "port {port} is below 1024"),
        }
    }
}

impl std::error::Error for PortError {
    fn source(&self) -> Option<&(dyn std::error::Error + 'static)> {
        match self {
            Self::NotANumber(cause) => Some(cause),
            _ => None,
        }
    }
}

/// Reads `port=N` from a line of settings, rejecting ports below 1024.
pub fn parse_port(line: &str) -> Result<u16, PortError> {
    if let Some(value) = line.strip_prefix("port=")
        && !value.is_empty()
    {
        let port: u16 = value.trim().parse().map_err(PortError::NotANumber)?;
        if port < 1024 {
            return Err(PortError::Reserved(port));
        }
        return Ok(port);
    }
    Err(PortError::Missing)
}
```

thiserror derives the `Display` and `source` written out here. `unwrap()` on input turns bad
data into a crash.

### Dependencies, tests and async

- **`Cargo.lock`:** `cargo new` tracks it, and Cargo leaves the choice to the package's needs,
  suggesting a commit as the starting point and tests against the latest dependencies either way
  (fact `rs-lockfile`). Neither "libraries must ignore it" nor "must commit it" is Cargo's rule.
  Install from it with `--locked` (fact `cargo-locked`).
- **The cooldown,** stable in 1.100, skips versions newer than the window you set. When a fix
  can't wait, allow one update by hand (fact `rs-cooldown`):

```toml
# .cargo/config.toml
[registry]
global-min-publish-age = "3 days"
```

```sh
CARGO_RESOLVER_INCOMPATIBLE_PUBLISH_AGE=allow cargo update clap --precise 4.6.9
```

- **cargo-deny and cargo-audit** check advisories, and cargo-deny licenses and sources too
  (fact `rs-cargo-tools`); what to do with a finding is `supply-chain-security`'s.
- **Tests:** nextest runs unit and integration tests, not doctests, so CI adds
  `cargo test --doc` (fact `rs-nextest-doctest`).
- **Tokio:** for fixes without new features, pin an LTS line, such as `version = "~1.53"`.
  Each line ends on a date, and Tokio raises its MSRV on its own schedule (fact `rs-tokio-lts`).

## Mistakes

Each is a case where Rust's own documentation says what's right:

- **A stale version or edition:** 1.99 as current, or an edition after 2024 (fact
  `rs-edition`).
- **Code for edition 2021 in a 2024 crate:** `&STATIC_MUT`, `set_var` outside `unsafe`, a bare
  `extern "C" {}` block (fact `rs-2024-unsafe`).
- **`#![deny(clippy::restriction)]`,** or `clippy::all` and `pedantic` in `[lints]` without a
  priority, so single lints can't override them.
- **`rustfmt` and `cargo fmt` disagreeing,** with no `style_edition` set.
- **Trusting nextest for doctests,** which it doesn't run.
- **`unwrap()` on a parse of user input,** or `unsafe impl Send` to silence the compiler.
- **A crate name or version from memory:** check it on crates.io before adding it.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Toolchain pinned and current | `rust-toolchain.toml`'s channel against fact `rs-current` | `GAP` if missing; `DRIFT` if behind | Pin the current stable |
| MSRV tested | `rust-version` set but no CI job on it | `DRIFT` | Test it, or raise it |
| Edition | `edition` below 2024, or missing (read as 2015) | `DRIFT` | `cargo fix --edition` |
| Format gated | No `cargo fmt --check` in CI; no `style_edition` | `GAP` | Add both |
| Clippy gated | No `cargo clippy --all-targets -- -D warnings`, or `restriction` whole | `GAP`; `DRIFT` | Gate it; pick lints singly |
| `unsafe` unexplained | `unsafe {` with no `SAFETY:` comment; no Miri job | `GAP` | Comment, and `cargo miri test` |
| Lockfile ignored | `Cargo.lock` in `.gitignore` with no stated reason | `GAP` | Commit it (fact `rs-lockfile`) |
| No cooldown | No `global-min-publish-age` on a 1.100+ toolchain | `GAP` | Add one (fact `rs-cooldown`) |
| Doctests unrun | nextest in CI, no `cargo test --doc` | `GAP` | Add the step |
| Tokio LTS ending | A `~1.51` pin near its end (fact `rs-tokio-lts`) | `DRIFT` | Move to a later line |

## Why

**1. Current stable, and an honest MSRV.** The project fixes only the latest stable (fact
`rs-support`), every six weeks (fact `rs-cadence`). Pinning in `rust-toolchain.toml` makes CI
and every machine agree; a bot or a person bumps it. Cost: a bump every six weeks. Otherwise: code a
distribution builds sets its MSRV to that distribution's Rust.

**2. Edition 2024.** Let chains and the 2024 lints exist only there (facts `rs-let-chains`,
`rs-2024-unsafe`). Cost: a migration per crate. Otherwise: a crate frozen for old toolchains.

**3. `style_edition`.** Bare `rustfmt` and `cargo fmt` default differently (fact
`rs-style-edition`), so editors and CI disagree until it's set.

**4. Clippy, by levels in `[lints]`.** One table applies to every target and every developer
(fact `rs-lints-table`). Clippy warns that `restriction` lints can contradict each other and
reasonable code (fact `rs-clippy-restriction`).

**6. Small, explained `unsafe`.** The compiler stops checking inside it; the comment says what
the author checked, and Miri checks the paths the tests reach.

**7 and 8. The lockfile and the cooldown.** A lockfile makes a build repeatable; testing against
the latest catches what users of a library will get (fact `rs-lockfile`). Malicious versions are
often caught within days, and a cooldown waits that out (fact `rs-cooldown`). Cost: fixes
arrive late, unless taken by hand.

**9. Doctests.** An example in the docs is a test only when something runs it. Cost: a second
test step.

## Facts

Each named here by its ID; `error-handling` holds `eh-rust-result` and `eh-rust-crates`, and
`supply-chain-security` `cargo-locked`.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `rs-current` | Rust 1.100.1, 2026-11-27 | [Rust blog](https://blog.rust-lang.org/2026/11/27/Rust-1.100.1/) | "The Rust team has published a new point release of Rust, 1.100.1." | 2026-12-03 | 2027-03-03 |
| `rs-support` | Only the latest stable gets fixes | [Cargo: rust-version](https://doc.rust-lang.org/cargo/reference/rust-version.html) | "the Rust Project only offers bug fixes and security updates for the latest version." | 2026-12-03 | 2027-06-03 |
| `rs-cadence` | A stable release every six weeks | [The Book, appendix G](https://doc.rust-lang.org/book/appendix-07-nightly-rust.html) | "Every six weeks, it’s time to prepare a new release!" | 2026-12-03 | 2027-12-03 |
| `rs-msrv` | Latest is the simplest MSRV; edition 2024's resolver reads `rust-version` | [Cargo: rust-version](https://doc.rust-lang.org/cargo/reference/rust-version.html), [Rust 1.85](https://blog.rust-lang.org/2025/02/20/Rust-1.85.0/) | "The simplest policy to support is to always use the latest Rust version." and "Rust-version aware resolver" | 2026-12-03 | 2027-06-03 |
| `rs-toolchain-file` | `rust-toolchain.toml` selects the toolchain | [rustup overrides](https://rust-lang.github.io/rustup/overrides.html) | "The rust-toolchain.toml file." | 2026-12-03 | 2027-12-03 |
| `rs-edition` | `cargo new` defaults to 2024, the newest edition; none means 2015 | [cargo new](https://doc.rust-lang.org/cargo/commands/cargo-new.html), [manifest](https://doc.rust-lang.org/cargo/reference/manifest.html) | "Default is 2024." and "Possible values: 2015, 2018, 2021, 2024" and "then the 2015 edition is assumed" | 2026-12-03 | 2027-06-03 |
| `rs-let-chains` | Let chains, 1.88, edition 2024 only | [Rust 1.88](https://blog.rust-lang.org/2025/06/26/Rust-1.88.0/) | "Let chains are only available in the Rust 2024 edition" | 2026-12-03 | 2027-12-03 |
| `rs-2024-unsafe` | Edition 2024: `static mut` refs denied, `set_var` unsafe, `unsafe extern`, `unsafe_op_in_unsafe_fn` warns | [static mut](https://doc.rust-lang.org/edition-guide/rust-2024/static-mut-references.html), [unsafe functions](https://doc.rust-lang.org/edition-guide/rust-2024/newly-unsafe-functions.html), [extern](https://doc.rust-lang.org/edition-guide/rust-2024/unsafe-extern.html), [unsafe fn](https://doc.rust-lang.org/edition-guide/rust-2024/unsafe-op-in-unsafe-fn.html) | "The static_mut_refs lint level is now deny by default." and "std::env::set_var" and "extern blocks must now be marked with the unsafe keyword." and "The unsafe_op_in_unsafe_fn lint now warns by default." | 2026-12-03 | 2027-12-03 |
| `rs-style-edition` | rustfmt and `cargo fmt` differ without `style_edition` | [rustfmt](https://raw.githubusercontent.com/rust-lang/rustfmt/main/Configurations.md) | "This can lead to inconsistencies between" | 2026-12-03 | 2027-06-03 |
| `rs-lints-table` | Cargo.toml's `[lints]` sets levels | [manifest](https://doc.rust-lang.org/cargo/reference/manifest.html) | "Configure linters for this package." and "priority is a signed integer" | 2026-12-03 | 2027-12-03 |
| `rs-clippy-restriction` | Never `restriction` whole; `pedantic` is strict | [Clippy](https://doc.rust-lang.org/clippy/) | "The restriction category should, emphatically, not be enabled as a whole." and "lints which are rather strict or have occasional false positives" | 2026-12-03 | 2027-06-03 |
| `rs-miri` | Miri detects undefined behavior in unsafe code | [Miri](https://raw.githubusercontent.com/rust-lang/miri/master/README.md) | "detect unsafe code that fails to uphold its safety requirements" | 2026-12-03 | 2027-06-03 |
| `rs-lockfile` | Cargo: do what's best for the project; commit as a start; test the latest | [Cargo FAQ](https://doc.rust-lang.org/cargo/faq.html), [Rust blog](https://blog.rust-lang.org/2023/08/29/committing-lockfiles/) | "whether you do is dependent on the needs of your package" and "suggest committing Cargo.lock as a starting point" and "we encourage regular testing against their latest dependencies" | 2026-12-03 | 2027-12-03 |
| `rs-cooldown` | 1.100: `global-min-publish-age`, overridable per update | [Rust 1.100](https://blog.rust-lang.org/2026/11/12/Rust-1.100.0/) | "Malicious versions of packages are often caught within hours or days" and "global-min-publish-age = \"3 days\"" and "CARGO_RESOLVER_INCOMPATIBLE_PUBLISH_AGE=allow" | 2026-12-03 | 2027-06-03 |
| `rs-cargo-tools` | cargo-deny 0.22.3, cargo-audit 0.23.0 | [cargo-deny](https://crates.io/api/v1/crates/cargo-deny), [cargo-audit](https://crates.io/api/v1/crates/cargo-audit) | "\"max_stable_version\":\"0.22.3\"" and "\"max_stable_version\":\"0.23.0\"" | 2026-12-03 | 2027-03-03 |
| `rs-nextest-doctest` | nextest doesn't run doctests | [nextest](https://nexte.st/docs/running/) | "Doctests are currently not supported because of limitations in stable Rust." | 2026-12-03 | 2027-06-03 |
| `rs-tokio-lts` | Tokio LTS: 1.51.x to 2027-03, 1.53.x to 2027-09; MSRV 1.85 | [Tokio README](https://raw.githubusercontent.com/tokio-rs/tokio/master/README.md) | "LTS release until March 2027" and "LTS release until September 2027" and "The current MSRV is 1.85." | 2026-12-03 | 2027-03-03 |

## Sources

The rules and examples are this module's own words and code.

| Source | Used for | License |
|---|---|---|
| The Rust Project's blog, Book, Edition Guide, Cargo, Clippy, rustfmt, rustup and Miri docs | Releases, editions, tools, lockfiles, the cooldown | MIT or Apache-2.0: quoted with attribution |
| [nextest](https://nexte.st/) | Doctests | MIT or Apache-2.0: quoted |
| [Tokio](https://github.com/tokio-rs/tokio) | LTS lines, MSRV | MIT: quoted |
| [crates.io](https://crates.io/) | Tool versions | Registry metadata, quoted |
