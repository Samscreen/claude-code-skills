# Supply chain security

Read this for adding a dependency or choosing its version, installing from a lockfile, install
scripts, building a dependency from source, code that downloads and installs an update,
publishing what others install, scanning for known vulnerabilities, SBOMs, or a dependency that
turned out to be malicious.

Auditing a repository's dependencies (update bots, cooldowns, unused packages, Scorecard,
licenses) is the standard's dimension 8, cited here. Actions and the publishing job are
`git-workflows`' `action-pinning` and `actions-security`; a leaked secret is `leaked-data`;
versions behind are `project-bootstrap-and-audit`'s `keeping-current`.

## Rules

1. **Ask whether you need it before adding it,** and check the name exists and is the one meant.
2. **Look a version up on the registry; never write one from memory.**
3. **Install exactly what was locked,** with the command that fails rather than updates.
4. **Don't run dependencies' install scripts** unless they're allowed by name.
5. **Build from source at a full commit SHA,** check the commit landed, and stop on a dirty tree.
6. **Code that installs an update checks who built it,** fails closed and refuses a downgrade.
7. **Publish with provenance,** in an immutable release, so others can apply rule 6 to you.
8. **After a malicious version installs, treat the machine as compromised.**

### Adding a dependency

- **Necessity first.** The OpenSSF guide's first check is whether existing components can do it
  (fact `openssf-necessity`). Copy a tiny, finished piece instead, keeping its license notice
  (fact `cox-copy`). Never copy cryptography, parsers of untrusted input or time zones.
- **Check the name letter by letter on the registry,** against the project's own docs. A model
  can name a package that doesn't exist, which someone can then register; the standard's
  dimension 8 has the rates and the lookup it requires.
- **Judge it by the tree it brings,** counted in the lockfile's diff, as dimension 8 does.
- **Pin the version you looked up.** Models' chosen versions carry known CVEs in 36.70% to
  55.70% of tasks, and anchoring versions to an outside source substantially reduces that
  (fact `pintrace`). Use `npm view <name> version`, `uv pip list --outdated` or `go list -m -u`.

### Installing exactly what was locked

| Ecosystem | Install that fails on drift | Hashes checked |
|---|---|---|
| npm | `npm ci` (fact `npm-ci`) | yes, the lockfile's `integrity` |
| pnpm | `pnpm install --frozen-lockfile`, the default in CI (fact `pnpm-frozen`) | |
| Yarn | `yarn install --immutable` (fact `yarn-immutable`) | |
| uv | `uv sync --locked`, never `--frozen` (fact `uv-locked`) | yes, `uv.lock` |
| pip | `pip install --require-hashes --no-deps -r requirements.txt` | only in this mode (fact `pip-hashes`) |
| Cargo | `cargo build --locked` (fact `cargo-locked`) | yes, `Cargo.lock` |
| Go | the default since 1.16 (fact `go-readonly`) | yes, `go.sum` |
| NuGet | `dotnet restore --locked-mode` (fact `nuget-locked`) | yes, in lockfile mode |
| Bundler | `bundle config set frozen true` (fact `bundler-frozen`) | in new lockfiles |

### Install scripts

- **npm runs them;** `ignore-scripts=true` in `.npmrc` stops them (fact `npm-ignore-scripts`).
  Allow back only what needs a build.
- **pnpm runs only those listed in `allowBuilds`,** and fails on any other (fact
  `pnpm-scripts`). Before 10.26.0, git dependencies' `prepare` ran anyway (fact
  `pnpm-git-prepare`): use 10.26.0 or later.

### Building from source

```sh
src=build/dependency
pin=<full-commit-sha>
git -C "$src" fetch --depth 1 origin "$pin"
git -C "$src" checkout --detach "$pin"
if [ "$(git -C "$src" rev-parse HEAD)" != "$pin" ]; then
  echo "not the pinned commit" >&2
  exit 1
fi
if [ -n "$(git -C "$src" status --porcelain)" ]; then
  echo "the source tree is dirty" >&2
  exit 1
fi
```

A short SHA names whatever is unique now (fact `git-short-sha`). Record the commit you built.

### Verifying an update or a package

- **Provenance, not a checksum beside the file:** whoever can replace the file can replace that.
- **GitHub releases:** `gh attestation verify FILE --repo OWNER/REPO --signer-workflow
  OWNER/REPO/.github/workflows/release.yml`. With `--bundle`, gh compares the repository's name
  only (fact `gh-attestation-verify`), so check its numeric ID too.
- **npm:** `npm audit signatures` checks registry signatures and attestations, on request only
  (fact `npm-audit-signatures`).
- **PyPI:** pip and uv don't check attestations (fact `pep740-clients`); `pypi-attestations
  verify pypi --repository URL` does (fact `pypi-attestations`).
- **Fail closed and refuse a downgrade.** No attestation, an unexpected signer or a verifier
  error means no install. A genuine older build passes provenance, so compare versions.

### Publishing

Publish from a job that only publishes (`actions-security`), attest each file, and release it
immutable (fact `immutable`). Provenance shows which workflow published, not that the publish
was meant: TanStack's malicious versions carried genuine provenance (fact `tanstack`).

### Scanning and SBOMs

- **Scanners mostly match versions.** govulncheck adds reachability from source; on a binary it
  can't (fact `govulncheck-binary`). A reachable finding comes first.
- **An SBOM from the lockfile,** in CycloneDX 1.7 or SPDX 3.0. CycloneDX 2.0 is announced, not
  shipped (fact `cyclonedx-2`).

### After a malicious version

1. **Treat the install host as compromised** (fact `tanstack-host`): uninstalling doesn't undo a
   script that already ran.
2. **Rotate every credential it could reach,** cloud, GitHub, registry and SSH (fact
   `cisa-rotate`), then revoke the old ones.
3. **Look for new workflows, self-hosted runners and publishes** you didn't make.
4. **Pin to a version from before the compromise,** and reinstall from the lockfile.

## Mistakes

- **A version written from memory,** often old and vulnerable (fact `pintrace`).
- **Installing a package because a model named it,** without the registry lookup.
- **`npm install` or `uv sync --frozen` in CI,** where `npm ci` and `--locked` were meant.
- **A source build at a short SHA,** or a dirty tree that only warns.
- **Verifying a download against a checksum from the same release,** or trusting provenance as
  proof the release was meant.
- **Inventing a flag,** such as `pip install --verify-attestations`.
- **Removing a malicious package and stopping there,** without rotating credentials.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Installs don't fail on drift | CI and Dockerfiles: `npm install`, `uv sync --frozen`, `pip install` without hashes | `GAP` | The table's command (rule 3) |
| Install scripts run by default | `.npmrc`, pnpm's version and `allowBuilds` | `DRIFT` | Allow by name (rule 4) |
| A source build pinned short, or building dirty | Checkouts: a pin under 40 characters, no `rev-parse HEAD` check, a status check that only warns | `GAP` | Rule 5's script |
| An updater checks a checksum only | Code that downloads and installs a release | `GAP`; `BLOCKER` where it runs with the user's rights | Verify provenance, fail closed (rule 6) |
| An updater installs an older version | The comparison before install | `GAP` | Refuse a downgrade (rule 6) |
| What others install carries no provenance | The release workflow | `GAP` at T2 and above | Attest each file (rule 7) |

## Why

### Looking versions up

- **The reason:** models choose stale versions with known CVEs (fact `pintrace`). **Cost:** one
  lookup per dependency.

### Installing what was locked

- **The reason:** an install that may update resolves something new, and a lockfile's hashes
  stop a swapped file only when checked. **Cost:** a stale lockfile fails the build.
- **When to choose differently:** `uv sync --frozen` where a lock check already ran, such as a
  Docker layer built before the project files are copied in.

### Pinning a source build

- **The reason:** a short SHA, an unchecked checkout or a dirty tree builds code the pin
  doesn't name (lesson L51). **Cost:** a full SHA to update by hand.

### Provenance, not a checksum

- **The reason:** a checksum from the same release proves the file arrived whole, not who made
  it (lesson L51). An attestation names the repository and workflow, so pin both.
- **What it costs:** `gh` or a Sigstore library where the update runs, and a refusal when it
  can't check.
- **When to choose differently:** where no provenance exists, a signature from a key published
  somewhere other than the release.

### Treating the host as compromised

- **The reason:** an install script runs once and takes what it reaches; removing the package
  returns nothing. **Cost:** rotating every credential on that machine.

## Facts

Versions, dates and defaults, each named elsewhere in this module by its ID. Checked
2026-11-30.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `openssf-necessity` | OpenSSF's first check: can it be avoided | [Concise Guide](https://best.openssf.org/Concise-Guide-for-Evaluating-Open-Source-Software.html) | "Evaluate whether the dependency can be avoided by utilizing existing components." | 2026-11-30 | 2027-05-30 |
| `cox-copy` | Copy a tiny fraction instead | [Russ Cox, 2019](https://research.swtch.com/deps) | "If you only need a tiny fraction of a dependency, it may be simplest to make a copy of what you need" | 2026-11-30 | 2027-11-30 |
| `pintrace` | Models' versions carry CVEs; anchoring helps | [arXiv:2605.06279](https://arxiv.org/abs/2605.06279) | "36.70%-55.70% of tasks contain at least one known CVE" and "externally anchored version constraints substantially reduce both vulnerability exposure and compatibility failures" | 2026-11-30 | 2027-05-30 |
| `npm-ci` | `npm ci` writes nothing | [npm ci](https://docs.npmjs.com/cli/v11/commands/npm-ci) | "It will never write to package.json or any of the package-locks: installs are essentially frozen." | 2026-11-30 | 2027-05-30 |
| `pnpm-frozen` | pnpm fails in CI on a stale lock | [pnpm install](https://pnpm.io/cli/install) | "in a CI environment, installation fails if a lockfile is present but needs an update" | 2026-11-30 | 2027-05-30 |
| `yarn-immutable` | `--immutable` fails on change | [yarn install](https://yarnpkg.com/cli/install) | "If --immutable is set, Yarn aborts if the lockfile" | 2026-12-24 | 2027-06-24 |
| `pip-hashes` | pip checks nothing by default | [Secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/) | "By default, pip does not perform any checks to protect against remote tampering" | 2026-11-30 | 2027-05-30 |
| `cargo-locked` | `--locked` holds to `Cargo.lock` | [cargo build](https://doc.rust-lang.org/cargo/commands/cargo-build.html) | "Asserts that the exact same dependencies and versions are used as when the existing Cargo.lock file was originally generated." | 2026-11-30 | 2027-05-30 |
| `go-readonly` | Go 1.16+: a `go.mod` change errors | [Go modules reference](https://go.dev/ref/mod) | "if any changes to go.mod are needed, the go command reports an error" | 2026-11-30 | 2027-11-30 |
| `nuget-locked` | Locked mode fails on change | [PackageReference](https://learn.microsoft.com/en-us/nuget/consume-packages/package-references-in-project-files) | "or fail if you updated the defined package dependencies for the project after lock file was created" | 2026-11-30 | 2027-05-30 |
| `bundler-frozen` | `frozen` blocks changes; checksums | [bundle config](https://guides.rubygems.org/command-reference/bundle-config/) | "Disallow any automatic changes to Gemfile.lock." and "to protect from compromised gem sources" | 2026-11-30 | 2027-05-30 |
| `npm-ignore-scripts` | `ignore-scripts` stops scripts | [npm config](https://docs.npmjs.com/cli/v11/using-npm/config) | "If true, npm does not run scripts specified in package.json files." | 2026-11-30 | 2027-05-30 |
| `pnpm-scripts` | pnpm runs only allowed builds | [Supply chain security](https://pnpm.io/supply-chain-security) | "pnpm does not run the build scripts of dependencies unless they are allowed in allowBuilds" | 2026-11-30 | 2027-05-30 |
| `pnpm-git-prepare` | CVE-2025-69264, fixed in 10.26.0 | [OSV](https://api.osv.dev/v1/vulns/GHSA-379q-355j-w6rj) | "git dependencies can still execute prepare, prepublish, and prepack scripts" and "10.26.0" | 2026-11-30 | 2027-11-30 |
| `git-short-sha` | git takes a unique prefix | [gitrevisions](https://git-scm.com/docs/gitrevisions) | "or a leading substring that is unique within the repository" | 2026-11-30 | 2027-11-30 |
| `gh-attestation-verify` | `--bundle` checks names only | [gh attestation verify](https://cli.github.com/manual/gh_attestation_verify) | "compares the --repo or --owner value only with the repository and owner names" and "Ideally, the path of the signer workflow is also validated" | 2026-11-30 | 2027-05-30 |
| `npm-audit-signatures` | Fails on bad attestations | [Viewing provenance](https://docs.npmjs.com/viewing-package-provenance/) | "If a package has missing or invalid signatures or attestations, it returns an error." | 2026-11-30 | 2027-05-30 |
| `pep740-clients` | No installer check | [Trail of Bits, 2024-11-14](https://blog.trailofbits.com/2024/11/14/attestations-a-new-generation-of-signatures-on-pypi/) | "it doesn’t mandate (or even define) a verification flow for installing clients" | 2026-11-30 | 2027-05-30 |
| `pypi-attestations` | Verifies against a repository | [README](https://raw.githubusercontent.com/trailofbits/pypi-attestations/main/README.md) | "pypi-attestations verify pypi --repository https://github.com/sigstore/sigstore-python" | 2026-11-30 | 2027-05-30 |
| `govulncheck-binary` | No call stacks on binaries | [govulncheck](https://pkg.go.dev/golang.org/x/vuln/cmd/govulncheck) | "Govulncheck output on binaries omits call stacks, which require source code analysis." | 2026-11-30 | 2027-05-30 |
| `cyclonedx-2` | 2.0 due fall 2026 | [CycloneDX, 2026-08-05](https://cyclonedx.org/news/cyclonedx-v2.0-coming-soon/) | "CycloneDX 2.0, due this fall with Ecma International approval anticipated in December" | 2026-11-30 | 2027-01-15 |
| `tanstack-host` | The install host is compromised | [Postmortem](https://tanstack.com/blog/npm-supply-chain-compromise-postmortem) | "treat the install host as potentially compromised" | 2026-11-30 | 2027-05-30 |
| `cisa-rotate` | Rotate credentials at once | [CISA, 2025-09-23](https://www.cisa.gov/news-events/alerts/2025/09/23/widespread-supply-chain-compromise-impacting-npm-ecosystem) | "Immediately rotate all developer credentials." | 2026-11-30 | 2027-11-30 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| npm, pnpm, Yarn, pip, Cargo, Go, NuGet and Bundler docs | Installs, hashes, scripts | Short quotes |
| [OpenSSF guide](https://best.openssf.org/Concise-Guide-for-Evaluating-Open-Source-Software.html), [Russ Cox](https://research.swtch.com/deps) | Necessity, copying | Short quotes |
| [arXiv:2605.06279](https://arxiv.org/abs/2605.06279) | Models' version choices | arXiv's license: a short quote |
| [gh manual](https://cli.github.com/manual/), [Trail of Bits](https://blog.trailofbits.com/), [pypi-attestations](https://github.com/trailofbits/pypi-attestations), [git docs](https://git-scm.com/docs) | Verifying provenance; short SHAs | Short quotes |
| [OSV](https://osv.dev/), [govulncheck](https://pkg.go.dev/golang.org/x/vuln/cmd/govulncheck), [CycloneDX](https://cyclonedx.org/) | pnpm's advisory; scanning; SBOMs | Short quotes |
| [TanStack](https://tanstack.com/blog/npm-supply-chain-compromise-postmortem), [CISA](https://www.cisa.gov/) | After a compromise | Short quotes; CISA's is a US government work |
| Research R05, R21, R24 and R21b; draft #73 | Leads, each checked again | Our own |
