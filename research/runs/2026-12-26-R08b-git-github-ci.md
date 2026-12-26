# Verification: R08b Git, GitHub and CI/CD follow-up (2026-12-26)

The owner ran prompt version 2 on claude.ai and attached the report on 2026-12-26. The claims that
reached `commit-signing`, `gitignore`, `action-pinning`, `ci-speed` or `rebasing-and-recovery` were
checked at their sources the same day, and each has a fact row in its module. The report below is
unedited.

| Claim | Status | Checked against (2026-12-26) |
|---|---|---|
| `pull_request_target` is blocked by default in affected public repositories since 2026-12-02 | verified; `actions-security` already said so | GitHub changelog, 2026-12-02 |
| Lockfiles generally available since 2026-10-28, on Free too | verified; `action-pinning` already said so | GitHub changelog |
| No Dependabot alert for an action pinned by SHA | verified, and added | GitHub Docs |
| Merge queues need an organization-owned repository | verified; already in `ci-workflows` | GitHub Docs |
| `ubuntu-latest` is Ubuntu 26.04, moved between 2026-10-19 and 2026-11-19 | verified | GitHub changelog, 2026-09-17 |
| Standard Linux jobs may run on AWS as well as Azure | verified; not added, since only an allowlist of addresses cares | GitHub changelog, 2026-10-28 |
| Git 2.98.0 of 2026-12-21; the numbers from 2.57 were skipped; 2.99.0, then 3.0.0 with 2.99.1 | verified, and the plan added | GitHub's Git 2.98 article; Git's BreakingChanges, which still gives no date |
| Commit signing: not covered | filled in from primary sources, and run here with Git 2.43 | GitHub Docs; the Gitsign README |
| Git LFS and its quotas: not covered | filled in from primary sources | GitHub Docs |
| Actions prices and allowances: not covered | filled in from primary sources | GitHub Docs |
| Not in the report: reflog entries expiring early in Git 2.50 to 2.56 | found while checking, and added | GitHub's Git 2.98 article |
| Not in the report: Dependabot alerts pause after a year without activity | found while checking, and added | GitHub changelog, 2026-11-10 |
| GitHub Apps trusting a workflow's own identity in place of a private key | verified as a public preview of 2026-12-18; not added until it's final | GitHub changelog |
| Pages on github.com itself | unverifiable from here: they refuse scripts, so tags and other hosts were read | `git ls-remote`; PyPI |
| Everything else | not yet checked | checked when a module uses it (`research/README.md`) |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R08b · FORM: research-result v1
Save as: R08b-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

## 1. Summary

- **pull_request_target is now blocked by default in public repositories.** Since 2 December 2026, GitHub Actions blocks it unless an applicable Actions event policy allows it. This covers GitHub Free, Team and Enterprise Cloud.\[1\] It does not cover private repositories, internal repositories or GitHub Enterprise Server.\[2\] The belief is right, with one wording caveat: GitHub says "affected public repositories".\[1\]
- **Workflow lockfiles are generally available, but not on "every plan".** They went GA on 28 October 2026 on Enterprise Cloud (including data residency), Team and Free.\[3\] The changelog does not name GitHub Pro or GitHub Enterprise Server. Dependabot regenerates a lockfile entry only when it opens a version update for an action in a workflow that has already been onboarded.\[2\]
- **Dependabot still raises no alert for an action pinned to a full commit SHA.** Current docs say so,\[4\] and no changelog entry from September to December changed it.
- **Merge queues still need an organization-owned repository.** That means any public repository owned by an organization, or a private repository owned by an organization on Enterprise Cloud.\[5\] Personal-account repositories still cannot use them.\[6\]
- **Node 20 is gone; there is no Node 26 action runtime yet.** Node 20 was removed from runners on 23 September 2026, and Node 24 is the only JavaScript-action runtime.\[7\] An open actions/runner issue confirms that `runs.using: node26` is not accepted.\[8\] ARM32 hosted job execution ended by 8 December 2026.\[2\]
- **ubuntu-latest is now Ubuntu 26.04.** The label moved from 24.04 between 19 October and 19 November 2026.\[9\] The Xcode 27 image (arm64 only) went GA on 15 October, and RHEL 9/10 larger-runner images went GA on 19 November (Team and Enterprise Cloud).\[2\]
- **actions/checkout v7.0.1 is still the newest release** (released 20 July 2026).\[10\]\[11\] v7 refuses fork pull request code in pull_request_target workflows, and that behaviour was backported to v2–v6 on the same day.\[11\]
- **Git 2.98.0 (21 December 2026) is current, and it was a deliberate number jump.**\[12\] The project skipped 2.57–2.97 to signal that Git 3.0 is coming.\[13\] The published plan is 2.99.0, then a bug-fix release shipped two ways: 3.0.0 with the new defaults and 2.99.1 without them.\[14\] BreakingChanges still says there is "no planned release date".\[15\]
- **Git 2.56.1 is dated 26 October 2026 on git-scm.com.** Wikipedia says 10 November.\[16\]\[17\] The project's own page wins.
- **Dependabot, Sept–Dec:** Python 3.15 support (3 November), version updates for Agent Package Manager (3 November), delegated dismissal requests that last a year (16 November), and alerts paused on repositories inactive for a year (from 8 December).\[18\]\[19\]\[20\]\[21\] I found no primary-source change to cooldown, security-update grouping or auto-triage rules.
- **Secret scanning:** Anthropic API keys are push-protected by default, including on free public repositories (13 October).\[22\] Scanning of Actions workflow logs is GA for Enterprise Cloud with Secret Protection or Advanced Security (8 December). Free public-repository scanning does not include logs.\[23\]
- **Copilot Autofix is now "agentic autofix".** It went GA on 15 October 2026 for Code Security or Advanced Security customers on Enterprise Cloud, and it uses AI credits and Actions minutes.\[24\] CodeQL CLI is at 2.27.6, and GitHub deploys each version automatically to code scanning on github.com.\[25\]\[26\]
- **Rulesets:** I found no new ruleset rule types or merge-queue settings in the changelog this quarter. The plan table for push rulesets and private-repository rules could not be re-verified this run (see section 9).
- **New on Actions:** lockfiles, multi-cloud hosted compute (eligible Linux jobs may run on AWS; update IP allowlists from the meta API), new blob-storage hosts (22 October), stateless App installation tokens about 520 characters long (2 October), and GitHub Agentic Workflows GA (28 October).\[2\]
- **Not covered this run:** signing (Q5), Git LFS (Q7) and Actions billing were not researched. They are listed in section 9.

## 2. Corrections

| # | What we believed | Status | Correct fact | Source |
|---|---|---|---|---|
| C1 | "Since 2 December 2026, a default rule blocks pull_request_target on public repositories that have no event policy." | **Confirmed, with precision added** | Enforcement began 2 December 2026, in "affected public repositories" on Free, Team and Enterprise Cloud.\[1\] It does not apply to GitHub Enterprise Server, private repositories or internal repositories.\[2\] An existing applicable event policy still applies, and a policy can be scoped to specific workflow files.\[1\] Enforcement had first been scheduled for 2 November, with brownouts on 9 and 16 November.\[2\] | https://blog.github.com/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo/ ; https://github.blog/changelog/2026-11-02-pull_request_target-blocked-by-default-december-2 |
| C2 | "Workflow lockfiles … generally available on every plan since 28 October 2026, and Dependabot regenerates their entries." | **Partly wrong** | GA on 28 October 2026 is right, but the plans named are only "GitHub Enterprise Cloud, GitHub Enterprise Cloud with data residency, Team, and Free".\[2\] GitHub Pro is not named (not found), and a secondary source says GitHub Enterprise Server is not supported.\[27\] Dependabot regenerates the entry only in a version-update PR, and only for a workflow that is already onboarded.\[2\] It does not onboard new workflows (secondary).\[28\] A "Require lockfile" policy exists at enterprise, organization and repository level.\[2\] | https://github.blog/changelog/2026-10-28-github-actions-workflow-lockfiles-are-generally-available |
| C3 | "Dependabot raises no security alert for an action pinned to a full commit SHA." | **Confirmed** | Docs: Dependabot "will not create alerts for actions pinned to SHA values".\[4\] | https://docs.github.com/en/actions/reference/security/secure-use |
| C4 | "Merge queues need a repository owned by an organization: public, or private on Enterprise Cloud." | **Confirmed** | The availability wording is unchanged, and personal accounts are not included.\[5\]\[29\] | https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/merging-a-pull-request-with-a-merge-queue |
| C5 | "A workflow skipped by a path filter leaves its required check pending … A job skipped by its 'if:' reports success." | **Not re-verified** | I could not open the docs page this run. Keep the R08 text, but mark it "unverified in R08b". | — |
| C6 | "Runners default to Node 24, and Node 20 was removed on 23 September 2026." | **Confirmed, with one addition** | Node 20 was removed on 23 September 2026, and Node 24 is the runtime.\[7\] Addition: ARM32 hosted job execution on Linux and Windows ended by 8 December 2026, because Node 24 does not support ARM32.\[2\] No node26 runtime exists yet.\[8\] | https://github.blog/changelog/2026-11-12-actions-for-arm32-linux-windows-retirement ; https://github.com/actions/runner/issues/4871 |
| C7 | "actions/checkout v7.0.1 is the newest release." | **Confirmed, date corrected** | v7.0.1 is marked "Latest". GitHub's releases page dates it 20 July, while a third-party tracker shows 17 July 2026; use 20 July.\[10\]\[30\] v7.0.0 was released 18 June 2026.\[11\] | https://github.com/actions/checkout/releases |
| C8 | "Git 2.98.0 (21 December 2026) is current, and Git 3.0 has no release date." | **Confirmed, with nuance** | git-scm.com lists 2.98.0 (2026-12-21).\[12\] BreakingChanges says "no planned release date".\[15\] However, the 2.98 announcement publishes a sequence (2.99.0, then 3.0.0 together with 2.99.1) and says the timing "isn't set in stone, but it is hardening".\[14\] There is no Git 2.57: the numbers were skipped.\[13\] | https://git-scm.com/ ; https://git-scm.com/docs/BreakingChanges ; https://blog.github.com/open-source/git/highlights-from-git-2-98/ |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | pull_request_target default block | Enforced from 2 Dec 2026, public repos | https://blog.github.com/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo/ | "GitHub Actions will block pull_request_target workflows by default in affected public repositories"\[1\] | 2026-12-02 |
| 2 | Scope of block | Not private/internal | same | "Private and internal repositories aren't affected"\[1\] | 2026-12-02 |
| 3 | Original enforcement date | 2 Nov 2026 (postponed) | https://github.blog/changelog/2026-11-02-pull_request_target-blocked-by-default-december-2 | "Enforcement was previously scheduled for November 2, 2026."\[2\] | 2026-11-02 |
| 4 | Plans affected | Free, Team, GHEC; not GHES | same | "GitHub Free, GitHub Team, and GitHub Enterprise Cloud, not GitHub Enterprise Server"\[2\] | 2026-11-02 |
| 5 | Lockfiles GA plans | GHEC, GHEC-DR, Team, Free | https://github.blog/changelog/2026-10-28-github-actions-workflow-lockfiles-are-generally-available | "Enterprise Cloud with data residency, Team, and Free plans"\[2\] | 2026-10-28 |
| 6 | Lockfile path and tool | `.github/workflows/actions.lock`, `gh actions-lock` | same | "generate .github/workflows/actions.lock for actions and their transitive dependencies"\[2\] | 2026-10-28 |
| 7 | Dependabot + lockfile | Regenerates entry in version-update PR | same | "it also regenerates the matching lockfile entry in the same pull request"\[2\] | 2026-10-28 |
| 8 | Lockfile limits | Not a safety check | same | "they don't determine whether a dependency is safe"\[2\] | 2026-10-28 |
| 9 | Lockfile preview | Public preview 14 Oct 2026 | https://github.blog/changelog/2026-10-14-github-actions-workflow-lockfiles-in-public-preview | "now in public preview for GitHub Enterprise Cloud"\[2\] | 2026-10-14 |
| 10 | Dependabot and SHA pins | No alerts | https://docs.github.com/en/actions/reference/security/secure-use | "will not create alerts for actions pinned to SHA values"\[4\] | read 2026-12-25 |
| 11 | Merge queue availability | Org public; org private on GHEC | https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/merging-a-pull-request-with-a-merge-queue | "in private repositories owned by organizations using GitHub Enterprise Cloud"\[5\] | read 2026-12-25 |
| 12 | Branch restrictions availability | Org public on Free; all on Team/GHEC | https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/managing-a-branch-protection-rule | "in public repositories owned by a GitHub Free organization"\[31\] | read 2026-12-25 |
| 13 | ARM32 retirement | By 8 Dec 2026 | https://github.blog/changelog/2026-11-12-actions-for-arm32-linux-windows-retirement | "ending support for ARM32 job execution on Windows and Linux by 8th Dec 2026"\[2\] | 2026-11-12 |
| 14 | Node 20 end | Precedes ARM32 retirement | same | "This follows our end of support for node20"\[2\] | 2026-11-12 |
| 15 | No node26 runtime | Not accepted in runs.using | https://github.com/actions/runner/issues/4871 | "JavaScript actions cannot specify Node.js 26 as their execution runtime."\[8\] | read 2026-12-25 |
| 16 | ubuntu-latest | Now Ubuntu 26.04 | https://blog.github.com/changelog/2026-09-17-ubuntu-26-generally-available-and-latest-migration/ | "roll out gradually between October 19 and November 19, 2026"\[9\] | 2026-09-17 |
| 17 | Xcode 27 image GA | arm64 only | https://github.blog/changelog/2026-10-15-xcode-27-runner-image-generally-available | "available on Apple Silicon (arm64) runners only, not Intel runners"\[2\] | 2026-10-15 |
| 18 | RHEL images GA | Larger runners, Team/GHEC | https://github.blog/changelog/2026-11-19-red-hat-enterprise-linux-runner-images-now-generally-available | "available for larger runners on GitHub Team and GitHub Enterprise Cloud plans"\[2\] | 2026-11-19 |
| 19 | Multi-cloud hosted compute | AWS for eligible Linux jobs | https://github.blog/changelog/2026-10-28-github-actions-adds-multi-cloud-compute-to-improve-reliability | "eligible Linux jobs may run on Amazon Web Services (AWS)"\[2\] | 2026-10-28 |
| 20 | Stateless App tokens | ~520 chars | https://github.blog/changelog/2026-10-02-stateless-github-app-installation-tokens-rolled-out | "they're now about 520 characters long instead of 40"\[2\] | 2026-10-02 |
| 21 | actions/checkout newest | v7.0.1 | https://github.com/actions/checkout/releases | "v7.0.1 Latest" / "released this 20 Jul"\[10\] | 2026-07-20 |
| 22 | Git current | 2.98.0 | https://git-scm.com/ | "2.98.0 Release Notes (2026-12-21)"\[12\] | 2026-12-21 |
| 23 | Git 2.56.1 date | 26 Oct 2026 | https://git-scm.com./ (search result of git-scm.com) | "2.56.1 Release Notes (2026-10-26)"\[17\] | 2026-10-26 |
| 24 | Why 2.98 | Signals Git 3.0 | https://blog.github.com/open-source/git/highlights-from-git-2-98/ | "intended to be a signal that Git 3.0 is approaching"\[14\] | 2026-12-21 |
| 25 | Git 3.0 plan | 3.0.0 alongside 2.99.1 | same | "v3.0.0 will include all bug fixes since v2.99.0"\[14\] | 2026-12-21 |
| 26 | Git 3.0 timing | Not fixed | same | "The timing isn't set in stone, but it is hardening."\[14\] | 2026-12-21 |
| 27 | Git 3.0 date (project doc) | None | https://git-scm.com/docs/BreakingChanges | "There is no planned release date for this breaking version yet."\[15\] | read 2026-12-25 |
| 28 | Git 2.98 size | 707 commits, 161 contributors | https://blog.github.com/open-source/git/highlights-from-git-2-98/ | "The release includes 707 non-merge commits and credits 161 contributors."\[14\] | 2026-12-21 |
| 29 | Git for Windows | 2.56.1(2), 30 Nov 2026 | https://git-scm.com/install/windows | "It was released on 2026-11-30."\[32\] | read 2026-12-25 |
| 30 | Dependabot dismissal requests | 1 year | https://github.blog/changelog/2026-11-16-dependabot-alert-dismissal-requests-now-last-one-year/ | "dismissal requests now stay open for one year instead of one week"\[19\] | 2026-11-16 |
| 31 | Dependabot inactive repos | Alerts off from 8 Dec 2026; not GHES | https://blog.github.com/changelog/2026-11-10-dependabot-alerts-will-pause-on-inactive-repositories/ | "GitHub will turn off Dependabot alerts on most repositories with no activity" | 2026-11-10 |
| 32 | Dependabot APM (secondary) | Version updates only | https://releases.fru.dev/companies/github/2026-11 | "This support covers version updates, not security updates."\[21\] | read 2026-12-25 |
| 33 | Anthropic keys push-protected | Incl. free public repos | https://github.blog/changelog/2026-10-13-secret-scanning-blocks-anthropic-keys-by-default-adds-salesforce/ | "including free public repositories"\[22\] | 2026-10-13 |
| 34 | Workflow-log secret scanning GA | GHEC + GHSP/GHAS | https://blog.github.com/changelog/2026-12-08-secret-scanning-alerts-for-github-actions-workflow-logs/ | "Free secret scanning for public repositories doesn't include workflow log scanning."\[23\] | 2026-12-08 |
| 35 | Push protection for users | On by default | https://docs.github.com/en/code-security/concepts/secret-security/push-protection | "Is enabled by default"\[33\] | read 2026-12-25 |
| 36 | Repository push protection | Needs Secret Protection | same | "Requires GitHub Secret Protection to be enabled"\[33\] | read 2026-12-25 |
| 37 | Agentic autofix GA | GHEC, Code Security/GHAS | https://blog.github.com/changelog/2026-10-15-agentic-autofix-for-code-scanning-alerts-general-availability/ | "Agentic autofix for code scanning alerts is now generally available."\[24\] | 2026-10-15 |
| 38 | CodeQL auto-deploy | Every version | https://blog.github.com/changelog/2026-11-04-codeql-2-27-4-improves-accuracy-and-query-metadata/ | "automatically deploys every new CodeQL version to users of GitHub code scanning"\[25\] | 2026-11-04 |
| 39 | Scheduled scans skip inactive repos | Weekly only after activity | https://github.blog/changelog/2026-10-01-scheduled-code-scanning-skips-inactive-repositories/ | "Weekly scheduled scanning only begins once a push or pull request triggers an analysis."\[34\] | 2026-10-01 |
| 40 | AI push-protection classifier | Off by default, preview | https://github.blog/changelog/2026-10-28-push-protection-beyond-predefined-secret-patterns/ | "The classifier is off by default in push protection."\[35\] | 2026-10-28 |

## 4. Findings

### Q1. GitHub Actions since 23 September 2026

I read the Actions-label changelog feed, which was last built on 30 November 2026, and supplemented it with December entries from the changelog index. The feed does not show entries between 23 September and 2 October, apart from the Node 20 notice. So the list below is complete for October–November and covers December only as far as titles go (see section 9).

| Date | Entry | Quote | What a workflow author must change |
|---|---|---|---|
| 2026-09-23 | Node 20 is no longer available in GitHub Actions (title seen linked from the 12 Nov entry) | "This follows our end of support for node20" (12 Nov entry) | Use actions whose `runs.using` is `node24`. Self-hosted runners must run a runner version that supports Node 24 (secondary: ≥ v2.327.1) on a supported OS and architecture.\[36\] |
| 2026-10-02 | Stateless GitHub App installation tokens rolled out | "they're now about 520 characters long instead of 40" | Remove any 40-character length checks and short database columns for `ghs_` tokens. The one-hour expiry is unchanged.\[2\] |
| 2026-10-14 | Workflow lockfiles in public preview | "Tags and branches can move after you review a workflow" | Superseded by GA (below). |
| 2026-10-15 | Xcode 27 runner image GA | "available on Apple Silicon (arm64) runners only, not Intel runners" | `runs-on: xcode-27` or `xcode-27-xlarge`. Each image now carries one Xcode major rather than one macOS version.\[2\] |
| 2026-10-22 | Meta API endpoints updated for Actions blob storage | "ensure you allow the following new hosts" | If you allowlist individual hosts, add `productionresultssa30–49` and `productionresultssa100–199.blob.core.windows.net`. A wildcard already covers them.\[2\] |
| 2026-10-28 | Workflow lockfiles GA | "it also regenerates the matching lockfile entry in the same pull request" | Run `gh extension install github/gh-actions-lock`, then `gh actions-lock`, and commit `.github/workflows/actions.lock`. Add a verify step in CI. Consider the "Require lockfile" policy. |
| 2026-10-28 | Multi-cloud compute for hosted runners | "eligible Linux jobs may run on Amazon Web Services (AWS)" | Sync IP allowlists and Entra Conditional Access with the `actions` array from `GET https://api.github.com/meta`. Enterprise Cloud opts in; Free, Pro and Team are switched over automatically.\[2\] |
| 2026-10-28 | GitHub Agentic Workflows GA | "GitHub Agentic Workflows compiles them into standard Actions YAML" | Optional. The compiled YAML is ordinary workflow code, so review it like any other workflow (AI review is out of scope here). |
| 2026-11-02 | pull_request_target blocked by default 2 December | "Enforcement was previously scheduled for November 2, 2026." | Use Insights to find affected runs. Either keep the block or allow the trigger in an event policy scoped to specific workflow files.\[2\] |
| 2026-11-12 | ARM32 Linux and Windows retirement | "ending support for ARM32 job execution on Windows and Linux by 8th Dec 2026" | Move ARM32 jobs to arm64 or emulate them. Native AArch32 user-space execution is also removed on hosted runners.\[2\] |
| 2026-11-19 | RHEL runner images GA | "available for larger runners on GitHub Team and GitHub Enterprise Cloud plans" | Optional: create a Linux x64 larger runner with a RHEL 9 or 10 partner image.\[2\] |
| 2026-12-02 | pull_request_target enforcement begins | "GitHub Actions will block pull_request_target workflows by default in affected public repositories" | Now in force (see above). |
| 2026-12-18 | GitHub Apps now trust Actions workflows as credentials (title only, seen in the related-posts list of the 2 Dec entry) | not read | Not found. Read this entry before documenting it. |

**pull_request_target as enforced.** In public repositories without an applicable event policy, a pull_request_target run is blocked by a default rule in GitHub's "workflow execution protections". During the brownouts, blocked attempts "will create failed runs with an error annotation". GitHub tells maintainers to configure policies under "control workflow execution".\[2\] This sits on top of the checkout change: v7 (June 2026), and v2–v6 after the 20 July backport, refuse fork pull-request code in pull_request_target and workflow_run unless `allow-unsafe-pr-checkout` is set (release notes, 20 July 2026).\[10\]\[11\] Floating major tags picked up the backport. Exact SHA or patch pins did not (secondary: linkloot.io).\[37\]

**Newest major of each actions/\* action.** Verified this run:

| Action | Newest major | Release tag | Date |
|---|---|---|---|
| actions/checkout | v7 | v7.0.1 | 20 Jul 2026 |
| github/codeql-action | v4 | 4.38.3 | 8 Oct 2026 (CHANGELOG entry; later releases not checked)\[38\] |

Other actions/\* repositories (setup-node, cache, upload-artifact, download-artifact, github-script, setup-python and others) were not verified this run; see section 9. Secondary sources mention setup-node v6 and cache v5, but these are unconfirmed.

**Lockfiles since GA.** Per the GA entry:
- You onboard workflows one at a time. Once a workflow is onboarded, every dependency must have a lockfile entry, and GitHub Actions runs the recorded commit even if the tag moves.\[2\]
- A stale-lockfile check exists that verifies without writing.\[2\]

Secondary sources (dev.to, devtoolhub.com) add more detail:
- Flags: `--verify`, `--verify-local`, `--relock`, `--no-fix`.\[39\]
- The tool rewrites `uses:` refs, so review the whole diff.\[40\]
- A reusable workflow's transitive actions are covered by the lockfile of the repository that defines it.\[39\]\[41\]
- gh-actions-lock is MIT-licensed, and the community discussion mentions v0.4.1.\[27\]\[42\]

**Runtime after Node 24.** None yet. Node.js 26 became LTS on 28 October 2026 (per issue #4871).\[8\] Even so, `runs.using` accepts only up to `node24`. Runner v2.338.1 was released on 22 October 2026, per its release page, and that release also switched the runner's internal operations to node24. It bundles Node 20.20.2 and 24.22.1 (secondary: game-ci issue #863). The releases list also shows v2.338.2, v2.339.0 and v2.339.1, so check the newest tag. I found no GitHub announcement of a node26 runtime or a Node 24 deprecation date.

**Runner images.**
- ubuntu-latest is now 26.04, on x64 and arm64 (`ubuntu-26.04`, `ubuntu-26.04-arm`).\[43\] Pin `ubuntu-24.04` if you need the old image.\[44\]
- macOS: Xcode-based labels (`xcode-27`).\[2\]
- Windows announcements on runner-images, all secondary and quoted by a third-party issue (cosmichackerx/node24-ready #50):
  - "D: drive will use ReFS instead of NTFS … from November 30, 2026"\[45\]
  - "Visual Studio 2027 are now available; Visual Studio 2026 labels begin deprecation in December"\[45\]
  - macOS 15 images "will begin deprecation on August 2 and will be fully unsupported by November 29, 2027"\[45\]
- Confirm these against actions/runner-images issues #15315, #15373 and #15456.

**Billing for hosted and self-hosted runners.** Not researched this run; see section 9.

### Q2. Rulesets and merge queues

- **New rule types or settings since September:** not found. I saw no rulesets changelog entry in what I read. The 9 September entry "Block pull requests with exposed secrets from merging" predates the window (per the subagent's reading of the changelog list).\[46\]
- **Which plan push rulesets need:** not found this run, because I could not open the rulesets docs.
- **Merge queue:** available "in any public repository owned by an organization, or in private repositories owned by organizations using GitHub Enterprise Cloud".\[5\] On GitHub Enterprise Server it is available in any organization-owned repository.\[47\]
- **Personal accounts:** no. They are not in the availability statement.\[48\] A user also reported on 11 November 2026 that the API rejected a `merge_queue` rule on a personal-account repository (secondary: GitHub issue Leostruka/devin-bundle #502).\[49\]
- **Ruleset level (secondary, cubic.dev):** "Require merge queue" works only in repository-level rulesets, not organization-level ones. A merge queue cannot be used with a wildcard branch-protection pattern.\[48\]
- **Queue defaults (secondary):** MERGE, ALLGREEN, build 5, group 1–5, wait 5 minutes, timeout 60 minutes (alchemy-run PR #2577).\[50\]

**Private-repository protections by plan** (only what was verified this run):

| Feature | Free (private) | Team (private) | Enterprise Cloud (private) | Source |
|---|---|---|---|---|
| Merge queue | No | No | Yes (org-owned) | merge-queue docs (row 11) |
| Branch restrictions (who can push) | No (Free: org public only) | Yes | Yes | branch-protection docs (row 12) |
| Rulesets, push rulesets, other protections | not verified | not verified | not verified | — |

### Q3. Dependabot

- **Cooldown:** no primary-source change found. One secondary source (shattered.io, citing vibecoding.inc) claims that GHES 3.23 RC makes Dependabot wait three days by default.\[51\] That is unverified and of poor quality; do not use it.
- **Grouping of security updates:** not found.
- **Ecosystems:**
  - Python 3.15 (3 November, title on the changelog index).\[18\]
  - Agent Package Manager version updates (3 November). These regenerate `apm.lock.yaml` and do not cover security updates (secondary summary).\[21\]
  - npm 12, pnpm 11 and 12, and Bun 1.4 (20 October 2026). The GitHub Changelog entry "Dependabot now supports npm 12, pnpm 11 and 12, and Bun 1.4" says the support "is available to all github.com users". It will ship in GHES 3.24.
- **Lockfile support for actions:** Dependabot regenerates `actions.lock` entries in version-update PRs for onboarded workflows (primary, row 7).\[2\] It does not onboard new workflows (secondary: classmethod.jp).\[28\]
- **Auto-triage rules:** no change found.
- **Other changes:**
  - Delegated dismissal requests last a year (16 November). This will ship in GHES 3.24.\[19\]
  - Alerts pause on repositories with no activity for a year, from 8 December 2026 (GitHub Changelog, 10 November 2026). The change "doesn't apply to GitHub Enterprise Server", and repositories with an enforced security configuration that enables alerts are exempt. Existing alerts are archived, not deleted (secondary).
  - Reachability analysis for alert prioritization: public preview on 28 October 2026, per the GitHub Changelog entry "Prioritize Dependabot alerts with reachability analysis". I could not read the page, so these details come from search snippets: it covers JS/TS only, on Enterprise Cloud only, and "a verdict never closes or dismisses an alert".
- **Alerts for SHA-pinned actions:** still none (C3).\[52\]

### Q4. Code scanning and secret scanning

*The subagent read most of these entries from search-returned changelog text. Where only a title was seen, that is stated.*

**CodeQL default setup**
- 1 October: scheduled weekly scans begin only after a push or PR triggers an analysis. Enterprise Cloud; GHES 3.24.\[34\]
- 4 August (pre-window): the `github-codeql-config-file` repository property merges a custom config into default setup.\[53\]
- 16 September (pre-window): AI Scan for PRs no longer requires default setup.\[54\]\[55\]\[56\]
- There is no dedicated change for public or private repositories.

**CodeQL versions**
- CodeQL CLI releases: 2.27.1 (22 September), 2.27.2 (7 October), 2.27.3 (20 October), 2.27.4 (2 November), 2.27.5 (19 November) and 2.27.6 (24 November). Dates are from the codeql.github.com changelog index.\[26\]
- GitHub deploys each version automatically on github.com.\[25\]

**CodeQL analysis of workflow files**
- No dedicated entry in the window.
- A secondary source says the 2.27.3 notes include a breaking change: the Actions control-flow graph moved to the shared CFG library, which can break custom queries.\[57\] This is unverified.

**Copilot Autofix (agentic autofix)**
- GA on 15 October 2026 for GitHub Code Security and Advanced Security customers on Enterprise Cloud, including data residency.\[24\]
- An enterprise admin must enable the policy. It replaces the free "Generate fix" button, uses AI credits and Actions minutes, and works only on default-branch alerts.\[24\]
- 16 December: alerts can be assigned to it via the REST API (title only).\[18\]
- The changelog does not say how this affects free autofix on public repositories (not found).

**Code scanning as merge protection:** no change found in the window.

**Push protection and secret scanning defaults**

| Date | Change | Public repositories | Private repositories |
|---|---|---|---|
| ongoing (docs) | User push protection "Is enabled by default"\[33\] | Yes, blocks pushes to public repos | n/a |
| ongoing (docs) | Repository push protection | Free public secret scanning applies | Needs GitHub Secret Protection; "Is disabled by default"\[33\] |
| 2026-10-07 | AI-detected secret alerts | — | Included in GHSP/GHAS at no extra charge (Team, GHEC)\[58\] |
| 2026-10-13 | Anthropic API keys push-protected by default | Yes, incl. free public repos\[22\] | Where secret scanning is enabled (GHSP/GHAS) |
| 2026-10-28 | Push-protection classifier beyond predefined patterns | — | Public preview, orgs with GHSP/GHAS; "off by default"; uses AI credits\[35\] |
| 2026-11-05 | Detector upgrades; SpaceX partner | Partner reporting for public repos\[59\] | User alerts in public or private repos\[59\] |
| 2026-11-09 → 2026-12-08 | Actions workflow-log scanning: preview, then GA | Not included in free public scanning\[23\] | GHEC + GHSP/GHAS; enterprise policy, off by default; no backfill\[23\]\[60\] |

### Q5. Signing commits

Not researched this run (section 9).

### Q6. Git itself

- **Releases after 2.56.1:**
  - **2.98.0 on 21 December 2026** is the only feature release. It has 707 non-merge commits from 161 contributors.\[14\]
  - Maintenance releases 2.50.2, 2.51.3, 2.52.1, 2.53.1, 2.54.1 and 2.55.1 are listed as 3 November 2026 by endoflife.date (secondary).\[61\] Their contents and any CVEs were not read this run.
  - Git for Windows release notes cite a CVE fixed with 2.56.1,\[62\] but I could not open the advisory (section 9).
- **Notable changes in 2.98, from the GitHub highlights post:**
  - **Connectivity check:** a new `transfer.connectivityCheck` setting (`full`, `incremental`, `auto`) speeds up the check on push and fetch. The default is still `full`. GitHub runs `auto` and measured P95 falling "from 147 ms to 58 ms".\[14\]
  - **Alternates:** packs-first object lookup through alternates is restored, which fixes a 2.53 regression.\[14\]
  - **Shallow fetches:** a fetch that sets a new shallow boundary no longer walks the alternate's entire history.\[14\]
  - **Merges:** `git status` now suggests `git merge --continue`.\[14\]
  - **Blame:** `.git-blame-ignore-revs` is read automatically.\[14\]
  - **Log:** plain `git log --follow` returns to its earlier behaviour, and `--follow=merges` gives per-parent tracking.\[14\]
  - **Reflog:** the documented expiry defaults (90 and 30 days) are restored after 2.50 swapped them (secondary summaries of the same post).\[63\]
- **Security fixes in 2.98:** not found in what I read. The full RelNotes (2.98.0.adoc) could not be opened.
- **Git 3.0 status:**
  - BreakingChanges says "There is no planned release date for this breaking version yet."\[15\]
  - The plan published with 2.98 is 2.99.0, then 3.0.0 and 2.99.1 released together. 3.0.0 flips the defaults for new repositories to SHA-256, reftable and `main`, and requires Rust to build from source.\[14\]
  - The last pre-3.0 version will be an LTS release: bug fixes for at least four release cycles and security fixes for six.\[15\]
  - A secondary report (LWN via alpeshkumar.com) puts 2.99 and 3.0 in April 2027.\[64\] That is not a project commitment.
- **Supported versions:** endoflife.date (secondary) shows 2.56 leaving active support on 21 December, with security fixes continuing for about 12 months of releases.\[61\]

### Q7. Large files

Not researched this run (section 9).

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| Git | VCS | 2.98.0 | 2026-12-21\[12\] | build from source / distro package | GPL-2.0 (not re-read this run) | https://git-scm.com/ |
| Git for Windows | Windows Git | 2.56.1(2) | 2026-11-30 | `winget install --id Git.Git -e --source winget` (winget package not maintained by GfW)\[32\] | GPL-2.0 (not re-read) | https://git-scm.com/install/windows |
| gh-actions-lock | Generate and verify `actions.lock` | not found (v0.4.1 mentioned, secondary) | not found | `gh extension install github/gh-actions-lock` then `gh actions-lock`\[40\] | MIT (secondary)\[27\] | https://github.blog/changelog/2026-10-28-github-actions-workflow-lockfiles-are-generally-available |
| actions/checkout | Check out repository | v7.0.1 | 2026-07-20\[10\] | `uses: actions/checkout@<sha> # v7.0.1` | MIT (not re-read) | https://github.com/actions/checkout/releases |
| CodeQL CLI | Code scanning engine | 2.27.6 | 2026-11-24\[26\] | bundled with codeql-action / default setup | GitHub CodeQL Terms (not re-read) | codeql.github.com changelog (subagent) |
| github/codeql-action | CodeQL in Actions | v4 (4.38.3) | 2026-10-08\[38\] | `uses: github/codeql-action/init@<sha> # v4` | MIT (not re-read) | github/codeql-action CHANGELOG (subagent) |
| actions/runner | Self-hosted runner | v2.339.1 or later (newest tag not verified; v2.338.2 and v2.339.0 also listed) | not found (v2.338.1: 2026-10-22) | from repository Settings → Actions → Runners | MIT (not re-read) | https://github.com/actions/runner/releases/tag/v2.338.1 |

## 6. Changing in the next 12 months

| When | Change | Status | Source |
|---|---|---|---|
| Next Git feature release | Git 2.99.0, the last 2.x feature release; expected to become the LTS line | Announced plan, no date | Highlights from Git 2.98 |
| After 2.99.0 | Git 3.0.0 (SHA-256, reftable, `main` defaults for new repos; Rust needed to build) together with 2.99.1 | "isn't set in stone"; April 2027 is secondary speculation | same; BreakingChanges |
| Already in force (2 Dec 2026) | pull_request_target blocked by default in public repos\[1\] | Enforced | row 1 |
| Already in force (8 Dec 2026) | ARM32 hosted jobs retired; Dependabot alerts paused on inactive repos\[2\]\[20\] | Enforced | rows 13, 31 |
| December 2026 onward | Windows Visual Studio 2026 labels begin deprecation | Secondary | runner-images #15373 via third party |
| 1 Feb 2027 | OAuth/GitHub App redirect URIs with fragments rejected\[65\] | Secondary (weekly digest) | https://github.com/joshjohanning/github-changelog-weekly/issues/102 |
| 2 Aug 2027 → 29 Nov 2027 | macOS 15 runner images deprecated, then unsupported (unsupported date is beyond 12 months) | Secondary | runner-images #15456 via third party |
| Unknown | node26 action runtime | Requested, not announced | actions/runner #4871 |

**Flag for end of support within 12 months:** Git 2.56 and older have left active support, with security fixes only (secondary).\[61\] Node 24 itself has no GitHub end date found.

## 7. Common mistakes (including those AI coding assistants make)

1. **Writing `actions/checkout@v4` as if it were current.** v7.0.1 is newest, and v4 now refuses fork PR checkout under pull_request_target, so old "pwn-request" workarounds fail (checkout releases).\[10\]\[11\]
2. **Using pull_request_target to get secrets on fork PRs.** In public repositories it is blocked by default since 2 December 2026, and the safe alternative remains `pull_request` without secrets (row 1).\[1\]
3. **Assuming SHA pinning gives you Dependabot alerts.** It does not. Pair SHA pins or lockfiles with Dependabot version updates (row 10).\[52\]
4. **Writing `runs.using: node26` in a JavaScript action.** It is not accepted (row 15).\[8\]
5. **Assuming `ubuntu-latest` means 24.04.** It is 26.04 now. Pin explicitly if a build depends on the OS (row 16).\[66\]
6. **Telling users to enable merge queue on a personal repository or a private Team repository.** Neither is supported (row 11).\[6\]
7. **Calling the next Git release 2.57.** The versions were skipped: 2.98.0 is current and 2.99.0 is next (rows 22, 24).\[14\]
8. **Quoting Wikipedia's 10 November date for 2.56.1.** git-scm.com says 26 October (row 23).\[17\]
9. **Treating a lockfile as a vetting tool, or expecting Dependabot to onboard new workflows.** It does neither (rows 7–8; classmethod.jp, secondary).\[2\]\[28\]
10. **Adding an advanced-setup CodeQL workflow while default setup is on.** GitHub refuses the workflow's results. Seen in a PR from 11 December 2026 (secondary: armstrongl/scryfall-app #93).\[67\]
11. **Allowlisting only Azure IP ranges for hosted runners.** Eligible Linux jobs now run on AWS too (row 19).\[2\]
12. **Validating App installation tokens as 40 characters.** They are now about 520 (row 20).\[2\]

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| GitHub Changelog / GitHub Blog (github.blog, blog.github.com) | © GitHub, all rights reserved (no open license found) | Brief quotes only (fair use) | Yes | No; re-write snippets independently | "GitHub Changelog, <title>, <date>, <URL>" |
| GitHub Docs (docs.github.com) | github/docs repository: CC-BY-4.0 for content, MIT for code (not re-read this run; verify) | Yes | Yes | Code samples: yes under MIT, with notice | "© GitHub, Inc., CC BY 4.0, <URL>" |
| git-scm.com pages and Git BreakingChanges/RelNotes | Git documentation in git.git is GPL-2.0 (not re-read); git-scm.com site license not verified | Brief quotes | Yes | Do not copy GPL code into Apache-2.0 files | "Git project, <doc>, <URL>" |
| actions/checkout releases | MIT (not re-read) | Yes | Yes | Yes, keep MIT notice | "actions/checkout, MIT, <URL>" |
| actions/runner issue #4871 | GitHub issue content, author copyright | Brief | Yes | No | "actions/runner issue #4871" |
| gh-actions-lock | MIT (secondary sources) | Yes | Yes | Yes, keep MIT notice | "github/gh-actions-lock, MIT" |
| Secondary: dev.to, endoflife.date, buildapps.co.uk, releases.fru.dev, cubic.dev, classmethod.jp, linkloot.io, third-party GitHub issues | Various; endoflife.date content MIT (not verified) | Brief, labelled "secondary" | Yes | No | Name the site and URL, and label it "secondary" |
| Wikipedia (Git) | CC BY-SA 4.0 | Not used as a fact source | — | No | — |

## 9. Not found, contested, not covered

**Contested**
- Git 2.56.1 date: git-scm.com says 2026-10-26, Wikipedia says 10 November 2026.\[16\]\[17\] Use git-scm.com.
- actions/checkout v7.0.1 date: GitHub's releases page says 20 July, releasealert.dev says 17 July 2026.\[10\]\[30\] Use GitHub's.
- pull_request_target scope wording: the 2 November entry says "all public repositories", while the 2 December entry says "affected public repositories".\[1\]\[2\] GitHub has not defined "affected".

**Not found**
- Push ruleset plan requirement; new ruleset rule types; a full plan table of rules for private repositories.
- Changes to Dependabot cooldown, security-update grouping or auto-triage.
- Code scanning as a ruleset merge rule.
- A node26 runtime date or a Node 24 deprecation date.
- The gh-actions-lock release date.
- Security fixes in 2.98.0; the CVEs in the 3 November maintenance releases.
- Whether GitHub Pro gets lockfiles.
- The 18 December "GitHub Apps now trust Actions workflows as credentials" details.
- December Actions changelog entries beyond titles.

**Pages that could not be read**
- github.blog/changelog index: the fetch was refused, so I used the label feed and search results.
- Git RelNotes 2.98.0 on GitLab/GitHub.
- docs.github.com pages for rulesets, required checks and path filters, LFS and commit signing.
- actions/runner-images issues.
- Individual secret-scanning entries marked "title only" in Q4.

**Not covered (search budget exhausted)**
- Q1 billing for hosted and self-hosted runners.
- Majors of the actions/\* actions other than checkout and codeql-action.
- Q5 signing: SSH, GPG and gitsign; "Verified"; vigilant mode; how the signed-commits rule treats web, bot and API merges; gitsign version.
- Q7 Git LFS version, quotas, billing, push size limits, and LFS versus release-asset guidance.
- C5 (path-filter and `if:` check states): carry the R08 text marked "unverified in R08b".

## Sources

1. [pull\_request\_target enforcement begins December 2 - GitHub Changelog](https://blog.github.com/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo/)
2. <https://github.blog/changelog/label/actions/feed/>
3. [GitHub Actions Workflow Lockfiles Are Generally Available: What Changes for CI Security?](https://phpmagazine.net/2026/11/github-actions-workflow-lockfiles-general-availability.html)
4. [Secure use reference - GitHub Docs](https://docs.github.com/en/actions/reference/security/secure-use)
5. [Merging a pull request with a merge queue - GitHub Docs](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/merging-a-pull-request-with-a-merge-queue)
6. [GitHub merge queue: merge\_group, required checks and batching - DEV Community](https://dev.to/kalemi/github-merge-queue-mergegroup-required-checks-and-batching-e4n)
7. [GitHub Actions Node 24 Migration Guide for CI](https://www.nandann.com/blog/github-actions-node-24-migration-guide)
8. [Support \`node26\` in \`runs.using\` for JavaScript actions · Issue #4871 · actions/runner · GitHub](https://github.com/actions/runner/issues/4871)
9. [Ubuntu 26 generally available and latest migration - GitHub Changelog](https://blog.github.com/changelog/2026-09-17-ubuntu-26-generally-available-and-latest-migration/)
10. [Releases · actions/checkout · GitHub](https://github.com/actions/checkout/releases)
11. [actions/checkout latest version: v7, and changes since v4](https://superci.dev/blog/actions-checkout-v7)
12. [Git](https://git-scm.com/)
13. [Git jumps to 2.98 to signal Git 3.0, cutting monorepo push CPU up to 98%](https://mlq.ai/news/git-jumps-from-256-to-298-to-signal-git-30-cutting-monorepo-push-cpu-up-to-98/)
14. [Highlights from Git 2.98](https://blog.github.com/open-source/git/highlights-from-git-2-98/)
15. [Git - BreakingChanges Documentation](https://git-scm.com/docs/BreakingChanges)
16. [Git](https://en.wikipedia.org/wiki/Git)
17. [Git](https://git-scm.com./)
18. [GitHub Changelog](https://blog.github.com/changelog/)
19. [Dependabot alert dismissal requests now last one year - GitHub Changelog](https://github.blog/changelog/2026-11-16-dependabot-alert-dismissal-requests-now-last-one-year/)
20. [GitHub will switch off Dependabot alerts on year-old inactive repositories from 8 December](https://buildapps.co.uk/signals/dependabot-alerts-pause-inactive-repositories-8-december/)
21. [GitHub new features November 2026](https://releases.fru.dev/companies/github/2026-11)
22. [Secret scanning blocks Anthropic keys by default, adds Salesforce - GitHub Changelog](https://github.blog/changelog/2026-10-13-secret-scanning-blocks-anthropic-keys-by-default-adds-salesforce/)
23. [Secret scanning for GitHub Actions workflow logs is generally available - GitHub Changelog](https://blog.github.com/changelog/2026-12-08-secret-scanning-alerts-for-github-actions-workflow-logs/)
24. [Agentic autofix for code scanning alerts general availability - GitHub Changelog](https://blog.github.com/changelog/2026-10-15-agentic-autofix-for-code-scanning-alerts-general-availability/)
25. [CodeQL 2.27.4 improves accuracy and query metadata - GitHub Changelog](https://blog.github.com/changelog/2026-11-04-codeql-2-27-4-improves-accuracy-and-query-metadata/)
26. [CodeQL change logs — CodeQL](https://codeql.github.com/docs/codeql-overview/codeql-changelog/)
27. [GitHub Actions Workflow Lockfiles Reach General Availability on Free, Team and Enterprise Cloud Plans](https://vinish.dev/github-actions-workflow-lockfiles-generally-available)
28. [GitHub Actions workflow lockfiles are now GA: Trying out how to prevent missed updates and forgotten onboarding with CI, Dependabot, and policies](https://dev.classmethod.jp/en/articles/github-actions-lockfile-ga-operations/)
29. [TIL - GitHub Merge Queue](https://k-candidate.github.io/2026/03/15/til-gh-merge-queue.html)
30. [actions/checkout on GitHub](https://releasealert.dev/github/actions/checkout)
31. [Managing a branch protection rule - GitHub Docs](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/managing-a-branch-protection-rule)
32. [Git - Install for Windows](https://git-scm.com/install/windows)
33. [Push protection - GitHub Docs](https://docs.github.com/en/code-security/concepts/secret-security/push-protection)
34. [Scheduled code scanning skips inactive repositories - GitHub Changelog](https://github.blog/changelog/2026-10-01-scheduled-code-scanning-skips-inactive-repositories/)
35. [Push protection beyond predefined secret patterns - GitHub Changelog](https://github.blog/changelog/2026-10-28-push-protection-beyond-predefined-secret-patterns/)
36. [How to Fix "Node.js 20 Actions Are Deprecated" in GitHub Actions - ConfigCrate](https://configcrate.com/fix-github-actions-node-20-deprecated.html)
37. [actions/checkout v7.0.1: Release Date and Breaking Changes](https://linkloot.io/blog/github-actions-checkout-v7-pwn-request-backport)
38. [codeql-action/CHANGELOG.md at main · github/codeql-action · GitHub](https://github.com/github/codeql-action/blob/main/CHANGELOG.md)
39. [GitHub Actions Lockfile Guide: How actions.lock Works - DEV Community](https://dev.to/amareswer/github-actions-lockfile-guide-how-actionslock-works-gnc)
40. [GitHub Actions Lockfile Guide: How actions.lock Works](https://devtoolhub.com/github-actions-workflow-lockfiles-guide/)
41. [GitHub Actions workflow lockfiles reach general availability across Free, Team and Enterprise Cloud](https://beyondthe.news/dossiers/github-actions-workflow-lockfiles-enterprise-cloud-preview)
42. [GitHub Actions workflow lockfiles are generally available · community · Discussion #194494 · GitHub](https://github.com/orgs/community/discussions/194494)
43. [GitHub Actions Ubuntu 26 Migration: Test ubuntu-latest Before It Moves](https://devopsboys.com/blog/github-actions-ubuntu-26-migration-2026)
44. [GitHub Actions Moves ubuntu-latest to Ubuntu 26.04 From 19 October 2026: What Changes on the Image and How to Pin, Test and Migrate — Belgavi.AI Lab](https://aicassindra.com/blogs/guides/github_actions_ubuntu_latest_26_04_migration.html)
45. [Node runtime facts: 5 change(s) to look at \[e7682675\] · Issue #50 · cosmichackerx/node24-ready](https://github.com/cosmichackerx/node24-ready/issues/50)
46. [Use Case: application security - GitHub Changelog](https://github.blog/changelog/label/application-security/)
47. [Managing a merge queue - GitHub Enterprise Server 3.21 Docs](https://docs.github.com/en/enterprise-server@3.21/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue)
48. [GitHub merge queue: how it works and how to set it up](https://www.cubic.dev/blog/github-merge-queue)
49. [Enable GitHub merge queue: changelog-position conflicts starve parallel PRs · Issue #502 · Leostruka/devin-bundle · GitHub](https://github.com/Leostruka/devin-bundle/issues/502)
50. [feat(github): add mergeQueue rule to GitHub.Ruleset by sam-goodwin · Pull Request #2577 · alchemy-run/alchemy · GitHub](https://github.com/alchemy-run/alchemy/pull/2577)
51. [Dependabot Security Updates: 12 Steps, 60 Min](https://shattered.io/dependabot-security-updates-dependabot-yml-actions-pinning-12-steps-2026/)
52. [about alerts for vulnerable dependencies](https://docs.github.com/en/github/managing-security-vulnerabilities/about-alerts-for-vulnerable-dependencies)
53. [Customize code scanning default setup at scale - GitHub Changelog](https://github.blog/changelog/2026-08-04-customize-code-scanning-default-setup-at-scale/)
54. [GitHub Changelog:Code scanning AI Scan no longer requires CodeQL default setup · Issue #643 · forks-felickz/github-changelog-reader · GitHub](https://github.com/forks-felickz/github-changelog-reader/issues/643)
55. [GitHub Changelog:Code scanning AI Scan no longer requires CodeQL default setup · Issue #1289 · abirismyname/github-changelog-reader · GitHub](https://github.com/abirismyname/github-changelog-reader/issues/1289)
56. [Code scanning AI Scan no longer requires CodeQL default setup — Techseen](https://techseen.com/story/code-scanning-ai-scan-no-longer-requires-codeql-default-setup-9b9123b)
57. [GitHub Describes CodeQL 2.27.3: Python 3.15 Syntax and JSON](https://sns.style/en/tech/2026/11/04/github-describes-codeql-2-27-3-python-3-15-syntax-and-json-data-extensions-but-a-4)
58. [Purpose-built model for leaked secret detection - GitHub Changelog](https://github.blog/changelog/2026-10-07-purpose-built-model-for-leaked-secret-detection/)
59. [Secret scanning upgrades detectors, adds SpaceX as partner - GitHub Changelog](https://github.blog/changelog/2026-11-05-secret-scanning-upgrades-detectors-adds-spacex-as-partner/)
60. [Secret scanning detects secrets in GitHub Actions workflow logs - GitHub Changelog](https://github.blog/changelog/2026-11-09-secret-scanning-detects-secrets-in-github-actions-workflow-logs/)
61. [Git](https://endoflife.date/git)
62. [build-extra/ReleaseNotes.md at main · git-for-windows/build-extra · GitHub](https://github.com/git-for-windows/build-extra/blob/main/ReleaseNotes.md)
63. [Git 2.98 Highlights](https://themondonews.com/technology/git-2-98-highlights/)
64. [Git 3.0: SHA-256, Reftable and What Breaks in CI » Alpesh Kumar](https://alpeshkumar.com/git-3-0-sha-256-reftable-ci/)
65. [\[Changelog\] Week of Nov 29, 2026](https://github.com/joshjohanning/github-changelog-weekly/issues/102)
66. [GitHub Actions Ubuntu 26.04: ubuntu-latest Fixes](https://computingforgeeks.com/github-actions-ubuntu-latest-migration/)
67. [Scan the JavaScript with CodeQL by armstrongl · Pull Request #93 · armstrongl/scryfall-app · GitHub](https://github.com/armstrongl/scryfall-app/pull/93)
