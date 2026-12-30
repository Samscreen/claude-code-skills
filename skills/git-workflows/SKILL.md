---
name: git-workflows
description: "Git and GitHub: commits, branches, forks, pull requests and agents tending them, issues, merges, conflicts, CI, hooks, leaked secrets, releases, rollouts, changelogs, versions. Read it before doing or fixing any, and before a question on them."
license: Apache-2.0
metadata:
  reviewed: "2026-12-28"
---

# Git workflows

**This page is an index. Before you answer, open the module file below that fits the request and read it** (`references/<module>.md` in this skill's folder, and each one the request spans): the module holds the facts, versions and checks an answer needs, and this page doesn't.

How to run a repository's history, pull requests, CI and releases so that nothing gets lost:
no stranded commits, no gate that never ran, no release that never published. It assumes
GitHub and GitHub Actions. Other forges have the same ideas under other names. With a shell, run
the commands; in a chat without one, give them to the person to run. On Windows, run a `sh` block
in Git Bash, which comes with Git for Windows.

## What applies to every module

1. **Choose the merge strategy by whether anything cites your commits.** A merge commit keeps a
   branch's commits; squash and rebase-merge don't (`branches-and-merging`).
2. **Never delete a branch until you've checked what still needs it,** and never bulk-delete
   remote branches from `git branch -r --merged` (`rebasing-and-recovery`).
3. **Never rewrite shared or cited history.** Revert, or add a commit. The one exception is
   removing personal information at the owner's request (`rebasing-and-recovery`,
   `leaked-data`).
4. **Never get to green by going around a check.** No `--no-verify`, and no skipping or
   quarantining a failing test to get green. Fix the cause (`ci-workflows`, `git-hooks`); a
   tracked quarantine with an owner is `testing`'s `flaky-tests`.
5. **Write down one commit grammar and check it** (`commits-and-pull-requests`).
6. **Harden every workflow:** `permissions:` at the top, `timeout-minutes` on every job, actions
   pinned to a full commit SHA, installs that fail on lockfile drift, a run on every change
   before or as it lands, and no path filter on a required check (`actions-security`,
   `action-pinning`, `ci-workflows`).
7. **Read the release module before release work,** even for a question you think you can
   answer. `releases-and-versions`: cutting, tagging or publishing a release, a release
   workflow that misbehaves, a changelog entry, a version number, a release branch or a
   backport. `versioning-and-releases`: release notes, support windows, whether to keep a
   long-term support line, advisories, deprecations, which release shows as latest, and a
   version to go back to. Both hold steps and traps a general answer misses.
8. **Read Git's output whole,** and never read an exit status through a pipe
   (`rebasing-and-recovery`, `ci-workflows`).

Before anything destructive, show what it will do, and wait for confirmation. That covers
deleting a branch or a tag, resetting, force-pushing, and rewriting history. Commit, stash or
copy uncommitted work before any command that touches the working tree.

## Modules

Read the module that fits the request, and each one a request spans, whole: a search of it
finds a line and misses the exception or trap beside it. Each holds its rules,
mistakes, audit checks, reasons, dated facts and sources. A module names a fact by its ID, such
as fact `node20`, and the fact's row is in whichever module holds it.

Then search [assets/related.md](assets/related.md) for that module's line. It names what to read
first, and what's usually needed with it: open those the request needs, not all of them.

| Module | Read it for |
|---|---|
| [`commits-and-pull-requests`](references/commits-and-pull-requests.md) | writing a commit message, naming a branch, opening or reviewing a pull request, choosing and checking the commit grammar, or the address commits carry |
| [`commit-signing`](references/commit-signing.md) | signing commits and tags with SSH or GPG, what GitHub's Verified badge means, checking signatures locally, commits made by bots, or requiring signatures on a branch |
| [`branches-and-merging`](references/branches-and-merging.md) | the branching model, protecting the default branch, choosing and enforcing the merge strategy, or moving off Git Flow or `master` |
| [`rebasing-and-recovery`](references/rebasing-and-recovery.md) | deleting a branch, rebasing and pushing your own branch, conflicts and conflict markers, recovering a lost commit, leaving shared history alone, reading Git's paths with `-z`, or 64-character commit IDs |
| [`keeping-a-fork`](references/keeping-a-fork.md) | a fork you keep: taking upstream's new release in, by merging or replaying your changes; keeping them few and named; behavior a clean merge broke; comparing two builds; sending a fix upstream, with its AI and sign-off rules; marking changed files; a fork's version string and which build made a file |
| [`ci-workflows`](references/ci-workflows.md) | a GitHub Actions workflow's triggers, timeouts, installs, path filters and required checks; checking that a gate, a test job or a workflow ran |
| [`ci-speed`](references/ci-speed.md) | how long CI should take, which suites run before and after merge, making CI faster without testing less, canceling superseded runs, caching builds, timing tests, and timeouts that come and go |
| [`actions-security`](references/actions-security.md) | a workflow's permissions and credentials, untrusted input in a `run:` step, `pull_request_target` and `workflow_run`, the cache they can write, the job that publishes, approving fork runs, or linting and scanning workflows with actionlint, zizmor or CodeQL |
| [`action-pinning`](references/action-pinning.md) | pinning a workflow's actions to commit SHAs, finding a tag's commit, workflow dependency lockfiles, Dependabot for actions and its cooldown, the SHA-pinning policy, or moving off Node 20 actions |
| [`git-hooks`](references/git-hooks.md) | writing, installing or testing a commit or push hook, or a hook that didn't run |
| [`releases-and-versions`](references/releases-and-versions.md) | cutting and publishing a release; release tags, annotated or lightweight, and protecting them; a release or publish workflow that didn't run; writing a changelog entry; choosing the next version number; release branches and backporting a fix to one |
| [`leaked-data`](references/leaked-data.md) | a secret or personal information that reached a commit, and rewriting history to remove it |
| [`gitignore`](references/gitignore.md) | writing or debugging `.gitignore`, ignoring secrets, committing lockfiles, untracking a file, or files too large for GitHub and Git LFS |
| [`pr-stewardship`](references/pr-stewardship.md) | writing or auditing a repository's steward skill, the file that tells agent sessions when to merge or hold a pull request, what to do about red or stalled CI, how to answer review, and what an owner's hold covers; a session reading whether a commit's checks are green, and why not |
| [`issue-triage`](references/issue-triage.md) | sorting a project's issues when one or two people maintain it: the weekly pass, reproducing, labels, duplicates, `needs-info` and when to close, stale bots, replies to reporters, reports written by AI, and AI that suggests labels |
| [`ci-cd`](references/ci-cd.md) | Deploying from GitHub Actions: environments and their gates, which refs may deploy, required reviewers, OIDC instead of cloud keys, one artifact promoted, one deploy at a time, smoke tests and rollback |
| [`careful-rollout`](references/careful-rollout.md) | Giving a new version to a few people first when there are a few dozen: pilot groups and rings, what to watch and when to stop, feature flags and removing them, going back a version, a database old and new versions share |
| [`versioning-and-releases`](references/versioning-and-releases.md) | release notes for people upgrading, a published support window, whether to keep a long-term support line, security advisories and CVEs, deprecation timelines, which release is marked latest, and keeping a known-good version to go back to; not tags, changelog entries or backports |

Tested examples to copy, each described in its module:

- [assets/githooks/commit-msg](assets/githooks/commit-msg) and
  [assets/githooks/pre-push](assets/githooks/pre-push), in `git-hooks`.
- [assets/workflows/commit-subjects.yml](assets/workflows/commit-subjects.yml), in
  `commits-and-pull-requests`.
- [assets/workflows/tests.yml](assets/workflows/tests.yml), in `ci-workflows`.
- [assets/workflows/release.yml](assets/workflows/release.yml) and
  [assets/rulesets/release-tags.json](assets/rulesets/release-tags.json), in
  `releases-and-versions`.
- [assets/rulesets/default-branch.json](assets/rulesets/default-branch.json), in
  `branches-and-merging`.
- [scripts/pr_verdict.py](scripts/pr_verdict.py), which says whether a commit's checks are
  green and why not, in `pr-stewardship`. Read that module before running it: it says what
  each verdict asks of a session.

## Check before you act

| Question | Command |
|---|---|
| Which merge methods does the repository allow? | `gh api repos/OWNER/REPO --jq '.allow_merge_commit, .allow_squash_merge, .allow_rebase_merge'` |
| Which rulesets protect the branches and tags? | `gh api repos/OWNER/REPO/rulesets --jq '.[].id'`, then `gh api repos/OWNER/REPO/rulesets/<id>` for each one's rules, or `gh api repos/OWNER/REPO/rules/branches/<branch>` for every rule on one branch |
| Is this cited commit still on the default branch? | `git merge-base --is-ancestor <commit> origin/main && echo reachable` |
| Which branches hold this commit? | `git branch -r --contains <commit>` |
| Which local branches lost their remote branch? | `git fetch --prune`, then `git for-each-ref --format='%(if:equals=[gone])%(upstream:track)%(then)%(refname:short)%(end)' refs/heads`; check each one's pull request before deleting it |
| Are the tags annotated? | `git for-each-ref refs/tags --format='%(refname:short) %(objecttype)'` (`tag` means annotated) |
| Which rule ignores this file? | `git check-ignore -v <path>` |
| Is the workflow valid? | `actionlint`, then `zizmor .` |
| Which local branches tracking a shared branch are merged into it? | `git branch --dry-run --delete-merged 'origin/*'` (Git 2.56 or later; it skips most branches made with `git push -u`) |

Without `gh`, as in a cloud session that lacks it, a public repository answers the same paths
without authentication, such as `curl -s https://api.github.com/repos/OWNER/REPO/rulesets`
(fact `rest-public`).
The merge settings come back only to a token with write access, and a ruleset's bypass list
only to one that can edit it, so read those in the settings, or report them
`UNVERIFIABLE-HERE`.

The Git commands answer from the refs you have. In a shallow or single-branch clone, such as
CI's or a cloud session's, fetch every branch first, with `--unshallow` if
`git rev-parse --is-shallow-repository` prints `true`.

## Reviewing a repository

Each module's Audit section checks its part of a repository, without a full audit. For a full
audit, with tiers and a report, use project-bootstrap-and-audit: it rates most of these checks
by tier (dimensions 6, 8 and 10, and its release gate), and its rating wins where the two
differ. The status words are the standard's:

- **`BLOCKER`:** a live exposure, or a check reporting success while measuring nothing.
- **`DRIFT`:** configured, but no longer doing what it says.
- **`GAP`:** missing something the project needs.
- **`OVER`:** heavier than the project needs.
- **`MIRROR`:** the truth is outside the repository, such as a platform setting you've read
  rather than a file.
- **`UNVERIFIABLE-HERE`:** can't be established from this session, such as a settings page
  without admin access.
- **`OK`**, and **`N/A`**.

Workflows may end in `.yml` or `.yaml`, so every search covers both.

## What this doesn't cover

- **A full audit, or a first-time setup of a repository:** use project-bootstrap-and-audit. It
  rates these practices by tier:
  - dimension 6, *Enforcement and review*: gates, merging and review;
  - dimension 10, *Documentation, versioning and handoff*;
  - its release gate;
  - its starter CI file.
- **How to design and write the tests CI runs:** that belongs to the `testing` skill. This one
  covers the job that runs them, and proving that job ran.
- **Git hosting administration:** servers, organizations, teams and Git LFS configuration.

## Where this came from

- The owner's earlier `git-workflows` skill, as a list of topics, checks and lessons. Nothing
  was copied from it. Where it advised against a lesson here, such as squash-merging feature
  branches, bulk-deleting merged branches, `--no-verify` or a status section in `CLAUDE.md`,
  the advice was dropped.
- Research runs R08 and R08b (Git, GitHub, CI/CD), R05 (versioning, releases), R21, R21b and R24
  (dependencies and versions), R30b and R30c (from a reported problem to its fix) and R66 (keeping
  a fork), filed in this skill's repository. They were leads until each claim was checked.
- A cold review by a second reader on 2026-09-30, and the split into modules on 2026-10-16,
  recorded in this skill's repository.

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
