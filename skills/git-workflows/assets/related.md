# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

A name in brackets is the skill that holds it. If you don't have that skill, say so and go on.

- `commits-and-pull-requests` **With:** `branches-and-merging`: pull requests, and what merging
  makes of their commits; `pr-stewardship`: answering review and keeping a pull request ready;
  `releases-and-versions`: commit messages that become changelog and version. **See:**
  `ai-code-review` (agent-engineering), `commit-signing`, `git-hooks`, `leaked-data`,
  `rebasing-and-recovery`, `repo-structure` (architecture).
- `commit-signing` **See:** `commits-and-pull-requests`, `leaked-data`, `releases-and-versions`.
- `branches-and-merging` **With:** `ci-workflows`: required checks on a protected branch;
  `commits-and-pull-requests`: pull requests, and what merging makes of their commits;
  `rebasing-and-recovery`: merge or rebase, and clearing the conflicts. **See:** `keeping-a-fork`,
  `pr-stewardship`, `releases-and-versions`.
- `rebasing-and-recovery` **With:** `branches-and-merging`: merge or rebase, and clearing the
  conflicts; `leaked-data`: rewriting history and what it does to others' clones. **See:**
  `commits-and-pull-requests`. **Leads to:** `keeping-a-fork`.
- `keeping-a-fork` **First:** `rebasing-and-recovery`: rebasing, conflicts and recovering a lost
  commit. **See:** `branches-and-merging`, `releases-and-versions`, `software-licenses` (security),
  `versioning-and-releases`.
- `ci-workflows` **With:** `branches-and-merging`: required checks on a protected branch;
  `git-hooks`: one check run on the laptop and again as the gate; `test-gates` (testing): a CI gate
  that can really go red. **See:** `docker-containers` (operations), `releases-and-versions`,
  `testing-patterns` (testing). **Leads to:** `action-pinning`, `actions-security`, `ci-cd`,
  `ci-speed`, `pr-stewardship`.
- `ci-speed` **First:** `ci-workflows`: jobs, triggers and required checks before trimming them.
  **With:** `flaky-tests` (testing): timing tests and timeouts that come and go. **See:**
  `benchmarking` (performance), `caching` (performance), `ci-cd`, `performance-and-concurrency`
  (performance), `pr-stewardship`, `test-gates` (testing), `test-strategy` (testing),
  `testing-patterns` (testing).
- `actions-security` **First:** `ci-workflows`: triggers, jobs and required checks, before locking
  them down. **With:** `action-pinning`: keeping other people's code from taking over a workflow;
  `ci-cd`: tokens and permissions of the job that deploys. **See:** `ai-agent-security`
  (agent-engineering), `coding-agent-hardening` (agent-engineering), `leaked-data`,
  `supply-chain-security` (security).
- `action-pinning` **First:** `ci-workflows`: how workflow files, triggers and jobs are written.
  **With:** `actions-security`: keeping other people's code from taking over a workflow. **See:**
  `ci-cd`, `infrastructure-as-code` (operations), `supply-chain-security` (security).
- `git-hooks` **With:** `ci-workflows`: one check run on the laptop and again as the gate. **See:**
  `commits-and-pull-requests`.
- `releases-and-versions` **With:** `ci-cd`: the tag and artifact that a deploy ships;
  `commits-and-pull-requests`: commit messages that become changelog and version; `python-packaging`
  (coding): version numbers and tags for a published package. **See:** `branches-and-merging`,
  `careful-rollout`, `ci-workflows`, `commit-signing`, `keeping-a-fork`, `pr-stewardship`,
  `release-notes` (user-experience), `windows-app-shipping` (coding). **Leads to:**
  `versioning-and-releases`.
- `leaked-data` **With:** `gitignore`: a secret file that Git already tracks;
  `rebasing-and-recovery`: rewriting history and what it does to others' clones. **See:**
  `actions-security`, `ai-agent-security` (agent-engineering), `commit-signing`,
  `commits-and-pull-requests`, `people-leaving` (operations), `privacy-and-compliance` (security),
  `supply-chain-security` (security).
- `gitignore` **With:** `leaked-data`: a secret file that Git already tracks. **See:**
  `repo-structure` (architecture).
- `pr-stewardship` **First:** `ci-workflows`: what each check, rerun and timeout really means.
  **With:** `ai-code-review` (agent-engineering): whether an AI's approval lets a pull request
  merge; `commits-and-pull-requests`: answering review and keeping a pull request ready. **See:**
  `branches-and-merging`, `ci-speed`, `releases-and-versions`, `review-loops` (agent-engineering).
- `issue-triage` **With:** `feedback-loop` (user-experience): user reports sorted, answered and
  confirmed fixed. **See:** `ai-agent-security` (agent-engineering), `crash-reporting`
  (user-experience).
- `ci-cd` **First:** `ci-workflows`: triggers, jobs and checks that a deploy builds on. **With:**
  `actions-security`: tokens and permissions of the job that deploys; `infrastructure-as-code`
  (operations): running plan and apply from CI without stored keys; `releases-and-versions`: the tag
  and artifact that a deploy ships. **See:** `action-pinning`, `careful-rollout`, `ci-speed`,
  `cloud` (operations), `docker-containers` (operations), `kubernetes` (operations),
  `versioning-and-releases`.
- `careful-rollout` **With:** `configuration` (coding): feature flags: reading, switching and
  removing them; `internal-tools-on-windows` (operations): updating an in-house tool and going back
  safely. **See:** `architecture-and-design` (architecture), `ci-cd`, `feedback-loop`
  (user-experience), `release-notes` (user-experience), `releases-and-versions`, `sql-craftsman`
  (data), `versioning-and-releases`, `windows-app-shipping` (coding).
- `versioning-and-releases` **First:** `releases-and-versions`: tags, version numbers and changelog
  entries. **See:** `careful-rollout`, `ci-cd`, `keeping-a-fork`, `release-notes` (user-experience).
