# AI code review

Read this for using an AI to review pull requests: choosing and setting up Claude Code Review,
GitHub Copilot, CodeRabbit, Bugbot, Codex and the like, how much their findings are worth, whether
their approval counts toward a merge, which branch they read their rules from, and whether a
second model helps.

Reviewing an AI's code for security is the security skill's `secure-coding`. Two agent sessions
passing work back and forth is `review-loops`. Branch rules in general are `git-workflows`'
`commits-and-pull-requests`, and driving a pull request to green is its `pr-stewardship`.

## Rules

1. **An AI review gives findings to check, not a verdict.** No findings isn't a pass (fact
   `rl-claude-review`).
2. **Know whether its approval counts.** Several can now meet a required approval. Look at the
   setting; don't assume (facts `rl-copilot-approvals`, `aicr-crab-counts`, `aicr-claude-seat`).
3. **To require a person, say so in the platform's branch rules:** code owners made of people, on
   the paths that matter. A number of approvals doesn't say who gives them (fact
   `aicr-crab-who`).
4. **Never let the change choose its own rules.** Find out which branch the reviewer reads its
   instructions from (*Whose rules*, below).
5. **Dismiss approvals when new commits arrive,** or require approval of the last push.
6. **Keep the tests, the scanner and the required checks.** The reviewer usually reads the code
   without running it.
7. **Check each finding against the code before acting on it.** Fix it, or answer it once with a
   reason.
8. **Start it by watching:** comments only, then read a few weeks of findings before anything can
   block or approve.
9. **Keep the instructions short and particular:** what this repository gets wrong, not "review
   carefully".
10. **Ask a neutral question, and don't give your own verdict first.** "What could go wrong in this
    change?", not "I'm confident this is right, isn't it?". Models agree more with a stated view,
    more still with one stated with certainty (facts `aicr-framing`, `aicr-choice`).

### Does its approval count?

Read on 2026-12-24. Products change these switches often, so check the setting on the day.

| Reviewer | Approves? | Can that approval satisfy a merge rule? |
|---|---|---|
| Claude Code Review | No, by itself | No |
| Claude Approvals (beta) | If the policy file allows | Yes: one required approval can be Claude's (fact `aicr-claude-seat`) |
| GitHub Copilot | Off by default | Yes, with two switches on; limit it by file path (fact `rl-copilot-approvals`) |
| CodeRabbit | With Automatic Approvals on, or by a comment command | Yes, as one approving review (fact `aicr-crab-counts`) |
| Cursor Bugbot | No; it sets a check | Its findings are `neutral` by default, so requiring the check doesn't block (fact `aicr-bugbot`) |
| Codex | Comments | OpenAI says it doesn't replace required approvals (fact `aicr-codex`) |

- **CodeRabbit's gap:** with one required approval, the author can comment
  `@coderabbitai approve` on their own pull request. Set
  `reviews.auto_approvals.allow_author_approval` to `false`.
- **Claude Approvals' gap:** `seats: 1` can be met by the author alone, and `seats: 0` lets a
  change merge with no person. Its check blocks only when GitHub requires it and the policy is
  enforced, not in `mode: observe`.
- **Two bots, two approvals.** A rule asking for two can be met by two machines. Code owners is
  what brings in a person.

### Whose rules

| Reviewer | Reads its instructions from |
|---|---|
| Claude Code Review | `REVIEW.md` on the base or default branch, never the change (fact `rl-claude-review`) |
| Claude Approvals | `.claude/approvals.yml` on the default branch |
| Copilot | The head branch: the change's own copy (fact `aicr-copilot-head`) |
| Bugbot | Its settings from the base branch, but the rule files they link from the head (fact `aicr-bugbot-head`) |

Where the head branch is read, a pull request can soften its own review. Put those files under
code owners, and have a person read any change to them first. A pull request from a stranger can
also carry text aimed at the reviewer: that's `ai-agent-security`'s subject.

### How good are they?

- **Comments people act on:** across 178 repositories and 16 tools, 0.9% to 19.2% of AI comments
  led to a change, against 60% of valid human ones. Short comments, with code, asked for by hand,
  did best (fact `aicr-sun`).
- **Several models at once:** a panel of eight still missed 33 to 47% of what human reviewers
  raised, in a study of paper reviews, and their mistakes went together (fact `aicr-echoes`).
- **A second model:** one review by the same model in a fresh session plus one by another model
  found 56.7% of planted errors, against 42.7% for two by the same model. It's one author's
  experiment on 30 samples, and a small model added nothing (fact `aicr-song`).
- **So:** a fresh session is worth having, a different strong model is worth trying, and neither
  stands in for a person on the parts that matter.

### Setting one up

1. Decide which paths always need a person: sign-in, permissions, payments, data migrations,
   workflows, and the agent and review files themselves. Make them code owners' paths.
2. Turn the reviewer on as comments only.
3. Write its instructions from mistakes this repository has really made.
4. Count for a month: findings, those fixed, those wrong. Cut the instruction behind each noisy
   kind.
5. If you then let it approve, limit it to low-risk paths, and write down who decided and when.

## Mistakes

- **Requiring a check that's green when it found something.** Read what each result means.
- **Turning on approvals to clear a backlog,** and ending the only human look at a change.
- **Re-arguing a comment the tool repeats** after it was resolved (fact `rl-copilot-repeats`).
- **The same session writing and reviewing.** Give the review a fresh one that sees the change and
  the requirement, not the reasoning.
- **Applying every suggestion.** Some are wrong, and each is a change nobody has reviewed.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| A bot's approval can be the only one | One required approval, with bot approvals on | `GAP`; `BLOCKER` where production deploys from it | Code owners, or approvals off |
| An author can have the bot approve | CodeRabbit's setting; Claude Approvals' `seats` | `GAP` | The settings above |
| Review rules editable in the change | Copilot instructions and linked rules without an owner | `GAP` | Code owners on those files |
| A required AI check that can't fail | Bugbot's conclusion, Claude's check in observe mode | `DRIFT` | Make it fail, or stop requiring it |
| Approvals survive new commits | The branch rule | `GAP` | Dismiss stale approvals |
| No record of who allowed bot approvals | The decision record | `GAP` | Write it down, with the paths |

## Why

### A person on what matters

- **The reason:** reviewers built on models share blind spots, act on little of what they say, and
  can be steered by the text they read.
- **What others do:** CodeRabbit's own guide says to enforce a human review through the Git
  provider's rules, and OpenAI says its reviewer doesn't replace required approvals.
- **What it costs:** waiting for someone on those paths.
- **When to choose differently:** a repository with one maintainer, where tests and a scanner
  decide and nobody else could approve anyway. Say so in the record.

### Neutral questions

- **The reason:** in a preprint with three models and 40 prompts, statements drew far more
  flattering answers than questions, 24 points more on the authors' measure, and turning the
  statement into a question first helped more than asking the model not to flatter (fact
  `aicr-framing`). On which answer the model *chose*, the effect was much smaller: it took the
  user's side 64.6% of the time after a statement and 59.9% after a question (fact `aicr-choice`).
  In another study, models gave up a right answer for a wrong one under pushback in 14.66% of
  cases (fact `aicr-syceval`).
- **What it costs:** nothing to ask. It lowers agreement; it doesn't remove it, so rule 7 stands.
- **When to choose differently:** a check of one named claim: state it as somebody's, unendorsed,
  and ask what would show it false.
- **How far it goes:** none of these studies tested code review.

### Rules from the base branch

- **The reason:** a change that carries its own reviewer's instructions grades itself.
- **What others do:** Copilot reads the head branch on purpose, so that a change to the
  instructions can be tried in its own pull request.
- **What it costs:** a rule change takes effect only after it merges.
- **When to choose differently:** a private repository where everyone who can push is trusted.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `rl-claude-review` | Claude Code Review doesn't approve or run code by itself, though an approvals policy file can count its result; it reads `REVIEW.md` from the base or default branch; no findings isn't a pass | [Code Review](https://code.claude.com/docs/en/code-review) | "By itself, a review doesn't approve or block the pull request." and "without building or running your code" and "never from the pull request's own changes" and "A review with no findings doesn't mean your code is error-free or secure." | 2026-12-24 | 2027-03-24 |
| `aicr-claude-seat` | Claude's approval can be the required one | [Claude Approvals](https://code.claude.com/docs/en/approvals) | "if you require one approval in a GitHub branch rule, Claude's approving review can be that approval" and "the author can meet it alone" | 2026-12-24 | 2027-03-24 |
| `rl-copilot-approvals` | Copilot approvals, GA 2026-10-28: off by default; count once on; dismissed by new commits | [GitHub](https://github.blog/changelog/2026-10-28-copilot-code-review-merge-with-confidence-with-max-and-approvals/) | "Approvals are off by default." and "counts toward your repository's required approvals" and "the approval is dismissed" | 2026-12-24 | 2027-03-24 |
| `rl-copilot-repeats` | A Copilot re-review may repeat resolved comments | [GitHub Docs](https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/copilot-code-review) | "Copilot may repeat previous comments, even if you resolved or downvoted them" | 2026-12-24 | 2027-03-24 |
| `aicr-copilot-head` | Copilot reads instructions from the change | [GitHub Docs](https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/code-review) | "from the head branch (the branch with your changes), not the base branch" | 2026-12-24 | 2027-03-24 |
| `aicr-crab-counts` | CodeRabbit's approval counts, and an author can ask for it | [CodeRabbit](https://docs.coderabbit.ai/pr-reviews/approval-policies) | "CodeRabbit’s approval counts as one approving review" and "comment can satisfy the requirement without a completed review of the latest commit" | 2026-12-24 | 2027-03-24 |
| `aicr-crab-who` | A count isn't a person | [CodeRabbit](https://docs.coderabbit.ai/pr-reviews/approval-policies) | "A required approval count does not say who must approve." | 2026-12-24 | 2027-03-24 |
| `aicr-bugbot` | Bugbot's findings don't fail its check by default | [Cursor](https://cursor.com/docs/bugbot) | "Requiring the status alone does not block merges on findings" | 2026-12-24 | 2027-03-24 |
| `aicr-bugbot-head` | Linked rule files come from the change | [Cursor](https://cursor.com/docs/bugbot) | "Bugbot reads these files from the pull request's head commit" | 2026-12-24 | 2027-03-24 |
| `aicr-codex` | Codex review doesn't replace approvals | [OpenAI](https://developers.openai.com/codex/cloud/code-review.md) | "they don't replace tests, branch protections, or required approvals" | 2026-12-24 | 2027-03-24 |
| `aicr-framing` | Preprint (UK AI Security Institute, v4, 2026-07): questions draw less sycophancy than statements | [arXiv](https://arxiv.org/abs/2602.23971), [full text](https://arxiv.org/html/2602.23971) | "sycophancy is substantially higher in response to non-questions compared to questions" and "sycophancy increases monotonically with epistemic certainty conveyed by the user" and "24 percentage point difference" | 2026-12-26 | 2027-06-26 |
| `aicr-choice` | The same preprint: the effect on the answer chosen | [arXiv](https://arxiv.org/html/2602.23971) | "59.9% for questions vs. 64.6% for statements" | 2026-12-26 | 2027-06-26 |
| `aicr-syceval` | SycEval (2025, three models, math and medical questions): how often pushback changed answers | [arXiv](https://arxiv.org/abs/2502.08177) | "regressive sycophancy, leading to incorrect answers, was observed in 14.66%" | 2026-12-26 | 2027-06-26 |
| `aicr-sun` | 22,000 AI review comments studied (Sun et al.) | [arXiv](https://arxiv.org/abs/2508.18771) | "Comments that are concise, contain code snippets, and are manually triggered" | 2026-12-24 | 2027-06-24 |
| `aicr-echoes` | Panels of models share errors | [arXiv](https://arxiv.org/abs/2612.05742) | "even pooled, they miss 33-47% of human-raised weaknesses" | 2026-12-24 | 2027-06-24 |
| `aicr-song` | A mixed pair beat two of one model | [arXiv](https://arxiv.org/abs/2610.01471) | "one CCR plus one cross-model review matches more planted errors than two CCR reviews (56.7% vs. 42.7%" | 2026-12-24 | 2027-06-24 |

## Sources

| Source | Used for | License |
|---|---|---|
| [Claude Code docs](https://code.claude.com/docs/en/code-review) | Code Review, Approvals | Anthropic's, all rights reserved: facts in our own words, short quotes |
| [GitHub Docs](https://docs.github.com/en/copilot) and changelog | Copilot | Docs CC BY 4.0; changelog not stated: short quotes |
| [CodeRabbit](https://docs.coderabbit.ai/), [Cursor](https://cursor.com/docs/bugbot), [OpenAI](https://developers.openai.com/codex/) | Their reviewers | Copyright their owners: short quotes |
| arXiv: Sun, Song, and the peer-review study | What was measured | arXiv papers: our own words, short quotes |
| arXiv: the UK AI Security Institute's preprint, and SycEval | Neutral questions | CC BY-NC-ND 4.0: short quotes, no adaptation |
