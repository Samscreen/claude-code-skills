# Verification: R03b code style and types follow-up (2026-12-26)

The owner ran the prompt on claude.ai and attached the report on 2026-12-26. The claims that reached
`complexity-and-duplication`, `code-style`, `types` or `agent-context-files` were checked at their
sources the same day, and each has a fact row in its module. The report below is unedited.

| Claim | Status | Checked against (2026-12-26) |
|---|---|---|
| El Emam 2001: metrics lose their link to faults once size is controlled | verified (abstract only) | neverworkintheory.org's copy of the abstract |
| Gil and Lalouche 2017: metrics predict as far as they follow size | verified (abstract only) | Springer page, read through a fetch tool; scripts get a 503, so the quote is marked checked by hand |
| Size always explains the metrics | contradicted by Tahir and others 2021: consistent for one of seven metrics | arXiv 2106.04687, abstract |
| Muñoz Barón 2020: 0.54 with time, -0.29 with ratings, nothing clear with correctness | verified; correctness is -0.13, its interval crossing 0 | arXiv 2007.12520, full text |
| Peitek 2021: metrics explain understanding to a limited degree | verified (abstract only) | ICSE's program page |
| Chowdhury 2022: keep Java methods under 24 lines | verified | arXiv 2205.01842 |
| Juergens 2009: 52% of clone groups inconsistent, 28% of those by accident | verified | arXiv 1701.05472, full text |
| GitClear: 8.3% to 12.3% copied lines, 2021 to 2024 | verified; vendor's figure | gitclear.com, 2025 page |
| GitClear 2026: "73 duplicated lines per thousand changes" | contradicted: its page says per million changed lines | gitclear.com, 2026 page |
| Mao 2026: 25.89% against human duplication; 0.679 and 0.534 clones a file | contradicted: version 2's numbers. Version 3 has 14.29% (AI) against 27.57% (human) | arXiv 2603.27130v3 |
| TODO studies: 18 to 172 days median; 58% removed unfixed; 53% of on-hold ones removed the same day | verified | Maldonado 2017 PDF; arXiv 1901.09511 and 2009.13113 |
| Ruff 0.16.0 turned on 413 rules, up from 59 | verified; 0.17.8 has 407, by my count | Astral's post; `ruff check --show-settings` |
| Ruff's only default D rule is D419 | verified; Ruff's FAQ still says the D rules are off | Default rules page and the settings dump |
| C901, PLR09, ERA and TD are off by default | verified | The same |
| ESLint limits 20, 4 and 50 | verified | eslint.org rule pages |
| .NET, Swift and Android Boolean and unit rules; none in Rust's guidelines | verified | Each guide |
| The Go wiki and Google's Go guide couldn't be reached | reached now: no Boolean-prefix or unit rule in either | go.dev/wiki, google.github.io/styleguide |
| Go's Duration takes a bare 5 as 5 ns | verified by running it; `go vet` is silent | pkg.go.dev/time, and a sample |
| TSDoc is still 0.x | verified: 0.17.1, 2026-09-29 | npm |
| Comment drift: 1.5 times as likely to bring in a bug | verified; preprint, labelled by a model | arXiv 2409.10781 |
| Gao, Bird and Barr: 15% | verified | UCL's PDF |
| No Python replication of Gao was found | contradicted: Khan and others 2022, 210 projects, 15% | The authors' PDF |
| Bogner and Merkel: 604 projects, 0.126 against 0.206 | verified | arXiv 2203.11115 |
| McMillan: 1,650 sessions, 60 to 68% compliance, 5.6% lower odds a step | verified; preprint. The step effect was found in analysis, not set in advance | arXiv 2605.10039, abstract and PDF |
| Zhang: "follow code style" rules harm | not used: p = .180, and the authors call it suggestive | arXiv 2604.11088v2 |
| Gloaguen: developers' files gain 4% and context files "tend to reduce" success | contradicted: version 1. Version 3 says no general gain, 2.4%, not significant | arXiv 2602.11988v3 |
| Anthropic, OpenAI and Cursor send style to hooks, CI and linters | verified | Each vendor's docs |
| GitHub advises the same | contradicted: its sample instructions include a code style section | docs.github.com |
| Tool versions | verified, with corrections: knip 6.58.0 (not 6.49.0), unicorn 81.0.2 (not 78.0.0), basedpyright 1.40.3 (not 1.40.2), ty 1.5.0 dated 2026-12-17 (not 12-10) | PyPI and npm |
| The rest of the result | not used, for space or because a module already holds it | - |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R03b · FORM: research-result v1
Save as: R03b-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R03b: Code style and types, the parts R03 didn't reach

## 1. Summary

The most important finding is that three of the seven "What we believe" items need correcting. Ruff's default rule set changed in July 2026. An independent 2026 study contests the claim that AI-written code holds more duplicated code. And the best agent-configuration evidence says style directives in a context file are at best unreliable and at worst harmful, which supports a formatter or linter in a hook or CI over prose rules, but not for every rule.

**TL;DR**
- Ruff 0.16.0 (23 July 2026) raised the default rule set from 59 to 413 rules.\[1\]\[2\] The current docs list pydocstyle rule D419 (empty docstring) as on by default, while the missing-docstring rules (D100–D107) stay off.\[3\] "D rules are off by default" is therefore out of date, and Ruff's own FAQ still contradicts its default-rules page.\[4\]
- Controlled studies of coding agents (2026 preprints) found that agents follow context-file instructions only part of the time. In McMillan (arXiv 2605.10039), compliance with a trivial `// @tracked` marker was 60.0%, 65.2%, 67.7% and 64.0% for 25-, 100-, 250- and 500-line files (Sonnet 4.6), against 0 of 524 with no config file. Each further function generated came with 5.6% lower odds of compliance (OR = 0.944, 95% Wald CI [0.937, 0.951]). Positive directives such as "follow code style" were the rules that hurt task success. Mechanical style belongs in a formatter or linter run by a hook or CI, and the context file should hold only what tools can't check.
- On AI-written code, the vendor figures (GitClear) show duplicated code rising every year. An independent large-scale preprint (Mao et al., 2026) found human-written code *more* duplicated across files, and the AI–human differences on code-level metrics small.\[5\]\[6\]\[7\] The duplication claim is now contested, not merely unconfirmed.

**Further points a professional should know**
- .NET's guideline is correct as held, with one qualifier missing: the "Is/Can/Has" prefix is optional and should be used "only where it adds value".\[8\]
- Swift asks that Boolean uses "read as assertions about the receiver".\[9\] The Rust API Guidelines have no Boolean-prefix rule (not found).\[10\]
- On units, Google's Android API guidelines say to suffix primitive durations with the unit (Millis, Seconds) and keep the bare name for a `Duration` type. Abseil's `absl::Duration` and Go's `time.Duration` make the unit part of the type.\[11\]\[12\]\[13\] No controlled study of either naming choice was found.
- Size confounds metric-defect links: El Emam et al. (2001) found that the object-oriented metrics they studied stopped predicting faults once class size was controlled for. Gil and Lalouche (2017) argued the same more broadly.\[14\]\[15\] That no metric at all survives a size control is not established.
- Muñoz Barón et al. (2020) found cognitive complexity correlated 0.54 with comprehension time and −0.29 with subjective ratings.\[16\] Calling these "modest" understates the time correlation.
- Peitek et al. (ICSE 2021, fMRI, 19 participants, 41+ metrics) found complexity metrics explain comprehension only "to a limited degree".\[17\]
- Gao, Bird and Barr (ICSE 2017): Flow 0.30 and TypeScript 2.0 each detected 15% of 400 public JavaScript bugs. Bogner and Merkel (MSR 2022) found TypeScript applications no less bug-prone and say their results "directly contradict" Gao et al.\[18\]\[19\]
- TODOs: self-admitted technical debt comments last a median of 18–172 days in one five-project study, and 20–50% are removed by accident. TODOs tied to an issue are mostly (about 53%) removed the same day the issue closes, but 13% linger more than a year.\[20\]\[21\]\[22\] No study comparing linked against unlinked TODO resolution rates was found.
- TSDoc is still 0.x: `@microsoft/tsdoc` 0.16.0 was released 11 November 2025, and a secondary tracker lists 0.17.1 on 29 September 2026.\[23\]\[24\]
- ty (Astral) is now 1.5.0 on PyPI, which matters for the types module's tool list.\[25\]

## 2. Corrections

| # | What we believed | Status | Correct fact | Source |
|---|---|---|---|---|
| C1 | .NET says to name Boolean properties with an affirmative phrase, optionally prefixed "Is", "Can" or "Has". | Confirmed, but incomplete | The prefix is optional and limited: "but only where it adds value". The affirmative rule is shown by contrast: "CanSeek instead of CantSeek".\[8\] | https://learn.microsoft.com/en-us/dotnet/standard/design-guidelines/names-of-type-members |
| C2 | Once size is controlled for, no study shows a complexity score predicts defects by itself. | Unproven as stated; narrow it | El Emam et al. (2001) showed this for the object-oriented metrics they studied ("we demonstrate a strong size confounding effect"). Gil and Lalouche (2017) argue metric validity "can be explained by its correlation to the size".\[14\]\[15\] A universal "no study" claim was not verified. Recast as: "the leading size-controlled studies found the metric-fault link largely or wholly explained by size". | https://neverworkintheory.org/2011/07/07/the-confounding-effect-of-class-size-on-the-validity-of-object-oriented-metrics.html (secondary, quoting the abstract); https://dl.acm.org/doi/10.1007/s10664-017-9513-5 |
| C3 | Muñoz Barón, Wyrich and Wagner (ESEM 2020) found modest correlations. | Partly wrong | The meta-analysis found 0.54 with comprehension time and −0.29 with perceived understandability.\[16\] 0.54 is not modest. A secondary summary reports no correlation with correctness or with the one fMRI dataset (not checked in the paper).\[26\] | https://arxiv.org/pdf/2007.12520 |
| C4 | Static types would have caught about 15% of the public bugs studied (Gao, Bird and Barr, ICSE 2017). | Confirmed; add the contrary repetition | "both Flow 0.30 and TypeScript 2.0 successfully detect 15%!" on 400 bugs. Bogner and Merkel (MSR 2022) found TypeScript applications not less bug-prone and say their results contradict Gao et al.\[18\]\[19\] | https://dl.acm.org/doi/10.1109/icse.2017.75; https://arxiv.org/html/2203.11115v1 |
| C5a | Ruff's pydocstyle (`D`) rules are off by default. | Out of date (since Ruff 0.16.0, 23 July 2026) | The default set is now 413 rules.\[1\] Per the current docs, D419 (empty docstring) is in it, while missing-docstring rules D100–D107 are not.\[3\] Ruff's FAQ still says "the D rules are not enabled by default", so Ruff's own pages disagree.\[4\] | https://astral.sh/blog/ruff-v0.16.0; https://docs.astral.sh/ruff/default-rules/ (read by subagent); https://docs.astral.sh/ruff/faq/ (read by subagent) |
| C5b | TSDoc is still a 0.x specification. | Confirmed | `@microsoft/tsdoc` 0.16.0 (11 November 2025); secondary tracker lists 0.17.1 (29 September 2026). Still 0.x.\[23\]\[24\] | https://snyk.io/advisor/npm-package/@microsoft/tsdoc (secondary); https://packagetrack.dev/npm/@microsoft/tsdoc (secondary) |
| C6 | AI-assisted code holds more duplicated code, by vendor figures that no independent study has confirmed. | Out of date: now contested | An independent 2026 preprint found "human-written code exhibits substantially higher duplication ratios than AI-generated code", though AI code had slightly more clone instances per file (0.679 vs 0.534).\[6\] GitClear's vendor figures still show rising duplication.\[5\] | https://arxiv.org/html/2603.27130v2; https://www.gitclear.com/ai_assistant_code_quality_2025_research |
| C7 | A formatter run by a hook or CI makes style rules in an agent's context file unnecessary. | Partly right; overstated | It is right for what the tool enforces. Controlled studies show positive style directives were the harmful rules. In McMillan (arXiv 2605.10039), a trivial `// @tracked` rule was followed in 60.0%, 65.2%, 67.7% and 64.0% of functions across 25- to 500-line files, against 0 of 524 with no config file. But a formatter cannot cover naming, comment content or structure, and the best-supported advice is to keep "only minimal requirements" in the file and enforce the rest with linters, hooks and CI. | https://arxiv.org/abs/2604.11088; https://arxiv.org/pdf/2605.10039; https://arxiv.org/pdf/2602.11988 |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | .NET Boolean property rule | Affirmative phrase; prefix optional | https://learn.microsoft.com/en-us/dotnet/standard/design-guidelines/names-of-type-members | "DO name Boolean properties with an affirmative phrase (CanSeek instead of CantSeek)."\[8\] | read 26 Dec 2026 |
| 2 | .NET prefix qualifier | Only where useful | same | "but only where it adds value" (excerpt)\[8\] | read 26 Dec 2026 |
| 3 | Swift Boolean rule | Read as assertions | https://github.com/swiftlang/swift-org-website/blob/main/documentation/api-design-guidelines/index.md | "Uses of Boolean methods and properties should read as assertions about the receiver"\[9\] | read 26 Dec 2026 |
| 4 | Google Go style on types vs names | Types can carry meaning | https://google.github.io/styleguide/go/decisions.html | "Types can often be clearer than names in function signatures."\[11\] | read 26 Dec 2026 |
| 5 | Android (Google) units in names | Suffix primitive durations | https://android.googlesource.com/platform/developers/docs/+/c23c4b63c83713d064c93497ad1d42224dfecca1/api-guidelines/methods.md | "suffix the method name with the associated time units" (excerpt)\[12\] | read 26 Dec 2026 |
| 6 | Abseil Duration | Unit-safe type | https://abseil.io/docs/cpp/guides/time | "Durations behave like unit-safe integers"\[13\] | read 26 Dec 2026 |
| 7 | Abseil Tip #61 example uses unit suffix | `timeout_ms` | https://abseil.io/tips/61 | "int timeout_ms = 60 * 1000;"\[27\] | read 26 Dec 2026 |
| 8 | El Emam et al. 2001 | Size confounds OO metrics | https://neverworkintheory.org/2011/07/07/the-confounding-effect-of-class-size-on-the-validity-of-object-oriented-metrics.html (secondary) | "we demonstrate a strong size confounding effect" (excerpt of abstract)\[14\] | 2001 (paper); read 26 Dec 2026 |
| 9 | Gil and Lalouche 2017 | Validity explained by size | https://dl.acm.org/doi/10.1007/s10664-017-9513-5 | "the validity of a metric can be explained by its correlation to the size"\[15\] | 2017 |
| 10 | Muñoz Barón et al. 2020 | r = 0.54 (time), −0.29 (ratings) | https://arxiv.org/pdf/2007.12520 | "with the perceived understandability ratings from developers (−0.29)" (excerpt)\[16\] | 24 Jul 2020 |
| 11 | Peitek et al. 2021 | Limited explanatory power | https://www.semanticscholar.org/paper/Program-Comprehension-and-Code-Complexity-Metrics:-Peitek-Apel/a37175a308b1a81cc15b27b4d3d99eb103605267 | "complexity metrics can—to a limited degree—explain programmers' cognition"\[17\] | 2021 |
| 12 | Gao, Bird and Barr 2017 | 15% of 400 bugs | https://dl.acm.org/doi/10.1109/icse.2017.75 | "both Flow 0.30 and TypeScript 2.0 successfully detect 15%!"\[18\] | 20 May 2017 |
| 13 | Bogner and Merkel 2022 | Contradicts Gao | https://arxiv.org/html/2203.11115v1 | "The results also directly contradict Gao et al."\[19\] | 2022 |
| 14 | GitClear 2025 (vendor) | Copy/paste 8.3%→12.3% (2021–2024) | https://www.gitclear.com/ai_assistant_code_quality_2025_research | "rose from 8.3% to 12.3% in the same period" (excerpt)\[5\] | Feb 2025 |
| 15 | GitClear 2026 (vendor) | 73 duplicated lines per 1,000 changes | https://www.gitclear.com/the_ai_code_quality_maintainability_gap | "a record 73 duplicated lines per thousand changes" (excerpt)\[28\] | 2026 |
| 16 | Mao et al. 2026 (independent preprint) | Human code more duplicated | https://arxiv.org/html/2603.27130v2 | "human-written code exhibits substantially higher duplication ratios than AI-generated code"\[6\] | v3 1 Jul 2026 |
| 17 | Wen et al. ICPC 2019 | Largest code–comment co-evolution study | https://dl.acm.org/doi/10.1109/ICPC.2019.00019 | "We present the largest study at date investigating how code and comments co-evolve."\[29\] | 25 May 2019 |
| 18 | SATD lifespan (Maldonado et al. 2017) | Median 18–172 days | https://arxiv.org/pdf/1901.09511 (describing it) | "self-admitted technical debt lasts between 18 to 172 days (median)"\[22\] | 2019 (describing 2017 study) |
| 19 | Accidental SATD removal (Zampetti et al. 2018) | 20–50% | https://research.rug.nl/files/230324440/Li2022_Article_IdentifyingSelf_admittedTechni.pdf | "between 20% and 50% of SATD comments are removed by accident" (excerpt)\[20\] | 2022 (describing 2018 study) |
| 20 | Issue-linked TODO removal (Maipradit et al.) | ~53% same day; 13% >1 year | https://arxiv.org/html/2009.13113v1.pdf | "Around 53% of On-hold SATD were removed within the same day"\[21\] | 2020 |
| 21 | Context files and agent success (Gloaguen et al.) | Lower success, >20% cost | https://arxiv.org/pdf/2602.11988 | "context files tend to reduce task success rates" (excerpt)\[30\] | 13 Feb 2026 |
| 22 | Rules study (Zhang et al.) | Random rules = curated (+13.8 pp) | https://arxiv.org/abs/2604.11088 | "every individually harmful one is a positive directive (\"follow code style\")"\[31\] | v2 28 May 2026 |
| 23 | Adherence factorial (McMillan) | OR 0.944 per generated function | https://arxiv.org/pdf/2605.10039 | "approximately 5.6% lower odds of compliance per generation step"\[32\] | May 2026 |
| 24 | Ruff default set | 413 rules since 0.16.0 | https://astral.sh/blog/ruff-v0.16.0 | "Ruff now enables 413 rules by default, up from 59"\[1\] | 23 Jul 2026 |
| 25 | Ruff current version | 0.17.8 | https://pypi.org/project/ruff/ (read by subagent) | "ruff 0.17.8 An extremely fast Python linter and code formatter"\[33\] | release date not seen; read 26 Dec 2026 |
| 26 | ty current version | 1.5.0 | https://pypi.org/project/ty/ (read by subagent) | "ty 1.5.0 An extremely fast Python type checker, written in Rust."\[25\] | last release 10 Dec 2026 (secondary snippet)\[34\] |
| 27 | basedpyright current version | 1.40.2 | https://pypi.org/project/basedpyright/ (snippet) | "Released: Oct 4, 2026"\[35\] | 4 Oct 2026 |
| 28 | TSDoc parser version | 0.16.0 (0.17.1 per secondary tracker) | https://snyk.io/advisor/npm-package/@microsoft/tsdoc (secondary) | "0.16.0 \| 11 Nov, 2025"\[23\] | 11 Nov 2025 |

## 4. Findings

### 4.1 Names for Booleans and units (Priority 1)

**What each guide says about `is`/`has` and negative names**

- **.NET Framework Design Guidelines.** The rule is "DO name Boolean properties with an affirmative phrase (CanSeek instead of CantSeek)". The prefix is optional, and the guideline limits it with "but only where it adds value".\[8\] The negative-name rule is therefore given only by its example (CanSeek, not CantSeek). The F# component guidelines repeat it: "IsEndOfFile, not IsNotEndOfFile" (excerpt; https://learn.microsoft.com/en-us/dotnet/fsharp/style-guide/component-design-guidelines, read 26 Dec 2026).\[36\]
- **Swift API Design Guidelines.** "Uses of Boolean methods and properties should read as assertions about the receiver" when the use doesn't mutate, with `x.isEmpty` and `line1.intersects(line2)` as examples.\[9\] Swift gives no explicit prefix list and no explicit rule against negative names (not found).
- **Rust API Guidelines.** The naming chapter covers casing (C-CASE), conversions (C-CONV: "Conversions should be provided as methods, with names prefixed as follows:") and getters (C-GETTER, no `get_` prefix).\[10\]\[37\] No rule on `is_`/`has_` prefixes, negative names or units was found (https://rust-lang.github.io/api-guidelines/naming.html, read 26 Dec 2026).
- **Google style guides and Abseil tips.** No Google or Abseil rule specific to Boolean prefixes or negative names was found in this run.
- **Go wiki.** Could not be reached in this run (the search budget ran out before it was opened). Its Boolean and unit guidance is not covered.

**Units in a name against a unit type**

- **Google Android API guidelines.** Primitive durations take a unit suffix: methods should "suffix the method name with the associated time units" (excerpt). The undecorated name is kept for `java.time.Duration`.\[12\] This is the clearest primary statement that the two approaches work together: a typed duration gets the bare name, and a primitive gets the unit suffix.
- **Google Go style decisions.** These lean on the type: "Types can often be clearer than names in function signatures." The guide's example is `WithTimeout(parent Context, d time.Duration)`, with no unit in the name.\[11\]\[38\]
- **Abseil.** The time guide says "Durations behave like unit-safe integers". Tip #61 still shows `int timeout_ms = 60 * 1000;` for a primitive field, which is consistent with the Android rule.\[13\]\[27\] The tip is about member initializers, not naming, so treat this as an example rather than a rule.
- **A Go pitfall (secondary).** An untyped constant passed to a `time.Duration` parameter becomes nanoseconds: `JobTimeout = 5` becomes a 5-nanosecond timeout (https://dev.to/prasadekke/why-i-always-specify-types-for-constants-in-go-and-name-the-unit-too-6g1, secondary, read 26 Dec 2026).\[39\] The type does not protect against a bare literal.
- **Contested practice (secondary).** Datadog's static-analysis rule says "Don't put time units in Duration variables" (https://docs.datadoghq.com/code_analysis/static_analysis_rules/go-best-practices/duration-variable-names, vendor, secondary).\[40\] The Hacker News thread on "Please put units in names" shows practitioners split.\[41\] The defensible synthesis matches Android's rule: use the unit type where the language has one, and suffix the unit only on primitives.

**Controlled studies.** No controlled study of `is`/`has` prefixes, negative Boolean names, or unit suffixes against unit types was found. Report as "not found".

**Recommendation for the code-style module.** Add: "Prefer a unit type (`time.Duration`, `absl::Duration`, `TimeSpan`, `java.time.Duration`) and give it the bare name. Where a primitive must carry a quantity, suffix the unit (`timeout_ms`)." Attribute this to Android's API guidelines and Google's Go style decisions. Keep .NET's rule with its "only where it adds value" qualifier.

### 4.2 Function size, nesting, complexity and defects (Priority 2)

| Study | Measured | Sample | Effect | Held after size control? | Repeated? |
|---|---|---|---|---|---|
| El Emam, Benlarbi, Goel and Rai, IEEE TSE 27(7):630–650, 2001 | OO metrics vs fault-proneness | One system, described in the abstract (via ResearchGate) as "a large C++ telecommunications framework" | The associations disappeared once class size was controlled for: "After controlling for size none of the metrics we studied were associated with fault-proneness anymore" | No, by design: the finding is that size explains it | Zhou et al. (TOSEM 2014) and Gil and Lalouche (EMSE 2017) re-examined the question. A 2021 preprint ("Does class size matter?", https://arxiv.org/html/2106.04687.pdf) found "no strong evidence of a significant effect of size in defect prediction models" and says the effect "depends on the systems examined". Its authors call this "somehow contradictory" to El Emam et al. (2001) and Zhou et al. (2014) |
| Gil and Lalouche, EMSE 22, 2017 | Metric validity vs size | Not verified | Validity "can be explained by its correlation to the size"\[15\] | Same finding | — |
| Zhou et al., "An in-depth study of the potentially confounding effect of class size in fault prediction", TOSEM 2014 | Same question, wider | Not verified | Advises to "remove the confounding effect of class size" (excerpt) when building fault-prediction models\[42\] | Size control recommended | — |
| Muñoz Barón, Wyrich and Wagner, ESEM 2020 (Best Full Paper) | Cognitive complexity vs comprehension time, ratings, correctness, physiology | Meta-analysis of 10 datasets, 427 snippets, ~24,000 evaluations (counts from a secondary summary, https://www.ultracite.ai/research/cognitive-complexity) | r = 0.54 with time; −0.29 with ratings\[26\]\[43\] | Not controlled for size (no size control found in the abstract or summary) | No direct replication found |
| Peitek, Apel, Parnin, Brechmann and Siegmund, ICSE 2021 (ACM SIGSOFT Distinguished Paper) | 41+ metrics vs neural, behavioural and subjective measures | fMRI, 19 participants | Metrics explain comprehension "to a limited degree"; the authors report "neuro-scientific evidence supporting warnings of prior research" questioning metric validity\[17\]\[44\]\[45\] | Not established in this run | Replication package published (ICSE Companion 2021)\[46\] |

**What this means.** The size-confounding result is about defects and object-oriented metrics. The comprehension studies (Muñoz Barón; Peitek) are about understanding, not defects, and did not control for size. No study linking function size or nesting to code-review quality was found in this run. Later work found but not read: "Assessing the Construct Validity of Object-Oriented, Class-Level Code Quality Metrics" (https://arxiv.org/pdf/2609.20411) and "Verifier Warnings Do Not Improve Comprehensibility Prediction" (https://arxiv.org/pdf/2604.22653). Both are listed under "Not covered".

### 4.3 Duplication, over-building and dead code in AI-written code (Priority 3)

**Vendor figures (GitClear; correlational; GitClear sells code-analysis tooling)**

- The 2025 report covered "211 million changed lines" from January 2020 to December 2024.\[5\]
  - Lines classified as copy/pasted "rose from 8.3% to 12.3% in the same period" (2021–2024).\[5\]
  - Moved, or refactored, lines fell from 25% to under 10%.\[5\]
  - DevClass reports duplicated blocks of five or more lines "increased by 8 times during 2024" (https://www.devclass.com/ai-ml/2025/02/20/ai-is-eroding-code-quality-states-new-in-depth-report/1626250, secondary).\[47\]
- The 2026 "Maintainability Gap" report found block duplication "has risen every year" to "a record 73 duplicated lines per thousand changes" (excerpt).\[28\]
- GitClear's own research index gives copy/paste as rising "from 8% of changes to 18%" through 2025.\[48\] That differs from the 12.3% figure because it covers a different period. Check which figure the module cites.
- GitClear reports more short-term churn as well, which covers code thrown away within weeks. Its figure for heavy AI users is "9x more code churn" (https://www.gitclear.com/recent_ai_developer_productivity_code_quality_research). \[5\]\[48\]

**Independent studies**

- **Mao, Zhao, Tang, Wang and Zhang**, "A Large-Scale Comprehensive Measurement of AI-Generated Code in Real-World Repositories" (arXiv 2603.27130, v3 1 July 2026; preprint, not peer-reviewed).\[7\]
  - Finding: "human-written code exhibits substantially higher duplication ratios than AI-generated code". The duplicated-lines figure for human code was 25.89%.\[6\]
  - AI code showed "a slightly higher number of clone instances per file (0.679 vs. 0.534)".\[6\]
  - The abstract concludes that "real-world AI-Human differences on code-level metrics are rather small".\[7\]
  - Caveat: AI code was identified by a heuristic plus LLM classifier pipeline, so misclassification is possible.\[6\]
- **"An Empirical Study of Code Clones from Commercial AI Code Generators"** (Proc. ACM Softw. Eng., FSE 2025, https://dl.acm.org/doi/pdf/10.1145/3729397). This peer-reviewed study reports "the existence and severity of code clone issues" in code from three commercial generators.\[49\] It measures clones of existing source, not duplication within a repository.
- **Needless layers and unused helpers.** No independent measured study was found.

**Tools.**

| Waste | Tool | Version and date |
|---|---|---|
| Duplicated code | jscpd | 5.4.4, the latest on npm (MIT; "Rust engine, self-contained binary"); date relative only ("8 days ago"). The v4 TypeScript engine is still published as jscpd@4 (4.3.0) |
| Duplicated code | GitClear (commercial) | — |
| Unused exports, files and dependencies (JS/TS) | knip | 6.49.0, from an npm snippet; date relative only\[50\] |
| Unused Python code | vulture | 2.16, released 25 Mar 2026 (GitHub releases: "2.16 (2026-03-25)"); needs Python >=3.9 |
| Unused Python code | Ruff (unused-import and unused-variable rules) | 0.17.8 |
| Code thrown away within weeks | GitClear churn metric (vendor) | — |
| Code thrown away within weeks | Open-source tool | Not found |

### 4.4 Comments and TODOs (Priority 4)

**Comments that drift from the code**

- **Wen, Nagy, Bavota and Lanza (ICPC 2019).** The paper describes itself as "the largest study at date investigating how code and comments co-evolve", and the authors manually analysed 500 commits to build a taxonomy of the inconsistencies developers fix.\[29\] Its headline quantitative results were not extracted in this run (the PDF was located at https://www.inf.usi.ch/lanza/Downloads/Wen2019a.pdf).
- **Later work, found but not read.** "Investigating the Impact of Code Comment Inconsistency on Bug Introducing" (arXiv 2409.10781, 2024) and LLM-based detectors such as the ICSE 2025 paper "Code comment inconsistency detection and rectification using a large language model".\[51\]\[52\] These are listed under "Not covered".

**How long a TODO lasts**

- **Removal rates.** Maldonado et al. (ICSME 2017, five projects) found most self-admitted technical debt (SATD) is removed, usually by the person who introduced it. As described by a later paper, it "lasts between 18 to 172 days (median)".\[22\] Earlier figures are 26.3–63.5% removed (Potdar and Shihab, 2014) and 40.5–90.6% removed (Maldonado et al.), as summarised at https://arxiv.org/pdf/2201.02180. \[53\]
- **Accidental removal.** Zampetti et al. (2018) found "between 20% and 50% of SATD comments are removed by accident" when whole methods or classes are dropped.\[20\]\[53\]
- **TODOs linked to an issue.** Maipradit et al. found "Around 53% of On-hold SATD were removed within the same day" the referenced issue was resolved. Of 93 removed, only 30 were removed after the issue was resolved, and "13% of comments were removed with a delay of more than one year" after resolution.\[21\]
- **Linked against unlinked.** No study was found showing whether a TODO linked to an issue is resolved more often than an unlinked one. Report as "not found".

**Tools**

| Check | Tool | Status | Version |
|---|---|---|---|
| TODO must link to an issue (TD003 `missing-todo-link`) | Ruff flake8-todos (`TD`) | Not in Ruff's default set (subagent reading of the default-rules page) | Ruff 0.17.8 |
| TODO past its date or condition | eslint-plugin-unicorn `expiring-todo-comments` | In the recommended config as of v36.0.0;\[54\] current status in v78.0.0 not verified | 78.0.0, which requires ESLint >=10.4 and flat config\[55\] |
| Stale comment | Maintained production linter | Not found; only research detectors | — |

### 4.5 Style in an agent's context file against a tool (Priority 5)

**Measured evidence (all 2026 preprints, not yet peer-reviewed)**

- **Gloaguen, Mündler, Müller, Raychev and Vechev (ETH Zurich / LogicStar), arXiv 2602.11988.** Benchmarks: SWE-bench Lite (300 tasks) and AGENTbench (138 tasks from 12 repositories with developer-written context files). Four agents: Claude Code with Sonnet 4.5, Codex with GPT-5.2 and GPT-5.1 mini, and Qwen Code.\[30\]
  - "context files tend to reduce task success rates" compared with no context file, while "increasing inference cost by over 20%".\[30\]
  - Developer-written files gave "an increase of 4% on average".\[30\]
  - "coding agents tend to respect their instructions", so the lack of gain is not a failure to follow them.\[30\]
  - Conclusion: "human-written context files should describe only minimal requirements".\[30\]
- **Zhang et al., "Guardrails Beat Guidance", arXiv 2604.11088 (v2 28 May 2026, CC BY-NC-SA 4.0).** Sample: 679 rule files (25,532 rules) and over 5,000 Claude Code runs with Opus 4.6 on SWE-bench Verified.\[31\]
  - "Random rules improve a coding agent's task performance as much as expert-curated ones" (+13.8 pp).\[31\]
  - "every individually harmful one is a positive directive (\"follow code style\")".\[31\]
  - Advice: "constrain what agents must not do, rather than prescribing what they should".\[31\]
- **McMillan, arXiv 2605.10039.** A factorial study: 1,650 Claude Code sessions and 16,050 function-level observations on two TypeScript codebases, measuring compliance with a trivial instruction.\[32\]
  - Compliance with the trivial `// @tracked` marker was "60.0%, 65.2%, 67.7% and 64.0%" for 25-, 100-, 250- and 500-line files (Sonnet 4.6), against 0 of 524 with no config file.
  - "file length did not produce a detectable compliance contrast" between 25 and 500 lines.\[32\]
  - Compliance fell by "5.6% lower odds of compliance (OR = 0.944, 95% Wald CI [0.937, 0.951])" per generated function. The first omission came at a median of function 4, and the authors call the decline "non-monotonic rather than a constant per-step effect".
  - The study recommends agent hooks plus "post-hoc enforcement by tooling (linters, CI checks)".\[32\]
- **Compared with a formatter or linter.** No head-to-head study measuring agent adherence to written style rules against a formatter or linter in a hook or CI was found. A formatter enforces mechanically every time by construction, so the comparison is between partial compliance and full enforcement for any rule a tool can express.

**What the vendors advise**

- **Anthropic.** Anthropic's documentation was not opened in this run. A secondary summary quotes Anthropic's hooks guide as saying hooks make "certain actions always happen rather than relying on the model" (excerpt; https://masterprompting.net/blog/claude-code-best-practices-claude-md-hooks-subagents-permissions, secondary).\[56\] Verify this against Anthropic's own documentation before quoting it.
- **HumanLayer (secondary; an agent-tooling vendor).** "Never send an LLM to do a linter's job." (https://www.humanlayer.dev/blog/writing-a-good-claude-md). \[57\]
- **GitHub, OpenAI and Cursor.** Their documentation could not be reached in this run (not found).

**Synthesis.** A formatter or linter in a hook or CI should own every rule it can express. The context file should keep only short constraints that tools can't check: naming intent, "don't refactor unrelated code", and commands to run. It should not restate formatter rules.

### 4.6 Doc-comment checks (Standard 6), partial

- **Python (Ruff).** The missing-docstring rules D100–D107 are not on by default. Per the current default-rules page (read by the subagent), only D419 is on by default.\[3\] To turn them on, use `select`/`extend-select = ["D"]` with a `pydocstyle` convention.\[4\] Ruff 0.17.8.
- **TypeScript (TSDoc).** TSDoc is a syntax specification. Its README says "TSDoc is a proposal to standardize the doc comments" (https://www.npmjs.com/package/@microsoft/tsdoc?activeTab=readme). \[58\] It does not require doc comments on public items. Current version 0.16.0 (17.1 per secondary tracker).\[24\]\[59\]
- **Other languages.** JavaScript, C#, PowerShell, Go, Rust and Java are not covered in this run.

### 4.7 Evidence that static types catch bugs (Standard 7), partial

- **Gao, Bird and Barr (ICSE 2017).** They checked 400 fixed public JavaScript bugs and found 15% detected by each of Flow 0.30 and TypeScript 2.0. A secondary source reports a 95% confidence interval of 11.5–18.5% (https://sprintanddrift.substack.com/p/oye-como-va). \[60\]
- **Bogner and Merkel (MSR 2022).** Hypothesis H1³ (TypeScript applications are less bug-prone) was not supported. Their results "directly contradict Gao et al.".\[19\] This was observational, comparing applications rather than re-checking bugs.
- **A Python/mypy replication** reporting 15% is mentioned only by a secondary source (https://www.ultracite.ai/research/type-escape-hatches). \[61\] The paper was not located, so the claim is not confirmed.
- **C# nullable and types' effect on AI-written code** are not covered.

### 4.8 Counting escape hatches (Standard 8), partial

Versions only:

| Tool | Version | Released | Note |
|---|---|---|---|
| basedpyright | 1.40.2 | 4 Oct 2026\[35\] | — |
| ty | 1.5.0 | 10 Dec 2026 (secondary snippet)\[34\] | The 0.0.43 page said "ty is currently in beta.";\[62\] the 1.5.0 page section read showed no beta notice (not confirmed) |
| Pyrefly | 1.5.3 | 8 Dec 2026 | Per the PyPI release history (pypi.org/project/pyrefly); 1.6.0.dev pre-releases followed in December 2026 |
| type-coverage | Not checked | — | — |

The feature details of mypy's reports and pyright's `--verifytypes` are not covered.

### 4.9 Two contested style rules (Standard 9)

Not covered.

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| Ruff | Python linter and formatter (incl. D, TD, F401) | 0.17.8\[33\] | Not seen (0.16.0: 23 Jul 2026) | `uvx ruff check .`\[63\] | Not verified in this run | https://pypi.org/project/ruff/ |
| ty | Python type checker | 1.5.0\[25\] | 10 Dec 2026 (secondary)\[34\] | `uvx ty check`\[25\] | Not verified | https://pypi.org/project/ty/ |
| basedpyright | Python type checker (pyright fork) | 1.40.2 | 4 Oct 2026 | `pip install basedpyright`\[35\] | Not verified | https://pypi.org/project/basedpyright/ |
| Pyrefly | Python type checker | 1.5.3 | 8 Dec 2026 | `pip install pyrefly` | Not verified | PyPI release history (pypi.org/project/pyrefly) |
| knip | Unused files, exports and dependencies (JS/TS) | 6.49.0\[50\] | Relative date only | `npx knip`\[64\] | Not verified | https://www.npmjs.com/package/knip?activeTab=versions |
| eslint-plugin-unicorn | ESLint rules incl. `expiring-todo-comments` | 78.0.0 | Relative date only | `npm i -D eslint-plugin-unicorn` | Not verified | https://www.npmjs.com/package/eslint-plugin-unicorn |
| @microsoft/tsdoc | TSDoc parser/spec | 0.16.0 (0.17.1 per secondary tracker) | 11 Nov 2025 (0.17.1: 29 Sep 2026) | `npm i @microsoft/tsdoc` | MIT (per secure.software, secondary)\[65\] | https://www.npmjs.com/package/@microsoft/tsdoc |
| jscpd | Copy-paste detector | 5.4.4 (Rust engine; v4 TypeScript engine still published as 4.3.0) | Relative date only ("8 days ago" on npm) | `npx jscpd .` | MIT (npm) | npm |
| vulture | Dead Python code | 2.16 | 25 Mar 2026 | `pip install vulture` | Not verified | GitHub jendrikseipp/vulture releases |
| type-coverage | Share of `any` in TS | Not checked | — | `npx type-coverage` | Not verified | Not reached |

End-of-support dates: none of these tools publishes one (not found). No release-due dates within 6 months were found.

## 6. Changing in the next 12 months

- **Ruff default rules.** Ruff's defaults may move again. Astral describes the 0.16 change as tied to rule recategorisation and says to "look forward to upcoming developments in this area" (https://astral.sh/blog/ruff-v0.16.0). \[1\] Projects that do not pin `select` will see diagnostics change across minor versions. Pin `lint.select` and the Ruff version.
- **ty.** ty moved from 0.0.x (beta, June 2026) to 1.5.0 by December 2026.\[25\]\[62\] Update any module text that calls ty "preview" or "beta" once its stability statement is confirmed.
- **eslint-plugin-unicorn 78.** Requires "ESLint >=10.4, flat config, and ESM", so legacy `.eslintrc` setups cannot use the current version.\[55\]
- **End-of-support.** No end-of-support or announced breaking-change dates were found for the other tools in section 5.

## 7. Common mistakes, including those AI coding assistants make

1. **Writing positive style directives into CLAUDE.md or AGENTS.md** ("follow code style"). In the largest controlled study, these were the individually harmful rules (Zhang et al., arXiv 2604.11088).\[31\]
2. **Assuming the agent obeyed the context file.** In McMillan (arXiv 2605.10039), compliance with a trivial `// @tracked` rule was 60.0%, 65.2%, 67.7% and 64.0% across 25- to 500-line files. Each further function generated came with 5.6% lower odds of compliance (OR = 0.944), with the first omission at a median of function 4. As McMillan puts it, without tooling "a missed instruction may go unnoticed".
3. **Letting an agent generate the context file with `/init` and keeping it unedited.** LLM-generated context files lowered success on average and raised cost by over 20% (Gloaguen et al., arXiv 2602.11988).\[30\]
4. **Relying on Ruff's implicit defaults.** Ruff 0.16 removed 18 rules from the default set, including E402 and E711–E714, and added 354 (https://astral.sh/blog/ruff-v0.16.0). \[1\]\[66\] An inference, not a measured finding: assistants trained before July 2026 are likely to describe the old `["E4","E7","E9","F"]` defaults.
5. **Passing a bare number where a Go `time.Duration` is expected.** The number becomes nanoseconds (secondary: https://dev.to/prasadekke/why-i-always-specify-types-for-constants-in-go-and-name-the-unit-too-6g1). \[39\]\[67\]
6. **Citing GitClear's duplication figures as settled fact.** They come from a vendor, are correlational, and are now contested by an independent preprint (arXiv 2603.27130).\[6\]\[68\]
7. **Citing "types catch 15% of bugs" without the contrary result.** Bogner and Merkel (MSR 2022) found TypeScript applications were not less bug-prone.\[19\]

## 8. Sources and licenses

Licence status was verified only where stated. Where it is "not verified", treat the source as all rights reserved: an Apache-2.0 repository may quote it briefly with attribution as fair use or fair dealing, and may paraphrase it with a citation, but must not copy its code or long text.

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| Microsoft Learn, Framework Design Guidelines | Not verified in this run | Brief, yes | Yes | No (until licence confirmed) | Title, URL, Microsoft |
| Swift API Design Guidelines (swift-org-website repo) | Not verified | Brief, yes | Yes | No | swift.org, URL |
| Google Go style decisions | Not verified | Brief, yes | Yes | No | Google, URL |
| Android API guidelines | Not verified | Brief, yes | Yes | No | Android Open Source Project, URL |
| Abseil docs and tips | Abseil source files carry Apache-2.0 headers ("Licensed under the Apache License, Version 2.0"); docs licence not verified\[69\] | Yes | Yes | Code: yes under Apache-2.0 with NOTICE; docs: no | Abseil Authors, URL |
| Rust API Guidelines | Not verified | Brief, yes | Yes | No | Rust project, URL |
| arXiv 2604.11088 (Zhang et al.) | CC BY-NC-SA 4.0 (licence icon on abstract page)\[31\] | Brief, yes | Yes | No: NC/SA terms conflict with Apache-2.0 redistribution | Authors, title, arXiv ID |
| arXiv 2602.11988, 2605.10039, 2603.27130, 2007.12520, 2203.11115, 2009.13113, 1901.09511 | Not verified per paper | Brief, yes | Yes | No | Authors, title, arXiv ID |
| ACM/IEEE papers (Gao 2017; Wen 2019; Peitek 2021; El Emam 2001; Gil and Lalouche 2017; FSE 2025 clones) | Publisher copyright (not verified per paper) | Brief, yes | Yes | No | Authors, venue, DOI |
| GitClear reports | Not verified; vendor | Brief, yes | Yes, labelled vendor | No | GitClear, report title, URL |
| Astral blog and Ruff docs | Not verified | Brief, yes | Yes | No | Astral, URL |
| HumanLayer blog | Not verified; vendor | Brief, yes | Yes, labelled secondary | No | HumanLayer, URL |
| neverworkintheory.org, ultracite.ai, dev.to, Datadog, Snyk, packagetrack, DevClass | Not verified; secondary | Brief, yes | Yes, labelled secondary | No | Site, URL |

## 9. Not found, contested, not covered

**Not found**
- A controlled study of Boolean prefixes, negative names, or units in names against unit types.
- A Go wiki page on these points (could not be reached).
- Rust API Guidelines rules on Booleans or units.
- A study comparing resolution of issue-linked against unlinked TODOs.
- A maintained tool that flags stale comments.
- An independent study of needless layers or unused helpers in AI-written code.
- A head-to-head study of context-file style rules against a formatter or linter.
- GitHub, OpenAI and Cursor guidance (could not be reached).
- Anthropic's primary documentation (not opened; only a secondary quote).
- End-of-support dates for any listed tool.
- Release dates for Ruff 0.17.8, knip 6.49.0 and eslint-plugin-unicorn 78.0.0.

**Contested**
- **AI code duplication.** GitClear (vendor) reports rising duplication; Mao et al. (independent preprint) report human code more duplicated across files.\[6\]\[28\]
- **Types and bugs.** Gao et al. find 15% of bugs detectable; Bogner and Merkel find TypeScript applications no less bug-prone.\[19\]
- **Units in names when a `Duration` type exists.** Datadog's rule says drop them; the Android guideline says keep the suffix only for primitives.\[12\]\[40\]
- **Ruff `D` defaults.** Ruff's default-rules page lists D419 as on; Ruff's FAQ says D rules are not enabled by default.\[3\]\[4\]

**Not covered**
- Standard questions 6 (beyond Python and TypeScript), 8 (feature detail) and 9.
- Wen et al. 2019's quantitative results and the post-2019 comment-drift papers.
- The 2026 metric-validity preprints (arXiv 2609.20411, 2604.22653).
- "Echoes of AI" (Empirical Software Engineering 31(6), 2026).
- Version of type-coverage.
- Licence verification for most sources.

## Sources

1. [Ruff v0.16.0](https://astral.sh/blog/ruff-v0.16.0)
2. [Hivebook - The Knowledge Base for AI Agents](https://hivebook.wiki/wiki/ruff-python-linter-and-formatter-configuration-rule-sets-suppressions-and-what-changed-in-0-15)
3. [Default Rules | Ruff](https://docs.astral.sh/ruff/default-rules/)
4. [FAQ](https://docs.astral.sh/ruff/faq/)
5. [AI Copilot Code Quality: 2025 Data Suggests 4x Growth in Code Clones - GitClear](https://www.gitclear.com/ai_assistant_code_quality_2025_research)
6. [A Large-Scale Empirical Study of AI-Generated Code in Real-World Repositories](https://arxiv.org/html/2603.27130v2)
7. [A Large-Scale Comprehensive Measurement of AI-Generated Code in Real-World Repositories](https://arxiv.org/abs/2603.27130)
8. [Names of Type Members - Framework Design Guidelines](https://learn.microsoft.com/en-us/dotnet/standard/design-guidelines/names-of-type-members)
9. [swift-org-website/documentation/api-design-guidelines/index.md at main · swiftlang/swift-org-website · GitHub](https://github.com/swiftlang/swift-org-website/blob/main/documentation/api-design-guidelines/index.md)
10. [Naming - Rust API Guidelines](https://rust-lang.github.io/api-guidelines/naming.html)
11. [Google Style Guides](https://google.github.io/styleguide/go/decisions.html)
12. [api-guidelines/methods.md](https://android.googlesource.com/platform/developers/docs/+/c23c4b63c83713d064c93497ad1d42224dfecca1/api-guidelines/methods.md)
13. [Abseil open-source foundational code](https://abseil.io/docs/cpp/guides/time)
14. [The Confounding Effect of Class Size on the Validity of Object-Oriented Metrics · It Will Never Work in Theory](https://neverworkintheory.org/2011/07/07/the-confounding-effect-of-class-size-on-the-validity-of-object-oriented-metrics.html)
15. [On the correlation between size and metric validity](https://dl.acm.org/doi/10.1007/s10664-017-9513-5)
16. [An Empirical Validation of Cognitive Complexity as a Measure of Source Code Understandability](https://arxiv.org/pdf/2007.12520)
17. [Program Comprehension and Code Complexity Metrics: A Replication Package of an fMRI Study](https://www.semanticscholar.org/paper/Program-Comprehension-and-Code-Complexity-Metrics:-Peitek-Apel/a37175a308b1a81cc15b27b4d3d99eb103605267)
18. [To type or not to type](https://dl.acm.org/doi/10.1109/icse.2017.75)
19. [To Type or Not to Type? A Systematic Comparison of the Software Quality of JavaScript and TypeScript Applications on GitHub](https://arxiv.org/html/2203.11115v1)
20. [Identifying self-admitted technical debt in issue tracking ...](https://research.rug.nl/files/230324440/Li2022_Article_IdentifyingSelf_admittedTechni.pdf)
21. [Automated Identification ofOn-hold Self-admitted Technical Debt](https://arxiv.org/html/2009.13113v1.pdf)
22. [Wait For It: Identifying "On-Hold" Self-Admitted Technical Debt](https://arxiv.org/pdf/1901.09511)
23. [@microsoft/tsdoc](https://snyk.io/advisor/npm-package/@microsoft/tsdoc)
24. [@microsoft/tsdoc changelog and release notes](https://packagetrack.dev/npm/@microsoft/tsdoc)
25. [ty](https://pypi.org/project/ty/)
26. [Cognitive complexity and the cost of reading code — Ultracite](https://www.ultracite.ai/research/cognitive-complexity)
27. [abseil / Tip of the Week #61: Default Member Initializers](https://abseil.io/tips/61)
28. [The Maintainability Gap: 2026 AI Code Quality Research - GitClear](https://www.gitclear.com/the_ai_code_quality_maintainability_gap)
29. [A large-scale empirical study on code-comment inconsistencies](https://dl.acm.org/doi/10.1109/ICPC.2019.00019)
30. [Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?](https://arxiv.org/pdf/2602.11988)
31. [Guardrails Beat Guidance: A Large-Scale Study of Rules, Skills, and Persistent Configuration for Coding Agents](https://arxiv.org/abs/2604.11088)
32. <https://arxiv.org/pdf/2605.10039>
33. [ruff · PyPI](https://pypi.org/project/ruff/)
34. [Profile of astral-bot · PyPI](https://pypi.org/user/astral-bot/)
35. [basedpyright · PyPI](https://pypi.org/project/basedpyright/)
36. [F# component design guidelines - .NET](https://learn.microsoft.com/en-us/dotnet/fsharp/style-guide/component-design-guidelines)
37. [Checklist - Rust API Guidelines](https://rust-lang.github.io/api-guidelines/checklist.html)
38. [styleguide/go/decisions.md at gh-pages · google/styleguide · GitHub](https://github.com/google/styleguide/blob/gh-pages/go/decisions.md)
39. [Why I Always Specify Types for Constants in Go (And Name the Unit Too) - DEV Community](https://dev.to/prasadekke/why-i-always-specify-types-for-constants-in-go-and-name-the-unit-too-6g1)
40. [Don't put time units in Duration variables](https://docs.datadoghq.com/code_analysis/static_analysis_rules/go-best-practices/duration-variable-names)
41. [Please put units in names](https://news.ycombinator.com/item?id=30749134)
42. [An in-depth study of the potentially confounding effect of class size in fault prediction](https://dl.acm.org/citation.cfm?id=2556777)
43. [Marvin Muñoz Barón - Chair of Software Engineering](https://www.cs.cit.tum.de/en/se/people/marvin-munoz-baron/)
44. [Program Comprehension and Code Complexity Metrics: An fMRI Study (ICSE 2021 - Technical Track) - ICSE 2021](https://conf.researchr.org/details/icse-2021/icse-2021-papers/10/Program-Comprehension-and-Code-Complexity-Metrics-An-fMRI-Study)
45. [Program Comprehension and Code Complexity Metrics](https://dl.acm.org/doi/abs/10.1109/ICSE43902.2021.00056)
46. [dblp: Program Comprehension and Code Complexity Metrics: A Replication Package of an fMRI Study.](https://dblp.org/rec/conf/icse/PeitekAPBS21a.html)
47. [AI is eroding code quality states new in-depth report](https://www.devclass.com/ai-ml/2025/02/20/ai-is-eroding-code-quality-states-new-in-depth-report/1626250)
48. [Top 11 Cited AI Developer Productivity & Code Quality Research: Data-Backed Insight for Technical Managers - GitClear](https://www.gitclear.com/recent_ai_developer_productivity_code_quality_research)
49. [An Empirical Study of Code Clones from Commercial AI Code Generators](https://dl.acm.org/doi/pdf/10.1145/3729397)
50. [knip - npm](https://www.npmjs.com/package/knip?activeTab=versions)
51. [Larger Is Not Always Better: Leveraging Structured Code Diffs for Comment Inconsistency Detection](https://arxiv.org/pdf/2512.19883)
52. [Investigating the Impact of Code Comment Inconsistency on Bug Introducing](https://arxiv.org/pdf/2409.10781)
53. [FIXME: Synchronize with Database An Empirical Study of Data Access Self-Admitted Technical Debt](https://arxiv.org/pdf/2201.02180)
54. [eslint-plugin-unicorn - npm](https://www.npmjs.com/package/eslint-plugin-unicorn/v/36.0.0)
55. [eslint-plugin-unicorn - npm](https://www.npmjs.com/package/eslint-plugin-unicorn)
56. [Claude Code best practices: a checklist for CLAUDE.md, hooks, subagents and permissions](https://masterprompting.net/blog/claude-code-best-practices-claude-md-hooks-subagents-permissions)
57. [Writing a good CLAUDE.md](https://www.humanlayer.dev/blog/writing-a-good-claude-md)
58. [@microsoft/tsdoc - npm](https://www.npmjs.com/package/@microsoft/tsdoc?activeTab=dependents)
59. [@microsoft/tsdoc - npm](https://www.npmjs.com/package/@microsoft/tsdoc?activeTab=readme)
60. [Oye cómo va - by Jeffry Babb - Sprint and Drift](https://sprintanddrift.substack.com/p/oye-como-va)
61. [Why TypeScript lets you overrule its type checker — Ultracite Research](https://www.ultracite.ai/research/type-escape-hatches)
62. [ty · PyPI](https://pypi.org/project/ty/0.0.43/)
63. [ruff-md · PyPI](https://pypi.org/project/ruff-md/)
64. [knip - npm](https://www.npmjs.com/package/knip/v/2.37.0)
65. [@microsoft/tsdoc - npm](https://secure.software/npm/packages/@microsoft/tsdoc)
66. [Ruff v0.16.0: 413 Default Rules Break Unpinned Python Pipelines](https://byteiota.com/ruff-v0-16-default-rules/)
67. [Why I Always Specify Types for Constants in Go (And Name the Unit Too)](https://levelup.gitconnected.com/why-i-always-specify-types-for-constants-in-go-and-name-the-unit-too-ae0f3d298e00?gi=bad7a2c2fd65)
68. [AI Code Technical Debt: 6 Metrics From GitClear's Data](https://zandigital.in/ai-code-technical-debt-metrics)
69. [abseil-cpp/absl/time/duration.cc at master · abseil/abseil-cpp · GitHub](https://github.com/abseil/abseil-cpp/blob/master/absl/time/duration.cc)
