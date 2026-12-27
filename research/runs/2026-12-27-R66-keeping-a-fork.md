# Verification: R66 keeping a fork that lasts (2026-12-27)

The owner ran the prompt on claude.ai and attached the report on 2026-12-27. The report below is unedited.

Checked 2026-12-27 for the module `keeping-a-fork`. Of 32 claims, 24 were verified, 4 were
contradicted in whole or part, 3 couldn't be verified and aren't used, and 1, the tools' versions, was
left unchecked and unused. 9 more rows are gaps in the report that a source or a run filled. Each page
behind a quote the report marked [S] was opened again where the module uses it. "Our run" is a
throwaway upstream and fork on Linux, with Git 2.43.0 and Python 3.13; nothing was run on Windows.

| Claim | Result | Source opened |
|---|---|---|
| Fact 1: GitHub's sync is a fetch, then a merge of `upstream/main` | verified; not used, since the module takes releases by tag | GitHub Docs, Syncing a fork |
| Fact 2, mistake 1: `gh repo sync` refuses on a conflict, and `--force` overwrites | verified, in stronger words: a hard reset | GitHub Docs; `gh` manual |
| Mistake 1: the web "Sync fork" button also threatens your changes | contradicted in part: on a conflict it offers a pull request instead | GitHub Docs, Syncing a fork |
| C1, facts 3 to 5: Actions and schedules are off on a fork; schedules stop after 60 quiet days | verified | GitHub Docs, two pages |
| C1, fact 6: Dependabot alerts are off by default everywhere, not on forks alone | verified | GitHub Docs, security settings |
| Fact 7: that default dates from 2025-06-17 | unverifiable: the issue's page refused us; not used | none |
| Fact 8: version updates aren't enabled on forks | verified; the page has moved | GitHub Docs, Dependabot |
| Fact 9: alerts stop after a year with no activity, from 2026-12-08; a push turns them back on | verified | GitHub's changelog |
| C2, fact 10: a public repository's fork stays public | verified; the page has moved, and adds "by itself" | GitHub Docs, Forks |
| Finding 4.4: when a public upstream is deleted, its forks go on in a separate network | contradicted in part: one of its active public forks becomes the network's new upstream; the separate network is for one made private | GitHub Docs, Forks |
| C3, fact 26: GPLv3 asks for a notice on the work, with a relevant date | verified | GPL-3.0 text |
| C3, fact 27: GPLv2 asks for one in each changed file, with the date (quoted from a mailing list) | verified at the license's text; LGPL 2.1 says the same, which the report missed | GPL-2.0 and LGPL-2.1 texts |
| C4, facts 28 and 29: Apache-2.0 marks changed files, with no date, and grants no name | verified | Apache-2.0 text |
| C5, facts 12 and 13: `rerere`'s cache is local, and `rerere-train.sh` rebuilds it | verified, and run; the script resets the working tree, and Ubuntu's Git package doesn't have it | git-rerere; Git's `contrib/`; our run |
| Fact 14: a shared cache kept as a repository | verified; not used as a fact, since our run shows the copy works | the project's README |
| C6: no indicator predicts how often conflicts happen | verified in the paper that cites it (PDF, by hand); not used | arXiv 2102.11307 |
| C7: frequent intake costs less in total, unmeasured | verified that the report found nothing; the module calls it our judgment | none |
| C8: "upstreams refuse AI work" is out of date, by QEMU's change | contradicted in part: Gentoo still forbids it and NetBSD needs written approval; QEMU bans large contributions an LLM mostly wrote, and asks for its own trailer | Gentoo, NetBSD and QEMU policy pages |
| Facts 15 and 16: Git applies clashing edits silently; 79% and 75% went unseen by tools | verified (PDF, by hand); the 75% is of four cases, so it isn't used | arXiv 2102.11307 |
| Fact 17: generated tests found 9 of 29 | verified | Chalmers' record |
| Facts 18 to 20: 15,306 hard forks, often unplanned | verified (PDF, by hand); not used | Zhou and others, ICSE 2020 |
| Fact 21: DEP-3's `Forwarded` | verified | DEP-3 |
| Fact 22: a DEP-3 refresh was proposed in January 2026 | verified; the published text was last edited on 2025-11-29, so it isn't in it | debian-devel; DEP-3 |
| Fact 23: Fedora asks for each patch's upstream status | unverifiable: Fedora's page showed a bot check, which we left alone; not used | none |
| Fact 24: use `git format-patch`, not `git show` | verified, in DEP-3 itself | DEP-3 |
| Fact 25: a stable fix must already be in "Linus' tree" | contradicted in its words: today's page says "Linux mainline"; not used, since backports are another module's | kernel docs |
| Facts 30 and 31: QEMU's sign-off and `AI-used-for:` | verified; the policy's own page, which the report couldn't open, says which use needs it | QEMU docs, two pages |
| Fact 32: QEMU's 2025 ban | unverifiable: the commit's page refused us; not used | none |
| Facts 33 and 34: the kernel's agent skills, and no sign-off by an agent | verified; the skills are in the `next` tree's page alone | kernel docs, current and `next` |
| Fact 35: the kernel dropped its `Assisted-by` rule (secondary) | verified in effect: none of the four pages names that tag; when it went wasn't checked | kernel docs |
| Facts 36 to 43: versions of Git, `gh`, StGit, quilt and others | not used; Git's is checked in `rebasing-and-recovery` | none |
| Fact 44: `git rebase --trailer`, from Git 2.54 | verified; not used, since it's newer than some systems' Git | GitHub's blog |
| "Not verified": version suffixes for a fork | found while checking: Python's `+` label is meant for a downstream project; PyPI refuses it, and a pin to upstream's version accepts it; Debian sorts `1.5.0+fork.2` between 1.5.0 and 1.5.1, by `dpkg --compare-versions` | PyPA's version rules; our run |
| Not covered: which AI rules differ between projects | found while checking: LLVM and the kernel accept disclosed work, and CPython keeps easy issues for people | each project's page |
| "Not found": rights in code after a license change | found while checking: GPLv3's are irrevocable while its conditions are met | GPL-3.0 text |
| Not covered: saying which build made a file | found while checking: `git describe` counts the commits on top of upstream's tag; a fork's own tag hides that without `--match`, a shallow clone gives a bare hash, and a source archive an error | our run |
| Missing: `git range-diff`, `git cherry` and `git merge-tree` | found while checking, and run; `git cherry` misses a change upstream altered | Git docs; 2.38.0 release notes; our run |
| Missing: a clean replay that changes an answer | found while checking: upstream changed a function's unit, the carried call replayed with no conflict, and its result went from 0.501 to 0.933; the module's script caught it, and passed when a build was compared with itself | our run |
| Missing: squashing an intake | found while checking: the next release, which touched only a README, brought the old conflict back; after a merge commit it didn't | our run |
| Missing: a shared cache between Windows and Linux checkouts | found while checking: a resolution recorded with LF endings isn't matched in a CRLF checkout | our run, with `core.autocrlf` on Linux |
| Missing: a patch saved by `>` in Windows PowerShell 5.1 | found while checking: `git apply` finds no patch in a UTF-16 file | our run, on a converted file |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R66 · FORM: research-result v1
Save as: R66-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R66: Keeping a fork that lasts (module `keeping-a-fork`)

Bottom line: a fork that lasts is a short, documented stack of small changes. It sits on top of a read-only copy of upstream, is re-applied often, is tested by comparing builds, and shrinks as changes go upstream.

Three items in "What we believe" need correcting:
- GitHub does not switch off Dependabot alerts specifically on forks. They are off by default on every repository, and they now also pause after a year of inactivity.
- The GPLv3 does not ask for each changed file to be dated; GPLv2 does.
- "Upstreams refuse AI work" is now out of date for QEMU, the best-known example.

Evidence marks:
- **[O]**: I opened the page and copied the quote on 27 Dec 2026.
- **[A]**: the research subagent opened the page and copied the quote.
- **[S]**: the quote comes from the search tool's extract of that exact URL, but the page was not opened in this run.

Under Rule 10, [S] items do not yet count as sources. The receiving session must open each [S] page and confirm the quote before relying on it.

## 1. Summary

- Keep upstream as a read-only reference (the remote-tracking ref `upstream/main` is enough) and carry your changes as a small, named stack on top; GitHub's own procedure is `git fetch upstream` then `git merge upstream/main` into your branch [S].\[1\]
- The conflicts that hurt are the ones Git does not report: Git "silently applies both edits with no conflict reported" when branches edit different lines in conflicting ways (Shen et al., arXiv 2102.11307) [O]. In their sample, 79% of compiling conflicts and 75% of dynamic conflicts were "not reported or reflected by any explored automatic approach" [O].\[2\]
- So every upstream intake needs a behaviour comparison of old build against new build, not just "it merged and compiled"; generated unit tests caught only nine of 29 semantic conflicts in the SAM study (Chalmers record) [S].\[3\]
- `git rerere` resolutions live in `.git/rr-cache` and are not pushed, but they can be shared by syncing that directory (Qualcomm publishes a shared kernel rr-cache, last updated 2 Dec 2026) [S] and rebuilt from past merges with `contrib/rerere-train.sh` [S].\[4\]\[5\]\[6\]
- Correction: Dependabot alerts are not a fork-specific switch-off — GitHub says Dependabot alerts "aren't enabled by default, even for public repositories" [S]. What is fork-specific is that Dependabot **version updates** "are not automatically enabled on forks" [S].\[7\]\[8\]
- New since 8 Dec 2026: GitHub "will turn off Dependabot alerts on most repositories with no activity in the past year" [O]. A one-bug fork that sits untouched for a year goes silent; any push turns alerts back on [O].\[9\]
- Actions: "Workflows don't run in forked repositories by default" [S], and scheduled workflows are disabled by default on forks of public repositories [S].\[10\]\[11\] Builds and releases from a fork need Actions turned on by hand.
- A fork of a public GitHub repository cannot be private: "All forks of public repositories are public. You cannot change the visibility of a fork" [S]. The workaround is a duplicated (non-fork) private repository, which loses fork-network features.\[12\]\[13\]
- Correction on licences: GPLv2 asks that "modified files … carry prominent notices stating that you changed the files and the date of any change" [S]; GPLv3 asks that "the work" carry notices "stating that you modified it, and giving a relevant date" [S] — per work, not per file.\[14\]\[15\]\[16\]\[17\]\[18\] Apache-2.0 asks for per-file notices without a date [S].\[19\]\[20\]
- Record why each change is carried, in a machine-readable header: Debian's DEP-3 (`Origin`, `Forwarded`, `Applied-Upstream`) [S] and Fedora's rule that all patches "SHOULD have a comment above them about their upstream status" [S] are the established models.\[21\]\[22\]\[23\]
- Taking one fix without the rest: the Linux stable rules require the fix "or an equivalent fix must already exist in Linus' tree (upstream)" and that you record the upstream commit ID [S] — the same discipline suits a fork's backports.\[24\]\[25\]\[26\]
- Correction on AI policy: QEMU's master documentation (11.2.50) no longer carries a blanket ban; it now defines an `AI-used-for:` commit tag for disclosing AI use [O].\[27\] The Linux kernel's guidance ships Agent Skills under `agents/skills/` [O] and says AI agents must not add `Signed-off-by` [S] (also reported, as secondary, by aibacon.net on 22 Oct 2026).
- Before sending AI-assisted work upstream, read the project's provenance/AI policy, `AGENTS.md` and DCO/CLA requirements; a human must make the DCO certification (QEMU: "Signed-off-by" is mandated for every commit [O]).\[27\]
- Current versions on 27 Dec 2026:
  - Git 2.98.0 (21 Dec 2026) [A]
  - Git for Windows 2.56.1(2) (30 Nov 2026) [A]
  - GitHub CLI 2.108.0 (16 Dec 2026) [A]
  - StGit 2.7.1 (23 Dec 2026) [A]
  - git-branchless 0.11.1 (21 May 2026) [A]
  - quilt 0.69 (29 Apr 2025) (secondary)
  - TopGit 0.19.14 (24 Jan 2025) [A] — flag: nearly two years without a release.
- Hard forks are common and often start by accident: Zhou et al. found 15,306 hard forks on GitHub and that hard forks "often evolve out of social forks rather than being planned deliberately" [O].\[28\]

## 2. Corrections

| # | What we believed | Verdict | Correct fact | Source |
|---|---|---|---|---|
| C1 | "GitHub turns off Actions and Dependabot alerts on new forks" | Partly wrong | Actions: correct ("Workflows don't run in forked repositories by default" [S]). Dependabot alerts: not fork-specific — "Dependency graph, Dependabot alerts, and push protection aren't enabled by default, even for public repositories" [S]; GitHub's docs issue tracker dates the change of default to 17 Jun 2025 [S]. Fork-specific: Dependabot *version updates* "are not automatically enabled on forks when a dependabot.yml configuration file is present" [S]. New: alerts pause on repositories inactive for a year, from 8 Dec 2026 [O].\[7\]\[8\]\[9\]\[11\]\[29\] | docs.github.com (security settings; events that trigger workflows; configuring version updates); github.com/github/docs/issues/46501; blog.github.com changelog 2026-11-10 |
| C2 | "A private fork of a public repository isn't possible" | Correct, with an omission | Correct for GitHub forks [S]. Omitted: you can keep a private *duplicate* (not a fork); it is outside the fork network. If upstream goes private, "its public forks are split off into a new network" and stay public [S].\[13\]\[30\] | docs.github.com about-permissions-and-visibility-of-forks; github/docs source file on deleted/visibility changes |
| C3 | "The GPL asks for changed files to be marked, with a date" | Out of date for GPLv3 | GPLv2 §2(a): per modified file, with the date of any change [S]. GPLv3 §5(a): "The work must carry prominent notices stating that you modified it, and giving a relevant date" [S] — the work as a whole, one relevant date.\[16\]\[20\]\[31\] | gnu.org/licenses/gpl-3.0.txt; LKML quoting GPLv2 2a |
| C4 | "Apache-2.0 also wants changed files marked" | Correct; add three duties | §4(b) "You must cause any modified files to carry prominent notices stating that You changed the files" [S] — no date required. Also §4(c) keep attribution notices, §4(d) carry the NOTICE file, and §6 grants no trademark rights [S]. | apache.org/licenses/LICENSE-2.0(.txt) |
| C5 | "`git rerere` … only on the PC where it happened unless shared" | Correct; add rebuild | Cache is local and not pushed [S, secondary]. It can also be rebuilt on a new PC from existing merge commits with `contrib/rerere-train.sh` [S]; Qualcomm shares a kernel rr-cache as a Git repository [S]. Needs `rerere.enabled` set first [S].\[4\]\[6\]\[32\]\[33\] | gitforwindows.org rerere page; github.com/qualcomm-linux/kernel-rrcache; man7 git-rerere(1) |
| C6 | "Small, separate and named changes last. A change spread over many files conflicts every time." | First half supported; second half overstated | Distribution and fork practice favours small, named patches (DEP-3, Fedora, ungoogled-chromium `patches/series`). But conflict prediction is weak: Leßenich et al. "found that none of the indicators can predict the frequency of conflicts" (as summarised in Shen et al.'s related work) [S].\[2\] "Every time" is not supported. | arxiv.org/pdf/2102.11307 |
| C7 | "Taking upstream in often … costs less in total than once a year" | Not measured in sources found | Plausible and recommended by Git's own book for rerere ("If you do this continuously, then the final merge should be easy") [S],\[34\] but no study found that measures total cost against interval. Mark as practice, not evidence. | git-scm.com/book/en/v2/Git-Tools-Rerere |
| C8 | "Upstreams that refuse work made with AI" (Q6 premise) | Out of date for the best-known case | QEMU's June 2025 policy said it would "DECLINE any contributions which are believed to include or derive from AI generated content" [S]; in 2026 it was relaxed — master docs now define "AI-used-for: when AI/LLM tools were used to produce the patch" [O].\[27\]\[35\]\[36\] A secondary blog (kbwen.com) claiming master still carries the ban is contradicted by the opened page.\[37\] | qemu.readthedocs.io/en/master/devel/code-provenance.html |

Items confirmed without correction:
- Keep a clean upstream copy. Refinement: the remote-tracking ref suffices.
- Merge for forks others build from; rebase a stack otherwise. This is the practice of Debian quilt and ungoogled-chromium; Git's own rebasing guidance was not re-opened.
- The silent conflict is the dangerous one (Q3).
- Sending a change upstream reduces carrying cost (Fedora and Debian policy). "Even when it takes months" is not measured.
- A fork must say it is a fork (GPLv3 §5(a), Apache §6).
- Use your own version suffix: not verified (section 9).

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | GitHub sync procedure | fetch, then merge upstream/main | https://docs.github.com/en/pull-requests/how-tos/work-with-forks/syncing-a-fork | "$ git merge upstream/main" [S]\[1\] | read 2026-12-27 |
| 2 | gh sync on conflict | refuses; `--force` overwrites | same | "If the changes from the upstream repository cause conflicts, the GitHub CLI can't sync." [S]\[1\] | read 2026-12-27 |
| 3 | Actions on forks | off by default | https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows | "Workflows don't run in forked repositories by default." [S]\[11\] | read 2026-12-27 |
| 4 | Scheduled workflows on forks | disabled by default | https://docs.github.com/en/actions/how-tos/manage-workflow-runs/disable-and-enable-workflows | "When a public repository is forked, scheduled workflows are disabled by default." [S]\[10\] | read 2026-12-27 |
| 5 | Scheduled workflows, inactivity | auto-disabled after 60 days (public repos) | same | "automatically disabled when no repository activity has occurred in 60 days" [S]\[10\] | read 2026-12-27 |
| 6 | Dependabot alerts default | off for all repos | https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-security-and-analysis-settings-for-your-repository | "aren't enabled by default, even for public repositories" [S]\[8\] | read 2026-12-27 |
| 7 | Default change date | 17 Jun 2025 | https://github.com/github/docs/issues/46501 | "no longer enabled by default since 2025/06/17" [S]\[29\] | read 2026-12-27 |
| 8 | Version updates on forks | need explicit enabling | https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/configuring-dependabot-version-updates | "Version updates are not automatically enabled on forks" [S]\[7\] | read 2026-12-27 |
| 9 | Alerts pause on inactive repos | from 8 Dec 2026, after one year; any push resets; not GHES | https://blog.github.com/changelog/2026-11-10-dependabot-alerts-will-pause-on-inactive-repositories/ | "will turn off Dependabot alerts on most repositories with no activity in the past year" [O]\[9\] | 2026-11-10 |
| 10 | Fork visibility | public forks stay public | https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/about-permissions-and-visibility-of-forks | "You cannot change the visibility of a fork." [S]\[13\] (opened page returned navigation only) | read 2026-12-27 |
| 11 | Upstream made private | public forks split off | https://github.com/github/docs/blob/main/content/pull-requests/collaborating-with-pull-requests/working-with-forks/what-happens-to-forks-when-a-repository-is-deleted-or-changes-visibility.md | "its public forks are split off into a new network" [S]\[30\] | read 2026-12-27 |
| 12 | rerere enabling | config or `.git/rr-cache` | https://git-scm.com/book/en/v2/Git-Tools-Rerere | "$ git config --global rerere.enabled true" [S]\[34\] | read 2026-12-27 |
| 13 | rerere training script | contrib/rerere-train.sh | https://gitforwindows.org/merge-conflicts-resolving-and-remembering-them.html | "run the contrib/rerere-train.sh" [S]\[6\] | read 2026-12-27 |
| 14 | Shared rr-cache in practice | Qualcomm kernel | https://github.com/qualcomm-linux/kernel-rrcache | "This repository stores a shared Git rerere cache under rr-cache/." [S]\[4\] | entries dated 2026-12-02 |
| 15 | Silent merges | Git applies both edits | https://arxiv.org/abs/2102.11307 | "git-merge silently applies both edits with no conflict reported" [O]\[2\] | 2021 (arXiv) |
| 16 | Undetected conflicts | 79% compiling, 75% dynamic; 204 conflicts, 15 repos | same | "not reported or reflected by any explored automatic approach" [O]\[2\] | 2021 |
| 17 | Generated tests vs semantic conflicts | 9 of 29 detected | https://research.chalmers.se/en/publication/541567 | "nine detected conflicts out of 29" [S]\[3\] | read 2026-12-27 |
| 18 | Hard forks on GitHub | 15,306 found; 18 interviews | https://www.cs.cmu.edu/~ckaestne/pdf/icse20-forks.pdf | "classify 15,306 hard forks on GitHub and interview 18" [O]\[28\] | ICSE 2020 |
| 19 | Hard forks' origin | evolve from social forks | same | "often evolve out of social forks rather than being planned deliberately" [O]\[28\]\[38\] | ICSE 2020 |
| 20 | Hard forks keep syncing | some exchange commits | same | "still at least occasionally exchange commits with the upstream repository" [O]\[28\] | ICSE 2020 |
| 21 | DEP-3 Forwarded | forwarded unless "no"/"not-needed" | https://dep-team.pages.debian.net/deps/dep3/ | "Any value other than \"no\" or \"not-needed\" means that the patch has been forwarded upstream." [S]\[21\] | read 2026-12-27 |
| 22 | DEP-3 refresh | proposed Jan 2026 | https://lists.debian.org/debian-devel/2026/01/msg00105.html | "The explanation of the Forwarded field has been redone from scratch." [S]\[39\] | 2026-01 |
| 23 | Fedora patch comments | upstream status required (SHOULD) | https://docs.fedoraproject.org/en-US/packaging-guidelines/ | "SHOULD have a comment above them about their upstream status" [S]\[23\] | read 2026-12-27 |
| 24 | Debian patch from upstream commit | use git format-patch | https://www.debian.org/doc/manuals/developers-reference/best-pkging-practices.en.html | "Avoid using git show as it lacks the full headers." [S]\[40\] (page opened; §6.8 beyond the fetched part)\[40\] | dev-ref 14.18 |
| 25 | Kernel stable backports | fix must exist upstream; record "commit <sha1> upstream." | https://docs.kernel.org/6.8/process/stable-kernel-rules.html | "It or an equivalent fix must already exist in Linus' tree (upstream)." [S]\[24\]\[26\] | kernel 6.8 docs |
| 26 | GPLv3 modified-work notice | per work, relevant date | https://www.gnu.org/licenses/gpl-3.0.txt | "The work must carry prominent notices stating that you modified it, and giving a relevant date." [S]\[16\]\[20\] | 2007-06-29 |
| 27 | GPLv2 modified-file notice | per file, date of change | https://lkml.iu.edu/hypermail/linux/kernel/0706.1/3275.html (quoting GPLv2) | "carry prominent notices stating that you changed the files and the date of any change" [S]\[31\] | 2007-06-15 |
| 28 | Apache-2.0 modified-file notice | per file, no date | https://www.apache.org/licenses/LICENSE-2.0 | "You must cause any modified files to carry prominent notices stating that You changed the files" [S]\[19\] | 2004 |
| 29 | Apache-2.0 trademarks | no trademark grant | https://www.apache.org/licenses/LICENSE-2.0.txt | "This License does not grant permission to use the trade names" [S]\[41\] | 2004 |
| 30 | QEMU DCO | mandatory sign-off | https://qemu.readthedocs.io/en/master/devel/code-provenance.html | "The QEMU community mandates all contributors to certify provenance" [O]\[27\] | master 11.2.50, read 2026-12-27 |
| 31 | QEMU AI disclosure tag | `AI-used-for:` | same | "when AI/LLM tools were used to produce the patch, this tag discloses what they were used for" [O]\[27\] | master 11.2.50 |
| 32 | QEMU earlier policy | blanket decline (June 2025) | https://github.com/qemu/qemu/commit/3d40db0efc22520fa6c399cf73960dced423b048 | "decline any contribution if use of AI is either known or suspected" [S]\[36\] | 2025 |
| 33 | Kernel AI guidance | Agent Skills in tree | https://kernel.org/doc/html/next/process/coding-assistants.html | "Skills for coding assistants live under agents/skills/" [O]\[42\] | next-20261221 |
| 34 | Kernel: AI must not sign off | human certifies DCO | same URL (earlier extract) | "AI agents MUST NOT add Signed-off-by tags." [S] (not visible in the truncated fetch)\[42\] | read 2026-12-27 |
| 35 | Kernel Assisted-by tag | requirement removed for 7.4 | (secondary) https://aibacon.net/posts/linux-kernel-drops-assisted-by-ai-tag-1884-of-18533-commits-7-3-docs-7-4-merged-agents-md-symlink.html | "removed the rule that AI-assisted kernel patches carry an Assisted-by tag" [S, secondary]\[43\] | 2026-10-21 |
| 36 | Git latest | 2.98.0 | https://git-scm.com | "Latest source release 2.98.0 Release Notes (2026-12-21)" [A]\[44\] | 2026-12-21 |
| 37 | Git for Windows latest | 2.56.1(2) | https://git-scm.com/install/windows | "latest (2.56.1(2)) x64 version … released on 2026-11-30" [A]\[45\] | 2026-11-30 |
| 38 | GitHub CLI latest | 2.108.0 | https://github.com/cli/cli/releases | "GitHub CLI 2.108.0 Latest" [A]\[46\] | 2026-12-16 |
| 39 | StGit latest | 2.7.1 | https://github.com/stacked-git/stgit/releases/tag/v2.7.1 | "github-actions released this 23 Dec 05:14 v2.7.1" [A]\[47\] | 2026-12-23 |
| 40 | git-branchless latest | 0.11.1 | https://github.com/arxanas/git-branchless/releases/tag/v0.11.1 | "claytonrcarter released this 21 May 23:25" [A]\[48\] | 2026-05-21 |
| 41 | TopGit latest | 0.19.14 | https://mackyle.github.io/topgit/changelog.html | "TopGit-0.19.14 - Typically Tawdry ## 2025-01-24" [A]\[49\] | 2025-01-24 |
| 42 | quilt latest | 0.69 | https://packagehub.suse.com/packages/quilt/ (secondary) | "0.69-bp160.1.1 … 2025-04-29" [A, secondary]\[50\] | 2025-04-29 |
| 43 | gbp latest in Debian | 0.9.43 | https://tracker.debian.org/pkg/git-buildpackage | "git-buildpackage 0.9.43 MIGRATED to testing" [A]\[51\] | 2026-05-31 |
| 44 | Git 2.54 rebase trailers | `git rebase --trailer` | https://blog.github.com/open-source/git/highlights-from-git-2-54/ | "git rebase learned a new --trailer option" [S]\[52\] | 2026-04-20 |

## 4. Findings

### 4.1 Question 1 — Whether to fork

**What the evidence supports.** There are four ways to carry a change:
- (a) a patch file applied at build time;
- (b) a plugin or wrapper that leaves upstream untouched;
- (c) a pinned upstream version plus a patch step;
- (d) a Git fork with its own history.

The distributions are the best long-run evidence for (a) and (c):
- Debian's "3.0 (quilt)" source format keeps changes as patch files, applied in `debian/patches/series` order over pristine upstream source [S, Debian dev-ref].
- Fedora lists each change as a `Patch:` line with a comment about its upstream status [S].

Fedora also states the cost plainly: carried patches put "the burden of maintaining those patches on Fedora, which includes keeping those patches in a functional state by rewriting or forward-porting them for every upstream release" [S, Fedora "Staying close to upstream"].\[53\] That is the main long-term cost of every option except a plugin or wrapper. It grows with the number of changes times the number of upstream releases you take.

**Cost over years, by option (judgement built on the sources above; no study measures these costs directly — see section 9):**

| Option | Cost profile | When it fits the reader |
|---|---|---|
| Patch file in a packaging repo (pinned version + patch step) | Low tooling; each upstream release needs a refresh; behaviour is easy to audit because the diff is the whole story | The "fix one bug" forks: one patch with a DEP-3 header, deleted when upstream ships the fix |
| Plugin / wrapper / config | Near zero merge cost; limited to what upstream exposes | Whenever upstream has an extension point; first choice if it works |
| Git fork with a patch stack rebased per release | Moderate; clean, reviewable stack; rerere helps; published history is rewritten | The dozen-change fork if few people build from your branch |
| Git fork that merges upstream | Lowest disruption for people building from you; history grows harder to read; your changes are smeared across merge commits | The dozen-change fork once others depend on its branch |

**How forks really start and end.** Zhou, Vasilescu and Kästner (ICSE 2020) mined 15,306 hard forks and interviewed 18 developers. They found:
- hard forks "often evolve out of social forks rather than being planned deliberately" [O];
- a substantial number "still at least occasionally exchange commits with the upstream repository" [O].

The authors describe their design as a conceptual replication of pre-GitHub studies [O]. No independent replication of the 2020 numbers was found. In practice, the reader's one-bug forks fit exactly this pattern of a social fork drifting into a hard fork. Decide on purpose at the first upstream release you skip.

**Signs a fork should end** (each tied to a source mechanism):
- Upstream has applied your change. DEP-3 records this in `Applied-Upstream`, and Debian's lintian tag `patch-not-forwarded-upstream` encourages forwarding [S].
- Fedora's "Patches Heading Upstream" are meant to be temporary, "until upstream merges the patches and does a new release" [S].
- The patch count has fallen to a single change that upstream rejected, and a plugin can replace it.
- Upstream has become unmaintained. At that point you are no longer carrying a fork but maintaining a project (Fedora: "Be wary of maintaining software with no upstream" [S]).

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Patch file + pinned version | Works with Git (`git apply`/`git am`); quilt has no native build — use WSL (secondary/unverified) | quilt, `git am`, distro packaging all native | Same on both | Check whether IT allows WSL; not found |
| Git fork | Git for Windows 2.56.1(2) lags Git 2.98.0 | Distro Git; version depends on distro | Same on both | Company may restrict GitHub forks of public repos to personal accounts; GitHub org rules not researched |

### 4.2 Question 2 — Structure that lasts

**Clean upstream copy.** GitHub's documented flow configures a remote named `upstream`, runs `git fetch upstream`, and merges `upstream/main` into your branch [S].\[1\] The remote-tracking ref `upstream/main` is already the "clean copy nobody commits to"; a separate local `upstream` branch is optional. Do not let the web "Sync fork" or `gh repo sync --force` run on a branch that carries your changes: the CLI documents that "To overwrite the destination branch, use the --force flag" [S].\[1\]

**Merge against rebase, as large downstreams do it.**
- *Patch stack re-applied per release.* Debian uses a quilt series [S].
  - ungoogled-chromium keeps every change as a `.patch` listed in order in `patches/series`, split into `core/` and `extra/` (secondary: deepwiki and project-derived pages).
  - Its derivatives copy the model. One Chromium fork's maintenance notes say "Patches/series lists the patches applied over the overlay, in order" [S, secondary].
- *Git fork that merges.* This is GitHub's default flow [S].
- Choose by who consumes your branch (see the table in 4.1). The repository's merge and rebase modules already cover this. The fork-specific addition: re-publish each rebased stack under a new tag, so people can still reproduce old builds.

**Patch-stack tools (versions in section 5).**
- `git format-patch` / `git am`: built into Git, so the same on Windows and Linux. Debian advises creating a single patch "with e.g. git format-patch -1" and to "Avoid using git show as it lacks the full headers" [S].\[40\]
- quilt 0.69: the distro workhorse; Debian 3.0 (quilt) format.\[54\]
- StGit 2.7.1: stack of patches as Git commits; official Windows `.msi` exists since v2.3.0 [A]; Debian/Ubuntu ship an old v0.19 [A].\[55\]
- git-branchless 0.11.1: stacked-commit workflow; `cargo install --locked git-branchless` on both systems [A].\[48\]
- TopGit 0.19.14: topic-branch dependencies; no release since Jan 2025 [A] — flag.\[49\]
- git-buildpackage (gbp) 0.9.43: Debian's Git packaging tool; patch-queue workflow (Debian only).\[51\]\[56\]
- Git 2.54 added `git rebase --trailer`, which "appends a trailer to every rebased commit" [S]. You can use it to stamp every carried commit (for example `Fork-Patch: <id>`) on each rebase.

**The list of what is carried and why.** Adopt DEP-3 headers even outside Debian [S]:
- `Description`
- `Origin` (upstream/backport/vendor)
- `Forwarded` (URL, `no`, or `not-needed`)
- `Applied-Upstream`
- `Last-Update`

DEP-3 defines that "Any value other than \"no\" or \"not-needed\" means that the patch has been forwarded upstream" [S].\[21\] A refresh of DEP-3 was proposed on debian-devel in January 2026: "The explanation of the Forwarded field has been redone from scratch" [S]. Whether it was adopted was not found, so pin to the published DEP-3 and re-check. Fedora's equivalent is the comment above each `Patch:` line [S].\[57\]

**Small and at the edges.** The evidence here is about where conflicts come from. Shen et al. found [O]:
- "51% of textual conflicts were caused by the contradictory statement updates between branches";
- "93% of compiling conflicts occurred when one branch adds one or more references to a program entity that is updated, removed, or replaced in another branch".

Changes that add new files and call into upstream through a few stable entry points avoid both patterns. But do not overclaim: Leßenich et al. found that no indicator, including the number of changed files, predicts how often conflicts happen (via Shen et al.) [S].

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| `git format-patch`/`am`, rerere, `--trailer` | Same on both (Git ≥ 2.54 for `--trailer`; Git for Windows 2.56.1 qualifies) | Same on both; check distro Git ≥ 2.54 | Same on both | IT-pinned Git versions may be older; not found |
| quilt / gbp / TopGit | WSL only (secondary) | Native packages | Same on both | WSL may be disabled by policy; not found |
| StGit | Official .msi [A] | `cargo` or distro (Debian's is old) [A] | Same on both | MSI install may need admin rights; not found |
| git-branchless | `cargo install` [A] | `cargo install` [A] | Same on both | Needs a Rust toolchain; may be blocked; not found |

### 4.3 Question 3 — Taking upstream in

**How often.** No study found measures total cost against how often you take upstream in (C7). The best primary support is the Git book's advice for rerere: attempt the merge occasionally, resolve it, back out, and "If you do this continuously, then the final merge should be easy" [S].

Recommendation:
- Take every upstream release.
- Also test-merge upstream's main branch weekly with rerere on, then throw the merge away.

The reason: the main cost is refreshing each patch, and that cost is paid for every release you skip, on top of conflicts that compound.

**A repeatable procedure** (both systems; commands are Git and identical on Windows and Linux):
1. `git fetch upstream --tags`.
2. Read what changed before touching anything:
   - `git log --oneline <old-tag>..<new-tag>`
   - `git diff --stat <old-tag>..<new-tag> -- <paths your patches touch>`
   - upstream's release notes, option/CLI changes, output and file-format changes, and dependency bumps.

   Grep especially for Shen et al.'s compiling-conflict pattern: one side references an entity the other renamed or removed [O].
3. Make sure `rerere.enabled` is set (rerere does nothing until it is [S]); on a new PC, rebuild the cache with `contrib/rerere-train.sh <old-range>` [S] or sync a shared rr-cache as Qualcomm does [S].\[4\]\[6\]\[33\]
4. Re-apply: `git rebase --onto <new-tag> <old-tag> fork/main` (stack) or `git merge <new-tag>` (merge fork).
5. Resolve conflicts; review every rerere auto-resolution — the man page warns rerere "relies on the conflict markers in the file" [S] and you should do "sanity checks with git diff" [S].\[58\]
6. Build both old and new fork builds and run the comparison tests below.
7. Refresh each patch's DEP-3 `Last-Update`; drop patches upstream has applied.

**Catching clean-but-different merges.** This is the risk that matters (Summary bullet 2).
- Shen et al. (2021; 204 conflicts from 15 Java repositories) found that most compiling and dynamic conflicts went unreported by any tool [O]. Their dynamic-conflict sample was only 4 cases, so the 75% figure is fragile.
- SAM (Leite et al., Journal of Systems and Software 214, 2024) used "a dataset of more than 80 pairs of changes … from 51 merge scenarios". Its generated unit tests detected nine of 29 semantic conflicts [S]: useful, but far from complete.
- No replication of either figure was found.

Practical tests for C and Python forks:
- **Differential runs:** run the old fork build and the new fork build on the same inputs and diff outputs (stdout, exit codes, generated files).
- **Option/format golden files:** snapshot `--help`, config parsing and file formats your users rely on.
- **Patch-specific tests:** every carried patch gets at least one test that fails without it, so a silently dropped or neutralised change shows up.
- **Three-build comparison:** upstream-new vs fork-new isolates your patches' effect; fork-old vs fork-new isolates upstream's.

**AI agents doing the merge (all tools).** The same procedure applies whichever agent runs it:
- Give the agent the patch list with reasons (DEP-3).
- Have it write the "what changed upstream" summary first.
- Forbid it from resolving a conflict without stating which side's intent it kept.
- Require the differential tests to pass.

How each vendor's agent reads project instructions (Claude, ChatGPT/Codex, Gemini, Copilot, Cursor, local models) was not researched in this run. The only finding is the kernel's move to an `AGENTS.md` entry point (secondary); see section 9.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Procedure steps 1–5 | Same on both | Same on both | Same on both | Same on both, if Git is allowed to reach upstream (proxy rules not researched) |
| `rerere-train.sh` | Shell script: needs Git Bash (ships with Git for Windows) | Ships in Git's contrib (path varies by distro; Ubuntu `/usr/share/doc/git/contrib/`, secondary)\[59\] | Same on both | Same on both |
| Differential test runs | Need Windows builds of both versions | Native | Same on both | Running self-built binaries may be blocked by application control; not found |

### 4.4 Question 4 — Security and upkeep

**Hearing of upstream fixes.** Watch releases and security advisories on the upstream repository itself, not on your fork. On GitHub, Dependabot alerts on your fork:
- only cover your fork's manifests;
- are off by default [S];
- since 8 Dec 2026, pause after a year without a push [O].

A rarely touched one-bug fork therefore needs a periodic push, or an organisation-level enforced security configuration, which the changelog names as the exception [O].

**Taking one fix without the rest.** Use the kernel stable model [S]:
- the fix "or an equivalent fix must already exist in Linus' tree (upstream)";
- backports carry a line "commit <sha1> upstream.";
- if the backport deviates, "this must be very clearly documented and justified in the patch description".

In Git, `git cherry-pick -x <sha>` records the source commit. The stable rules' own example uses `git cherry-pick` [S]; the `-x` behaviour was not re-verified this run. In DEP-3 terms, write `Origin: backport, <url>` [S].

**Automation that opens a merge pull request.** Dependabot tracks dependencies, not upstream code. The options:
- A scheduled GitHub Actions workflow in the fork that fetches upstream and opens a PR. But scheduled workflows are disabled by default on forks of public repositories [S], and are disabled automatically after 60 days of inactivity in public repositories [S].
- `gh repo sync` run from a home PC's scheduler. It fails on conflict, by design [S].
- Third-party apps exist (not researched).

**What GitHub switches off on a fork:**
- Actions workflows, until you enable them [S].
- Scheduled workflows [S].
- Dependabot version updates [S].

Not fork-specific: Dependabot alerts, which are off by default everywhere [S]. Also, workflows triggered from forks get no secrets other than `GITHUB_TOKEN`, which is read-only in fork pull requests [S].

**When upstream disappears, goes private or changes licence.**
- If a public upstream on GitHub is made private, "its public forks are split off into a new network" and remain public. If it is then deleted, public forks "continue to exist in a separate network" [S].
- Keep a full local mirror (`git clone --mirror`) plus release tarballs. A fork on the same host does not back up upstream's issues or releases.
- A licence change applies to new upstream versions. What happens to your rights in code already received under the old licence was not researched with a primary source in this run: "not found".

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Dependabot / Actions settings | Same on both (web) | Same on both (web) | Personal account controls | Org policy may enforce or forbid; enterprise policy exempts from the pause [O]\[9\] |
| Scheduled `gh repo sync` | Task Scheduler + gh (winget) | cron/systemd timer + gh | Same on both | Scheduled tasks and stored tokens may be disallowed; not found |
| Mirror backup | Same on both | Same on both | Same on both | Copying company forks to personal storage may breach data rules; not found |

### 4.5 Question 5 — Saying what a build is

**Licence-driven marking.**
- GPLv3 §5(a): the work must carry notices that you modified it, with a relevant date [S].
- GPLv3 §5(d): interactive interfaces must display "Appropriate Legal Notices" [S].
- GPLv2 §2(a): notices on each modified file, with dates [S].
- Apache-2.0 §4(b): notices on each modified file [S]. §6 gives no permission to use upstream's trade names [S].

Recommendation for the reader's C and Python forks:
- a `FORK.md` (or `README` section) stating "This is a fork of X at version Y, carrying N patches, listed in patches/series; report bugs here first";
- a version string that names the fork.

**Version numbers and suffixes.** Not verified in this run: the search budget ran out before the PEP 440, SemVer and Debian version-comparison pages could be opened. Leads to verify:
- PEP 440 local version labels for Python;
- SemVer pre-release and build-metadata rules;
- how Debian and RPM compare versions containing `~` and `+`.

Until these are verified, the module should state only the principle that licences and naming practice support: never ship a build that reports exactly upstream's version.

**Names and trademarks.** Zhou et al. note that in the traditional hard fork "the name and the direction of the project also typically change" [O].\[28\] Apache §6 grants no trademark rights [S]; for GPL projects, trademark policy is set by each project (not researched). Where bug reports should go was not found as a primary rule. The closest model is the DEP-3 and Fedora practice of pointing each patch at an upstream bug URL [S].

**Build information in the program, and shipping for Windows and Linux.** Not researched with primary sources beyond the Actions constraints in 4.4 — see section 9.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Licence notices, fork name | Same on both | Same on both | Same on both | Company distribution may need legal review; not found |
| Version suffix rules | Not verified | Not verified | — | — |
| Building releases in Actions | Enable Actions on the fork first [S]\[11\] | Same | Same on both | Org may restrict Actions minutes/runners; not found |

### 4.6 Question 6 — Giving back

**Getting a change accepted.** Fedora's tips [S]:
- make patches "generic enough to be maintained by upstream developers";
- match upstream's coding style;
- remember that "Broken patches leave a long-lasting bad impression".

For a carried change, split it so that each upstream submission does one thing; the kernel stable rule "It must fix only one thing" is a good model [S]. Rewrite the commit message for upstream's audience rather than your fork's.

**When upstream does not answer.**
- Record the submission in DEP-3 `Forwarded: <url>` so the attempt is visible [S].
- Debian guidance (found in an agent-skill repository, secondary) separates "submission" from "acceptance".
- Re-ping on upstream's channel. If there is still no answer, keep carrying the change with the URL recorded.
- No primary rule on timelines was found.

**Upstreams and AI-made work — how to find out.** Check, in order:
1. a provenance or AI-usage page in the contributor docs;
2. `AGENTS.md` at the top level;
3. `CONTRIBUTING`;
4. recent commit trailers.

State of two flagship C projects on 27 Dec 2026:
- **QEMU:** June 2025 blanket decline [S] → 2026 relaxation; master docs now carry an `AI-used-for:` tag and a separate "Use of AI-generated content" page [O]. Sign-off is mandatory [O].\[27\]
- **Linux kernel:** coding-assistants guidance ships Agent Skills under `agents/skills/` in the Agent Skills format [O]; AI agents must not add `Signed-off-by` [S] (secondary support, aibacon.net: "AI agents still must not add a Signed-off-by, since only a human can certify the Developer Certificate of Origin"); the `Assisted-by` requirement was removed for 7.4. Per aibacon.net (22 Oct 2026, secondary), "Only 1,884 of the 18,533 commits in the 7.3 cycle carried it", and the removal was merged on 21 Oct 2026 through the docs-7.4 pull [S].
- What holds for every AI tool: the human submitter certifies the DCO and must understand the patch; the AI tool does not sign off.\[43\]\[60\] Tool-specific differences (Claude, ChatGPT/Codex, Gemini, Copilot, Cursor, local models) in instruction files were not researched (section 9).

**Sign-off and contributor agreements.** DCO 1.1 via `Signed-off-by:` (QEMU quotes the full text and mandates it [O]); the name "does not need to be your legal name" but "should not be anonymous" [O].\[27\] CLAs: per project; not researched.

**Licence duties when shipping a fork.**
- GPLv2 and GPLv3: the notices and source duties above. When conveying object code with a written offer, GPLv3 requires the offer to be "valid for at least three years" (secondary extract of GPLv3 §6) [S].
- Apache-2.0: give a copy of the licence, mark modified files, keep the NOTICE file [S].
- MIT: not opened in this run.

**Studies of merges between forks going wrong.** See Q3 (Shen et al. 2021; SAM). Zhou et al. 2020 for fork evolution. No study of AI agents performing fork merges was found — "not found".

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| `git commit -s` sign-off | Same on both | Same on both | Personal identity | Employer may need to approve contributions or require a corporate email/CLA; not found |
| AI-assisted upstream patches | Same on both | Same on both | Your own AI accounts | Company AI policy and data rules may forbid sending code to cloud models; not found |

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
|---|---|---|---|---|---|---|---|
| Git | Version control; rerere, format-patch, am | 2.98.0 | 2026-12-21 [A]\[44\] | via Git for Windows (below) | `dnf install git` / `apt install git` / `pacman -S git` (unverified) | GPL-2.0 (unverified); free for work | git-scm.com |
| Git for Windows | Git on Windows, with Git Bash | 2.56.1(2) | 2026-11-30 [A] | `winget install --id Git.Git -e --source winget` [A] (winget package "not maintained by the Git for Windows project" [A])\[45\] | n/a | GPL-2.0 (unverified); free | git-scm.com/install/windows |
| GitHub CLI (gh) | `gh repo sync`, PRs | 2.108.0 | 2026-12-16 [A]\[46\] | `winget install --id GitHub.cli` (unverified) | `dnf install gh`; Debian/Ubuntu via cli.github.com repo (unverified) | MIT (unverified); free | github.com/cli/cli/releases |
| quilt | Patch series over a source tree | 0.69 | 2025-04-29 (secondary)\[50\] | No native build; WSL (unverified) | `apt/dnf install quilt`, `pacman -S quilt` (unverified) | GPL-2.0-or-later (SUSE Package Hub, secondary); free\[50\] | packagehub.suse.com |
| StGit | Patch stack as Git commits | 2.7.1 | 2026-12-23 [A]\[47\] | Official .msi (since v2.3.0) [A]\[55\] | `cargo install --locked stgit` (unverified); Debian/Ubuntu ship v0.19 [A] | GPL-2.0 [A]; free\[55\] | stacked-git.github.io |
| git-branchless | Stacked commits, restack | 0.11.1 | 2026-05-21 [A]\[61\] | `cargo install --locked git-branchless` [A]\[48\] | same [A] | MIT OR Apache-2.0 [A]; free | github.com/arxanas/git-branchless |
| TopGit | Topic branches with dependencies | 0.19.14 | 2025-01-24 [A]\[49\] | Not available (WSL) [A] | `dnf install topgit` [A]; Arch AUR [A] | GPL-2.0 (Fedora spec) [A]; free | mackyle.github.io/topgit |
| git-buildpackage (gbp) | Debian packaging with patch queues | 0.9.43 | in testing 2026-05-31 [A]\[51\] | Not available (WSL) | `apt install git-buildpackage` (unverified) | GPL-2.0-or-later (unverified); free | tracker.debian.org |

**End of support, flags and upcoming releases:**
- **End-of-support dates:** Git publishes none for 2.x releases; third-party trackers list "Not announced" (secondary).
- **Flag within 12 months:** TopGit reaches two years without a release around Jan–Feb 2027 [A].
- **Release due within 6 months:** Git 3.0. Git's BreakingChanges page (git-scm.com/docs/BreakingChanges, search extract, page not opened) says "There is no planned release date for this breaking version yet". It adds that "The Git project will declare the last version before Git 3.0 to be a long-term support release". GitLab's "What's new in Git 2.56.0?" post (search extract) reports the schedule agreed at the Git Contributor Summit as "2.99 and 3.0 | Spring 2027", the two to be "shipped together". The date is "contested": a contributor plan, not an official release date.

## 6. Changing in the next 12 months

- **GitHub Dependabot alert pause** — in effect from 8 Dec 2026 for repositories without activity for a year; not GitHub Enterprise Server [O].\[9\] Affects every dormant one-bug fork.
- **Git 3.0** — a breaking release. The commonly reported changes are the default branch name and the hash; neither was verified this run. Git's BreakingChanges page says there is "no planned release date for this breaking version yet" (search extract). GitLab reports a Contributor Summit plan of "2.99 and 3.0 | Spring 2027" (search extract). Watch Git's release notes, and re-check the module's assumptions about `rerere`, `format-patch` and the default branch.
- **Git version jump** — Git went from 2.56.1 to 2.98.0 on 21 Dec 2026 [A]; Git for Windows has not yet followed (2.56.1(2)) [A].\[45\]\[62\] Expect a Git for Windows 2.98 build; scripts that parse `git --version` numerically should be checked.
- **Linux kernel AI guidance** — `Assisted-by` requirement removed for 7.4 (secondary); AI must still not sign off [S]; guidance now points agents to in-tree Agent Skills [O].\[42\]\[43\]\[63\]
- **QEMU AI policy** — relaxed in 2026 with `AI-used-for:` [O];\[27\] policies are moving fast, so re-check before each submission.
- **TopGit** — no release since January 2025 [A]; treat as maintenance-only.\[49\]

## 7. Common mistakes (including those AI assistants make)

1. **"Sync fork" on the branch that carries your patches.** `gh repo sync --force` overwrites the destination branch [S];\[1\] the web button and CLI are for branches that track upstream. Keep patches on a separate branch.
2. **Saying Dependabot alerts are disabled because it is a fork.** They are off by default on all repositories [S]; only version updates are fork-specific [S]. And alerts now pause after a year of inactivity [O].\[7\]\[8\]\[9\]
3. **Expecting scheduled sync workflows to run on a fork.** They are disabled by default on forks of public repositories [S] and auto-disabled after 60 days of inactivity [S].\[10\]
4. **Treating `git rerere` as shared or as always on.** It needs `rerere.enabled` [S]. The cache is local [S, secondary] unless you sync it (Qualcomm example [S]) or retrain it (`rerere-train.sh` [S]). Agents also wrongly trust rerere output without review; the man page asks for sanity checks with `git diff` [S].
5. **"It merged cleanly, so it's fine."** Git "silently applies both edits with no conflict reported" in conflicting-semantics cases [O]; most compiling/dynamic conflicts went undetected by tools in Shen et al. [O].\[2\]
6. **Reusing upstream's exact version string.** Breaks bug triage; suffix rules themselves were not verified this run (section 9).
7. **Marking GPLv3 changes per file with dates as if it were GPLv2** (harmless but not required), or **forgetting Apache-2.0's per-file notice and NOTICE file** (required) [S].\[20\]\[41\]
8. **Claiming a project bans AI contributions from memory.** QEMU's ban is out of date [O];\[27\] check the project's current docs.
9. **Letting the agent add `Signed-off-by`.** The kernel forbids AI sign-off [S]; QEMU requires the human's DCO certification [O].\[27\]\[42\]
10. **Using `git show` to export a patch.** Debian advises against it because "it lacks the full headers"; use `git format-patch` [S].\[40\]

## 8. Sources and licenses

Most source licences were not verified in this run. "Unverified" marks my understanding of the licence; check it before quoting at length or adapting. Brief quotation with attribution is the safe default for every row.

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| GitHub Docs (docs.github.com) | CC BY 4.0 for docs content (unverified) | Yes, brief | Yes | Code samples: check repo licence (unverified) | "GitHub Docs, <page title>, <URL>, read 2026-12-27" |
| GitHub Changelog (blog.github.com) | Not found | Yes, brief | Yes | No code | "GitHub Changelog, 2026-11-10" |
| Git book (git-scm.com/book) | CC BY-NC-SA 3.0 (unverified) — NC may conflict with Apache-2.0 reuse | Brief quotes only | Yes | No | "Pro Git, Chacon & Straub" |
| Git man pages / contrib scripts | GPL-2.0 (unverified) | Yes, brief | Yes | No — GPL-2.0 code cannot be relicensed into an Apache-2.0 repo (unverified this run) | "Git documentation" |
| Linux kernel docs | GPL-2.0 (unverified) | Yes, brief | Yes | No (GPL) | "Linux kernel documentation, <file>" |
| QEMU docs | GPL-2.0 (unverified) | Yes, brief | Yes | No (GPL) | "QEMU documentation, code-provenance" |
| Debian DEP-3, Developer's Reference | Not found | Yes, brief | Yes | Header field names are facts — safe to reuse | "Debian DEP-3" |
| Fedora Packaging Guidelines | CC BY-SA (unverified) | Yes, brief | Yes | Short examples only, with attribution | "Fedora Project" |
| Apache License 2.0 text | Licence text; copying of the text itself is customary (unverified) | Yes | Yes | n/a | "Apache License 2.0, §x" |
| GNU GPL text | Verbatim copying permitted, changing not (unverified) | Yes | Yes | n/a | "GNU GPLv3, §x" |
| Zhou et al., ICSE 2020 (author PDF) | © authors; ACM | Brief quotes | Yes | No | Full citation, DOI 10.1145/3377811.3380412 |
| Shen et al., arXiv 2102.11307; SAM (Chalmers) | Not checked | Brief quotes | Yes | No | Full citation |
| Secondary: aibacon.net, deepwiki.com, packagehub.suse.com, kbwen.com | Not found | Avoid; facts only | Yes, labelled "secondary" | No | Label "secondary" |

## 9. Not found, contested, not covered

**Not verified by opening (Rule 10).** The receiving session must open these before relying on them. This covers every item marked [S] above, notably:
- GitHub docs on Actions in forks, scheduled workflows, Dependabot defaults, and version updates on forks;
- GitHub docs on fork visibility (my fetch of that page returned navigation only) and on what happens to forks when upstream is deleted or changes visibility;
- the Git book and man pages on rerere;
- the GPLv2, GPLv3 and Apache texts;
- DEP-3 and the Fedora guidelines;
- the kernel stable rules;
- the kernel's "AI agents MUST NOT add Signed-off-by" sentence (the opened page was truncated before it);
- SAM's nine-of-29 figure.

**Not found:**
- A study measuring total cost of frequent versus rare upstream intake.
- Quantitative multi-year cost comparison of patch file vs plugin vs fork.
- Primary rules on where fork bug reports should go.
- Rights in already-received code after an upstream licence change (primary source).
- Any study of AI agents performing fork merges.
- Company-PC specifics: whether WSL, winget, cargo or self-built binaries are commonly blocked; Windows Home vs Pro/Enterprise differences for these tools.
- Licences of several sources (section 8).

**Contested:**
- **Latest Git version:** git-scm.com shows 2.98.0 (21 Dec 2026) [A] and one tracker agrees; endoflife.date (updated 23 Dec 2026) and ereznet (16 Dec 2026) still show 2.56/2.55 as newest (secondary, likely stale).\[44\]\[64\]\[65\] Use git-scm.com.
- **QEMU policy:** opened master docs show the `AI-used-for:` tag [O]; a secondary blog says master still bans AI.\[27\]\[37\] The opened primary page wins, but the separate llm-usage page could not be opened.
- **Git 3.0 date:** GitLab reports a Contributor Summit plan of "2.99 and 3.0 | Spring 2027", and a secondary source citing LWN gives April 2027 for an LTS Git 2.99. Git's BreakingChanges page says "There is no planned release date for this breaking version yet". Both are search extracts.

**Not covered (search budget exhausted before reaching):**
- Version-suffix rules (PEP 440 local versions, SemVer, Debian/RPM `~`/`+` comparison) and package naming.
- GitLab and Codeberg fork/mirroring documentation (pull mirroring, fork sync).
- Arch and openSUSE patch-carrying guides.
- LLVM, Chromium-vendor (Brave, Vivaldi, Edge) and downstream kernel (Android common kernel) process docs.
- Build information embedded in program output; shipping signed Windows and Linux builds from a fork.
- MIT licence text; CLA practice.
- Per-vendor AI differences (Claude, ChatGPT/Codex, Gemini, GitHub Copilot, Cursor, local models) in instruction files and merge behaviour; tool-specific files such as `CLAUDE.md`, `.cursorrules` and `.github/copilot-instructions.md` appear only in a secondary account of a kernel RFC.\[66\]

## Sources

1. [Syncing a fork - GitHub Docs](https://docs.github.com/en/pull-requests/how-tos/work-with-forks/syncing-a-fork)
2. <https://arxiv.org/pdf/2102.11307>
3. [Detecting semantic conflicts with unit tests](https://research.chalmers.se/en/publication/541567)
4. [GitHub - qualcomm-linux/kernel-rrcache: rerere cache for Kernel · GitHub](https://github.com/qualcomm-linux/kernel-rrcache)
5. [Git branches - Python for Data Science](https://python4data.science/en/latest/productive/git/branch.html)
6. [Merge Conflicts Resolving and Remembering them](https://gitforwindows.org/merge-conflicts-resolving-and-remembering-them.html)
7. [Configuring Dependabot version updates - GitHub Docs](https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/configuring-dependabot-version-updates)
8. [Managing security and analysis settings for your repository - GitHub Docs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-security-and-analysis-settings-for-your-repository)
9. [Dependabot alerts will pause on inactive repositories](https://blog.github.com/changelog/2026-11-10-dependabot-alerts-will-pause-on-inactive-repositories/)
10. [Disabling and enabling a workflow - GitHub Docs](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/disable-and-enable-workflows)
11. [Events that trigger workflows - GitHub Docs](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)
12. [GitHub How to make a fork of public repository private?](https://codemia.io/knowledge-hub/path/github_how_to_make_a_fork_of_public_repository_private)
13. [about permissions and visibility of forks](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/about-permissions-and-visibility-of-forks)
14. [GPLv3 - Last call draft — GPLv3](https://gplv3.fsf.org/draft)
15. [GNU General Public License v3.0](https://choosealicense.com/licenses/gpl-3.0/)
16. [GNU GENERAL PUBLIC LICENSE Version 3, 29 June 2007](https://www.gnu.org/licenses/gpl-3.0.txt)
17. [GPL v3](https://www.gnu.de/documents/gplv3.en.html)
18. [GNU General Public License, version 3 (GPLv3)](https://manuals.plus/m/da24dbed99b417e28755a725968f55ecabfd649274025cddd9f4001e2d66ffc2.pdf)
19. [Apache License, Version 2.0](https://www.apache.org/licenses/LICENSE-2.0)
20. [GPLv3 GNU General Public License (Version 3)](https://support.usr.com/support/3510/licenses/GPLv3.htm)
21. [DEP-3: Patch Tagging Guidelines](https://dep-team.pages.debian.net/deps/dep3/)
22. [How to work with Debian patches - Ubuntu project documentation](https://documentation.ubuntu.com/project/contributors/patching/work-with-debian-patches/)
23. [Fedora Packaging Guidelines :: Fedora Docs](https://docs.fedoraproject.org/en-US/packaging-guidelines/)
24. [Everything you ever wanted to know about Linux -stable releases — The Linux Kernel documentation](https://www.kernel.org/doc/html/v4.15/process/stable-kernel-rules.html)
25. [Documentation/process/stable-kernel-rules.rst - linux - Git at Google](https://gbmc.googlesource.com/linux/+/refs/heads/dev-6.5/Documentation/process/stable-kernel-rules.rst)
26. [Everything you ever wanted to know about Linux -stable releases — The Linux Kernel documentation](https://docs.kernel.org/6.8/process/stable-kernel-rules.html)
27. [Code provenance — QEMU 11.2.50 documentation](https://qemu.readthedocs.io/en/master/devel/code-provenance.html)
28. <https://www.cs.cmu.edu/~ckaestne/pdf/icse20-forks.pdf>
29. [Dependency graph and Dependabot alerts no longer enabled by default since 2025/06/17 · Issue #46501 · github/docs · GitHub](https://github.com/github/docs/issues/46501)
30. [docs/content/pull-requests/collaborating-with-pull-requests/working-with-forks/what-happens-to-forks-when-a-repository-is-deleted-or-changes-visibility.md at main · github/docs · GitHub](https://github.com/github/docs/blob/main/content/pull-requests/collaborating-with-pull-requests/working-with-forks/what-happens-to-forks-when-a-repository-is-deleted-or-changes-visibility.md)
31. [Re: Dual-Licensing Linux Kernel with GPL V2 and GPL V3](https://lkml.iu.edu/hypermail/linux/kernel/0706.1/3275.html)
32. [Reusing Conflict Resolutions with rerere](https://www.git-automation.com/conflict-resolution-safe-merge-operations/rerere-conflict-automation/)
33. [Git-rerere (1) Linux Manual Page - SysTutorials](https://www.systutorials.com/linux-manual-page-1-git-rerere/)
34. [Git - Rerere](https://git-scm.com/book/en/v2/Git-Tools-Rerere)
35. [QEMU Now Allowing AI Contributions, Restricting Scope Of Security Disclosures - Phoronix](https://www.phoronix.com/news/QEMU-AI-Changes)
36. [docs: define policy forbidding use of AI code generators · qemu/qemu@3d40db0 · GitHub](https://github.com/qemu/qemu/commit/3d40db0efc22520fa6c399cf73960dced423b048)
37. [The Assisted-by trailer in GCC, the Linux kernel and QEMU](https://www.kbwen.com/assisted-by-trailer-gcc-kernel-qemu/)
38. [How Has Forking Changed in the Last 20 Years? A Study of Hard Forks on GitHub](https://par.nsf.gov/biblio/10180334-how-has-forking-changed-last-years-study-hard-forks-github)
39. [Refresh of the Patch Tagging Guidelines](https://lists.debian.org/debian-devel/2026/01/msg00105.html)
40. [6\. Best Packaging Practices](https://www.debian.org/doc/manuals/developers-reference/best-pkging-practices.en.html)
41. [Apache License Version 2.0, January 2004](https://www.apache.org/licenses/LICENSE-2.0.txt)
42. [AI Coding Assistants — The Linux Kernel documentation](https://kernel.org/doc/html/next/process/coding-assistants.html)
43. [Linux Kernel Drops Its Assisted-by AI Tag After Only 10% of 7.3 Commits Used It · AI Bacon](https://aibacon.net/posts/linux-kernel-drops-assisted-by-ai-tag-1884-of-18533-commits-7-3-docs-7-4-merged-agents-md-symlink.html)
44. [Git](https://git-scm.com/)
45. [Git - Install for Windows](https://git-scm.com/install/windows)
46. [Releases · cli/cli · GitHub](https://github.com/cli/cli/releases)
47. [Release Stacked Git 2.7.1 · stacked-git/stgit · GitHub](https://github.com/stacked-git/stgit/releases/tag/v2.7.1)
48. [Release v0.11.1 · arxanas/git-branchless · GitHub](https://github.com/arxanas/git-branchless/releases/tag/v0.11.1)
49. [TopGit](https://mackyle.github.io/topgit/changelog.html)
50. [SUSE Package Hub - quilt](https://packagehub.suse.com/packages/quilt/)
51. [git-buildpackage - Debian Package Tracker](https://tracker.debian.org/pkg/git-buildpackage)
52. [Highlights from Git 2.54 - The GitHub Blog](https://blog.github.com/open-source/git/highlights-from-git-2-54/)
53. [maintainer-docs/modules/ROOT/pages/Staying\_Close\_to\_Upstream\_Projects.adoc at main - packaging/maintainer-docs - Fedora Forge](https://forge.fedoraproject.org/packaging/maintainer-docs/src/branch/main/modules/ROOT/pages/Staying_Close_to_Upstream_Projects.adoc)
54. [Quilt (software)](<https://en.wikipedia.org/wiki/Quilt_(software)>)
55. [Stacked Git – Stacked Git](https://stacked-git.github.io/)
56. [git-buildpackage(1) — git-buildpackage — Debian stretch — Debian Manpages](https://manpages.debian.org/stretch/git-buildpackage/git-buildpackage.1.en.html)
57. [Patch status :: Fedora Docs](https://docs.fedoraproject.org/my/packaging-guidelines/PatchUpstreamStatus/)
58. [git-rerere(1) - Linux manual page](https://www.man7.org/linux/man-pages/man1/git-rerere.1.html)
59. [Training git rerere](https://sim642.eu/blog/2021/10/16/training-git-rerere/)
60. [Linux Kernel Quits Making Devs Admit AI Use. Linus Explains](https://linuxstans.com/linus-torvalds-rejects-no-ai-rules-as-the-linux-kernel-drops-its-assisted-by-tag/)
61. [git-branchless: a branchless workflow for Git](https://hysenlabs.com/projects/arxanas-git-branchless)
62. [Why Git Skipped to 2.98: Preparing Repos and CI/CD for Git 3.0 - Ajit Singh](https://singhajit.com/why-git-skipped-to-2-98/)
63. [Linux Kernel Drops Mandatory AI Disclosure Tag as Torvalds Defends AI Use](https://xenospectrum.com/en/linux-kernel-ai-attribution-tag-removal/)
64. [Git end-of-life (EOL) dates and versions](https://www.ereznet.co.il/en/reference/eol/git)
65. [Git](https://endoflife.date/git)
66. [The Linux Kernel's AI Moment: Official Guidelines for Code Assistants](https://www.tobias-weiss.org/content/ai/linux-kernel-ai-coding-guidelines/)
