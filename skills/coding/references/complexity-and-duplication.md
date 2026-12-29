# Complexity and duplication

Read this for deciding whether a function is too long, too nested or too complex, what a
complexity score is worth, setting a limit in CI that can't be gamed, finding and judging
duplicated code, unused code, needless layers and old TODOs, and checking what AI-written code
adds to a code base.

How code is named, formatted and commented is `code-style`'s. Splitting modules and services, and
refactoring in steps, are `architecture`'s. Coverage is `testing`'s, slow code
`performance-and-concurrency`'s, and a dependency's risk `security`'s.

## Rules

1. **Look at size first.** Length is the cheapest signal, and most other scores follow it (facts
   `cplx-gil`, `cplx-emam`). Read a function again once it passes about 25 to 40 lines (facts
   `cplx-24-lines`, `style-google-length`), then decide by meaning.
2. **Treat a complexity score as a prompt to look, never as a grade or a target** (fact
   `style-clippy-cognitive`). Don't tell anyone it predicts bugs.
3. **Name the tool with the score.** One sample function here scored 11 in Ruff, 12 in radon and
   lizard, and 33 in complexipy, which counts cognitive complexity.
4. **Set the limit from your own code, and gate only what's new.** Old findings go in a baseline
   that shrinks.
5. **Split where the meaning splits, and handle errors first.** Each part should have a name that
   says what it does without "part 2". Returning early is fine: a single exit isn't a rule worth
   keeping (fact `cplx-single-return`).
6. **Merge copies that must change together, and leave the ones that only look alike.** Ask what
   happens when one copy is fixed and the other isn't.
7. **Add a layer when a second user of it exists.** An interface with one implementation, a wrapper
   that only forwards, and an option nobody sets are code to read with nothing in return.
8. **Delete unused code, after checking what the tool can't see:** routes, plug-in hooks,
   serialized fields, templates and callers in another repository.
9. **When you close an issue, search the code for its number** and settle each TODO that names it.
10. **Hold AI-written code to the same limits, on the change.** Ask of each new helper whether the
    project already had one, and of each new option who sets it.

### Set a limit that means something

1. **List the scores you have.** A limit of 0 makes Ruff print every function's:
   `ruff check --select C901 --config 'lint.mccabe.max-complexity=0' --output-format concise`.
2. **Read the worst ten.** Where the limit would fall on code everyone finds clear, it's too low.
3. **Gate new code from there,** with the settings below.
4. **Record what already fails:** `ruff check --select C901 --add-noqa` marks each line, and
   `eslint --suppress-all` writes `eslint-suppressions.json`. Commit that by itself.
5. **An exception is a comment with a reason** on the one function. Raising the limit for everyone
   to pass one function is how a limit dies.

```toml
[tool.ruff.lint]
extend-select = ["C901", "PLR0912", "PLR0915"]

[tool.ruff.lint.mccabe]
max-complexity = 15
```

```javascript
import { defineConfig } from "eslint/config";
import tseslint from "typescript-eslint";

export default defineConfig({
  files: ["src/**/*.ts"],
  languageOptions: { parser: tseslint.parser },
  rules: {
    complexity: ["error", 20],
    "max-depth": ["error", 4],
    "max-lines-per-function": ["error", { max: 60, skipBlankLines: true, skipComments: true }],
  },
});
```

None of these Ruff rules is on by default (fact `cplx-ruff-off`). Ruff's limits are 10 for
complexity, 12 branches and 50 statements; ESLint's are 20, a depth of 4 and 50 lines (fact
`cplx-eslint-max`). They're starting points, not findings.

### Tools that find each

Each command ran on 2026-12-26 on a small sample, and found what was planted.

| Find | Command | Fails the build? | Know first |
|---|---|---|---|
| Copies, any language | `npx jscpd src --baseline-from-ref origin/main --fail-on-new-clones` | Exit 1 on a new one | Exact copies only; `--ignore-identifiers` finds renamed ones |
| Copies, where Java is installed | `pmd cpd --minimum-tokens 100 --language typescript --dir src` | Exit 4 | Lower the tokens for small copies |
| Unused files, exports, packages in JavaScript | `npx knip` | Exit 1 | Name the entry points, or it reports live files |
| Unused Python | `vulture src --min-confidence 80` | Exit 3 | Unused functions rate only 60%, so read a run without the flag too |
| Unused Python packages | `deptry .` | Exit 1 | Finds undeclared ones too |
| Unused Go, in a package | `staticcheck ./...`, check `U1000` | Exit 1 | Exported names are left out |
| Unused Go, whole program | `deadcode -test ./...` | **No: exit 0 with findings** | Starts from `main` and the tests |
| Commented-out Python, TODOs with no link | `ruff check --extend-select ERA001,TD003` | Exit 1 | Off by default |
| JavaScript TODOs past a date | eslint-plugin-unicorn's `expiring-todo-comments` | Exit 1 as an error | Set `checkDates: true`: dates are off by default (fact `cplx-unicorn-todo`) |

Versions run: jscpd 5.5.0 and knip 6.59.0, run again on 2026-12-29 (fact `cplx-npm`), vulture 2.16
and deptry 0.25.1 (fact `cplx-pypi`), PMD 7.30.0, staticcheck 2026.2.2, deadcode 0.54.0, ESLint
10.17.0 and Ruff 0.17.8.

## Mistakes

- **Splitting a function into one-call fragments to quiet a rule.** The reader now jumps between
  five functions to follow one idea, and the score improved. Split where the meaning splits.
- **One shared function with a flag per caller,** made from two that looked alike. Copies are easier
  to separate than a wrong abstraction is to undo.
- **A duplication percentage as a goal.** Tests, generated code and data tables move it most.
- **`deadcode` as a CI step on its own.** It never fails. Test that its output is empty.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Functions far beyond the rest | The score list above, top ten, read | `OVER` | Split by meaning, in a change of its own |
| A limit raised to pass | `git log -p` on the linter's settings | `DRIFT` | Lower it; an exception on the one function |
| A baseline that grows | Suppressions counted now and six months ago | `DRIFT` | Fail on new ones only |
| Copies fixed in one place | jscpd, on the files a bug fix touched | `GAP` | Fix all, then merge them |
| Unused code or packages | The table's finders, each hit checked | `OVER` | Delete in its own commit |
| Layers with one user | Interfaces, wrappers, options with one caller | `OVER` | Inline them |
| TODOs whose issue is closed | Issue numbers in TODOs, looked up | `DRIFT` | Do it, or delete it |

## Why

### What the studies show

| Study | Measured | Found | Size controlled? |
|---|---|---|---|
| El Emam and others, 2001 | Class metrics against faults in one large C++ system | The link vanished once size was counted (fact `cplx-emam`) | Yes |
| Gil and Lalouche, 2017 | 26 metrics, Java projects | The more a metric follows size, the better it predicts (fact `cplx-gil`) | Yes |
| Tahir and others, 2021 | Seven class metrics against defects | Size explained only one of them consistently (fact `cplx-tahir`) | Yes |
| Muñoz Barón and others, 2020 | Cognitive complexity against understanding, 427 snippets | 0.54 with time taken, -0.29 with how clear readers rated it, almost nothing with right answers (fact `cplx-cognitive`) | No |
| Peitek and others, 2021 | 41 metrics, 19 people in a brain scanner | Metrics explain understanding "to a limited degree"; text size drew attention (fact `cplx-peitek`) | No |
| Chowdhury and others, 2022 | 785,000 Java methods | Those of 24 lines or fewer changed less and had fewer bug fixes (fact `cplx-24-lines`) | Size was the subject |

- **What to take from it:** size carries most of the signal, and cognitive complexity says something
  about reading time. "Complexity predicts bugs" isn't shown apart from size, and that size explains
  every metric isn't settled either.
- **What it costs:** more names to follow. **When to choose differently:** a long flat `switch`, a
  table or a parser reads better whole.

### Duplication and unused code

- **The reason:** copies drift. In five systems, half the groups of copies differed, over a quarter
  of those by accident, and the authors tied nearly every second accidental difference to a fault
  (fact `cplx-clones`). Unused code still has to be read, tested and upgraded.
- **What others do:** many copy on purpose and change the copy, about three quarters of the
  differences in that study. That's sound when the two will go separate ways.
- **When to choose differently:** tests may repeat themselves, so each reads by itself.

### Code written with AI

Vendor and independent figures disagree, so quote neither as settled:

- **GitClear, which sells code analysis,** reports copied lines up from 8.3% of changes in 2021 to
  12.3% in 2024, and repeated blocks up 81% from 2023 to 2026 (facts `cplx-gitclear-2025`,
  `cplx-gitclear-2026`). It compares years, not AI code with human code.
- **Mao and others, a 2026 preprint,** compared the two within the same repositories: 14.29% of
  lines duplicated in AI-written code against 27.57% in human-written, with small differences in
  complexity, and more follow-up changes to AI code within 30 and 90 days (fact `cplx-mao`). It
  finds AI code by comments that say so, so quiet use is missed.
- **Not found:** a study that measures needless layers or unused helpers in it. Rule 7 rests on
  judgment.

### TODOs

- **The reason:** many outlive their cause, and most that go weren't done. Half were gone after 18
  to 172 days, by project (fact `cplx-satd-life`), but 58% of sampled removals took the comment,
  often with its code, and never fixed the problem (fact `cplx-satd-removed`). Of those waiting on
  an issue, 53% went the day it closed and 13% took over a year (fact `cplx-satd-onhold`).
- **Not found:** a study of whether a TODO with an issue is settled more often than one without.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `cplx-emam` | El Emam and others, 2001 | [Abstract](https://neverworkintheory.org/2011/07/07/the-confounding-effect-of-class-size-on-the-validity-of-object-oriented-metrics.html) | "none of the metrics we studied were associated with fault-proneness any more" | 2026-12-26 | 2027-12-26 |
| `cplx-gil` | Gil and Lalouche, 2017: size predicts how valid a metric is | [Springer](https://link.springer.com/article/10.1007/s10664-017-9513-5) | Checked by hand, 2026-12-26: “metrics controlled for size, tend to eliminate their predictive capabilities” | 2026-12-26 | 2027-12-26 |
| `cplx-tahir` | Tahir and others, 2021 | [arXiv](https://arxiv.org/abs/2106.04687) | "the size effect is not always significant for all metrics" | 2026-12-26 | 2027-12-26 |
| `cplx-cognitive` | Muñoz Barón and others, 2020 | [arXiv](https://arxiv.org/html/2007.12520) | "large positive correlation of 0.54" and "medium negative correlation of −0.29" and "small negative correlation of −0.13" | 2026-12-26 | 2027-12-26 |
| `cplx-peitek` | Peitek and others, 2021 | [ICSE](https://conf.researchr.org/details/icse-2021/icse-2021-papers/10/Program-Comprehension-and-Code-Complexity-Metrics-An-fMRI-Study) | "to a limited degree" and "textual size drives programmers" | 2026-12-26 | 2027-12-26 |
| `cplx-24-lines` | Chowdhury and others, 2022: 24 lines | [arXiv](https://arxiv.org/abs/2205.01842) | "keep their Java methods under 24 lines in length" | 2026-12-26 | 2027-12-26 |
| `style-google-length` | Google: look again past about 40 lines | [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html) | "If a function exceeds about 40 lines, think about whether it can be broken up" | 2026-12-26 | 2027-06-26 |
| `style-clippy-cognitive` | Clippy's complexity lint isn't a measure | [Clippy lints](https://rust-lang.github.io/rust-clippy/master/index.html) | "so as to not mislead users into using this lint as a measurement tool" | 2026-12-26 | 2027-06-26 |
| `cplx-single-return` | C++'s guidelines reject the single exit | [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines) | "The single-return rule can lead to unnecessarily convoluted code" | 2026-12-26 | 2027-12-26 |
| `cplx-clones` | Juergens and others, 2009 | [arXiv](https://arxiv.org/html/1701.05472) | "About half of the clones (52%) contain inconsistencies" and "nearly every second unintentionally inconsistent change to a clone leads to a fault" | 2026-12-26 | 2027-12-26 |
| `cplx-gitclear-2025` | GitClear, a vendor, 2020 to 2024 | [GitClear](https://www.gitclear.com/ai_assistant_code_quality_2025_research) | "rose from 8.3% to 12.3%" | 2026-12-26 | 2027-06-26 |
| `cplx-gitclear-2026` | GitClear, a vendor, per million changed lines | [GitClear](https://www.gitclear.com/the_ai_code_quality_maintainability_gap) | "block duplication climbed from 40.3 in 2023 to 73.0 year-to-date" | 2026-12-26 | 2027-06-26 |
| `cplx-mao` | Mao and others, 2026, preprint, version 3 | [arXiv](https://arxiv.org/html/2603.27130v3) | "duplicated lines: 27.57% vs. 14.29%" and "more follow-up activity within 30 and 90 days" | 2026-12-26 | 2027-06-26 |
| `cplx-satd-life` | Maldonado and others, 2017, five Java projects | [Paper](https://pure.tue.nl/ws/files/125006035/ICSME2017.pdf) | Checked by hand, 2026-12-26: “SATD can last between approx. 18–172 days, on median” | 2026-12-26 | 2027-12-26 |
| `cplx-satd-removed` | Maipradit and others, 2019 | [arXiv](https://arxiv.org/html/1901.09511) | "the commit did not actually fix the problem described in the comment" | 2026-12-26 | 2027-12-26 |
| `cplx-satd-onhold` | Maipradit and others, 2020 | [arXiv](https://arxiv.org/html/2009.13113) | "Around 53% of On-hold SATD were removed within the same day" | 2026-12-26 | 2027-12-26 |
| `cplx-ruff-off` | Ruff's default list has no `C901`, `PLR09`, `ERA` or `TD` rule; read here with 0.17.8 | [Default rules](https://docs.astral.sh/ruff/default-rules/) | "Ruff enables the following rules by default" | 2026-12-26 | 2027-03-26 |
| `cplx-eslint-max` | ESLint's defaults | [complexity](https://eslint.org/docs/latest/rules/complexity), [max-lines-per-function](https://eslint.org/docs/latest/rules/max-lines-per-function) | "(default is 20)" and "(default 50) enforces a maximum number of lines" | 2026-12-26 | 2027-06-26 |
| `cplx-unicorn-todo` | The rule skips dates unless told otherwise | [Rule](https://raw.githubusercontent.com/sindresorhus/eslint-plugin-unicorn/main/docs/rules/expiring-todo-comments.md) | "Date expiry checks are disabled by default." | 2026-12-26 | 2027-06-26 |
| `cplx-npm` | jscpd 5.5.0 (2026-12-28); knip 6.59.0 (2026-12-27) | [jscpd](https://registry.npmjs.org/jscpd/latest), [knip](https://registry.npmjs.org/knip/latest) | "\"version\":\"5.5.0\"" and "\"version\":\"6.59.0\"" | 2026-12-29 | 2027-03-29 |
| `cplx-pypi` | vulture 2.16 (2026-03-25); deptry 0.25.1 (2026-03-18) | [vulture](https://pypi.org/pypi/vulture/json), [deptry](https://pypi.org/pypi/deptry/json) | "\"version\":\"2.16\"" and "\"version\":\"0.25.1\"" | 2026-12-26 | 2027-03-26 |

## Sources

| Source | Used for | License |
|---|---|---|
| Papers on arXiv, at Springer and at TU Eindhoven | Studies | Chowdhury and Mao CC BY 4.0; the rest all rights reserved |
| [GitClear](https://www.gitclear.com/) | Its own figures | All rights reserved |
| [Google's guide](https://google.github.io/styleguide/), [Clippy](https://rust-lang.github.io/rust-clippy/), [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/) | Size, scores, exits | CC BY 3.0; MIT or Apache-2.0; its own permissive license |
| Ruff, ESLint, jscpd, vulture, deptry, unicorn; knip; PMD; Go tools | Commands, defaults | MIT; ISC; BSD-style; MIT, BSD-3-Clause |
