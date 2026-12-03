# Actions security

Read this for writing or reviewing a workflow's permissions and credentials, untrusted input in a
`run:` step, triggers that run with secrets such as `pull_request_target`, the cache and the job
that publishes, or linting and scanning workflows.

It covers what a workflow can be made to do by someone else. Pinning third-party actions, and
moving off Node 20 actions, are `action-pinning`. Triggers, timeouts and required checks are
`ci-workflows`; a secret that already reached a commit is `leaked-data`.

## Rules

1. **Every workflow narrows its token at the top,** with `permissions: contents: read`, and a
   job that needs more asks for it by name (fact `permissions`).
2. **Never put `${{ … }}` of untrusted text inside a `run:` script.** Pass it through an
   environment variable.
3. **Prefer `pull_request` to `pull_request_target`,** and never check out or run a pull
   request's code with secrets in reach.

### Permissions and credentials

- **One workflow without the `permissions:` block is a finding,** however many others have it.
- **Set the repository's default to read-only too,** under Settings, Actions, General, Workflow
  permissions, and leave "Allow GitHub Actions to create and approve pull requests" off (fact
  `workflow-permissions`). A workflow that forgets its block then gets read access, not write.
  A new repository in a personal account starts that way (fact `token-default`). Check an older
  one, and one an organization owns.
- **`persist-credentials: false` on checkout,** unless a later step in that job pushes. Otherwise
  the token stays in the checkout for every later step, including third-party ones (fact
  `persist-creds`).
- **The `id-token` permission goes on a job that only publishes,** with `cache-mode: none` and no
  build, test or install: any code in it can mint the publishing token (facts `tanstack`,
  `cache-mode`). Build elsewhere and pass the files on as an artifact.
- **Secrets come only through `secrets.*`, into the steps that need them.** Never echo a secret,
  never write one to a file you upload, and never put one in a command's arguments, where
  process listings and logs can show it.

### Untrusted input

Pull request titles, branch names (`github.head_ref` among them), issue and comment bodies, and
commit messages are all written by whoever opened them. The shell runs whatever such text
contains, so pass it through an environment variable (fact `injection`):

```yaml
      - name: Greet the pull request
        env:
          TITLE: ${{ github.event.pull_request.title }}
        run: printf 'Checking %s\n' "$TITLE"
```

### Triggers that run with secrets

- **`pull_request_target` runs in the base repository's context, with its secrets,** for pull
  requests from forks. Since 8 December 2025 it always runs the default branch's copy of the
  workflow (fact `prt-branch`). `actions/checkout` v7 refuses the common unsafe checkouts in it,
  and `allow-unsafe-pr-checkout` opts out (fact `checkout-v7`). Since 2 December 2026, public
  repositories that set no event policy of their own have it disabled by default (fact
  `prt-default`).
- **So prefer `pull_request`,** which runs a fork's code without your secrets. Where you need
  `pull_request_target`, such as for labeling or commenting, never check out or run the pull
  request's code in it.
- **`workflow_run` carries the same risk** when it acts on the output of a pull request's run.
  Treat what that run produced as untrusted input.
- **Leave their cache read-only,** as it has been since 26 June 2026 (fact `cache-readonly`).
  `cache-mode: write` there lets the run poison what a release restores (fact `cache-mode`).
- **On a public repository, require approval for all external contributors** before their pull
  requests' workflows run. The default asks only first-time contributors, and one merged
  change, however small, ends that (fact `fork-approval`).

### Linting and scanning workflows

- **actionlint** checks syntax, expressions and job wiring, and with ShellCheck on the path, the
  scripts in `run:` steps (fact `actionlint`). It catches things like an unquoted `: ` in a step
  name, which makes the file invalid YAML.
- **zizmor** looks for security problems: dangerous triggers, template injection, credentials
  left in a checkout (its `artipacked` audit, fact `zizmor-artipacked`), and over-broad
  permissions (fact `zizmor`). Its injection audit follows more contexts than a search for
  `${{ github.event` can. How to read its Dependabot cooldown finding is in `action-pinning`.
- **Run both in CI, with the tools pinned by version.** Both run offline. Neither can tell you
  the workflow ran, only that it could.
- **CodeQL's default setup** is available on every public repository, under Settings, Advanced
  Security (fact `codeql-default`). It adds a check to each pull request, and a release job that
  waits on every check then waits on it too.

### Moving off `pull_request_target`

1. Move what the workflow does to `pull_request`, which has no secrets for forks.
2. Where it must stay, because it labels or comments, make sure it never checks out or runs the
   pull request's code.
3. On a public repository, set an explicit event policy: since 2 December 2026, without one it
   doesn't run (fact `prt-default`).

## Mistakes

- **`${{ github.event.pull_request.title }}` inside `run:`**, which is shell injection (fact
  `injection`).
- **Checking out the pull request's head in `pull_request_target`** to build or test it. Fork
  code then runs with your secrets.
- **Testing in the job that holds the `id-token` permission,** as TanStack's release did (fact
  `tanstack`).

## Audit

Severity uses the standard's status words, defined in this skill's `SKILL.md`. The checks of
the trigger policy and the token's default need admin access to the settings, or they're
`UNVERIFIABLE-HERE`.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Every workflow narrows its token at the top | `grep -L '^permissions:' .github/workflows/*.y*ml`, then read each top-level block for `write-all` or a write grant | `GAP` per workflow | `contents: read` at the top, and any wider grant on the job that needs it (fact `permissions`) |
| `pull_request_target` or `workflow_run` runs a pull request's code | Read those workflows' checkout and `run:` steps | `BLOCKER` | Move it to `pull_request`, which runs a fork's code without your secrets |
| `pull_request_target` on a public repository with no event policy | Read the workflows, and the repository's Actions policy | `GAP`: it hasn't run since 2 December 2026 (fact `prt-default`) | Move it, or set a policy |
| Untrusted text inside a `run:` script | `grep -nE -e '[$][{][{] *github[.]event' -e '[$][{][{] *github[.]head_ref' .github/workflows/*.y*ml`, then zizmor, whose injection audit follows more contexts | `BLOCKER` where the value is user-written | An environment variable (fact `injection`) |
| A checkout keeps its credentials, and no later step in the job pushes | `grep -n -A4 'actions/checkout' .github/workflows/*.y*ml` for `persist-credentials: false`, or zizmor's `artipacked` audit | `GAP` per checkout | `persist-credentials: false` (facts `persist-creds`, `zizmor-artipacked`) |
| A job with the `id-token` permission does more than publish | Read its steps | `GAP` | A job of its own (fact `tanstack`) |
| `cache-mode: write` on an untrusted trigger | `grep -n 'cache-mode' .github/workflows/*.y*ml` | `BLOCKER` | Remove it (fact `cache-mode`) |
| Workflows aren't linted and scanned in CI | A job running actionlint and zizmor, each pinned by version | `GAP` | Add both, pinned (facts `actionlint`, `zizmor`) |
| The token's default is read and write | Settings, Actions, General, Workflow permissions | `GAP`, whatever the workflows declare: one that forgets its block gets write access | The read-only setting (fact `workflow-permissions`) |

## Why

### Narrowing the token

**The advice.** `permissions: contents: read` at the top of every workflow, wider grants only on
the job that needs them, and a read-only default for the repository.

**Why.** A token that can only read can't be used to write, whatever a compromised step tries.
The repository's default catches the workflow that forgets its block.

**What it costs.** A job that needs to write must say so, and one that forgets fails with a
permissions error the first time it runs.

### Dropping the checkout's credentials

**Why.** A token left in the checkout reaches every later step, third-party actions too, and a
step that uploads the workspace can publish it (fact `zizmor-artipacked`). **Cost:** a job that
pushes keeps them, or sets them back for that step.

### Publishing in a job of its own

**Why.** Trusted publishing proves which workflow published, not that the publish was meant
(fact `tanstack`). **Cost:** one more job.

### Linting and scanning in CI

**Why.** A workflow that isn't valid never runs its jobs, and actionlint says so before the
push. A scan in CI catches an injection or a widened permission in review, not after a release.
**Cost:** a few seconds a run, and a pinned version to keep current.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `permissions` | `permissions:` narrows the job's `GITHUB_TOKEN` | [Workflow syntax](https://docs.github.com/en/actions/using-workflows/workflow-syntax-for-github-actions) | "modify the default permissions granted to the GITHUB_TOKEN" | 2026-09-30 | 2027-03-31 |
| `injection` | Untrusted input reaches an inline script through an environment variable, not `${{ }}` | [Security hardening](https://docs.github.com/en/actions/security-guides/security-hardening-for-github-actions) | "Use an intermediate environment variable" | 2026-09-30 | 2027-03-31 |
| `checkout-v7` | `actions/checkout` v7 refuses common pwn-request checkouts; SHA, minor and patch pins got no backport; `allow-unsafe-pr-checkout` opts out | [Changelog, 2026-06-18](https://github.blog/changelog/2026-06-18-safer-pull_request_target-defaults-for-github-actions-checkout/) | "refuses common pwn request patterns by default" | 2026-09-30 | 2026-12-31 |
| `persist-creds` | `actions/checkout` leaves the token in the git config unless `persist-credentials: false` | [checkout README](https://raw.githubusercontent.com/actions/checkout/main/README.md) | "configure the token or SSH key with the local git config" and "Default: true" | 2026-09-30 | 2026-12-31 |
| `prt-branch` | From 2025-12-08, `pull_request_target` takes its workflow file and checkout commit from the default branch | [Changelog, 2025-11-07](https://github.blog/changelog/2025-11-07-actions-pull_request_target-and-environment-branch-protections-changes/) | "always be taken from the repository’s default branch" | 2026-09-30 | 2027-03-31 |
| `prt-default` | A default rule blocks `pull_request_target` on public repositories with no event policy, enforced from 2026-12-02 (moved from 2026-11-02 by an editor's note of 2026-10-21) | [Changelog, 2026-09-17](https://github.blog/changelog/2026-09-17-workflow-execution-protections-in-github-actions-generally-available/) | "On December 2nd, 2026, we'll automatically enforce the default rule" | 2026-12-03 | 2027-06-03 |
| `workflow-permissions` | Settings, Actions, General, Workflow permissions sets the token's default, read and write or read-only, and whether it can create and approve pull requests | [Actions settings](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository) | "read access for the contents and packages permissions (the restricted setting)" and "Allow GitHub Actions to create and approve pull requests" | 2026-10-05 | 2027-04-05 |
| `token-default` | A new personal repository's token starts read-only, unable to create or approve pull requests | [Actions settings](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository) | "in your personal account, GITHUB_TOKEN only has read access" and "not allowed to create or approve pull requests" | 2026-10-05 | 2027-04-05 |
| `fork-approval` | Public repositories hold a first-time contributor's workflows for approval; one merged change ends that, and a stricter setting covers every external contributor | [Actions settings](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository) | "all first-time contributors require approval" and "any commit or pull request merged into the repository will not require approval" and "Require approval for all external contributors" | 2026-10-05 | 2027-04-05 |
| `cache-readonly` | Untrusted triggers get a read-only cache from 2026-06-26 | [Changelog](https://github.blog/changelog/2026-06-26-read-only-actions-cache-for-untrusted-triggers/) | "read-only cache tokens to the default branch" | 2026-11-30 | 2027-05-30 |
| `cache-mode` | `cache-mode` is `read`, `write`, `write-only` or `none`; a declared one overrides that default | [Changelog](https://github.blog/changelog/2026-09-10-control-github-actions-cache-access-with-cache-mode/) | "none prevents all cache access" | 2026-11-30 | 2027-05-30 |
| `tanstack` | On 2026-05-11 a poisoned cache let TanStack's release job publish 84 malicious versions with its own token | [Postmortem](https://tanstack.com/blog/npm-supply-chain-compromise-postmortem) | "any code path in the workflow can mint a publish-capable token" | 2026-11-30 | 2027-05-30 |
| `actionlint` | actionlint's newest tag is v1.7.12 | `git ls-remote --tags https://github.com/rhysd/actionlint` | `refs/tags/v1.7.12` | 2026-09-30 | 2026-12-31 |
| `zizmor` | zizmor 1.30.1, released 2026-09-09, MIT: static security analysis for workflows | [PyPI](https://pypi.org/project/zizmor/) | version 1.30.1, uploaded 2026-09-09 | 2026-09-30 | 2026-12-31 |
| `zizmor-artipacked` | zizmor's `artipacked` audit flags a checkout that keeps its credential on disk, at lower severity from checkout v6, which keeps it under `$RUNNER_TEMP` | [zizmor audits](https://docs.zizmor.sh/audits/) | "Detects local filesystem git credential storage on GitHub Actions" and "this audit produces lower-severity findings when v6.0.0 or higher of actions/checkout is used" | 2026-10-27 | 2027-04-27 |
| `codeql-default` | CodeQL's default setup is on every public repository, under Settings, Advanced Security | [Default setup](https://docs.github.com/en/code-security/code-scanning/enabling-code-scanning/configuring-default-setup-for-code-scanning) | "Public repositories on GitHub.com" and "click Advanced Security" | 2026-10-05 | 2027-04-05 |

## Sources

| Source | Used for | License |
|---|---|---|
| [GitHub Docs](https://docs.github.com/) (security hardening, workflow syntax, Actions settings, code scanning) | Permissions, injection, approval, scanning | CC BY 4.0: facts in our own words, with short quotes |
| [GitHub changelog](https://github.blog/changelog/) (2025-11-07, 2026-06-18, 2026-06-26, 2026-09-10, 2026-09-17) | Dated platform changes | © GitHub: short quotes only |
| [actions/checkout README](https://github.com/actions/checkout) | Credentials left in a checkout | MIT: facts with short quotes |
| [TanStack's postmortem](https://tanstack.com/blog/npm-supply-chain-compromise-postmortem) | The attack | Not stated: short quotes |
| [zizmor's audits](https://docs.zizmor.sh/audits/), its [PyPI page](https://pypi.org/project/zizmor/), and tags of [actionlint](https://github.com/rhysd/actionlint) | What zizmor flags, and tool versions | MIT: facts with short quotes, versions only |
