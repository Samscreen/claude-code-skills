# Releases and versions

Read this for cutting and publishing a release; making or protecting a release tag; a release
workflow, such as a publish workflow that never runs after the tag; checking a release's
provenance; a changelog entry; the next version number; or backporting to a release branch.

The commits it releases are `commits-and-pull-requests`; the checks that must pass first are
`ci-workflows`; deploys, `ci-cd`; support windows, advisories and deprecation timelines,
`versioning-and-releases`.

## Rules

1. **Release from an annotated tag on the release commit's SHA,** after the changelog entry and
   after CI is green on that commit. The tag is optional where the project's records make a
   release a commit named in a committed manifest that consumers pin by SHA.
2. **A tag or release a job makes with `GITHUB_TOKEN` starts no other workflow** (fact
   `token-no-trigger`), so a workflow on `push: tags` or `release` never runs.
   Publish in the same job, or call the publish workflow with `workflow_call`.
3. **Add the changelog entry in the same pull request as the change,** written for its users.
4. **Keep a second release line only when users need it,** and backport to it with
   `git cherry-pick -x`, one focused pull request per fix.

### Releases

1. **Write the changelog entry,** under the version's heading, before the tag.
2. **Read CI's conclusion on the exact commit you're releasing.** A green run on another commit
   proves nothing here.
3. **Tag that commit by its SHA,** never a branch, whose tip may move, and before a later commit
   changes a workflow: a job's token can't push a tag on a commit whose workflow file no branch
   still has as is (fact `workflow-scope`).
4. **Make an annotated tag** (facts `tag-kinds`, `describe`), and push it before
   `gh release create --verify-tag` (fact `gh-release-tag`). With no local clone, a
   `workflow_dispatch` job makes it (project-bootstrap-and-audit's release gate).
5. **Publish in the release job, or call the publish workflow** (rule 2).
6. **With immutable releases,** create the release as a draft, attach its assets, then publish.
   Then the tag can't move, and a deleted release's tag name can't be reused (fact `immutable`).
7. **A provenance check knows the repository by its ID,** the signing certificate's
   `sourceRepositoryIdentifier`, never by its name alone, which changes when it moves to another
   owner (fact `repo-identifier`). The release test runs the installed verifying hook on the
   release it has published.

Example, tested: [assets/workflows/release.yml](../assets/workflows/release.yml) takes a version
and a commit SHA. It refuses a version that isn't Semantic Versioning, and a commit off the
default branch, without a `CHANGELOG.md` section, carrying a workflow file no branch has as is,
or without every check passed (its own runs aside). Then it pushes the annotated tag as
`github-actions[bot]` (fact `bot-identity`), and a rerun goes on from that tag. Only its job
may write, and checkout keeps no credentials.

**Protect the release tags.**
[assets/rulesets/release-tags.json](../assets/rulesets/release-tags.json) stops a `v*` tag
being moved, deleted or force-pushed, and leaves creation open for the release job. Import it
under Settings, Rules, Rulesets (fact `ruleset-import`).

**Test a release job without spending a tag,** which immutable releases never give back: in a
fork, a test repository, or as a pre-release such as `1.4.0-rc.1`.

**Moving from lightweight tags:** make every new tag annotated, and leave published ones, which
immutable releases lock (fact `immutable`) and others' clones hold.

**Signed tags.** If you sign, use `git tag -s`, which annotates; the release job then needs a
key it can reach.

### Changelog entries

Keep a Changelog 2.0.0 (fact `kac`) keeps 1.1.0's format, so a 1.1.0 changelog stays valid:
update its preamble's link, and take up the new guidance.

- `## [Unreleased]` sits at the top, and entries go under six headings: Added, Changed,
  Deprecated, Removed, Fixed and Security. Dates are `YYYY-MM-DD`, a pulled release is marked
  `[YANKED]`, and each version links to a compare view of its diff.
- Write what changed for the people using the project: a commit has a different reader, so
  rewrite one drafted from the other.
- A Security entry that has a CVE starts with it.
- Mark a breaking change, with its upgrade steps beside it.
- At release, the `Unreleased` entries move under the new version, before the tag.
- Where coding agents work, the changelog brief goes in their context file (fact
  `kac-agents`).

### Version numbers

The scheme, what a major change is, and deprecating before removing are
project-bootstrap-and-audit's (dimension 10): Semantic Versioning (fact `semver`), which needs a
declared public API. pip numbers by the calendar (fact `pip-calver`); semantic-release derives
each version from Conventional Commits (fact `semantic-release`).

### Release lines and backports

- **Each line has a branch,** `release/X.Y`.
- **A fix lands on the default branch first,** then goes to the line with `git cherry-pick -x`,
  so the commit names its source (fact `cherry-x`), as FFmpeg does.
- **A fix meant for a backport stays focused,** so it applies cleanly, as FFmpeg asks.
- **Each backport is its own pull request against the release branch,** so that line's CI runs
  on it.
- **What a point release may take** is project-bootstrap-and-audit's release gate.
- **Which lines need a fix:** those holding the commit that brought the bug, which the fix's
  `Fixes:` trailer names where known. Run `git branch -r --contains <commit>` and
  `git tag --contains <commit>`.

## Mistakes

- **A release staged and never published.** Work committed after it, under its dated changelog
  heading, makes the heading describe what the tag won't hold, and whatever waits on it waits
  silently. Publish it, or move the heading back to `Unreleased`.
- **A release candidate proved only in the working tree.** One failed a freshness check on a
  clean checkout: its regeneration step missed two derived files. Build each candidate from a
  clean checkout, regenerate with one command, and promote the same artifact, never a rebuild.
  Check what consumers install, and change one checksum digit in it to see the check fail.
- **A publish retried after a server error, blind.** A 5xx doesn't say what was made: one
  release took three tries. Read the release, each asset and its attestation, then retry only
  what's missing.
- **`gh release create` with a new tag name,** which makes a lightweight tag (fact
  `gh-release-tag`). Push the annotated tag first, then use `--verify-tag`.
- **Tagging a branch instead of a commit.** With immutable releases it can't be undone.
- **Expecting a tag or release made with `GITHUB_TOKEN` to start the publish workflow** (fact
  `token-no-trigger`).
- **Deleting an immutable release to redo it,** which loses the tag name, or **attaching assets
  after publishing:** attach them in draft.
- **Tagging before the changelog entry exists,** or tagging a commit whose CI you haven't read.
- **`git push --tags`,** which pushes every local tag, including stray ones. Push the one tag:
  `git push origin refs/tags/v1.4.0`.
- **A changelog copied from the commit log,** written for the wrong reader.
- **A provenance check that matches the repository's name.** It fails every install once the
  repository moves to another owner, unseen until the next release.

## Audit

Severity uses this skill's status words. A public repository's rulesets read without
authentication (fact `rest-public`); a private one's need access, or it's `UNVERIFIABLE-HERE`.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Release tags are lightweight, or the release route makes them so | `git for-each-ref refs/tags --format='%(refname:short) %(objecttype)'`; `commit` is lightweight | `GAP`, rating how the next tag is made; `N/A` for a release rule 1 lets go untagged | An annotated tag on the release commit's SHA, made by a job (fact `gh-release-tag`) |
| A release made with `GITHUB_TOKEN` that another workflow is meant to publish | `on: release` or `on: push: tags` workflows | `BLOCKER` where the docs say releases publish | Publish in the same job, or `workflow_call` (fact `token-no-trigger`) |
| A second release line with no branch, or backports without `-x` | `git log release/X.Y --grep 'cherry picked from'` | `GAP` | A `release/X.Y` branch, and `git cherry-pick -x` for each backport (fact `cherry-x`) |
| Release tags can be moved or deleted | A tag ruleset matching the release tags | `GAP` where releases are tagged and the plan allows rulesets | Import `assets/rulesets/release-tags.json` |
| A provenance check that knows the repository by name | What the verifier compares | `GAP` where installs verify releases | Compare the certificate's repository ID; test against the published release |

## Why

### Releasing from a tag

**Why.** Git's documentation keeps annotated tags for releases (fact `tag-kinds`), and
`git describe` counts only them by default (fact `describe`). An annotated tag records who
tagged, when, and why. A tag on a commit whose CI you haven't read releases whatever
that commit holds.

**What others do.** Many use the release page or `gh release create`, which makes a lightweight
tag for a new name (fact `gh-release-tag`). towncrier builds notes from a file per
change, so parallel pull requests don't conflict (fact `towncrier`).

**What each choice costs.** A job's annotated tag is one more step than "Publish release". A
generated changelog saves writing, but reads like its commit log.

**When to choose differently.** For a release rule 1 lets go untagged, the pinned SHA can't
move, as a protected tag can't. The manifest is the record; a tag adds a name.

### Provenance by repository ID

**Why.** A repository's name changes when it moves to another owner; the ID its signing
certificate carries doesn't (fact `repo-identifier`). Here a move broke every verifying install,
unseen until a release was built after it (lesson L78). **What it costs:** a test that installs
the release it published.

### Release lines and backports

**What others do.**

| Project | Practice | Its reason |
|---|---|---|
| Linux kernel | A fix goes into mainline, then back to stable lines, at most 100 lines (fact `kernel-stable`) | A fix only on a stable line regresses at the next upgrade |
| Git | Bug fixes build up on `maint`, and `master` contains all of `maint` (fact `git-branches`) | One commit ID serves both lines, so nothing needs `-x` |
| FFmpeg | Cherry-picks with `-x`: 78 of the last 80 commits on its `release/9.0` | Each backport names its source commit |

**What each choice costs.** Merging forward keeps one commit ID, but the fix is written against
the old code. Cherry-picking back suits drifted lines, and `-x` records each copy's source.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `describe` | `git describe` uses only annotated tags by default | [git-describe](https://git-scm.com/docs/git-describe) | "git describe only shows annotated tags." | 2026-09-30 | 2027-09-30 |
| `tag-kinds` | Git's docs mean annotated tags for releases | [git-tag](https://git-scm.com/docs/git-tag) | "Annotated tags are meant for release" | 2026-09-30 | 2027-09-30 |
| `cherry-x` | `git cherry-pick -x` names the source commit | [git-cherry-pick](https://git-scm.com/docs/git-cherry-pick) | "append a line that says \"(cherry picked from commit …)\"" | 2026-09-30 | 2027-09-30 |
| `token-no-trigger` | Events made with `GITHUB_TOKEN` start no workflow run, but for `workflow_dispatch` and `repository_dispatch` | [Triggering a workflow](https://docs.github.com/en/actions/using-workflows/triggering-a-workflow) | "events triggered by the GITHUB_TOKEN will not create a new workflow run" | 2026-09-30 | 2027-03-31 |
| `workflow-scope` | A token without the workflow permission pushes a workflow file only if another branch has it as is | [Scopes for OAuth apps](https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/scopes-for-oauth-apps) | "(with both the same path and contents) exists on another branch" | 2026-10-05 | 2027-04-05 |
| `bot-identity` | Checkout's README commits as `github-actions[bot]` | [checkout README](https://raw.githubusercontent.com/actions/checkout/main/README.md) | `git config user.name "github-actions[bot]"` | 2026-09-30 | 2027-03-31 |
| `immutable` | Publishing locks the tag and assets; a deleted release's tag name isn't reused; assets go on in draft | [Immutable releases](https://docs.github.com/en/code-security/supply-chain-security/understanding-your-software-supply-chain/immutable-releases) | "Git tags cannot be moved" | 2026-09-30 | 2027-03-31 |
| `gh-release-tag` | `gh release create` with a new tag name makes a lightweight tag; `--verify-tag` needs an existing one | [gh release create](https://cli.github.com/manual/gh_release_create) | "To create a release from an annotated git tag, first create one locally" and "Use --verify-tag to abort the release if the tag doesn't already exist" | 2026-09-30 | 2027-03-31 |
| `kac` | Keep a Changelog 2.0.0 (2026-06-07) kept the format | [keepachangelog.com](https://keepachangelog.com/en/2.0.0/) | "It breaks the guidance, not the format" | 2026-09-30 | 2027-03-31 |
| `kac-agents` | Keep a Changelog 2.0.0 puts the brief in agents' context file | [keepachangelog.com](https://keepachangelog.com/en/2.0.0/) | "for example an AGENTS.md or CLAUDE.md file" | 2026-09-30 | 2027-03-31 |
| `semver` | Semantic Versioning 2.0.0 requires a declared public API | [semver.org](https://semver.org/) | "MUST declare a public API" | 2026-09-30 | 2027-09-30 |
| `pip-calver` | pip numbers releases by the calendar, as YY.N | [pip release process](https://pip.pypa.io/en/stable/development/release-process/) | "The version number of pip is YY.N" | 2026-09-30 | 2027-03-31 |
| `semantic-release` | semantic-release versions and publishes from commit messages | [semantic-release README](https://raw.githubusercontent.com/semantic-release/semantic-release/master/README.md) | "Fully automated version management" | 2026-09-30 | 2027-03-31 |
| `towncrier` | towncrier builds release notes from one file per change | [towncrier](https://towncrier.readthedocs.io/en/stable/) | "towncrier reads “news fragments”" | 2026-09-30 | 2027-03-31 |
| `repo-identifier` | Sigstore's signing certificate names the repository by URL, which may change, and by an immutable ID | [Fulcio OID information](https://raw.githubusercontent.com/sigstore/fulcio/main/docs/oid-info.md) | "Immutable identifier for the source repository the workflow was based upon." and "MAY be a mutable resource identifier" | 2026-12-03 | 2027-06-03 |
| `kernel-stable` | A stable kernel fix is in mainline first, at most 100 lines | [Stable kernel rules](https://docs.kernel.org/process/stable-kernel-rules.html) | "must already exist in Linux mainline" and "It cannot be bigger than 100 lines" | 2026-09-30 | 2027-03-31 |

## Sources

| Source | Used for | License |
|---|---|---|
| [Git documentation](https://git-scm.com/docs) | Tags and backports | GPL-2.0: our own words, short quotes |
| [GitHub Docs](https://docs.github.com/) | Tokens and immutable releases | CC BY 4.0: our own words, short quotes |
| actions/checkout and the gh manual, linked in Facts | The bot identity, `gh release create` | MIT: short quotes |
| Sigstore Fulcio's OID document, in Facts | The certificate's repository ID | Apache-2.0: short quotes |
| [Semantic Versioning 2.0.0](https://semver.org/) | Version numbers | CC BY 3.0: summarized, attributed |
| [Keep a Changelog 2.0.0](https://keepachangelog.com/en/2.0.0/) | Changelogs | MIT: summarized |
| Other projects, linked in Facts | What other projects do | Not stated: short quotes only |
| FFmpeg's tree and history, read 2026-09-30 | Its backports | Facts, in our own words |
