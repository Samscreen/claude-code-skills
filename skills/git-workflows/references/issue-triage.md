# Issue triage

Read this for keeping a project's issues under control when one or two people maintain it: the
weekly pass, reproducing a report, labels, duplicates, waiting for information, closing kindly,
stale bots, reports written by machines, and letting an AI suggest labels.

Report buttons, issue forms, severity and checking that a fix helped are the `user-experience`
skill's `feedback-loop`; crash files, its `crash-reporting`. The defenses for an agent that reads
issues are the `agent-engineering` skill's `ai-agent-security`.

## Rules

1. **Look at new issues once a week, at a set time,** and give each one an answer: a label and a
   sentence.
2. **Send security reports to a private channel first,** before triage makes them public (fact
   `triage-gh-private`).
3. **Reproduce a bug before you accept it,** on the newest release (fact `triage-k8s-repro`). If
   you can't, say what you tried and on which version.
4. **Ask once, for everything you need, and label it `needs-info`.** Close it when nobody answers
   by the date you gave, and say it can be reopened.
5. **Never close on age alone.** Close on a missing answer, a fix, a duplicate, or a decision
   not to do it, with that reason written down.
6. **Take off `needs-info` when the reporter answers.** From then on, the delay is yours.
7. **Close the duplicate, keep the better report,** and link the two (fact `triage-k8s-dup`).
8. **An AI may suggest a label; a person applies it.** In one test, half of what models
   called bugs weren't (fact `triage-ai-precision`).

### The weekly pass

For each new issue, oldest first, stop at the first line that fits:

1. **A vulnerability:** ask for a private report, and take any working exploit out of the issue.
2. **Several problems in one:** ask for one issue each, or split it yourself.
3. **Unreadable title:** rewrite it as what goes wrong and where, such as "Export stops at 1,000
   rows on 4.2.1".
4. **Already reported:** comment `Duplicate of #12` (fact `triage-gh-dup`), copy over anything
   new, and close it.
5. **A question:** answer it, close it, and fix the page that should have answered it.
6. **Can't follow it:** ask, and label it `needs-info`.
7. **You reproduced it:** label it `bug`, and write the steps and version in a comment.
8. **You believe it but can't reproduce it:** label it `cannot-reproduce` and leave it open. Mozilla
   does the same (fact `triage-moz-stalled`).
9. **A request:** label it `enhancement`, or say no now, with the reason.

Then open the `needs-info` list, and close what has run out of time.

### Labels

Six are enough: `bug`, `enhancement`, `question`, `needs-info`, `cannot-reproduce`, and `accepted`
for work you'll do. Duplicates and refusals are reasons for closing, not labels. Add an area
label once a search needs it. Severity belongs to `feedback-loop`.

### How long to wait

| Project | Waits for an answer |
|---|---|
| VS Code | 7 days, by bot (fact `triage-vsc-7`) |
| Mozilla | Two weeks at most (fact `triage-moz-needinfo`) |
| Kubernetes | 20 days (fact `triage-k8s-20`) |
| GNOME | 6 weeks (fact `triage-gnome-6`) |

We use 30 days, since reporters to a small project look in rarely. Any date works if the comment
states it. This workflow closes only issues that carry `needs-info`:

```yaml
name: needs-info
on:
  schedule:
    - cron: "17 6 * * 1"
  issue_comment:
    types: [created]
permissions: {}
jobs:
  answered:
    if: >-
      github.event_name == 'issue_comment' && !github.event.issue.pull_request &&
      github.event.comment.user.login == github.event.issue.user.login &&
      contains(github.event.issue.labels.*.name, 'needs-info')
    runs-on: ubuntu-latest
    timeout-minutes: 5
    permissions:
      issues: write
    steps:
      - run: gh issue edit "$ISSUE" --remove-label needs-info
        env:
          GH_TOKEN: ${{ github.token }}
          GH_REPO: ${{ github.repository }}
          ISSUE: ${{ github.event.issue.number }}
  unanswered:
    if: github.event_name == 'schedule'
    runs-on: ubuntu-latest
    timeout-minutes: 5
    permissions:
      issues: write
    steps:
      - uses: actions/stale@4391f3da665fdf50b6810c1a66712fb9ba21aa93 # v11.0.0
        with:
          only-issue-labels: needs-info
          days-before-issue-stale: 23
          days-before-issue-close: 7
          stale-issue-message: We still need the details asked for above. This closes in 7 days.
          close-issue-message: Closed without the details we asked for. Reply and we'll reopen it.
          days-before-pr-stale: -1
          days-before-pr-close: -1
```

Without the first job the bot closes issues whose reporter answered and whose maintainer was slow:
a comment restarts its clock and leaves your label on (fact `triage-stale-restart`). zizmor
flags any `issue_comment` trigger; this one runs none of the comment's text. Not run on a live
repository here: start with `debug-only: true`.

### What to write back

Save these as saved replies. Thank people, give the reason, and say what would change your mind;
GNOME asks for a reason every time (fact `triage-gnome-why`).

- **More information:** "Thanks for reporting this. I couldn't reproduce it on 4.2.1 on Windows
  11. Could you send the version from Help > About, the steps from opening the program, and the
  crash file? I'll close this on January 25 if I don't hear back, and reopen it when I do."
- **Duplicate:** "Thanks. This is the same fault as #12, so I'm closing this one and have copied
  your steps there. Follow #12 for the fix."
- **Not doing it:** "Thanks for explaining the case. I won't add this: it's a second file format to
  maintain, and export covers most of it. I'd look again if export can't do your job."
- **Fixed:** "Fixed in 4.2.2. Could you check it on your file and tell me either way?" VS Code's
  bot asks reporters the same (fact `triage-vsc-verify`).

At a small company the reporters are colleagues. File the issue for them while they show you the
fault, and tell them in person when it's fixed.

### Reports a machine wrote

Judge the report, not its author. curl publishes its numbers, and they changed:

- **Money drew noise.** Its confirmed rate fell under 5% in 2025, and it ended its bug bounty on
  2026-01-31 (fact `triage-curl-end`).
- **Then the reports got good.** By October 2026 the junk was "practically gone", and the load was
  many sound reports (fact `triage-curl-volume`). Lesser vulnerabilities now go to public issues
  (fact `triage-curl-public`).
- **What it asks for:** say when a tool found it (fact `triage-curl-reveal`), and explain it
  briefly in your own words (fact `triage-curl-voice`).

Those are security reports to a large project; no count for ordinary bugs was found. Ask two things
in the issue form: did a tool find this, and which steps did you run yourself? In a flood, limit who
can open issues for a day or a week (fact `triage-gh-limit`).

### An AI that sorts issues

- **Have it suggest:** a label, likely duplicates, missing details. In one preprint, models given
  no examples found over 92% of bugs, but only 50% to 58% of what they called bugs were (fact
  `triage-ai-precision`), and questions were often called bugs.
- **Measure it on yours.** Accuracy dropped by 12 to 16 points on a repository the classifier
  hadn't seen (fact `triage-ai-shift`). Label 50 old issues by hand and compare. VS Code applies a
  label only above a set confidence, and leaves the rest to people (fact `triage-vsc-conf`).
- **Never let it close, reply or run a report's steps by itself.** An issue is text from a
  stranger. A planted one made a coding agent leak private repositories, in a security vendor's
  own demonstration (fact `triage-injection`). Give it read access to one repository and no
  secrets; `ai-agent-security` holds the defenses.

## Mistakes

- **A stale bot over every issue.** It closes real bugs because you were busy.
- **"Works for me," then closed.** Give the version and steps you used.
- **Silence as a no.** A plain refusal takes a minute.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| No private route for vulnerabilities | `SECURITY.md`; the repository's security settings | `BLOCKER` | Private reporting on |
| An agent with secrets or write access reads issues | Workflows on `issues` or `issue_comment` | `BLOCKER` | Read-only; no secrets |
| Issues closed by age | A stale workflow with no `only-issue-labels` | `DRIFT` | Limit it to `needs-info` |
| `needs-info` left on after an answer | Last comment by the reporter | `DRIFT` | The job above |
| New issues with no answer | Open, no label, over two weeks old | `GAP` | The weekly pass |
| Closed with no reason | Recently closed issues | `GAP` | Saved replies |

## Why

### Closing on a missing answer, not on age

- **The reason:** a bug doesn't mend by waiting, but a report nobody can reproduce or ask about
  can't be worked on.
- **What others do:** both. Kubernetes marks any issue stale after 90 quiet days and later closes
  it (fact `triage-k8s-90`).
- **What studies show:** in 20 large projects fewer contributors were active after a stale bot came
  in (fact `triage-stale-study`), but that study covered pull requests, and what follows isn't
  always caused. A study of 765 projects' settings found bugs the issues most often exempted (fact
  `triage-stale-exempt`). We found none counting real bugs that stale bots closed.
- **The cost:** a longer open list. **Choose differently** when releases replace the product: ask
  for a retest on the new version, then close under rule 4.

### One pass a week

- **The reason:** a set hour is one you'll keep, and a quick first answer brings the details
  while the reporter remembers them. Our practice, not a measured one.
- **The cost:** a bad fault can wait six days. **Choose differently** in the days after a
  release, when you look daily.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `triage-moz-needinfo` | Two weeks for a question | [Mozilla](https://firefox-source-docs.mozilla.org/bug-mgmt/policies/triage-bugzilla.html) | "linger for more than two weeks" | 2026-12-26 | 2027-12-26 |
| `triage-moz-stalled` | `stalled`: nothing more to ask, kept open | [Mozilla](https://firefox-source-docs.mozilla.org/bug-mgmt/policies/triage-bugzilla.html) | "the bug should be kept open" | 2026-12-26 | 2027-12-26 |
| `triage-k8s-repro` | Reproduce first | [Guide](https://www.kubernetes.dev/docs/guide/issue-triage/) | "validate if the problem is a bug by trying to reproduce it" | 2026-12-26 | 2027-12-26 |
| `triage-k8s-dup` | Tell, link, close | [Guide](https://www.kubernetes.dev/docs/guide/issue-triage/) | "reference the original issue, and close the duplicate" | 2026-12-26 | 2027-12-26 |
| `triage-k8s-20` | 20 days | [Guide](https://www.kubernetes.dev/docs/guide/issue-triage/) | "if you do not get a response within 20 days" | 2026-12-26 | 2027-12-26 |
| `triage-k8s-90` | Stale by age, then closed | [Guide](https://www.kubernetes.dev/docs/guide/issue-triage/) | "When an issue goes 90 days without activity" | 2026-12-26 | 2027-12-26 |
| `triage-vsc-7` | 7 days, by bot | [Triaging](https://raw.githubusercontent.com/wiki/microsoft/vscode/Issues-Triaging.md) | "within 7 days the bot closes the issue" | 2026-12-26 | 2027-12-26 |
| `triage-vsc-conf` | 75% by default | [Automation](https://raw.githubusercontent.com/wiki/microsoft/vscode/Automated-Issue-Triaging.md) | "minimum of 75% of issues being correctly assigned" | 2026-12-26 | 2027-12-26 |
| `triage-vsc-verify` | Reporters verify fixes | [Automation](https://raw.githubusercontent.com/wiki/microsoft/vscode/Automated-Issue-Triaging.md) | "author-verification-requested" | 2026-12-26 | 2027-12-26 |
| `triage-gnome-6` | Six weeks | [Review](https://handbook.gnome.org/issues/review.html) | "for longer than 6 weeks" | 2026-12-26 | 2027-12-26 |
| `triage-gnome-why` | Give the reason | [Management](https://handbook.gnome.org/issues/management.html) | "Always provide an explanation." | 2026-12-26 | 2027-12-26 |
| `triage-gh-private` | Private reports, public repositories | [GitHub](https://docs.github.com/en/code-security/security-advisories/working-with-repository-security-advisories/configuring-private-vulnerability-reporting-for-a-repository) | "securely in the repository by enabling private vulnerability reporting" | 2026-12-26 | 2027-06-26 |
| `triage-gh-dup` | The words GitHub reads | [GitHub](https://docs.github.com/en/issues/tracking-your-work-with-issues/administering-issues/marking-issues-or-pull-requests-as-a-duplicate) | "Duplicate of" | 2026-12-26 | 2027-06-26 |
| `triage-gh-limit` | 24 hours to 6 months | [GitHub](https://docs.github.com/en/communities/moderating-comments-and-conversations/limiting-interactions-in-your-repository) | "24 hours, 3 days, 1 week, 1 month, or 6 months" | 2026-12-26 | 2027-06-26 |
| `triage-stale-restart` | A comment restarts the clock | [actions/stale](https://raw.githubusercontent.com/actions/stale/main/README.md) | "the stale label will be removed and the timer will restart" | 2026-12-26 | 2027-03-26 |
| `triage-stale-study` | Fewer contributors; pull requests only | [TOSEM](https://arxiv.org/abs/2305.18150) | "considerable decrease in their number of active contributors after the adoption" | 2026-12-26 | 2027-12-26 |
| `triage-stale-exempt` | Bugs most often exempt | [BotSE 2019](https://www.ime.usp.br/~gerosa/papers/BotSE2019.pdf) | Checked by hand, 2026-12-26: “the most frequently exempt label category for issues is that representing bug reports” | 2026-12-26 | 2027-12-26 |
| `triage-curl-end` | Under 5%; ended | [curl](https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/) | "the confirmed-rate plummeted to below 5%" and "officially stops on January 31, 2026" | 2026-12-26 | 2027-06-26 |
| `triage-curl-volume` | Junk gone, volume high | [curl](https://daniel.haxx.se/blog/2026/10/22/ignore-the-slop/) | "Since spring 2026 the slop reports are practically gone." | 2026-12-26 | 2027-06-26 |
| `triage-curl-public` | Low and medium in public, from 2026-10-26 | [curl](https://daniel.haxx.se/blog/2026/10/20/do-minor-curl-vulnerabilities-in-the-open/) | "should instead be submitted as issues in our GitHub repository" | 2026-12-26 | 2027-06-26 |
| `triage-curl-reveal` | Say a tool found it | [curl](https://raw.githubusercontent.com/curl/curl/master/docs/CONTRIBUTE.md) | "reveal this fact in your report" | 2026-12-26 | 2027-06-26 |
| `triage-curl-voice` | In your own words | [curl](https://raw.githubusercontent.com/curl/curl/master/docs/VULN-DISCLOSURE-POLICY.md) | "briefly and clearly in your own human voice" | 2026-12-26 | 2027-06-26 |
| `triage-ai-precision` | Few misses, many false bugs | [Preprint](https://arxiv.org/html/2612.04975) | "very high Recall (92.5% to 95.7%) but exhibit low Precision (49.6% to 57.6%)" | 2026-12-26 | 2027-06-26 |
| `triage-ai-shift` | Worse on another repository | [Preprint](https://arxiv.org/html/2612.04975) | "decreasing by 11.8–15.6" | 2026-12-26 | 2027-06-26 |
| `triage-injection` | A planted issue; vendor's own test | [Invariant Labs](https://invariantlabs.ai/blog/mcp-github-vulnerability) | "via a malicious GitHub Issue" | 2026-12-26 | 2027-06-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| Kubernetes guide; actions/stale; GitHub Docs | Waiting, duplicates, limits | Apache-2.0 or CC BY 4.0; MIT; CC BY 4.0: quoted with attribution |
| VS Code wiki; Mozilla docs; GNOME handbook | Triage, waiting, replies | Not confirmed: short quotes |
| curl's docs and Daniel Stenberg's blog | Machine reports | curl license; blog not stated: short quotes |
| arXiv 2305.18150, 2612.04975; BotSE 2019 | Stale bots; AI labels | Not confirmed: short quotes |
| Invariant Labs | Prompt injection | Not stated: a vendor's report, short quote |
