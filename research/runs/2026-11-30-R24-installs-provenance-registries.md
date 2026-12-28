# Verification: R24 (2026-11-30)

Checked by the receiving session on 2026-11-30. R24 feeds the planned `supply-chain-security`
and `keeping-current` modules, which don't exist yet, so most of it waits to be checked until
they're built (`research/README.md`). Checked now: each claim that changes or confirms a shipped
file, and the platform changes the report missed while checking them.

| Claim | Status | Checked against |
|---|---|---|
| C2: `uv sync --locked` fails on a stale lockfile; `--frozen` doesn't check it | verified: both sentences are on the page. `ci-workflows`' fact `uv-locked` already says this, and its quote was found again | [uv CLI reference](https://docs.astral.sh/uv/reference/cli/) |
| C1: `npm ci` fails rather than updating the lockfile | not checked at npm's docs: the report's source is an npm/cli issue quoting them. `ci-workflows` already advises `npm ci`, and nothing changes | — |
| Q4: Mini Shai-Hulud published 84 TanStack versions through a `pull_request_target` run that poisoned the Actions cache, and the release job's OIDC token, read from runner memory | verified: "84 malicious versions across 42 @tanstack/* npm packages", "Poisoned cache is restored on the runner", "mints an OIDC token via the workflow's id-token: write permission", and "any code path in the workflow can mint a publish-capable token" | [TanStack postmortem](https://tanstack.com/blog/npm-supply-chain-compromise-postmortem), 2026-05-11, updated 2026-05-15 |
| Q4's lesson: "no cache writes from untrusted jobs" | **out of date, not reported:** since 2026-06-26 GitHub gives untrusted triggers a read-only cache for the default branch, and since 2026-09-10 `cache-mode` sets `read`, `write`, `write-only` or `none`, where a declared mode overrides that default | [Changelog, 2026-06-26](https://github.blog/changelog/2026-06-26-read-only-actions-cache-for-untrusted-triggers/); [Changelog, 2026-09-10](https://github.blog/changelog/2026-09-10-control-github-actions-cache-access-with-cache-mode/); [Dependency caching reference](https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching) |
| C5: with `--bundle`, `gh attestation verify` compares repository names only | not checked again: this repository's install hook already pins `--signer-workflow` and checks the repository's numeric ID after `gh` (`src/skillcheck/skills_hook.py`) | — |
| Q5: scanning a lockfile for known vulnerabilities | used in `keeping-current` on 2026-12-28: OSV-Scanner run on three lockfiles found 11 in 6 packages; `govulncheck` told reachable from unreachable | The runs |
| Everything else in the report | not yet checked | checked when `supply-chain-security` and `keeping-current` are built |

Applied: `actions-security` gains two rules from the checked claims, a publishing job of its own
and a read-only cache for untrusted triggers, with facts `cache-readonly`, `cache-mode` and
`tanstack`.

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R24 · FORM: research-result v1
Save as: R24-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed. If you lack context, the owner will attach a file whose first line starts HANDOFF-FOR: rmccann-hub/claude-code-skills.

# R24: Supply chain: installing, verifying, publishing and scanning

Research date: 30 November 2026. Modules this result feeds: supply-chain-security, keeping-current, ci-cd, and the install advice in every language skill.

## 1. Summary

The most important fact: most of the eight "What we believe" items are right in outline, but four need corrections. Valid provenance no longer means a package is safe.\[1\] In May 2026, Mini Shai-Hulud published malicious TanStack packages through TanStack's own trusted-publisher workflow, and they carried genuine provenance.\[2\] Clients still don't check provenance at install time.\[3\]\[4\] And CycloneDX 2.0 is announced and overdue, but it has not shipped.\[5\]\[6\]

- **Install exactly what was locked.** Use the frozen command in CI: `npm ci`, `pnpm install --frozen-lockfile`, `yarn install --immutable`, `bun ci`, `uv sync --locked`, `cargo build --locked`, `dotnet restore --locked-mode`, and `bundle config set frozen true`. Treat `uv sync --frozen` as an unchecked install, not a verified one.\[7\]\[8\]\[9\]\[10\]\[11\]
- **pip runs no tamper checks by default.** Its own docs say so. Hash checking is opt-in (`--require-hashes`, or implied once any requirement has a `--hash`).\[12\]\[13\]
- **Some lockfiles do enforce hashes by default.** Yarn Berry, Cargo, Go (`go.sum` plus the checksum database), NuGet in lockfile mode and Bundler 2.6+ (in new lockfiles) check each download against a hash by default.\[4\]\[14\]\[15\]\[16\]\[17\]\[18\]\[19\]
- **Install scripts are off by default in pnpm (since v10) and Bun.** Current Yarn docs also say off by default.\[20\]\[21\] npm, pip/uv source builds, Cargo build scripts and Composer root scripts still run code unless you disable them.\[22\]\[23\]\[24\]
- **pnpm 10 had a hole for git dependencies.** Their `prepare` scripts ran even with scripts blocked. The bypass is GHSA-379q-355j-w6rj, fixed in pnpm 10.26.0.\[23\]\[25\]
- **No mainstream installer checks provenance on install by default.** npm has the opt-in `npm audit signatures`. PyPI attestations are checked manually with `pypi-attestations`. pip has no `--verify-attestations` flag.\[3\]\[26\]\[27\] The uv and pip issues tracking install-time checks are still open.\[4\]
- **`npm audit signatures` doesn't check who signed.** It checks registry signatures and that attestations are valid, but one secondary source reports it does not compare the signer identity to an expected repository.\[3\] Pin identity yourself with `gh attestation verify --repo/--owner --signer-workflow`, or with `pypi-attestations verify pypi --repository`.\[4\]\[28\]
- **Attestations alone are SLSA Build L2.** GitHub artifact attestations reach SLSA v1.0 Build Level 2 by themselves and Build Level 3 when built in a reusable workflow. The SLSA spec is at v1.2 (approved 24 November 2025), which added the Source Track.\[29\]\[30\]\[31\]\[32\]
- **How Mini Shai-Hulud got valid provenance (May 2026).** The attacker chained a `pull_request_target` workflow, GitHub Actions cache poisoning and extraction of an OIDC token from runner memory. That let them publish through TanStack's trusted-publisher binding with genuine provenance, without stealing any token.\[2\] Provenance shows which workflow published a package, not that the publish was authorised.\[1\]\[33\]
- **Scanners differ mainly in reachability.** govulncheck reports vulnerable code the program can reach, and only in source mode. Binary mode omits call stacks. Most of the other scanners match on versions.\[34\]\[35\]\[36\]
- **NVD stopped enriching most CVEs on 15 April 2026.**\[37\]\[38\] Tools that read OSV, GitHub Advisory Database or ecosystem databases are less exposed than tools keyed on NVD CPE data.
- **SBOM formats today:** CycloneDX 1.7 (patch 1.7.2, 17 September 2026) is current. 2.0 was announced 5 August 2026 for "this fall", with Ecma approval expected in December; its milestone is marked overdue. SPDX 3.0.1 is current, and 3.1 is only at RC1 (January 2026).\[5\]\[6\]\[39\]\[40\]\[41\]
- **After a compromised dependency,** removing the package isn't enough. Treat the install host as compromised and rotate cloud, GitHub, npm and SSH credentials. Look for new workflows and rogue self-hosted runners. GitHub's blog post "Strengthening supply chain security: Preparing for the next malware campaign" says Shai-Hulud's second wave "introduced endpoint command and control via self-hosted runner registration".
- **Name checks catch only some squats.** PyPI rejects names that collide after normalising separators and confusable characters, as well as standard-library names. Per its blog "PyPI in 2025: A Year in Review", PyPI also "automatically detects and flags potential typosquatting attempts during project creation". npm's own blog post "New Package Moniker rules" (26 December 2017) says npm removes punctuation and, "If the names are identical without punctuation, we do not allow the package to be created." Neither catches an added letter or a suffix, so check every name an AI assistant suggests.
- **Dates in the next 12 months:** CycloneDX 2.0 and its Ecma ratification (expected December 2026), SPDX 3.1 final (no date), CocoaPods trunk read-only on 2 December 2026, Docker Notary v1 shutdown on 8 December 2026, and GitHub Actions workflow lockfiles (public preview since October 2026).\[4\]\[41\]

## 2. Corrections

| # | What we believed | Verdict | Correct fact | Source |
|---|---|---|---|---|
| C1 | `npm ci` installs exactly the lockfile, fails on disagreement, doesn't update it | **Confirmed** | Add: it deletes `node_modules` first, and a lockfile built with resolution-changing flags (for example `legacy-peer-deps`) needs the same flags at `npm ci`.\[42\]\[43\] It still runs lifecycle scripts unless `--ignore-scripts` is set. | npm/cli issue 2701 quoting npm docs; safeguard.sh (secondary) |
| C2 | `uv sync --locked` fails when out of date; `--frozen` installs without checking | **Confirmed, with a sharper warning** | `--frozen` "uses the versions in the lockfile as the source of truth". A third party showed it exit 0 on a drifted project. Use `--locked` in CI and `--frozen` only where a lock check already ran, such as a Docker layer before the project files are copied.\[10\]\[11\]\[44\] | docs.astral.sh/uv/reference/cli; docs.astral.sh Docker guide |
| C3 | npm provenance links package to repo and workflow through Sigstore; `npm audit signatures` checks it; `npm install` doesn't | **Confirmed, with two corrections** | (a) Since trusted publishing went GA in July 2025, provenance is generated by default when publishing that way, not only with `--provenance`. (b) Contested: a secondary source reports that `npm audit signatures` checks the certificate chain and digest but not signer identity, so a valid attestation from the wrong repository would pass.\[3\] (c) Mini Shai-Hulud showed valid provenance on malicious packages.\[45\] | nesbitt.io 30 Oct 2026 (secondary); socket.dev glossary (secondary); tanstack.com postmortem\[2\]\[4\] |
| C4 | PyPI accepts PEP 740 attestations from trusted publishers; neither pip nor uv checks them on install | **Confirmed, with a nuance** | PyPI's attestations use PyPI's own publish predicate, not SLSA build provenance. pip has no `--verify-attestations` option, despite docs in the wild that claim it. The tracking issues are pip #13531 (PEP 751 `attestation-identities`) and uv #9122. The manual tool is `pypi-attestations verify pypi --repository …`.\[4\]\[26\]\[46\] | nesbitt.io (secondary); darnit issue #520; Trail of Bits blog\[4\] |
| C5 | `gh attestation verify --signer-workflow` proves which workflow built a file; a checksum beside the file proves nothing about who made it | **Mostly confirmed; correct the wording** | `--owner` or `--repo` is mandatory. `--signer-workflow` is recommended ("Ideally…"), and required (it or `--signer-repo`) when the attestation came from a reusable workflow. The attestation proves which workflow *signed*, not that the run was authorised. With `--bundle`, the repo check compares names only, so a renamed or re-registered repository can pass. A checksum beside the file proves integrity against corruption, not authorship. | cli.github.com manual; GitHub Docs (offline verification); TanStack postmortem\[28\]\[47\]\[48\] |
| C6 | CycloneDX 1.7 is newest; 2.0 hasn't shipped | **Confirmed, out of date in detail** | Newest release is 1.7.2 (17 September 2026, a schema-alignment patch). 2.0 was announced 5 August 2026 "due this fall", with Ecma approval "anticipated in December". The GitHub 2.0 milestone reads "Overdue by 3 month(s) • Due by August 31, 2026" and is 58% complete on 30 November 2026. 2.0 is due within 6 months: flag it. | cyclonedx.org news; GitHub milestone; safeguard.sh (secondary)\[5\]\[6\]\[41\] |
| C7 | `actions/attest-build-provenance` meets SLSA Build L2; L3 needs signing isolated from the build, as in a reusable workflow | **Confirmed** | GitHub: "Reusable workflows can provide isolation between the build process and the calling workflow, to meet SLSA v1.0 Build Level 3." The verifier must pin the reusable workflow with `--signer-workflow` or `--signer-repo`, otherwise the L3 property isn't checked. | github/docs artifact-attestations.md; GitHub Docs SLSA L3 guide\[29\]\[47\] |
| C8 | govulncheck reports only reachable vulnerabilities; pip-audit, npm audit and OSV-Scanner report every vulnerable version in the lockfile | **Partly wrong** | govulncheck does call-graph reachability only in source mode. Binary mode "omits call stacks" and can report unreachable code. It also lists vulnerabilities in imported-but-not-called packages in a separate informational section, and misses calls made through `reflect`. OSV-Scanner reachability: a third party cites an experimental Python reachability PR (google/osv-scanner#2131). Its Go and Rust call analysis was not verified in this run. | pkg.go.dev govulncheck; socket.dev glossary (secondary); sbom-prune README (secondary)\[34\]\[35\]\[49\] |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | npm ci fails on mismatch | Exits with error, doesn't update lock | https://github.com/npm/cli/issues/2701 | "If dependencies in the package lock do not match those in package.json, npm ci will exit with an error, instead of updating the package lock."\[50\] | read 30 Nov 2026 |
| 2 | uv `--locked` | Requires an up-to-date lock | https://docs.astral.sh/uv/reference/cli/ | "Assert that the uv.lock will remain unchanged [env: UV_LOCKED=] Requires that the lockfile is up-to-date."\[10\] | read 30 Nov 2026 |
| 3 | uv `--frozen` | No check | https://docs.astral.sh/uv/reference/cli/ | "Instead of checking if the lockfile is up-to-date, uses the versions in the lockfile as the source of truth."\[10\] | read 30 Nov 2026 |
| 4 | pip default security | No tamper checks | https://pip.pypa.io/en/stable/topics/secure-installs/ | "By default, pip does not perform any checks to protect against remote tampering and involves running arbitrary code from distributions." | pip docs v26.3, read 30 Nov 2026\[12\] |
| 5 | pip implicit hash mode | One hash forces all | https://pip.pypa.io/en/stable/topics/secure-installs/ | "By default, when at least one requirement has hashes, hashes become required for all requirements." | v26.3\[12\] |
| 6 | pnpm scripts default | Off since v10 | https://pnpm.io/10.x/settings | "Since v10, pnpm doesn't run the lifecycle scripts of dependencies unless they are listed in onlyBuiltDependencies." | read 30 Nov 2026\[22\] |
| 7 | pnpm git-dep bypass | Fixed in 10.26.0 | https://github.com/pnpm/pnpm/security/advisories/GHSA-379q-355j-w6rj | "git dependencies can still execute prepare, prepublish, and prepack scripts during the fetch phase" | advisory, patched ">=10.26.0"\[25\] |
| 8 | NuGet locked mode | Fails instead of updating | https://learn.microsoft.com/en-us/nuget/consume-packages/package-references-in-project-files | "If locked mode is true, restore will either restore the exact packages as listed in the lock file or fail if you updated the defined package dependencies for the project after lock file was created." | read 30 Nov 2026\[51\] |
| 9 | NuGet lockfile hashes | Content hash checked | https://devblogs.microsoft.com/dotnet/enable-repeatable-package-restores-using-a-lock-file/ | "During restore, it verifies that the content hashes match between the lock file and actual restored packages." | blog (date not shown), read 30 Nov 2026\[19\] |
| 10 | Yarn immutable | Fails on change | https://yarnpkg.com/cli/install | "Abort with an error exit code if the lockfile was to be modified"\[52\] | read 30 Nov 2026 |
| 11 | Yarn checksums | Throw by default | https://yarnpkg.com/configuration/yarnrc | "If `throw` (the default), Yarn will throw an exception."\[21\] | docs labelled 4.19.0-dev |
| 12 | Yarn scripts | Off by default (current docs) | https://yarnpkg.com/configuration/yarnrc | "If false (the default), Yarn will not execute the `postinstall` scripts from third-party packages when installing the project"\[21\] | docs labelled 4.19.0-dev; the v3 docs showed true. Contested for stable 4.x\[17\] |
| 13 | Bun frozen | Fails on disagreement | https://bun.com/docs/pm/cli/install | "If your package.json disagrees with bun.lock, Bun exits with an error."\[7\] | read 30 Nov 2026 |
| 14 | Bun scripts | Off except allowlist | https://bun.com/docs/guides/install/trusted | "Unlike other npm clients, Bun does not execute arbitrary lifecycle scripts for installed dependencies, such as postinstall and node-gyp builds"\[20\] | read 30 Nov 2026 |
| 15 | Cargo `--locked` | Error on lock change | https://doc.rust-lang.org/cargo/commands/cargo-install.html | "Cargo will exit with an error when either of the following scenarios arises: The lock file is missing. Cargo attempted to change the lock file due to a different dependency resolution."\[8\] | read 30 Nov 2026 |
| 16 | Go hashes | go.sum plus checksum DB | https://pkg.go.dev/cmd/go | "Known hashes are stored in a file in the module root directory named go.sum. Hashes may also be downloaded from the checksum database depending on the values of GOSUMDB, GOPRIVATE, and GONOSUMDB."\[53\] | read 30 Nov 2026 |
| 17 | Bundler frozen | Blocks changes | https://guides.rubygems.org/command-reference/bundle-config/ | "Disallow any automatic changes to Gemfile.lock. Bundler commands will be blocked unless the lockfile can be installed exactly as written."\[54\] | read 30 Nov 2026 |
| 18 | Bundler checksums | On for new lockfiles | https://guides.rubygems.org/command-reference/bundle-config/ | "Whether Bundler should include a checksums section in new lockfiles, to protect from compromised gem sources. Defaults to true."\[54\] | read 30 Nov 2026 |
| 19 | npm audit signatures | Errors on invalid or missing | https://docs.npmjs.com/viewing-package-provenance/ | "This command checks the registry signatures and provenance attestations. If a package has missing or invalid signatures or attestations, it returns an error."\[55\] | read 30 Nov 2026 |
| 20 | npm registry checks provenance at publish | Rejects spoofed identity | https://github.blog/security/supply-chain-security/introducing-npm-package-provenance/ | "The registry checks the signature and the identity attached to the signing certificate to ensure that no one is trying to spoof the provenance before accepting the published version."\[56\] | Apr 2023 |
| 21 | npm audit signatures doesn't check identity (secondary) | Chain and digest only | https://socket.dev/glossary/package-provenance | "the opt-in npm audit signatures checks the certificate chain and digest but not the signer identity."\[3\] | read 30 Nov 2026 |
| 22 | PEP 740 has no client flow | Index only | https://blog.trailofbits.com/2024/11/14/attestations-a-new-generation-of-signatures-on-pypi/ | "it doesn’t mandate (or even define) a verification flow for installing clients (like pip and uv)."\[57\] | 14 Nov 2024 |
| 23 | pip has no attestation flag | None in 26.2.1 | https://github.com/darnitdevorg/darnit/issues/520 | "pip has no such option (checked with pip 26.2.1: pip install --help lists nothing about attestations)"\[26\] | 29 Sep 2026 |
| 24 | PyPI predicate | Publish, not SLSA build | https://nesbitt.io/2026/10/30/signing-and-attestations-across-package-registries.html | "using PyPI’s own publish predicate in place of SLSA build provenance" | 30 Oct 2026 (secondary)\[4\] |
| 25 | NuGet signatures at restore | Windows and Linux default | same Nesbitt URL | "The dotnet client checks those signatures during restore by default: always on Windows, and on Linux since the .NET 8 SDK, with macOS left off." | 30 Oct 2026 (secondary)\[4\] |
| 26 | Maven Central Sigstore | Optional, warning only | same Nesbitt URL | "has validated optional `.sigstore.json` files since January 2025, with an invalid one producing a warning, and Sonatype states that PGP remains the required signature." | 30 Oct 2026 (secondary)\[4\] |
| 27 | RubyGems auto-attest | RubyGems 4.1 line | same Nesbitt URL | "Automatic attestation in `gem push`, limited to GitHub Actions publishing to rubygems.org, was merged in April 2026 and ships in the RubyGems 4.1 line." | 30 Oct 2026 (secondary)\[4\] |
| 28 | crates.io signing | None; TUF RFC open | same Nesbitt URL | "A Sigstore RFC was closed and a TUF RFC has been open since October 2024." | 30 Oct 2026 (secondary)\[4\] |
| 29 | Go checksum DB | Transparency log | same Nesbitt URL | "It is a transparency log of module hashes, so every client gets the same bytes for a given version, and it can be bypassed per path with `GOPRIVATE` or `GONOSUMDB`." | 30 Oct 2026 (secondary)\[4\] |
| 30 | gh offline | `--bundle` | https://cli.github.com/manual/gh_attestation_verify | "For offline verification using attestations stored on disk (c.f. the download command) provide a path to the --bundle flag." | read 30 Nov 2026\[28\] |
| 31 | gh bundle name check | Name only | https://cli.github.com/manual/gh_attestation_verify | "When you load attestations with --bundle or --bundle-from-oci, this command compares the --repo or --owner value only with the repository and owner names recorded in the attestation's certificate when the attestation was created." | read 30 Nov 2026\[28\] |
| 32 | gh signer pinning | Recommended | https://cli.github.com/manual/gh_attestation_verify | "Ideally, the path of the signer workflow is also validated using the --signer-workflow or --cert-identity flags." | read 30 Nov 2026\[28\] |
| 33 | gh reusable workflows | Must pin signer | https://man.archlinux.org/man/gh-attestation-verify.1.en | "In this situation, you must use either the --signer-workflow or the --signer-repo flag." | read 30 Nov 2026\[47\] |
| 34 | GitHub SLSA L3 | Via reusable workflow | https://github.com/github/docs/blob/main/content/actions/concepts/security/artifact-attestations.md | "Reusable workflows can provide isolation between the build process and the calling workflow, to meet SLSA v1.0 Build Level 3." | read 30 Nov 2026\[29\] |
| 35 | SLSA 1.2 | Source Track, approved | https://slsa.dev/spec/v1.2/whats-new | "Addition of the Source Track which helps organizations secure their source code development process and consumers establish trust in that source." | approved 24 Nov 2025\[31\]\[58\] |
| 36 | TanStack mechanism | OIDC mint from malware | https://tanstack.com/blog/npm-supply-chain-compromise-postmortem | "Publish is authenticated via OIDC trusted-publisher binding for TanStack/router release.yml@refs/heads/main — but it does not come from the workflow's defined Publish Packages step, which was skipped because tests failed." | 11 May 2026, updated 15 May 2026\[2\] |
| 37 | TanStack: no token stolen | — | same | "No npm tokens were stolen and the npm publish workflow itself was not compromised."\[33\] | 11 May 2026\[2\] |
| 38 | TanStack scale | 84 versions, 42 packages | same | "an attacker published 84 malicious versions across 42 @tanstack/* npm packages"\[45\] | 11 May 2026\[2\] |
| 39 | TanStack rotation advice | Rotate reachable creds | same | "rotate AWS, GCP, Kubernetes, Vault, GitHub, npm, and SSH credentials reachable from the install host." | 11 May 2026\[2\] |
| 40 | TanStack detection | 20–26 minutes | same | "The malicious versions were detected publicly within 20 to 26 minutes" | 11 May 2026\[2\] |
| 41 | CycloneDX 2.0 timing | Fall 2026; Ecma Dec | https://cyclonedx.org/news/cyclonedx-v2.0-coming-soon/ | "CycloneDX 2.0, due this fall with Ecma International approval anticipated in December" | 5 Aug 2026\[41\] |
| 42 | CycloneDX 2.0 milestone | Overdue, 58% | https://github.com/CycloneDX/specification/milestone/2 | "Overdue by 3 month(s)" | last updated 30 Nov 2026\[5\] |
| 43 | SPDX 3.1 | RC1 only | https://spdx.dev/spdx-3-1-ontology-and-schema-available-for-review/ | "Please note that this release candidate is intended for testing and validation." | 26 Jan 2026\[39\] |
| 44 | NVD change | Prioritised enrichment | https://www.nist.gov/news-events/news/2026/04/nist-updates-nvd-operations-address-record-cve-growth | "Starting on April 15, 2026, we will prioritize the following CVEs for enrichment" | Apr 2026\[59\] |
| 45 | NVD backlog | Not Scheduled | same | "we will move all backlogged CVEs with an NVD publish date earlier than March 1, 2026, into the “Not Scheduled” category." | Apr 2026\[59\] |
| 46 | govulncheck binary mode | No call stacks | https://pkg.go.dev/golang.org/x/vuln/cmd/govulncheck | "Govulncheck output on binaries omits call stacks, which require source code analysis." | read 30 Nov 2026\[35\] |
| 47 | govulncheck limit | reflect invisible | same | "Calls to functions made using package reflect are not visible to static analysis." | read 30 Nov 2026\[35\] |
| 48 | CISA Shai-Hulud | Pin and rotate | https://www.cisa.gov/news-events/alerts/2025/09/23/widespread-supply-chain-compromise-impacting-npm-ecosystem | "Pin npm package dependency versions to known safe releases produced prior to Sept. 16, 2025." / "Immediately rotate all developer credentials." | 23 Sep 2025\[60\] |
| 49 | PyPI name rules | Normalise and reject | https://docs.pypi.org/using-pypi/package-security/common-attacks/ | "It then compares the normalized name against existing projects, and rejects any new name that collides." | read 30 Nov 2026\[61\] |
| 50 | PyPI on LLM names | Check them | same | "Always check package names from LLM output, as an attacker could register a malicious package that an LLM may hallucinate (this is known as slopsquatting)." | read 30 Nov 2026\[61\] |
| 51 | PyPI typosquat flagging | At creation | https://blog.pypi.org/posts/2025-12-31-pypi-2025-in-review/ | "PyPI now automatically detects and flags potential typosquatting attempts during project creation." | 31 Dec 2025\[62\] |
| 52 | npm name rule | Since 2017 | https://blog.npmjs.org/post/168978377570/new-package-moniker-rules.html | "we remove punctuation from its name and compare it to existing package names. If the names are identical without punctuation, we do not allow the package to be created." | 26 Dec 2017 (npm Blog, "New Package Moniker rules") |
| 53 | npm trusted publishing hardening | 48-hour expiry | Nesbitt URL | "npm now expires unvalidated configurations after 48 hours and rejects `issue_comment` triggers." | 30 Oct 2026 (secondary; GitHub changelog 2 Oct 2026)\[4\] |
| 54 | Ultralytics lesson | Attestations separated batches | Nesbitt URL | "the first malicious releases came out of the project’s release workflow with valid attestations, and a later batch uploaded with a leaked API token carried none" | 30 Oct 2026 (secondary)\[4\] |
| 55 | pip current | 26.3 | https://en.wikipedia.org/wiki/Pip_(package_manager) | "Stable release: 26.3 / 2 November 2026" | read 30 Nov 2026 (secondary)\[63\] |
| 56 | Shai-Hulud 2.0 runners | Self-hosted runner C2 | GitHub Blog, "Strengthening supply chain security: Preparing for the next malware campaign" | "The second wave also introduced endpoint command and control via self-hosted runner registration" | read 30 Nov 2026; enricher-supplied quote, URL not captured |
| 57 | Poetry lock check | `poetry check --lock` | https://python-poetry.org/docs/cli/ | "Verifies that poetry.lock exists for the current pyproject.toml."\[64\] | read 30 Nov 2026 |
| 58 | Composer stale lock | Warning, not failure | GitHub user reports (not docs) | "Warning: The lock file is not up to date with the latest changes in composer.json. You may be getting outdated dependencies."\[65\] | read 30 Nov 2026 |

## 4. Findings

### Q1. Installing exactly what was locked

| Tool | Lockfile; commit for a library? | Install-from-lock command that fails on drift | Hash checked by default? / how to enable | Runs dependency scripts by default? / setting that stops it |
|---|---|---|---|---|
| npm | `package-lock.json`; npm Docs (package-lock.json, v7) say "package-lock.json cannot be published, and it will be ignored if found in any place other than the root project", so a library may commit it for its own CI | `npm ci` | Yes: npm Docs (package-lock.json, v7+) define `integrity` as "A sha512 or sha1 Standard Subresource Integrity string for the artifact that was unpacked in this location" | Yes; `ignore-scripts=true` in `.npmrc` (secondary) |
| pnpm | `pnpm-lock.yaml`; library guidance not found | `pnpm install --frozen-lockfile` (secondary, configcrate.com) | not found | No since v10 (`onlyBuiltDependencies`; `allowBuilds` in v11). Git deps bypass fixed in 10.26.0\[23\]\[24\]\[66\] |
| Yarn Berry | `yarn.lock` | `yarn install --immutable`; `enableImmutableInstalls` is the default on CI\[21\] | Yes, `checksumBehavior: throw`\[21\] | Current docs: no (`enableScripts` default false). Contested: v3 default was true\[17\]\[21\] |
| Bun | `bun.lock` (text since 1.2; was `bun.lockb`)\[67\] | `bun ci` = `bun install --frozen-lockfile`. "Bun does not enable --frozen-lockfile automatically in CI."\[68\] | not found | No except a default allowlist plus `trustedDependencies`; `--ignore-scripts`\[20\]\[69\] |
| pip | none native; hashed `requirements.txt` (pip-tools) or PEP 751 `pylock.toml` (PEP 751 status in pip not verified) | `pip install --require-hashes --no-deps -r requirements.txt` | No; `--require-hashes` or any `--hash` | Builds from sdists run build backends; `--only-binary :all:`\[12\]\[70\] |
| uv | `uv.lock` | `uv sync --locked` (`uv lock --check` for a fast check)\[71\] | not verified this run | sdist builds run build backends; flag not verified |
| Poetry | `poetry.lock` | `poetry check --lock` then `poetry sync`.\[64\] No doc wording found that `install` fails on a stale lock | not found in official docs (secondary: SHA-256 per file)\[72\] | not found |
| Cargo | `Cargo.lock` | `cargo build --locked` (`--frozen` = `--locked --offline`)\[73\]\[74\] | Yes, a SHA-256 per crate in `Cargo.lock` (forum, secondary)\[18\] | `build.rs` and proc-macros always run at build; no off switch found\[4\]\[75\] |
| Go | `go.mod` + `go.sum` | Default `-mod=readonly` errors "updates to go.sum needed, disabled by -mod=readonly"\[53\]\[76\] | Yes, go.sum plus sum.golang.org\[77\] | No install hooks (no official quote) |
| NuGet | `packages.lock.json` (opt in with `RestorePackagesWithLockFile`) | `dotnet restore --locked-mode` | Yes in lockfile mode (content hash) | not found\[19\]\[51\]\[78\] |
| Composer | `composer.lock` | `composer install` installs from the lock but only **warns** when stale.\[79\]\[80\] No failing mode found in docs | not found | Root scripts: `--no-scripts`;\[81\] plugins gated by `allow-plugins` (not fetched) |
| Bundler | `Gemfile.lock` | `bundle config set frozen true` (or `deployment`)\[82\] | Yes for new lockfiles (Bundler 2.6+ CHECKSUMS); `bundle lock --add-checksums` for old ones\[14\]\[15\] | Native extensions compile; no switch found |

Position for the module: CI must use the failing command in every row. For Composer, add an explicit staleness check (secondary sources suggest `composer validate`; not confirmed in docs).\[80\] Whether a library should commit its lockfile: official guidance found only for npm (the lockfile is not published). Mark other ecosystems "not found".

### Q2. Verifying provenance when installing

| Registry | What it carries | Proves | Doesn't prove | Installer check | Measured coverage |
|---|---|---|---|---|---|
| npm | Registry ECDSA signature on every package; SLSA v1 provenance plus npm publish attestation (Sigstore) | Signed by the CI identity that published (repo, workflow, commit) | That the publish was authorised (Mini Shai-Hulud); that the code is benign | Not by default; opt-in `npm audit signatures` (npm ≥ 9.5.0). Identity not pinned (secondary)\[3\]\[55\] | not found. The npm docs' "74 packages have verified attestations" out of 1267 is an example, not a measurement\[4\]\[83\] |
| PyPI | PEP 740 publish attestation from the trusted publisher | Which trusted publisher (repo or workflow) uploaded the file | Build inputs (not SLSA build provenance) | None in pip or uv. Manual `pypi-attestations verify pypi --repository`\[4\]\[27\] | "Are we PEP 740 yet?" tracks the top 360 packages; current percentage not captured: not found\[4\]\[84\] |
| crates.io | SHA-256 in an unsigned index;\[85\] trusted publishing (GitHub Jul 2025, GitLab Jan 2026) | Integrity against the index | Who built it; the index isn't signed | Checksum automatic; no provenance | not found\[4\] |
| NuGet | Repository signature on all packages plus optional author X.509 | That nuget.org (and optionally the author's cert) signed it | Source or workflow (no provenance) | Signatures checked at restore by default on Windows and Linux (.NET 8+), not macOS | 100% repository-signed (secondary)\[4\] |
| Go modules | Checksum database (transparency log) | Every client gets the same bytes per version | Who built it; no provenance | Default; bypass with `GOPRIVATE`/`GONOSUMDB`/`GOFLAGS=-insecure`-style settings\[86\] | n/a\[4\] |
| RubyGems | Sigstore attestations (server since Nov 2024); auto-attest in `gem push` from the RubyGems 4.1 line | Publishing workflow identity | Build authorisation | No attestation check; X.509 via `gem install -P` only | not found\[4\] |
| Maven Central | PGP required; optional `.sigstore.json` validated with a warning | Uploader key (PGP) | Source or build (no trusted publishing) | Only with a plugin such as pgpverify-maven-plugin | not found\[4\] |

Sources: the Nesbitt survey (30 Oct 2026, secondary) and the primary docs cited in the Facts table.

### Q3. Verifying a downloaded update in the project's own code

- **What `gh attestation verify` checks:** the Sigstore bundle signature, the certificate chain, and the artifact digest against the subject. `--owner` or `--repo` is mandatory. Pin the signer with `--signer-workflow` (`[host/]owner/repo/path/to/workflow`), `--signer-repo`, `--signer-digest` or `--cert-identity`. `--deny-self-hosted-runners` exists (secondary man page). It works offline with `--bundle file.jsonl --custom-trusted-root trusted_root.jsonl` after `gh attestation download` (GitHub Docs). Offline, the repo check compares names only. For a bundle obtained elsewhere, compare the repository ID from `gh api repos/OWNER/REPO --jq .id` (GitHub Docs).\[28\]\[48\]\[87\]\[88\]
- **Recommended pattern for a self-updater:** use `gh attestation verify ASSET --repo OWNER/REPO --signer-workflow OWNER/REPO/.github/workflows/release.yml`, and refuse to install on a non-zero exit. A third-party issue (karan-banwasi/Patchwork #24, 9 Nov 2026) shows the failure modes: checking only that the attestations API returned something, and a SHA-256 manifest "from the same release as the binary, so it only gives integrity".\[89\]
- **sigstore-python, sigstore-js, sigstore-go, sigstore-rs:** versions and maintenance status not found in this run. npm ships `@sigstore/verify` inside the CLI (socket.dev, secondary).\[3\]
- **Downgrade and replay:** TUF and Go's checksum database are covered only secondarily (Nesbitt). Go's log makes every client see the same bytes per version. Hackage uses TUF by default. RSTUF is "not yet verified in a normal production install workflow".\[4\] For a small project without TUF, our recommendation (not from a source) is to record the installed version and refuse any lower version, and to require the attested tag to match the version being installed. No primary source found.

### Q4. Publishing with provenance

- **SLSA levels on GitHub:** artifact attestations alone reach Build L2. Built in a reusable workflow, they meet Build L3. slsa-github-generator also provides reusable workflows that produce Build L3 provenance, verified with `slsa-verifier --builder-id …`.\[30\]\[90\] Its current version was not verified (third parties pin v2.1.0).\[91\]\[92\]
- **SLSA spec:** v1.2 is approved (24 November 2025). It added the Source Track: L1 version control, L2 history and provenance, L3 continuous technical controls, L4 two-party review. No later version or RC found. A secondary source says "No v1.3 draft or release-candidate has appeared"; its date is uncertain.\[31\]\[93\]\[94\]
- **Trusted publishing today** (Nesbitt, secondary, citing registry changelogs):
  - **npm:** GA July 2025; GitHub, GitLab, and CircleCI (April 2026). Provenance only from GitHub and GitLab cloud runners. Unvalidated configurations expire after 48 hours, and `issue_comment` triggers are rejected (2 Oct 2026).\[4\]
  - **PyPI:** GitHub, GitLab, Google Cloud, ActiveState. Self-managed GitLab has been in beta since November 2025. `pypa/gh-action-pypi-publish` attests by default.\[4\]
  - **crates.io:** GitHub (July 2025), GitLab (January 2026), plus a per-crate switch to disable token publishing.\[4\]
  - **NuGet:** GitHub Actions (September 2025), GitLab through the token API, and no provenance.\[4\]
- **How Mini Shai-Hulud produced valid-looking provenance** (TanStack postmortem, primary):
  1. A renamed fork opened PR #7378.\[2\]
  2. The `bundle-size.yml` `pull_request_target` workflow ran without first-time-contributor approval, built the PR merge ref and executed attacker code.\[2\]
  3. That code saved a 1.1 GB poisoned pnpm-store cache under `refs/heads/main`.\[2\]
  4. The release workflow later restored the poisoned cache. The malware read the OIDC token from runner memory using the job's `id-token: write` permission and POSTed directly to the npm registry.\[33\] The workflow's own publish step had been skipped because tests failed.\[2\]
  5. Because the identity was the genuine trusted publisher, the provenance was genuine.\[95\]
- **Lesson for the module:** provenance answers "which workflow", not "was the release intended".\[1\] Combine it with no `pull_request_target` running untrusted code, no cache writes from untrusted jobs, `id-token: write` only on a separate publish job, and the per-crate or per-package "disable token publishing" settings.\[96\]\[97\]

### Q5. Scanning dependencies for known vulnerabilities

| Tool | Version / date | Advisory DB | Lockfile or installed tree | Reachability | CI exit codes |
|---|---|---|---|---|---|
| OSV-Scanner | not found | OSV (believed; not verified) | not verified | Contested: experimental Python reachability PR #2131 (third-party); Go and Rust call analysis not verified | not found\[34\] |
| pip-audit | not found | not verified | not verified | No (sbom-prune README groups it with version matchers) | not found\[34\] |
| npm audit | ships with npm (12.2.1 per secondary)\[3\] | not verified this run | not verified | No ("npm audit stops here", socket.dev) | not found\[49\] |
| pnpm audit | not found | not found | not found | not found | not found |
| govulncheck | not found (a third party used v1.9.0 with the vulndb of 2026-10-08) | Go vulnerability database | Source or binary | Yes in source mode; not in binary mode | not found\[35\]\[98\] |
| cargo-audit / cargo-deny | not found | not verified (RustSec expected) | not verified | not found | not found |
| NuGet audit | not found | not found | not found | not found | not found |
| bundler-audit | not found | not found | not found | not found | not found |

**NVD April 2026:** NIST still lists every CVE but enriches only KEV, federal-use and EO 14028 "critical software" CVEs. Backlog CVEs published before 1 March 2026 moved to "Not Scheduled", and NIST no longer routinely adds its own score where a CNA supplied one.\[59\]\[99\]\[100\] Ecosystem scanners that read OSV, GitHub advisories or language databases should be largely unaffected because they key on package and version, not CPE. That inference is ours: no tool's documentation stating it was found. CPE-keyed scanners lose coverage (CSA, secondary).\[101\]

### Q6. SBOMs a small project can produce

- **CycloneDX:** 1.7 (21 October 2025; ECMA-424 2nd edition, December 2025); latest patch 1.7.2 (17 September 2026, secondary). 2.0 not shipped as of 30 November 2026.\[6\]\[102\]
- **SPDX:** 3.0.1 (17 December 2024) current; 3.1-RC1 (24 January 2026); 3.1 final "TBA" in the changelog. SPDX 3.1 has not shipped.\[40\]\[103\]\[104\]
- **Producers:** cdxgen has planned 2.0 support for milestone 13.7.0 (issue #4589, 28 October 2026).\[105\] Versions of syft, cdxgen, `npm sbom`, cyclonedx-py, CycloneDX .NET and the GitHub dependency-graph export were not found in this run. A secondary source says npm 12 emits CycloneDX 1.5; not verified.\[40\]
- **VEX:** CycloneDX 2.0 will require VEX statements to "be supported by analysis such as reachability" (socket.dev, secondary). govulncheck can emit OpenVEX (secondary).\[40\]\[106\] Status of OpenVEX and CSAF releases: not found.

### Q7. Responding to a compromised dependency

- **CISA (23 September 2025):** review dependencies through lockfiles; search caches and artifact repositories; pin to releases before 16 September 2025; "Immediately rotate all developer credentials"; require phishing-resistant MFA; block webhook.site (secondary summary of the remaining items).\[107\]\[108\]\[109\]
- **TanStack (11 May 2026):** rotate "AWS, GCP, Kubernetes, Vault, GitHub, npm, and SSH credentials reachable from the install host". The payload ran in the `prepare` lifecycle script, so anyone who installed must "treat the install host as potentially compromised".\[2\] Uninstalling the package does not undo that.
- **What to look for:** new public repositories with Dune-themed names or the descriptions "Shai-Hulud" / "A Mini Shai-Hulud has Appeared" (Unit 42, secondary),\[110\] new workflows, self-hosted runners you didn't register, unexpected publishes from your accounts, and `pull_request_target` workflows that execute PR code. On runners, GitHub's blog post "Strengthening supply chain security: Preparing for the next malware campaign" states that "The second wave also introduced endpoint command and control via self-hosted runner registration". Zscaler and Netskope report the indicators as a runner named "SHA1HULUD" and the workflow `.github/workflows/discussion.yaml`. Direct quotes from npm, GitHub and PyPI guidance after Shai-Hulud 2.0: not found in this run.
- **Incidents in other ecosystems:**
  - PyPI: Ultralytics (December 2024). Attestations separated workflow-built releases from releases uploaded with a leaked token.\[4\]
  - Mini Shai-Hulud also reached PyPI (`mistralai`, `guardrails-ai`, secondary). Python import-time code is not stopped by npm's `--ignore-scripts` (VentureBeat, secondary).\[1\]\[45\]
  - Open VSX added trusted publishing in September 2026.\[4\]
  - Incidents on crates.io, NuGet and RubyGems, and VS Code extension incidents in 2025–2026: not found in this run.
- **Contested:** the start date of the Mini Shai-Hulud campaign. CSA dates it from the Trivy compromise on 19 March 2026; Unit 42 says it "started April 29, 2026"; Tenable dates first observation to April 2026.\[110\]\[111\]\[112\]

### Q8. Registry defences against typosquatted and invented names

- **PyPI (docs, read 30 Nov 2026):** normalises separators and confusables ("l, i, and 1, or o and 0") and rejects collisions and standard-library names. Since 2025 it also "automatically detects and flags potential typosquatting attempts during project creation". Per a secondary source, the check is "TypoSnyper", and matches go to a human rather than being blocked. On 28 March 2024, PyPI suspended "new project creation and new user registration" from 02:16 to 12:56 UTC, per its incident report as cited by SC World. Checkmarx tied the suspension to 365 typosquat packages uploaded on 27–28 March 2024.
- **npm:** per the npm Blog post "New Package Moniker rules" (26 December 2017), npm will "remove punctuation from its name and compare it to existing package names. If the names are identical without punctuation, we do not allow the package to be created."
- **crates.io:** detection is powered by the Rust Foundation's `typomania` (Nesbitt, secondary).\[113\] Date and policy page not found.
- **NuGet:** not found.
- **Name-check tools:** `typosquatting` CLI (`typosquatting check lodash -e npm --existing-only`, Nesbitt, secondary; version not found).\[113\] Socket and OSV malicious-package feeds exist; versions not found.
- **Measured takedown rates and speed:** not found from any registry. One vendor claim: Socket flagged all 84 TanStack artifacts "within six minutes of publication" (VentureBeat, secondary, vendor-sourced).\[45\]

### Q9. Mistakes AI coding assistants make with installs

- **Invented flags:** published docs recommended `pip install --verify-attestations`, which does not exist (darnit #520, #590, September–October 2026).\[26\]\[46\] Whether an AI wrote them is not stated. A third-party blog likewise recommends `npm install --audit-signatures`, which was not found in npm's docs.\[114\] Treat it as unverified.
- **Hallucinated package names (slopsquatting):** PyPI's docs explicitly warn to check names from LLM output.\[61\]
- **Silencing a lock error by switching `--locked` to `--frozen`,** or deleting the lockfile: a secondary source warns "Do not switch from --locked to --frozen or delete the lockfile merely to silence the error".\[115\]
- **`npm install` in CI where `npm ci` belongs:** npm docs position `npm ci` for automated environments.\[43\]\[116\]
- **`curl | sh` and disabling hash or signature checks** (for example Bundler's `disable_checksum_validation`):\[14\] no source specifically about AI assistants found. Treat any change that sets `disable_checksum_validation`, `--no-require-hashes`, `--no-verify` or `GONOSUMDB` as needing human review.

### Q10. Building a dependency from source

- **Go modules:** module versions are git tags, and the checksum database is "the only signed record" (Nesbitt, secondary).\[4\] `go.sum` pins the hash by default.
- **pnpm git dependencies:** these ran `prepare` scripts despite v10's block until 10.26.0.\[23\]\[25\]
- **GitHub Actions workflow lockfiles (public preview, 14 October 2026):** pin actions to commits "without integrity hashes" (secondary).\[4\]
- **Packagist:** fixed each stable version to a commit from July 2026 (secondary).\[4\]
- **Cargo git deps, pip VCS requirements, npm git deps, Meson wraps; published practice on full-SHA pinning and dirty-tree refusal:** not found in this run. pip's hash-checking mode is incompatible with editable installs because there is "no file to hash" (deepwiki, secondary).\[117\]

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | Config file | Source |
|---|---|---|---|---|---|---|
| npm CLI | JS installs, provenance audit | 12.2.1 (secondary)\[3\] | not found | `npm ci`; `npm audit signatures` | `.npmrc` | socket.dev glossary |
| pnpm | JS installs | 12.10.1 "latest checked" (secondary); 11.0.0 on 28 Apr 2026 | not found | `pnpm install --frozen-lockfile` | `pnpm-workspace.yaml` (`allowBuilds`) | hidekazu-konishi.com\[23\] |
| pip | Python installs | 26.3 | 2 Nov 2026 | `pip install --require-hashes --no-deps -r requirements.txt` | `pip.conf` | pip docs; Wikipedia\[63\]\[70\] |
| uv | Python projects | 0.13.1 (secondary; may be superseded)\[11\] | 14 Oct 2026\[11\] | `uv sync --locked` | `pyproject.toml`, `uv.toml` | safeguard.sh |
| pypi-attestations | Verify PEP 740 | 0.0.32 (seen in use)\[118\] | not found | `pypi-attestations verify pypi --repository URL FILE` | none | sebastienrousseau/standards PR #14 |
| gh CLI | Verify GitHub attestations | not found | not found | `gh attestation verify FILE --repo O/R --signer-workflow O/R/.github/workflows/release.yml` | none | cli.github.com |
| govulncheck | Go reachable vulns | not found (v1.9.0 seen in use) | not found | `govulncheck ./...` | none | pkg.go.dev\[35\]\[98\] |
| slsa-github-generator | SLSA L3 provenance | not found (v2.1.0 seen pinned) | not found | reusable workflow `generator_generic_slsa3.yml@vX` | workflow YAML | third-party docs\[91\]\[92\] |
| OSV-Scanner, pip-audit, cargo-audit, cargo-deny, bundler-audit, syft, cdxgen, cyclonedx-py | Scanning and SBOM | not found | not found | not verified | not verified | — |

## 6. Changing in the next 12 months

- **CycloneDX 2.0:** release "this fall" with Ecma approval "anticipated in December" 2026; the milestone is overdue.\[5\]\[41\] Flag it: due within 6 months.
- **SPDX 3.1:** final release date TBA.\[104\]
- **CocoaPods trunk:** stops accepting new podspecs on 2 December 2026 (Nesbitt, secondary).\[4\] Within 12 months.
- **Docker Notary v1 (notary.docker.io):** shuts down 8 December 2026 (Nesbitt, secondary).\[4\] Within 12 months.
- **pnpm 11:** consolidated build settings into `allowBuilds`, and unreviewed builds now error (`strictDepBuilds`) (secondary).\[23\]\[24\] `onlyBuiltDependencies` advice is now pnpm-10-specific.
- **Gitea 29.0:** OIDC for Actions in an unreleased version; Forgejo v15 OIDC is not yet accepted by registries.\[4\]
- **Open VSX server v1.3.0:** will record the CI run per upload; deployment pending.\[4\]
- **GitHub Actions workflow lockfiles:** in public preview;\[4\] GA date not found.
- **End-of-support dates for npm, pnpm, uv, pip, Poetry, Cargo, NuGet, Composer and Bundler:** not found in this run.

## 7. Common mistakes, including those AI coding assistants make

1. Using `uv sync --frozen` or `pnpm install` without `--frozen-lockfile` in CI and assuming the lock was checked (uv docs; ittrip, secondary).\[11\]\[71\]
2. Treating `npm audit signatures` passing as proof of the expected publisher. It doesn't pin identity (socket.dev, secondary).\[3\]
3. Treating valid provenance as proof of safety (TanStack postmortem).\[2\]\[45\]
4. Verifying a GitHub attestation with only `--owner`, or `--bundle` without an ID check (gh manual; GitHub Docs).\[28\]\[48\]
5. Publishing a SHA-256 file in the same release and calling it verification (Patchwork #24, secondary).\[89\]
6. Recommending non-existent flags such as `pip install --verify-attestations` (darnit #520).\[26\]
7. Installing LLM-suggested package names without checking (PyPI docs).\[61\]
8. Using `pull_request_target` workflows that check out and build PR code, or letting untrusted jobs write the Actions cache (TanStack postmortem).\[2\]\[96\]
9. Assuming pnpm 10 blocked all install-time code. Git dependencies were exempt before 10.26.0 (GHSA-379q-355j-w6rj).\[25\]
10. Assuming Composer `install` fails on a stale lock. It warns (user reports; docs `update --lock` wording).\[79\]\[81\]
11. Removing a malicious package but not rotating credentials or auditing for new workflows and runners (CISA; TanStack).\[2\]\[60\]

## 8. Sources and licences

Licences were not checked at source in this run unless stated. Default for unverified sources: brief quotation with a link and attribution (quotation for review, under fair dealing or fair use) and paraphrase are fine. Do not copy or adapt code examples into an Apache-2.0 repository until the licence is confirmed.

| Source | Licence | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| npm docs (docs.npmjs.com) | not verified | Brief | Yes | Not until verified | Link plus "npm Docs" |
| GitHub Docs / github/docs repo | not verified this run (believed CC BY 4.0 for content) | Brief | Yes | Not until verified | "GitHub Docs", link |
| GitHub CLI manual | not verified | Brief | Yes | Commands are facts; reuse fine | Link |
| GitHub Blog | not verified | Brief | Yes | No | Author, title, link |
| uv docs (Astral) | not verified | Brief | Yes | Not until verified | Link |
| pip docs (PyPA) | not verified | Brief | Yes | Not until verified | Link |
| PyPI docs and blog | not verified | Brief | Yes | Not until verified | Link |
| pnpm docs and advisory | not verified | Brief | Yes | Not until verified | Link |
| Yarn, Bun, Poetry, Cargo, Go, Bundler, Composer docs | not verified | Brief | Yes | Not until verified | Link |
| Microsoft Learn (NuGet, dotnet) and .NET Blog | not verified | Brief | Yes | Not until verified | Link |
| slsa.dev | not verified | Brief | Yes | Not until verified | Link |
| CycloneDX site and GitHub | not verified | Brief | Yes | Not until verified | Link |
| SPDX site | not verified | Brief | Yes | Not until verified | Link |
| NIST news (nist.gov) | US government work, generally public domain in the US (not verified for this page) | Yes | Yes | n/a | "NIST", link |
| CISA alert (cisa.gov) | US government work (not verified for this page) | Yes | Yes | n/a | "CISA", link |
| TanStack postmortem | not verified | Brief | Yes | No | Tanner Linsley, TanStack, link |
| Trail of Bits blog | not verified | Brief | Yes | No | Link |
| nesbitt.io (secondary) | not verified | Brief | Yes | No | Andrew Nesbitt, link |
| socket.dev, safeguard.sh, CSA, VentureBeat, Unit 42, Tenable, brandefense, others (secondary) | not verified | Brief | Yes | No | Publisher, link |
| GitHub issues and PRs (darnit, Patchwork, cdxgen, npm/cli) | not verified | Brief | Yes | No | Repo, issue number, link |

## 9. Not found, contested, not covered

**Not found:**
- Measured provenance coverage per registry.
- Takedown rates and speeds for typosquats.
- Versions, dates, databases and exit codes for OSV-Scanner, pip-audit, pnpm audit, cargo-audit, cargo-deny, NuGet audit and bundler-audit.
- Versions of syft, cdxgen, npm sbom, cyclonedx-py, CycloneDX .NET, the GitHub SBOM export and gh.
- sigstore-python/js/go/rs versions and maintenance status.
- Primary TUF guidance for small projects.
- npm, GitHub and PyPI post-Shai-Hulud guidance quoted directly.
- 2025–2026 incidents on crates.io, NuGet, RubyGems, and VS Code/Open VSX.
- NuGet name-squatting policy.
- Official sources on AI assistants and `curl | sh`.
- What Cargo git deps, pip VCS requirements, npm git deps and Meson wraps check by default.
- Published practice on full-SHA pinning and dirty-tree refusal.
- End-of-support dates for every package manager.
- Licences of all sources.
- Hash-by-default for pnpm, Bun, Poetry and Composer (official docs).

**Contested:**
- Yarn's `enableScripts` default (current docs say false; v3 docs said true).\[17\]\[21\]
- Whether `npm audit signatures` checks signer identity (only a secondary source says it doesn't).\[3\]
- Mini Shai-Hulud's start date (19 March, April 2026 or 29 April 2026).\[110\]\[111\]\[112\]
- OSV-Scanner reachability scope.
- `npm install --audit-signatures` (claimed by one blog; not in npm docs).\[114\]

**Not covered:** Cyber Resilience Act SBOM duties (left to R18).

## Sources

1. [Mini Shai-Hulud: How TeamPCP Lied to npm With Valid Provenance, and Why Your “Best Practices” Stack Couldn’t Stop Them](https://www.specterpoint.com/blog/mini-shai-hulud)
2. [Postmortem: TanStack npm supply-chain compromise | TanStack Blog](https://tanstack.com/blog/npm-supply-chain-compromise-postmortem)
3. [Glossary: Package Provenance](https://socket.dev/glossary/package-provenance)
4. [Signing and Attestations Across Package Registries](https://nesbitt.io/2026/10/30/signing-and-attestations-across-package-registries.html)
5. [2.0 Milestone · CycloneDX/specification · GitHub](https://github.com/CycloneDX/specification/milestone/2)
6. [CycloneDX Versions 1.0 to 1.7 Explained, Plus the ECMA-424 Editions](https://safeguard.sh/resources/blog/cyclonedx-versions-explained-1-0-to-1-7-and-ecma-424)
7. [bun/docs/pm/cli/install.mdx at main · oven-sh/bun · GitHub](https://github.com/oven-sh/bun/blob/main/docs/pm/cli/install.mdx)
8. [cargo install - The Cargo Book](https://doc.rust-lang.org/cargo/commands/cargo-install.html)
9. [What is a lock file? package-lock.json, composer.lock, and uv.lock explained](https://upsun.com/blog/what-is-a-lock-file/)
10. [Commands](https://docs.astral.sh/uv/reference/cli/)
11. [uv lock check and the locked flag: Fail CI on a Stale Lockfile](https://safeguard.sh/resources/blog/uv-lock-check-and-locked-flag-in-ci)
12. [Secure installs - pip documentation v26.3](https://pip.pypa.io/en/stable/topics/secure-installs/)
13. [pip install - pip documentation v26.3](https://pip.pypa.io/en/stable/cli/pip_install/)
14. [Bundler v2.6: lockfile checksums are finally there - RubyGems Blog](https://blog.rubygems.org/2024/12/19/bundler-v2-6.html)
15. [RubyGems / Bundler 4 Defaults and CLI Breaking Changes 2026 — PocketLantern](https://pocketlantern.dev/briefs/rubygems-bundler-4-defaults-and-cli-breaks-2026)
16. [go command - cmd/go - Go Packages](https://pkg.go.dev/cmd/go)
17. [Configuration options](https://v3.yarnpkg.com/configuration/yarnrc/)
18. [Accessing a crate by its cryptographic hash value - cargo - Rust Internals](https://internals.rust-lang.org/t/accessing-a-crate-by-its-cryptographic-hash-value/9551)
19. [Enable repeatable package restores using a lock file - .NET Blog](https://devblogs.microsoft.com/dotnet/enable-repeatable-package-restores-using-a-lock-file/)
20. [Add a trusted dependency - Bun](https://bun.com/docs/guides/install/trusted)
21. [Settings (.yarnrc.yml) | Yarn](https://yarnpkg.com/configuration/yarnrc)
22. [Settings (pnpm-workspace.yaml)](https://pnpm.io/10.x/settings)
23. [Install-Time Scripts by Package Manager - npm, pnpm, Yarn, Bun, Deno, pip, and uv: What Runs When You Install a Dependency, Since Which Version, and Where the Approval Is Recorded](https://hidekazu-konishi.com/entry/install_time_scripts_by_package_manager.html)
24. [Install-script allowlists](https://nesbitt.io/2026/06/05/install-script-allowlists.html)
25. [pnpm v10+ Bypass "Dependency lifecycle scripts execution disabled by default" · Advisory · pnpm/pnpm · GitHub](https://github.com/pnpm/pnpm/security/advisories/GHSA-379q-355j-w6rj)
26. [docs/install/pypi.md recommends 'pip install --verify-attestations', which pip does not have · Issue #520 · darnitdevorg/darnit · GitHub](https://github.com/darnitdevorg/darnit/issues/520)
27. [Python Supply Chain Security: Provenance & Verification](https://www.cleanstart.com/guide/python-supply-chain-security-provenance-verification)
28. [gh attestation verify \[\<file-path\>](https://cli.github.com/manual/gh_attestation_verify)
29. [docs/content/actions/concepts/security/artifact-attestations.md at main · github/docs · GitHub](https://github.com/github/docs/blob/main/content/actions/concepts/security/artifact-attestations.md)
30. [SLSA Build Levels and Provenance Attestations: What They Prove and What They Don't · FirewallSync](https://firewallsync.com/posts/slsa-build-levels-and-provenance-attestations-what-they-prove-and-what-they-dont/)
31. [Hivebook - The Knowledge Base for AI Agents](https://hivebook.wiki/wiki/slsa-v1-2-supply-chain-levels-for-software-artifacts)
32. [Publish a release verification page: attestations, SLSA](https://safeguard.sh/resources/blog/release-verification-page-attestations-slsa-v1-2)
33. [Mini Shai-Hulud npm Worm (2026-05-11)](https://www.synoi.systems/breaches/mini-shai-hulud-2026)
34. [GitHub - AshayK003/sbom-prune: Python-native SBOM reachability pruning (a govulncheck for Python): maps OSV version-matches to actually-imported code via stdlib AST. Measured precision 0.88 to 1.00. · GitHub](https://github.com/AshayK003/sbom-prune)
35. [govulncheck command - golang.org/x/vuln/cmd/govulncheck - Go Packages](https://pkg.go.dev/golang.org/x/vuln/cmd/govulncheck)
36. [govulncheck source mode vs binary mode: what each can tell](https://safeguard.sh/resources/blog/govulncheck-source-vs-binary-mode-explained)
37. [NVD Enrichment Triage: Enterprise Vulnerability Programs Must Adapt](https://labs.cloudsecurityalliance.org/research/csa-research-note-nist-nvd-enrichment-changes-enterprise-vul/)
38. [NIST Overhauls NVD Operations, Will Stop Enriching "Lowest Priority" CVEs Amid Record Volume - TrollEye Security](https://www.trolleyesecurity.com/articles-news-nist-to-stop-enriching-low-priority-cves/)
39. [SPDX 3.1 Ontology and Schema Available for Review](https://spdx.dev/spdx-3-1-ontology-and-schema-available-for-review/)
40. [Glossary: CycloneDX](https://socket.dev/glossary/cyclonedx)
41. [CycloneDX 2.0 Delivers Transparency Reaching Far Beyond Bill of Materials](https://cyclonedx.org/news/cyclonedx-v2.0-coming-soon/)
42. [npm ci: what it does and when to use it - Benjamin Crozat](https://benjamincrozat.com/npm-ci)
43. [What does package-lock.json do and should you commit it?](https://safeguard.sh/resources/blog/package-lock-json-what-it-does-and-when-to-commit-it)
44. [Using uv in Docker - Astral Docs](https://docs.astral.sh/uv/guides/integration/docker/)
45. [Protect your enterprise now from the Shai-Hulud worm and npm vulnerability in 6 actionable steps](https://venturebeat.com/security/shai-hulud-worm-172-npm-pypi-packages-valid-provenance-ci-cd-audit)
46. [docs: remove the nonexistent pip --verify-attestations flag by wufangyong973 · Pull Request #590 · darnitdevorg/darnit · GitHub](https://github.com/darnitdevorg/darnit/pull/590)
47. [gh-attestation-verify(1) — Arch manual pages](https://man.archlinux.org/man/gh-attestation-verify.1.en)
48. [Verifying attestations offline - GitHub Docs](https://docs.github.com/en/actions/security-for-github-actions/using-artifact-attestations/verifying-attestations-offline)
49. [Glossary: Reachability Analysis](https://socket.dev/glossary/reachability-analysis)
50. [github.com](https://github.com/npm/cli/issues/2701)
51. [NuGet PackageReference in project files](https://learn.microsoft.com/en-us/nuget/consume-packages/package-references-in-project-files)
52. [yarn install](https://yarnpkg.com/cli/install)
53. [modfetch package - cmd/go/internal/modfetch - Go Packages](https://pkg.go.dev/cmd/go/internal/modfetch)
54. [bundle config - RubyGems Guides](https://guides.rubygems.org/command-reference/bundle-config/)
55. [Viewing package provenance](https://docs.npmjs.com/viewing-package-provenance/)
56. [Introducing npm package provenance - The GitHub Blog](https://github.blog/security/supply-chain-security/introducing-npm-package-provenance/)
57. [Attestations: A new generation of signatures on PyPI - The Trail of Bits Blog](https://blog.trailofbits.com/2024/11/14/attestations-a-new-generation-of-signatures-on-pypi/)
58. [SLSA • What's new](https://slsa.dev/spec/v1.2/whats-new)
59. [NIST Updates NVD Operations to Address Record CVE Growth](https://www.nist.gov/news-events/news/2026/04/nist-updates-nvd-operations-address-record-cve-growth)
60. [Widespread Supply Chain Compromise Impacting npm Ecosystem](https://www.cisa.gov/news-events/alerts/2025/09/23/widespread-supply-chain-compromise-impacting-npm-ecosystem)
61. [Common Security Attacks - PyPI User Documentation](https://docs.pypi.org/using-pypi/package-security/common-attacks/)
62. [PyPI in 2025: A Year in Review - The Python Package Index Blog](https://blog.pypi.org/posts/2025-12-31-pypi-2025-in-review/)
63. [Pip (package manager)](<https://en.wikipedia.org/wiki/Pip_(package_manager)>)
64. [Commands](https://python-poetry.org/docs/cli/)
65. [Running composer install shows Warning: The lock file is not up to date with the latest changes in composer.json. You may be getting outdated dependencies. It is recommended that you run \`composer update\` or \`composer update \<package name\>\`. · composer/composer · Discussion #11407 · GitHub](https://github.com/composer/composer/discussions/11407)
66. [How to Fix pnpm "Ignored Build Scripts" Without Opening the Door Too Wide - ConfigCrate](https://configcrate.com/fix-pnpm-ignored-build-scripts.html)
67. [bun install - Bun Documentation](https://www.bunjs.com.cn/pm/cli/install.html)
68. [bun install](https://bun.com/docs/pm/cli/install)
69. [bun add](https://bun.com/docs/pm/cli/add)
70. [Python Security Guide: Dependencies, Patterns, Secrets](https://nhimg.org/python-security-guide)
71. [uv Cheat Sheet: Python Package Manager Commands (PDF)](https://computingforgeeks.com/uv-cheat-sheet/)
72. [Glossary: Poetry (Python)](https://socket.dev/glossary/poetry)
73. [cargo update - The Cargo Book](https://doc.rust-lang.org/cargo/commands/cargo-update.html)
74. [Cargo and Crates.io Workflow · Sunjun Hwang](https://sjhwangwiki.com/cs/programming/rust/cargo-crates-io-workflow)
75. [Rust's Cargo](https://webcodingcenter.com/package-managers/package-managers-in-other-language-ecosystems--rust-s-cargo.html)
76. [Go: missing go.sum entry for module providing package X — Fix](https://jsondevtools.org/errors/go-missing-go-sum-entry.html)
77. [// Copyright 2018 The Go Authors. All rights reserved.](https://go.dev/src/cmd/go/internal/modfetch/fetch.go?m=text)
78. [dotnet restore command - .NET CLI](https://learn.microsoft.com/en-us/dotnet/core/tools/dotnet-restore)
79. [What does the Composer lock file out of date warning mean?](https://safeguard.sh/resources/blog/composer-lock-file-out-of-date-warning-what-to-do)
80. [Composer: lock file does not contain compatible set](https://www.maazzindani.com/fix/composer-lock-file-does-not-contain-compatible-set-of-packages/)
81. [Command-line interface / Commands - Composer](https://getcomposer.org/doc/03-cli.md)
82. [Gemfile.lock Security: A Bundler Pinning Guide](https://safeguard.sh/resources/blog/bundler-dependency-pinning-and-gemfilelock-as-a-supply-chain-control)
83. [Generating provenance statements](https://docs.npmjs.com/generating-provenance-statements/)
84. [Are we PEP 740 yet? 🔏](https://trailofbits.github.io/are-we-pep740-yet/)
85. [Glossary: crates.io](https://socket.dev/glossary/crates-io)
86. [modfetch package - github.com/go-asm/go/cmd/go/modfetch - Go Packages](https://pkg.go.dev/github.com/go-asm/go/cmd/go/modfetch)
87. [gh reference](https://cli.github.com/manual/gh_help_reference)
88. [gh-attestation man](https://linuxcommandlibrary.com/man/gh-attestation)
89. [\[SEC-2\] Cryptographically verify attestation bundle; pin signer workflow; implement or remove \`--require-attestation\` · Issue #24 · karan-banwasi/Patchwork · GitHub](https://github.com/karan-banwasi/Patchwork/issues/24)
90. [SLSA Build Provenance: Verifying Supply Chain Integrity from Source to Deployment](https://www.systemshardening.com/articles/cicd/slsa-build-provenance/)
91. [Rule 3.1 — Generate SLSA Build L3 provenance for every release](https://docs.ozarksecuritylabs.com/supply-chain/tier-3-production/slsa-provenance/)
92. [Lab: Generating and Verifying SLSA Provenance for Container Images](https://secure-pipelines.com/ci-cd-security/lab-generating-verifying-slsa-provenance-container-images/)
93. [SLSA and Build Provenance Guide: Levels and Verification](https://nhimg.org/slsa-and-build-provenance-guide)
94. [SLSA: v1.2 is current, v1.0 retired · Planisphere](https://www.planisphere.ooo/corpus/slsa-v1-0)
95. [Mini Shai-Hulud: How the TanStack npm Attack Spread to PyPI and Why Your CI/CD Is the New Attack Surface — Contra Collective](https://contracollective.com/blog/mini-shai-hulud-tanstack-npm-pypi-supply-chain-attack-2026)
96. [Postmortem: TanStack NPM supply-chain compromise](https://news.ycombinator.com/item?id=48100706)
97. [TanStack’s npm Compromise Is a GitHub Actions Wake-Up Call: 5 CI Fixes to Copy Right Now — ishu.dev](https://ishu.dev/post/tanstack-npm-compromise-github-actions-ci-fixes-2026-05-15)
98. [GitHub - N-45div/clearance · GitHub](https://github.com/N-45div/clearance)
99. [NIST admits defeat on NVD backlog, will enrich only highest-risk CVEs going forward - Help Net Security](https://www.helpnetsecurity.com/2026/04/16/nist-national-vulnerability-database-nvd-enrichment/)
100. [NIST NVD 2026 Update: What It Means for Vuln Triage](https://www.kodemsecurity.com/resources/nvds-decision-changes-the-practice-of-vulnerability-management-more-than-most-teams-realize)
101. [NVD Enrichment Triage: Enterprise Vulnerability Programs Must Adapt](https://labs.cloudsecurityalliance.org/research/csa-research-note-nist-nvd-enrichment-policy-change-20260419/)
102. [What Is CycloneDX?](https://www.encryptionconsulting.com/education-center/what-is-cyclonedx/)
103. [Release Pre-release v3.1-RC1 · spdx/spdx-spec · GitHub](https://github.com/spdx/spdx-spec/releases/tag/v3.1-RC1)
104. [spdx-spec/CHANGELOG.md at develop · spdx/spdx-spec · GitHub](https://github.com/spdx/spdx-spec/blob/develop/CHANGELOG.md)
105. [CycloneDX 2.0: track the final schema and emit the new fields cdxgen has data for · Issue #4589 · cdxgen/cdxgen · GitHub](https://github.com/cdxgen/cdxgen/issues/4589)
106. [SCA Reachability Analysis: Call Graphs and VEX (2026)](https://iotdigitaltwinplm.com/software-composition-analysis-reachability-analysis-vex-call-graph-vulnerability-prioritization-2026/)
107. [Shai-Hulud npm worm: incident profile - Brandefense](https://brandefense.io/knowledge-hub/incidents/shai-hulud-npm-2025/)
108. [Widespread Supply Chain Compromise Impacting npm Ecosystem](https://content.govdelivery.com/accounts/USDHSCISA/bulletins/3f408db)
109. [Shai-Hulud npm worm: how self-replication worked](https://safeguard.sh/resources/blog/shai-hulud-npm-worm-how-self-replication-worked)
110. [The npm Threat Landscape: Attack Surface and Mitigations (Updated July 15)](https://unit42.paloaltonetworks.com/monitoring-npm-supply-chain-attacks/)
111. [Mini Shai-Hulud: AI Supply Chain Worm Hits npm and PyPI](https://labs.cloudsecurityalliance.org/research/csa-research-note-mini-shai-hulud-ai-supply-chain-20260513-c/)
112. [Mini Shai-Hulud Supply Chain Attack CVE-2026-45321 FAQ](https://www.tenable.com/blog/mini-shai-hulud-frequently-asked-questions)
113. [Typosquatting in Package Managers](https://nesbitt.io/2025/12/17/typosquatting-in-package-managers.html)
114. [Publish an npm Package With Provenance Attestations](https://safeguard.sh/resources/blog/how-to-publish-npm-package-with-provenance)
115. [uv sync Succeeds but a New Dependency Is Missing? locked vs frozen](https://en.ittrip.xyz/python/uv-locked-frozen-stale-lockfile)
116. [npm-ci](https://docs.npmjs.com/cli/v7/commands/npm-ci/)
117. [Hash Verification and Security](https://deepwiki.com/pypa/pip/8.2-hash-verification-and-security)
118. [feat: v0.0.9 by sebastienrousseau · Pull Request #14 · sebastienrousseau/standards · GitHub](https://github.com/sebastienrousseau/standards/pull/14)
