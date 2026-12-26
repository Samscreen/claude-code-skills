# Feedback loop

Read this for learning what's wrong with an interface once people use it, and fixing it safely:
reporting from inside the program, GitHub issue forms, usage data and consent, severity against
priority, one fix for every screen with the fault, screenshot tests that guard it, and how many
people or events it takes to show that it helped, internal tools included.

Crashes, dumps and symbols are `crash-reporting`'s; sorting, answering and closing issues, the
`git-workflows` skill's `issue-triage`; the severity scale, `usability-review`'s; test sessions and
questionnaires, `testing-with-people`'s; driving a toolkit from tests, `gui-testing`'s. Redacting
logs is the `coding` skill's `logging-and-observability` and `logging-libraries`.

## Rules

1. **Let people who won't file an issue report from inside the program,** with context attached
   and personal data removed, the whole report shown before it's sent.
2. **Where reports go to GitHub, use an issue form the program fills in** through URL parameters
   named by each field's `id`, and create every label it names first (fact `fl-gh-forms`).
3. **Collect usage data only with consent where EU law applies, and little:** off until turned
   on, no stable ID, and one switch for every channel that an organization can set.
4. **Rate severity apart from priority.** Severity is harm to users, 0 to 4 (fact
   `uxr-severity-scale`); priority adds market impact (fact `fl-nng-market`), cost and risk.
5. **Keep the view apart from the state, and fix the pattern, not the screen:** every screen
   that shares the fault, each with a regression test.
6. **Guard a visual fix with a screenshot test,** a baseline per platform, made in CI's container.
7. **Check that the fix helped, and choose how before you change anything:** the measure, its
   value now, and how large a change would show with the people you have.

### What a report carries

The version and build, the OS, screen size and scale, the window and last action, the last log
lines with home-folder paths, host and user names removed, and the person's words. A screenshot
goes only if they add one, as Sentry's web widget offers (fact `fl-sentry-screenshot`).

### An issue form the program fills in

`.github/ISSUE_TEMPLATE/problem.yml`:

```yaml
name: Problem report
description: Something didn't work as you expected
labels: ["bug", "triage"]
body:
  - type: textarea
    id: what-happened
    attributes:
      label: What happened, and what did you expect?
    validations:
      required: true
  - type: input
    id: version
    attributes:
      label: Version
```

The program opens `https://github.com/OWNER/REPO/issues/new?template=problem.yml&version=4.2.1`,
and the person sees each value before submitting. Issue forms are in public preview (fact
`fl-gh-forms`): recheck the syntax when one stops rendering.

### Usage data and consent

- **The law:** in the EU, storing or reading information on a person's device needs consent,
  unless it carries a communication or is strictly necessary for a service they asked for (fact
  `fl-eprivacy`). The EDPB reads "information" as any data, personal or not, and the rule as
  wider than cookies (fact `fl-edpb-scope`): an install ID is in scope. Not legal advice.
- **What projects do:** VS Code and Firefox collect until the person opts out (facts
  `fl-vscode-default`, `fl-firefox`). Follow KDE, opt-in with no unique ID (fact
  `fl-kde-telemetry`), and GNOME, which showed its data before upload (fact `fl-gnome-show`).
- **One switch:** VS Code's setting doesn't cover extensions (fact `fl-vscode-ab`), and
  Firefox's daily ping has its own (fact `fl-firefox`). List every channel, make the switch
  cover them all, and let an organization set it by policy (fact `fl-vscode-policy`).

### Internal tools on a local network

Reports go to a tracker on the network. The users are few and known: ask them. How consent applies
on an employer's devices wasn't researched: ask the data protection contact, and default to opt-in.

### A fix that reaches every screen

Each platform names the split: MVVM (fact `fl-mvvm`), Qt's model/view (fact `fl-qt-modelview`)
and SwiftUI's data model (fact `fl-swiftui-model`). Then:

1. Reproduce the report, and write the test that fails.
2. List every screen sharing the cause (component, model, string, handler). Ask an agent for
   this list before it edits.
3. Fix it where they share it, and test each screen through the program's own entry point.
4. Ship a large change behind a flag, and remove it once it settles (fact `config-toggle-life`).

Screenshots differ by browser and platform, so each gets its own baseline, compared where it
was made (fact `fl-pw-platforms`): CI's container, run locally too. Set `maxDiffPixels` on the
test that needs it; `gui-testing` covers driving the toolkit.

### Did the fix help?

First, the reporter tries it, as VS Code asks them to (fact `triage-vsc-verify`). Then count. These
two functions cover most of what a small program needs:

```python
from math import ceil, comb


def per_group(before: float, after: float) -> int:
    """People needed in each group, for 95% confidence and 80% power."""
    spread = before * (1 - before) + after * (1 - after)
    return ceil((1.96 + 0.84) ** 2 * spread / (before - after) ** 2)


def luck(fewer: int, more: int) -> float:
    """How often chance alone splits the counts at least this unevenly."""
    ways = sum(comb(fewer + more, i) for i in range(fewer + 1))
    return min(1.0, 2 * ways / 2 ** (fewer + more))
```

- **Different people before and after:** use `per_group`, the usual formula (fact
  `fl-sample-size`). Success going from 50% to 75% is (1.96 + 0.84)² × (0.25 + 0.1875) ÷ 0.25² =
  54.9, so 55 people in each group. From 50% to 90% takes 17; from 90% to 95%, 432.
- **The same people, twice:** count only those whose result changed (fact `fl-paired`). Six better
  and none worse is `luck(0, 6)`, 0.03; five and none, 0.06. They've also learned the task, so give
  half of them the new version first.
- **Events, such as errors or tickets, over equal use:** 12 before and 3 after is `luck(3, 12)`,
  0.04; 12 and 4, 0.08. Seeing a halving four times in five takes about 50 events before. Count
  affected people or sessions, since one person can hit a fault ten times.
- **A fault that should be gone:** if it struck once in 20 sessions, an unfixed program would pass
  59 in a row 5% of the time. So wait for three times the usual gap.

Under 0.05 is the usual line. Above it, say "not shown", never "no effect".

**With ten users,** two groups of five show only a near-total change: 1 of 5 before, 5 of 5 after.
So:

- Ask all ten. That's a count of everyone, not a sample: "9 of 10 finish it now, 4 did before".
- For future users, give the range: 9 of 10 means 60% to 98% (fact `fl-wilson`).
- Measure what needs few people: the test that reproduced the fault, the steps in the task, and
  tickets per month.

## Mistakes

- **"Tickets fell from 4 to 2, so it worked."** `luck(2, 4)` is 0.69.
- **Calling analytics strictly necessary,** or reading the rule as cookies only. Ask first.
- **An off switch that misses a channel,** such as extensions or a daily ping.
- **Fixing only the screen in the report,** or with no test. Fix the siblings; test each.
- **An A/B test on an opt-in user base:** small, self-chosen groups. Compare before and after.
- **Choosing the measure after seeing the numbers.** Something always improves.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| No report path in the program | The help menu | `GAP` | A report item showing its payload |
| Usage data on by default for EU users | The telemetry default; IDs written | `BLOCKER` | Opt-in, no stable ID |
| A channel the off switch misses | Each call sending usage or crash data | `DRIFT` | One switch, set by policy too |
| Form labels that don't exist | `labels:` in `.github/ISSUE_TEMPLATE/` | `DRIFT` | Create them |
| Severity and priority in one label | The triage labels | `GAP` | Two labels |
| A fix to one screen of several, or untested | The diff, against a search for the cause | `GAP` | Fix the rest; add tests |
| A fix called a success with no number | The closed issue; release notes | `GAP` | Before and after counts |
| Baselines shared across platforms | Baseline names; where CI makes them | `DRIFT` | Per platform, in CI's container |

## Why

### A report path inside the program

- **The reason:** people who won't open a tracker still press a menu item, and a report with its
  version and logs can be reproduced. Our practice: no study found compares it with email.
- **The cost:** redaction and a form. **Choose differently** where a support desk takes calls: give
  it the same fields.

### Consent, opt-in and no stable ID

- **The reason:** EU law asks for consent (facts `fl-eprivacy`, `fl-edpb-scope`), and an ID
  that follows a person is what makes usage data personal.
- **Others:** VS Code and Firefox opt out, for numbers big enough for experiments.
- **The cost:** fewer, self-chosen numbers, and no A/B tests. **Choose differently** only on a
  lawyer's reading for your market.

### Severity apart from priority

NN/g weighs market impact apart from frequency, impact and persistence (fact `fl-nng-market`).
One label hides which drove a call; two cost one more label to keep.

### The pattern, guarded by a test

- **The reason:** the split makes an interface easier to test and change (facts `fl-mvvm`,
  `fl-swiftui-model`), so a fix lands once and a test reaches it. A looser threshold hides small
  real changes. **The cost:** a model layer, and a baseline per platform.

### Before and after, not A/B

- **The reason:** experiments need full telemetry (fact `fl-vscode-ab`) and hundreds of people for
  a modest gain, which small and opt-in user bases lack.
- **The cost:** a before-and-after count also moves with the season or a new hire, so note what
  else changed. **Choose differently** with many consenting users: run the experiment.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `fl-gh-forms` | Preview; `id` names the prefill; missing labels dropped | [Forms](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-issue-forms), [schema](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-githubs-form-schema) | "currently in public preview" and "it will not be automatically added to the issue" and "the canonical identifier for the field in URL query parameter prefills" | 2026-11-16 | 2027-02-16 |
| `fl-sentry-screenshot` | Screenshot offered by default; self-hosted needs 24.4.2 | [User Feedback](https://docs.sentry.io/platforms/javascript/guides/react-router/user-feedback/) | "by default it is set to true" and "you also need release 24.4.2 and above" | 2026-11-16 | 2027-02-16 |
| `fl-eprivacy` | Art. 5(3): consent, or strictly necessary | [EUR-Lex](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02002L0058-20091219) | "has given his or her consent" and "explicitly requested by the subscriber or user" | 2026-11-16 | 2027-05-16 |
| `fl-edpb-scope` | Any information, not only cookies | [EDPB 2/2023 v2.0](https://www.edpb.europa.eu/system/files/documents/2024-10/edpb_guidelines_202302_technical_scope_art_53_eprivacydirective_v2_en_0.pdf) | "includes both non-personal data and personal data" and "does not exclusively apply to cookies" | 2026-11-16 | 2027-05-16 |
| `fl-vscode-default` | VS Code telemetry on by default | [Source](https://raw.githubusercontent.com/microsoft/vscode/main/src/vs/platform/telemetry/common/telemetryService.ts) | "'default': TelemetryConfiguration.ON" | 2026-11-16 | 2027-02-16 |
| `fl-vscode-ab` | Experiments need full telemetry; extensions not covered | [Telemetry](https://raw.githubusercontent.com/microsoft/vscode-docs/main/docs/configure/telemetry.md) | "To participate in the A/B experimentation" and "These extensions may be collecting their own usage data" | 2026-11-16 | 2027-02-16 |
| `fl-vscode-policy` | Policies set telemetry and feedback | [Enterprise](https://code.visualstudio.com/docs/enterprise/telemetry) | "Configure feedback mechanisms (issue reporter and surveys)" | 2026-11-16 | 2027-02-16 |
| `fl-firefox` | On by default; daily ping separate | [all.js](https://raw.githubusercontent.com/mozilla-firefox/firefox/main/modules/libpref/init/all.js), [notice](https://www.mozilla.org/en-US/privacy/firefox/) | "Health Report is enabled by default" and "will not impact the Daily Usage Ping" | 2026-11-16 | 2027-02-16 |
| `fl-kde-telemetry` | Opt-in, no unique ID | [Policy](https://community.kde.org/Policies/Telemetry_Policy) | "application telemetry is always opt-in" and "unique device, installation or user id" | 2026-11-16 | 2027-05-16 |
| `fl-gnome-show` | Data shown before upload | [GNOME blog](https://blogs.gnome.org/aday/2022/08/25/help-improve-gnome/) | "The tool shows the data that will be collected prior to uploading" | 2026-11-16 | 2027-05-16 |
| `fl-nng-market` | Market impact weighed too | [NN/g](https://www.nngroup.com/articles/how-to-rate-the-severity-of-usability-problems/) | "one needs to assess the market impact of the problem" | 2026-11-16 | 2027-05-16 |
| `fl-mvvm` | MVVM eases testing and change | [MVVM](https://learn.microsoft.com/en-us/dotnet/architecture/maui/mvvm) | "makes an application easier to test, maintain, and evolve" | 2026-11-16 | 2027-05-16 |
| `fl-qt-modelview` | Storage apart from presentation | [Qt](https://doc.qt.io/qt-6/model-view-programming.html) | "separates the way that data is stored from the way that it is presented" | 2026-11-16 | 2027-05-16 |
| `fl-swiftui-model` | A separate data model | [SwiftUI](https://developer.apple.com/documentation/swiftui/managing-model-data-in-your-app.md) | "improves testability" | 2026-12-24 | 2027-06-24 |
| `fl-pw-platforms` | A baseline per platform, compared where made | [Playwright](https://playwright.dev/docs/test-snapshots) | "you will need different snapshots for them" and "the same environment where the baseline screenshots were generated" | 2026-11-16 | 2027-02-16 |
| `fl-sample-size` | The formula; 15% to 25% takes 248 each | [Select Statistics](https://select-statistics.co.uk/calculators/sample-size-calculator-two-proportions/) | "compare 248 customers" and "the critical value is 1.96" | 2026-12-26 | 2027-12-26 |
| `fl-paired` | The exact paired test is binomial | [statsmodels](https://www.statsmodels.org/stable/generated/statsmodels.stats.contingency_tables.mcnemar.html) | "If exact is True, then the binomial distribution will be used." | 2026-12-26 | 2027-12-26 |
| `fl-wilson` | An interval for a proportion | [NIST](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm) | "The Wilson method for calculating confidence intervals for proportions" | 2026-12-26 | 2027-12-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| GitHub Docs; Microsoft Learn | Issue forms; MVVM | CC BY 4.0: quoted with attribution |
| VS Code docs and source | Telemetry | Docs CC BY 3.0 US, code MIT: quoted with attribution |
| Sentry docs | Feedback | FSL-1.1-Apache-2.0: short quotes, nothing adapted |
| EUR-Lex; EDPB | Consent | Not confirmed: short quotes with citation |
| Mozilla notice; Firefox source | Defaults | Creative Commons, version unnamed; MPL-2.0: short quotes |
| KDE wiki; GNOME blog; Apple docs | Opt-in; SwiftUI | Not stated: short quotes only |
| NN/g | Market impact | All rights reserved: short quotes, our own words |
| Qt docs | Model/view | GFDL 1.3: short quotes, never adapted |
| NIST; statsmodels; Select Statistics | Intervals; tests; sample size | Public domain; BSD-3-Clause; not stated: short quotes |
| Playwright docs | Baselines | Apache-2.0: quoted with attribution |
