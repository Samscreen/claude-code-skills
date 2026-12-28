# Verification: R75 numbers from small samples (2026-12-28)

The owner ran the prompt on claude.ai and attached the report on 2026-12-28. The report below is unedited.

Checked 2026-12-28 for the module `small-data-statistics`. Of 23 claims, 16 were verified, 3 were contradicted or corrected, and 4 couldn't be checked and aren't used. 7 more rows are gaps in the report that a source or a run filled. "Our run" is SciPy 1.18.1, statsmodels 0.15.0 and NumPy 2.5.5 on Python 3.14.6, Linux, and LibreOffice 24.2.7.2 for the spreadsheet formulas. Nothing was run on Windows or in Excel itself.

| Claim | Status | Checked against (2026-12-28) |
|---|---|---|
| 3/n is a one-sided 95% bound; two-sided is about 3.7/n; 30 clean tries give 9.5% and 11.6% | verified | Our run, by formula, SciPy and statsmodels |
| 299 clean tries for under 1%, 59 for under 5% | verified; agrees with `machine-upkeep` (59 for 1 in 20) and `shop-quality` (59 good parts) | Our run |
| 8 of 50 against 2 of 50: interval 0.005 to 0.235, "only just excludes zero" | contradicted: that is the textbook interval, which is too narrow here. Newcombe's, statsmodels' own default, gives -0.002 to 0.248, and Fisher's exact test 0.092 | Our run; statsmodels docs |
| 12 faults then 4: 0.0384 one-sided, 0.0768 two-sided | verified | Our run, SciPy and LibreOffice |
| About 432 a group to detect 10% against 5% | verified by the formula; given as about 430 | Our run |
| Average of percentages 7.5% against 5.05% pooled | verified | Our run |
| NIST's XmR example: 45.82 and 55.80 | verified | NIST 6.3.2.2; our run |
| Six values make an XmR chart; stop recomputing at 15 to 20 | verified | Wheeler DJW240 |
| False alarms over 2.5% a point under 10 values, under 1.0% from 20 | verified, and measured: 4.4% at 6, 2.2% at 10, 1.0% at 20 | Wheeler DJW240; our run |
| Effective degrees of freedom 0.62 (k-1); soft under 10 | verified; not used | Wheeler DJW277 |
| Limits are the process's voice, not tolerances | verified | Wheeler DJW090 |
| statsmodels defaults to the normal interval, 0 to 0 at zero failures | verified, and run | statsmodels docs and source |
| SciPy `proportion_ci` is exact and two-sided; `binomtest` tests against 0.5 | verified | SciPy docs; our run |
| Rule of 30 | verified for regression only, which is what the paper simulated | arXiv 2409.06413, abstract |
| ASA on p-values | verified | ASA statement, a university's copy |
| Goodhart: several failure modes | verified | arXiv 1803.04585, abstract |
| Pair a target with a measure of harm | couldn't be checked: no primary source. The module labels it our advice | |
| Ranges cost little trust; five experiments, 5,780 people | verified | PNAS 2020, university repository |
| "Excel only prints a p-value; arguments not confirmed" | gap filled: T.TEST, BINOM.DIST and CONFIDENCE.T arguments, each formula run | Microsoft Support; LibreOffice |
| `ttest_ind` and `bootstrap` defaults | gap filled: equal spread, and BCa with 9,999 resamples | SciPy docs; our run |
| BCa at zero failures, and on a median | gap filled: `nan` with a warning for all zeros; on 7 lead times the median's upper end was 30 by BCa and 5 by percentile | Our run |
| Rare events by time between | gap filled: g and t charts, and the 1/3.6 power. Raw gaps on an XmR chart gave a false signal in 40% of steady 20-point series against 3% converted | Minitab; qicharts2 vignette and code; our run |
| How a t chart shows worsening | gap filled by arithmetic: its lower limit is about 0.006% of the mean gap, so worsening shows only as a run of short gaps | Our run |
| Run rules | gap filled: classic rules raise false alarms from one in 371 to one in about 92; a run rule that adapts to the count | NIST 6.3.2; qicharts2 |
| Peeking gives 22% false results (Simmons and others) | couldn't be opened (403). Another source gives 26.1%, and our run of 10 to 50 records a side 23% | Evan Miller; our run |
| Report's Python, not executed | gap filled: rewritten, linted and run; every printed figure is in the module | Our run |
| BMC study of assistants' statistics mistakes | couldn't be checked: PubMed Central answered with a blank page. Not used | |
| "XmR baseline: firm at roughly 17 to 50" | corrected to Wheeler's own plainer advice, 15 to 20 | Wheeler DJW240 |
| Bootstrap too narrow under about 10 records | corrected: our run on skewed data covered 91% at 8 records and 94% at 20 for a median, by percentile, so a little narrow. Not used as a rule | Our run |
| R and Python version and support dates | couldn't be checked; not needed, not used | |

The rest (install notes, platform tables) wasn't used.

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R75 · FORM: research-result v1
Save as: R75-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R75: Trusting numbers from small samples — did it change, how sure are we, and which number to watch

Bottom line: with 10 to 1,000 records, report every before/after result as an estimate with an interval and its raw counts, judge changes over time on an XmR (process behavior) chart whose limits come from the process's own data, and never trust a software or AI default without checking it — this run found that statsmodels still defaults to the normal-approximation interval for proportions, which returns a zero-width interval when there are zero failures. Five of the eight "What we believe" items hold as written, three need correction or narrowing (the 3/n rule, the rule of 30, and the 10-to-20-point chart rule), and two items (rare-event methods, measure pairing) could not be confirmed from a primary page opened in this run and are listed as such; optional stopping was confirmed with Simmons, Nelson & Simonsohn's (2011) simulations.

Scope note: this run reached Question 1 and Question 2 (core charting) and the evidence parts of Question 4 in depth. Much of Question 3 and the seasonal / interrupted-time-series parts of Question 2 had no opened primary source; those are marked "not found" or "not covered" rather than filled from memory. All Python code below was **not executed** in this run.

## 1. Summary

- **Report an interval, not a verdict.** The ASA statement (2016) says a large p-value does not show "no effect" and lists confidence intervals among methods that estimate size and uncertainty.\[1\] Belief 1 is confirmed.
- **Zero failures in n tries: 3/n is a one-sided 95% upper bound.** By hand: (1 − p)^n = 0.05 gives p ≈ 3.0/n. The two-sided 95% exact interval's upper end is larger, about 3.7/n (n = 30: 9.5% one-sided vs 11.6% two-sided).\[2\] Say which one you mean.
- **To show a failure rate below 1% with zero failures you need 299 consecutive successes** (one-sided 95%; worked below). Fewer tries can only rule out higher rates.
- **The "n ≥ 30" rule is not baseless but not general.** A 2024/2026 simulation of over 22 billion regressions found it "overly conservative in some cases and insufficient in others", depending on skew.\[3\]
- **XmR limits = mean ± 3 × (average moving range ÷ 1.128) = mean ± 2.66 × average moving range** (NIST e-Handbook 6.3.2.2). Worked with NIST's own 10-point example below: limits 45.82 to 55.80.\[4\]\[5\]
- **How many points for an XmR chart:** Wheeler says a chart can be built from as few as six values, limits are "very soft" below about 10 degrees of freedom (≈ 17 values), and re-computing them is worth it until 15 to 20 values.\[6\]\[7\] The belief "about 10 to 20 points" is roughly right but too confident at 10.
- **Process limits are not tolerances.** Wheeler: natural process limits are "the voice of the process"; specifications are "the voice of the customer".\[8\] Confirmed.
- **statsmodels `proportion_confint` defaults to `method="normal"`** (Wald).\[9\]\[10\] At 0 failures it returns 0 to 0. Always pass `method="wilson"` or `method="beta"`.
- **SciPy `binomtest(...).proportion_ci()` defaults to `method='exact'`** (Clopper–Pearson), which is conservative but safe at zero counts.\[11\]\[12\]
- **Current versions confirmed on opened pages:** SciPy 1.18.1 (21 Aug 2026); statsmodels stable docs 0.15.0 (docs built 27 Aug 2026; release date not found); statsmodels 0.16.0 in development; R 4.6.2 ("Diversified Portfolio", released 2026-10-29, per developer.r-project.org). Python versions could not be confirmed on an opened page in this run.
- **Averaging percentages misleads when group sizes differ.** Worked: 1/10 and 50/1,000 average to 7.5%, but the true pooled rate is 5.05%.
- **AI tools reproduce statistics fallacies.** A 2026 BMC study of six LLM configurations found that even when models rejected a false statement, their explanations "often introduced additional fallacies"; asking one question at a time reduced errors.\[13\]
- **Showing uncertainty as a numeric range costs little trust.** Five experiments (n = 5,780, PNAS 2020) found only a small drop in trust, "mostly for verbal" uncertainty.\[14\] Prefer "between 2% and 9%" to "roughly 5%, but uncertain".
- **Goodhart effects have several distinct mechanisms** (Manheim & Garrabrant, arXiv 2018).\[15\] The specific advice to pair each target with a harm-detecting counter-measure was not found in a primary source this run.
- **Never accept a statistical number from an AI tool without its code and a hand check.** This holds for every assistant; no vendor-specific measured error rates for Claude, Codex, Cursor or local models were found.

## 2. Corrections

| Belief | Verdict | Corrected fact | Source |
|---|---|---|---|
| "With no failures in n tries, the true rate could still be as high as about 3 divided by n." | **Correct but incomplete** | 3/n is the **one-sided** 95% upper bound, derived from (1 − p)^n = 0.05 → p = 1 − 0.05^(1/n) ≈ 2.996/n. The upper end of a **two-sided** 95% exact interval solves (1 − p)^n = 0.025 → ≈ 3.69/n. It also assumes independent tries with one shared failure probability; clustered faults make it too optimistic. | Worked arithmetic in Finding 1.4. Hanley & Lippman-Hand (JAMA 1983;249(13):1743-5, McGill author copy) say one can be 95% confident the chance is "at most three in n", that it agrees with the exact calculation "to the nearest percentage point" when n > 30, and derive it from "(1 — Maximum Risk)^n = 0.05", a one-sided bound. |
| "The 'at least 30 samples' rule has no general basis." | **Narrow it** | The rule has a partial basis but no general one: Randahl's simulation of "over 22 billion regression models" found n ≥ 30 "overly conservative in some cases and insufficient in others"; t-values converge well below 30 when either variable is symmetric, and need far more when both are highly skewed.\[3\] | https://arxiv.org/abs/2409.06413 |
| "A process behavior chart tells signal from noise with about 10 to 20 points." | **Roughly right; correct the lower end** | Wheeler: "you can construct an XmR chart using as few as six original data", but with fewer than 10 degrees of freedom (k ≈ 17 values at 0.62(k − 1)) "your limits will be very soft"; re-computing stops paying off "by the time you have 15 to 20 values"; carrying limits forward from fewer than 10 values gives a future false-alarm risk over 2.5%, which "argues against extending the limits from a short baseline".\[6\]\[7\] So: start at 6, treat as provisional until about 15–20, firm at roughly 17–50. | https://spcpress.com/pdf/DJW240.pdf ; https://www.spcpress.com/pdf/DJW277.pdf |
| "A confidence interval says more than a p-value, and 'not significant' doesn't mean 'no difference'." | Confirmed | — | ASA statement, see facts 5–7 |
| "Its limits aren't tolerances." | Confirmed | — | Wheeler DJW090, facts 20–21 |
| "Looking at the data every day and stopping when it looks good makes false results likely." | Confirmed | ASA principle 4: valid interpretation is "severely compromised" when what is presented depends on results. Simmons, Nelson & Simonsohn (Psychological Science 22(11), 2011, Fig. 1): testing after every new observation from n = 10 "finds a significant effect 22% of the time" (22.1%) against a nominal 5%; adding 10 per cell once gives 7.7%; four common flexibilities together give a "stunning 61% false-positive rate" (60.7%, 15,000 simulations). | ASA statement; Simmons, Nelson & Simonsohn (2011) |
| "Counts of rare faults need their own methods, such as time between events." | **Not confirmed** this run | No opened primary page. Listed under section 9. | — |
| "A percentage without its count misleads, and averaging percentages is usually wrong." | Confirmed by worked arithmetic (Finding 3.2) | Averaging is wrong whenever denominators differ; it is exact only when they are equal. | Arithmetic shown |
| "A measure used as a target gets gamed, so pair it with one that would show the harm." | First half supported; second half **not found** in a primary source | Manheim & Garrabrant document "several distinct failure modes" of optimizing a metric;\[15\] the pairing remedy appeared only in secondary blog posts. | https://arxiv.org/abs/1803.04585 |

Software correction (not a belief item, but the most practical finding): statsmodels' `proportion_confint` default is still `method="normal"` in the 0.15.0 source, unchanged from older versions; it is unsafe for small counts.\[9\]\[16\]

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote (extract) | Date |
|---|---|---|---|---|---|
| 1 | Individuals chart uses moving ranges of two points | MR = abs(x_i − x_(i−1)) | https://itl.nist.gov/div898/handbook/pmc/section3/pmc322.htm | "use the *moving range* of two successive observations to measure the process variability" | undated; read 28 Dec 2026 |
| 2 | d2 constant for n = 2 | 1.128 (so 3/1.128 = 2.66) | same | "Note that 1.128 is the value of" | read 28 Dec 2026 |
| 3 | NIST worked example | x̄ = 50.81, MR̄ = 1.8778, UCL 55.8041, LCL 45.8159 | same | "none of the plotted points fall outside either the" | read 28 Dec 2026 |
| 4 | NIST allows a target as the centre | averages may be replaced | same | "either or both averages may be replaced by a standard or target" | read 28 Dec 2026 |
| 5 | Large p-value ≠ no effect | ASA principle 5 | https://events.gwdg.de/event/482/attachments/391/581/ASA_statement.pdf | "larger p-values do not imply a lack of importance or even lack of effect" | statement approved 29 Jan 2016; article online 9 Jun 2016 |
| 6 | Large p-value is not evidence for the null | ASA principle 6 | same | "a relatively large p-value does not imply evidence in favor of the null" | 2016 |
| 7 | Intervals as an alternative | estimation over testing | same | "methods that emphasize estimation over testing, such as confidence" | 2016 |
| 8 | Selective reporting invalidates p-values | ASA principle 4 | same | "P-values and related analyses should not be reported selectively." | 2016 |
| 9 | Decisions should not rest on a threshold | ASA principle 3 | same | "should not be based only on whether a p-value passes a specific threshold" | 2016 |
| 10 | Approval date of ASA statement | 29 January 2016 | same | "on January 29, 2016, the Executive Committee of the ASA approved" | 2016 |
| 11 | SciPy binomtest CI default | method='exact' (Clopper–Pearson) | https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binomtest.html | "proportion_ci(confidence_level=0.95, method='exact')" | docs v1.18.0, built 19 Jun 2026 |
| 12 | SciPy worked example to self-check | 3 of 15 vs 10%, one-sided p = 0.18406106910639114 | same | "15 cars are inspected for safety, 3 were found to be unsafe." | 19 Jun 2026 |
| 13 | SciPy 1.18.0 release | 19 June 2026 | https://scipy.org/news/ | "June 19, 2026 – SciPy 1.18.0 has been released!" | 19 Jun 2026 |
| 14 | SciPy current stable | 1.18.1, 21 August 2026 | same | "first release to include binaries for Python 3.15 on PyPI" | 21 Aug 2026 |
| 15 | SciPy 1.17.0 release | 10 January 2026 | same | "January 10, 2026 – SciPy 1.17.0 has been released!" | 10 Jan 2026 |
| 16 | statsmodels proportion_confint default | method="normal" | https://www.statsmodels.org/stable/_modules/statsmodels/stats/proportion.html | `alpha: float = 0.05, method="normal", alternative: str = "two-sided"` | docs 0.15.0, built 27 Aug 2026 |
| 17 | statsmodels stable docs version | 0.15.0 | https://www.statsmodels.org/stable/generated/statsmodels.stats.proportion.proportion_confint.html | "statsmodels 0.15.0" (page title) | built 27 Aug 2026 |
| 18 | statsmodels development version | 0.16.0 (dev) | https://www.statsmodels.org/dev/generated/statsmodels.stats.proportion.proportion_confint.html | "Release 0.16.0" | built 28 Dec 2026\[17\] |
| 19 | n ≥ 30 rule evaluated | depends on skew of both variables | https://arxiv.org/abs/2409.06413 | "overly conservative in some cases and insufficient in others" | v2, 16 Oct 2024 |
| 20 | Size of that simulation | > 22 billion models, n = 4 to 10,000 | same | "an extensive simulation study involving over 22 billion regression models" | 16 Oct 2024 |
| 21 | Process limits describe the process | voice of the process | https://www.spcpress.com/pdf/DJW090.pdf | "The Natural Process Limits are the *voice of the process*." | June 1996 |
| 22 | Specifications are different | voice of the customer | same | "specifications should be thought of as the voice of the customer" | June 1996 |
| 23 | A large-looking value can be noise | 2,800 vs limits 850–3,160 | same | "Thus, the July value of 2800 is not a signal." | June 1996 |
| 24 | Minimum data for an XmR chart | 6 values | https://spcpress.com/pdf/DJW240.pdf | "you can construct an XmR chart using as few as six original data." | 5 Mar 2012 |
| 25 | When to stop re-computing limits | 15–20 values | same | "by the time you have 15 to 20 values" | 5 Mar 2012 |
| 26 | Short baselines carried forward | > 2.5% false-alarm risk under 10 values | same | "argues against extending the limits from a short baseline" | 5 Mar 2012 |
| 27 | Degrees of freedom of XmR limits | ≈ 0.62 (k − 1) | https://www.spcpress.com/pdf/DJW277.pdf | "effective d.f. for mR— ≈ 0.62 (k–1)" | 6 Jan 2015 |
| 28 | Soft limits | < 10 d.f. | same | "fewer than 10 degrees of freedom your limits will be very soft" | 6 Jan 2015 |
| 29 | When updating limits stops mattering | 30–40 d.f. | same | "little need to continue to update limits once … 30 or 40 degrees of freedom" | 6 Jan 2015 |
| 30 | Goodhart has several mechanisms | at least four | https://arxiv.org/abs/1803.04585 | "There are several distinct failure modes for overoptimization of systems" | v3, 9 Apr 2018\[15\] |
| 31 | LLM explanations add fallacies | 25 false statements, six configurations | https://pmc.ncbi.nlm.nih.gov/articles/PMC13831806 | "outputs correctly rejecting the benchmark claim often introduced additional fallacies" | published 14 Sep 2026\[13\] |
| 32 | One question at a time helps | fewer endorsements | same | "Under single-item administration, erroneous endorsements were markedly reduced" | 14 Sep 2026\[13\] |
| 33 | Study authors' recommendation | expert review | same | "should not be relied upon for methodological guidance without critical evaluation" | 14 Sep 2026\[13\] |
| 34 | Uncertainty and trust: sample | 5 experiments, n = 5,780 | https://pure.rug.nl/ws/files/131063442/7672.full.pdf | "(total n = 5,780)" | PNAS, 7 Apr 2020\[14\] |
| 35 | Uncertainty and trust: effect | small drop, mostly verbal | same | "only a small decrease in trust in numbers and trustworthiness of the source" | 7 Apr 2020\[14\] |
| 36 | Excel T.TEST returns a probability | p-value, not t | https://support.microsoft.com/en-us/excel/functions/t-test-function | "Returns the probability associated with a Student's t-Test." (page description) | page dated 14 Dec 2026 |

## 4. Findings

### Question 1: Did it change?

**1.1 Which method for which kind of data.** Pick by what was recorded, then report the estimate, its interval and the raw counts.

| Data | Example | Method (small samples) | Python | Excel |
|---|---|---|---|---|
| Yes/no per item | faulty jobs out of jobs done | exact (Clopper–Pearson) or Wilson interval per period; exact test for the difference | `binomtest(k, n).proportion_ci()`; `proportion_confint(k, n, method="wilson")` | arithmetic formulas below; exact difference tests need Python or R |
| Counts over time | faults per week | conditional binomial test: given the total, are they split as exposure predicts? | `binomtest(k_after, k_total, p=exposure_share)` | `BINOM.DIST` (syntax not confirmed on an opened Microsoft page this run) |
| Times / amounts | lead time in days | compare medians; bootstrap or permutation interval; XmR chart over time | see 1.6 (SciPy bootstrap docs not opened) | median with `MEDIAN`; no built-in bootstrap |
| Zero events | no failures after a repair | one-sided upper bound 1 − 0.05^(1/n) ≈ 3/n | `1 - 0.05**(1/n)` | `=1-0.05^(1/A1)` |

**1.2 Worked: yes/no before and after (by hand).** Before: 8 faulty jobs out of 50. After: 2 out of 50.

- Before rate = 8 ÷ 50 = 0.16 (16%). After rate = 2 ÷ 50 = 0.04 (4%). Difference = 0.12.
- Normal-approximation standard error of the difference = √(0.16 × 0.84 ÷ 50 + 0.04 × 0.96 ÷ 50) = √(0.002688 + 0.000768) = √0.003456 = 0.0588.
- 95% interval = 0.12 ± 1.96 × 0.0588 = 0.12 ± 0.1152 → **0.005 to 0.235**.
- Caution: with only 2 events after, this approximation is unreliable; the interval only just excludes zero, so the honest verdict is "probably fewer faults; size uncertain". Confirm with an exact method in Python or R.
- **One plain sentence:** "Faults fell from 8 in 50 jobs (16%) to 2 in 50 (4%); with this few jobs the real drop could be anywhere from almost nothing to about 24 points, so the repair probably helped but we need more jobs to say by how much."

**1.3 Worked: counts over equal time (by hand).** Before the repair: 12 faults in 4 weeks. After: 4 faults in 4 weeks. Total 16. If the rate did not change and exposure is equal, each fault is equally likely to fall in either period (p = 0.5).

- P(4 or fewer of 16 in "after") = [C(16,0) + C(16,1) + C(16,2) + C(16,3) + C(16,4)] ÷ 2^16 = (1 + 16 + 120 + 560 + 1,820) ÷ 65,536 = 2,517 ÷ 65,536 = **0.0384** (one-sided).
- Two-sided: the distribution is symmetric at p = 0.5, so double it: 5,034 ÷ 65,536 = **0.0768**.
- If exposure differs (e.g. 4 weeks before, 6 after), use p = 6 ÷ 10 = 0.6 instead of 0.5.
- **One plain sentence:** "Faults dropped from 12 to 4 in equal four-week periods; a drop this big would happen by luck about 8 times in 100 if nothing had changed, so it is suggestive, not proof — keep counting."

**1.4 Worked: zero failures and "how many tries do I need?" (by hand).** If each try fails independently with probability p, P(no failures in n) = (1 − p)^n.

- One-sided 95% upper bound: set (1 − p)^n = 0.05 → p = 1 − 0.05^(1/n). Since ln(0.05) = −2.9957 and ln(1 − p) ≈ −p for small p, p ≈ 2.9957 ÷ n ≈ **3/n**.
- n = 30: ln(0.05) ÷ 30 = −0.099858; e^(−0.099858) = 0.90497; bound = 1 − 0.90497 = **0.0950** (9.5%). The 3/n shortcut gives 0.100.\[2\]
- Two-sided 95% exact interval (what SciPy's default `proportion_ci` reports): set (1 − p)^n = 0.025. ln(0.025) = −3.6889; ÷ 30 = −0.12296; e^(−0.12296) = 0.88430; upper = **0.1157** (11.6%), about 3.69/n.
- **Tries needed to show a rate below 1% with zero failures:** n ≥ ln(0.05) ÷ ln(0.99) = −2.9957 ÷ −0.0100503 = 298.07 → **299 consecutive successes**. For below 5%: −2.9957 ÷ ln(0.95) = −2.9957 ÷ −0.051293 = 58.4 → **59**.
- **Comparing two failure rates instead** (e.g. 10% before vs 5% after, 5% two-sided, 80% power) needs far more: with the usual normal-approximation formula n per group = (1.96 + 0.84)² × (0.10 × 0.90 + 0.05 × 0.95) ÷ (0.10 − 0.05)² = 7.84 × 0.1375 ÷ 0.0025 = **431.2 → 432 per group**. (Formula derived here, not confirmed on an opened page this run.) This is why small shops should prefer zero-failure demonstrations or run charts over before/after significance tests.
- **Faults that cluster:** the formulas above assume independent tries. If faults come in bursts (same batch, same day, same customer), the effective sample is the number of independent clusters, not the number of items, and every interval above is too narrow.\[18\] Count clusters (e.g. days with any fault) or chart the data over time (Question 2). No opened primary source quantified this in this run.

**1.5 Excel (works the same in Excel for Windows and LibreOffice-style formulas; uses only arithmetic).**

```
A1: 30                      (tries, zero failures)
B1: =1-0.05^(1/A1)          one-sided 95% upper bound  -> 0.0950 (derived above)
C1: =1-0.025^(1/A1)         two-sided 95% exact upper  -> 0.1157 (derived above)
D1: =LN(0.05)/LN(1-0.01)    tries to show < 1%         -> 298.07, round up to 299
E1: =(1+16+120+560+1820)/2^16   one-sided count test   -> 0.0384 (derived above)
```

Excel's `BINOM.DIST`, `T.TEST` and `CONFIDENCE.T` syntax could not be copied from an opened Microsoft page in this run (the T.TEST page loaded only its description); confirm arguments before use.

**1.6 Python. Not executed in this run.** Expected outputs are given only where derived by hand above or taken from SciPy's own documentation, as marked.

```python
# Not executed in this run.
from scipy.stats import binomtest
from statsmodels.stats.proportion import proportion_confint

# Self-check against SciPy's documented example (expected value from the SciPy 1.18.0 docs):
r = binomtest(3, n=15, p=0.1, alternative='greater')
print(r.pvalue)                    # docs: 0.18406106910639114

# 1.3 counts: 4 of 16 faults fell after the repair, equal exposure
r = binomtest(4, 16, p=0.5)        # two-sided by default (docs)
print(r.pvalue)                    # derived by hand: 0.0768 (assumes SciPy's two-sided rule
                                   # equals doubling, which holds for symmetric p=0.5; not confirmed)

# 1.4 zero failures in 30 tries
print(binomtest(0, 30).proportion_ci().high)        # default 'exact': derived 0.1157
print(proportion_confint(0, 30))                    # default 'normal': derived (0.0, 0.0)  <- trap
print(proportion_confint(0, 30, method="beta"))     # Clopper-Pearson: derived upper 0.1157
print(proportion_confint(0, 30, method="wilson"))   # Wilson: value not derived here
```

For times (lead times), compare medians and use a resampling interval; `scipy.stats.bootstrap` exists in SciPy but its documentation page was not opened in this run, so its defaults are not stated here.

**1.7 How to say the answer in one plain sentence.** Template: "[Measure] went from [count/denominator] to [count/denominator]; the real change is probably between [low] and [high]; [decision]." The ASA statement supports leading with size and uncertainty: a p-value "does not measure the size of an effect" (principle 5), and decisions should not rest on a threshold alone (principle 3).\[1\]

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Hand arithmetic and formulas in 1.2–1.4 | the same on both | the same on both | the same on both | the same on both |
| Arithmetic-only spreadsheet formulas (1.5) | Excel desktop | Excel desktop not found for Linux; LibreOffice Calc or Excel for the web availability not confirmed this run | any licence | the same; company data rules apply to cloud spreadsheets (policy specifics not found) |
| SciPy / statsmodels code (1.6) | runs where Python can be installed | the same | you are administrator | may need IT approval or a managed Python; specifics not found |
| Sending counts to an AI tool | the same on both | the same on both | your choice | check the employer's data policy first (specific policies not found) |

### Question 2: Over time — run charts and XmR charts

**2.1 Limits (NIST e-Handbook 6.3.2.2).** UCL = x̄ + 3 × MR̄ ÷ 1.128; LCL = x̄ − 3 × MR̄ ÷ 1.128, where MR̄ is the average of the moving ranges of two observations.\[5\] Since 3 ÷ 1.128 = 2.6596, this is x̄ ± 2.66 × MR̄.\[19\]\[20\]

**2.2 Worked with NIST's 10 flow-rate batches (by hand, matches NIST).**

- Values: 49.6, 47.6, 49.9, 51.3, 47.8, 51.2, 52.6, 52.4, 53.6, 52.1. Sum = 508.1; x̄ = 508.1 ÷ 10 = **50.81**.\[5\]
- Moving ranges: 2.0, 2.3, 1.4, 3.5, 3.4, 1.4, 0.2, 1.2, 1.5. Sum = 16.9; MR̄ = 16.9 ÷ 9 = **1.8778**.\[5\]
- 3 × 1.8778 ÷ 1.128 = 5.6334 ÷ 1.128 = 4.9942.
- UCL = 50.81 + 4.9942 = **55.80**; LCL = 50.81 − 4.9942 = **45.82** (NIST: 55.8041 and 45.8159).\[5\]
- No point falls outside, so NIST calls the process in control.\[5\]
- **But how firm are these limits?** Using Wheeler's effective degrees of freedom ≈ 0.62 × (k − 1) = 0.62 × 9 = **5.6**, below the 10 at which Wheeler says limits stop being "very soft".\[7\] Treat them as provisional and re-compute as data arrive, until about 15–20 values (Wheeler DJW240).\[6\]

```python
# Not executed in this run. Expected values taken from the NIST e-Handbook example (cited).
import numpy as np
x = np.array([49.6, 47.6, 49.9, 51.3, 47.8, 51.2, 52.6, 52.4, 53.6, 52.1])
mr_bar = np.abs(np.diff(x)).mean()           # NIST: 1.8778
center = x.mean()                            # NIST: 50.81
ucl = center + 3 * mr_bar / 1.128            # NIST: 55.8041
lcl = center - 3 * mr_bar / 1.128            # NIST: 45.8159
```

Excel: with values in A2:A11, moving ranges in B3:B11 as `=ABS(A3-A2)` filled down, then `=AVERAGE(A2:A11)+3*AVERAGE(B3:B11)/1.128` and the same with a minus sign (arithmetic only).

**2.3 How many points.** Wheeler's own numbers (SPC Press manuscripts 240 and 277):
- Minimum: six values ("as few as six original data").\[6\] Shewhart's experience, as reported by Wheeler, was that useful limits need about six **degrees of freedom**, which at 0.62(k − 1) is about 11 values.\[7\] These are different claims; keep them apart.
- Soft below 10 d.f. (≈ 17 values); firming between 10 and 30 d.f. (≈ 17 to 50 values); little need to update after 30–40 d.f.\[7\]
- Carrying limits forward from fewer than 10 baseline values gives a future false-alarm risk above 2.5%; from 20 or more, under 1.0% (Neave's simulation, reported in DJW240).\[6\]
- If the baseline itself shows signals, Wheeler says revising limits is moot and action is required.\[6\]

**2.4 Limits against tolerances.** Natural process limits describe what the process does; specifications describe what the customer wants (Wheeler 1996).\[8\] A point inside the specification can still be a signal, and a process can be fully predictable yet routinely out of specification. If you dislike the limits, Wheeler's advice is to change the process, not the arithmetic.\[8\] Note a nuance: NIST says the centre line "may be replaced by a standard or target"\[5\] — that is a different use (checking against a target), not a way to set tolerances as limits.

**2.5 Why a chart beats month-over-month comparisons.** Wheeler's 1996 example: an inventory of 2,800 lb was 42% above plan and the "worst" number on the report, yet on the X chart (average 2,004, limits 850 to 3,160) it was "not a signal". Writing a report to explain it was explaining noise.\[8\]

**2.6 Rare events, seasons, step against slope, "what else changed that week", interrupted time series, and studies outside factories.** No primary source was opened for these in this run. In particular: the time-between-events method for rare faults (belief 5), additional run rules beyond "a point outside the limits", seasonal adjustment, segmented regression for step versus slope, and peer-reviewed evaluations of XmR charts in offices or software teams are **not covered** (see section 9). What can be said from opened sources: a chart only separates routine from exceptional variation; it cannot say *why* a shift happened, so log every other change (staff, supplier, software release, definition change) alongside the chart.

**2.7 When a chart like this misleads (from the opened sources only).** (a) Too few baseline points — soft limits (Wheeler).\[7\] (b) Limits computed from the global standard deviation instead of moving ranges inflate the limits; NIST's formula uses moving ranges (NIST 6.3.2.2).\[5\]\[21\] (c) Treating limits as targets or tolerances (Wheeler 1996).\[8\] Autocorrelation, seasonality and count data with very low rates are further known risks but were not confirmed on an opened page.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| XmR arithmetic (2.1–2.2) | the same on both | the same on both | the same on both | the same on both |
| Spreadsheet XmR with `ABS` and `AVERAGE` | Excel | spreadsheet availability on Linux not confirmed this run | any | the same; shared-drive and data rules are company-specific (not found) |
| Python XmR (numpy) | where Python runs | the same | admin rights | may need IT approval (not found) |
| Logging "what else changed" | the same on both | the same on both | a notes column is enough | change logs may already exist in IT/ERP systems (not found) |

### Question 3: Defining a measure

Opened primary sources covered only parts of this question; the rest is marked.

**3.1 Write the definition down.** For each measure record: numerator (what counts as an event), denominator (what counts as an opportunity), data source (system and field), owner (who fixes it when it breaks), and the date the definition last changed. No opened primary source prescribes this list; it follows from the arithmetic below, where the same events give different "rates" under different denominators.

**3.2 Worked: why averaging percentages is wrong.** Shift A: 1 fault in 10 jobs = 10%. Shift B: 50 faults in 1,000 jobs = 5%.
- Average of the two percentages = (10% + 5%) ÷ 2 = **7.5%**.
- Pooled rate = (1 + 50) ÷ (10 + 1,000) = 51 ÷ 1,010 = **5.05%**.
- The average of percentages is right only when denominators are equal. Always sum numerators and denominators first, and print counts next to every percentage ("5.05% (51/1,010)").

**3.3 Medians and percentiles against averages (worked).** Lead times in days: 2, 3, 3, 4, 4, 5, 30. Mean = 51 ÷ 7 = **7.29**; median = **4**. One late order moves the mean by more than 3 days and leaves the median unchanged. For skewed measures such as lead times, report the median and a high percentile (e.g. the 90th) with the count of records. (Worked arithmetic; no opened source.)

**3.4 Late data.** Not found in an opened primary source. Practical rule from the definitions above: mark periods whose data are still arriving as provisional, and never compare a provisional period with a closed one.

**3.5 Targets and gaming.** Manheim & Garrabrant (arXiv 2018) separate "several distinct failure modes" of optimizing a measure and note that more optimization power makes them worse.\[15\] Named real-world cases and the "pair with a harm measure" remedy were found only in secondary sources this run (not used). Wheeler's 1996 example shows a related failure: demanding explanations for noise produces "works of fiction".\[8\]

**3.6 How few measures a small company should watch.** Not found.

**3.7 Checking that two reports with the same name agree.** Not found in a primary source. Minimum check: reconcile the numerator count and denominator count separately (not just the percentage), for the same date range and time zone, and diff the definitions (3.1).

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Definition record (3.1) | the same on both | the same on both | a text file is enough | may belong in a controlled document system (not found) |
| Pooled rates and medians (3.2–3.3) | the same on both | the same on both | the same on both | the same on both |
| Report reconciliation (3.7) | the same on both | the same on both | — | requires access to both source systems; permissions are company-specific (not found) |

### Question 4: Doing it safely with tools

**4.1 Excel traps.** Confirmed on an opened page only: `T.TEST` "Returns the probability associated with a Student's t-Test" — that is, a p-value, not the t statistic (Microsoft, page dated 14 Dec 2026).\[22\] Its tails and type arguments, and the behaviour of other statistical functions, could not be copied from the opened page in this run. Safe practice: write the formula from arithmetic (as in 1.5 and 2.2) where possible, so the method is visible.

**4.2 SciPy and statsmodels defaults that surprise.**
- statsmodels `proportion_confint(count, nobs)` defaults to `method="normal"` (source, version 0.15.0).\[9\] At count = 0 the normal formula gives 0 ± 1.96 × √(0 × 1 ÷ n) = **0 to 0** — a claim of certainty from no information. Pass `method="wilson"` or `method="beta"`.
- SciPy `binomtest(...).proportion_ci()` defaults to `method='exact'` (Clopper–Pearson),\[12\]\[23\] which is two-sided; at zero failures its upper end is ≈ 3.69/n, not 3/n (1.4).
- SciPy `binomtest` defaults to `p=0.5` and `alternative='two-sided'` (SciPy 1.18.0 docs).\[12\] Forgetting to set `p` to the historical rate tests the wrong question.
- `scipy.stats.ttest_ind`'s equal-variance default could not be confirmed on an opened page this run.

**4.3 Bootstrapping as a plain general method.** Resample the records with replacement many times, recompute the statistic (median lead time, difference in medians) each time, and read the middle 95% of the results as an approximate interval. It works for medians and percentiles where formulas are awkward. SciPy provides `scipy.stats.bootstrap`, but its documentation was not opened in this run, so its defaults and limits are not stated. With very small samples (under about 10) resampling intervals are known to be too narrow — not confirmed on an opened page; treat as a caution.

**4.4 AI tools' measured mistakes and how to check them.**

What holds for every assistant (Claude, ChatGPT/Codex, Gemini, GitHub Copilot, Cursor, local models):
- A 2026 BMC Medical Research Methodology study (Rovetta, Castaldo, Mansournia; tested Dec 2025–Jan 2026) gave six LLM configurations 25 statements that are false by construction. Most were rejected at the label level, but "both sporadic errors and systematic misclassifications were frequently observed"; correct rejections "often introduced additional fallacies"; asking one statement at a time markedly reduced errors.\[13\] Repeated? Not found. The authors say results may not transfer to other model versions.\[24\]
- Checks that work regardless of vendor: (1) ask for the code, not just the number; (2) run it yourself; (3) recompute one number by hand with the formulas in Finding 1; (4) ask one statistical question per prompt; (5) make the tool state the method and its assumptions (independence, one-sided vs two-sided, which interval); (6) reject any output that says "proves" or "no effect" from a p-value (ASA principles 2 and 6).\[1\]

Differences by tool: the study's six configurations, listed in its Table 2, were ChatGPT 5 mini, ChatGPT 5.2, Gemini 3, Perplexity, Microsoft Copilot and Grok 4, all in default modes, tested 25 Dec 2025–5 Jan 2026 with 10 batch runs and 3 single-item runs per model-prompt pair; no Claude configuration was tested. **No measured statistics error rates were found for Claude, Codex, Cursor, or models run on one's own PC.** Tools that can execute code (agentic modes in several products) let you see the computation; whether a given product runs code by default was not checked in this run.

**4.5 Showing uncertainty so a manager reads it rightly.** van der Bles et al. (PNAS 2020; four experiments plus a BBC News field experiment; total n = 5,780) found people perceive more uncertainty when it is shown, with "only a small decrease in trust in numbers and trustworthiness of the source", mostly for verbal wording.\[14\] The field experiment was a partial replication; a preregistered replication with a national sample was among the five.\[14\] Practice: write "fault rate 4% (2 of 50); likely between 0.5% and 14%" rather than "about 4%, but this is uncertain". Evidence on which *charts* work best was not found in this run.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| statsmodels/SciPy defaults (4.2) | the same on both | the same on both | the same on both | the same on both (library behaviour) |
| Installing Python libraries | `py -m pip install scipy statsmodels` (not verified this run) | `python3 -m pip install --user scipy statsmodels`, or distro packages; on immutable systems (Bazzite, Fedora Atomic) use a container such as toolbox (not verified this run) | admin available | may be blocked by policy or proxy; ask IT (not found) |
| AI assistant checks (4.4) | the same on both | the same on both | personal plans | company data policy and approved-tool lists apply (not found) |
| Local models | not covered | not covered | possible | often restricted (not found) |

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
|---|---|---|---|---|---|---|---|
| SciPy | exact binomial tests and intervals | 1.18.1 | 21 Aug 2026 | `py -m pip install scipy` (not verified this run) | `python3 -m pip install --user scipy` (not verified this run) | not confirmed on an opened page (docs show "© Copyright 2008, The SciPy community.") | https://scipy.org/news/ |
| statsmodels | proportion intervals, power | 0.15.0 (stable docs); 0.16.0 in development | release date not found (docs built 27 Aug 2026) | `py -m pip install statsmodels` (not verified) | `python3 -m pip install --user statsmodels` (not verified) | not confirmed on an opened page | https://www.statsmodels.org/stable/_modules/statsmodels/stats/proportion.html |
| Python | runs the above | not confirmed on an opened page (devguide table did not load) | not found | python.org installer or `winget` (not verified) | distro package (not verified) | not confirmed this run | https://devguide.python.org/versions/ (refused to show table) |
| R | alternative to Python | 4.6.2 ("Diversified Portfolio") | 2026-10-29; next release date not yet set | CRAN installer (not verified) | distro package (not verified) | not confirmed this run | developer.r-project.org |
| Microsoft Excel | spreadsheet arithmetic, T.TEST | Microsoft 365 (no version numbers changed advice) | page dated 14 Dec 2026 | installed with Microsoft 365 | Linux desktop version not found | commercial licence; terms not checked this run | https://support.microsoft.com/en-us/excel/functions/t-test-function |

## 6. Changing in the next 12 months

- **statsmodels 0.16.0** is in development (dev docs labelled "Release 0.16.0", built 28 Dec 2026).\[17\] Release date not found. Check whether the `proportion_confint` default changes; it was `method="normal"` in 0.15.0.\[9\]\[17\]
- **SciPy:** 1.17.0 shipped 10 Jan 2026 and 1.18.0 on 19 Jun 2026.\[25\] A next minor release around early 2027 is an inference from that pattern, not an announcement.
- **Python:** end-of-support dates could not be read from the opened devguide page; the devguide's own search snippet (table not opened) lists 3.10 as "end-of-life… 2026-10-01" and 3.11 (PEP 664) ending "2027-10". If confirmed, **3.11 reaches end of support within 12 months — flag**.
- **R, Excel:** no announced breaking changes found; developer.r-project.org says the date for the next R release is not yet set.

## 7. Common mistakes

1. **"p > 0.05, so there is no difference."** Wrong: "larger p-values do not imply a lack of importance or even lack of effect" (ASA 2016).\[1\] AI assistants make related errors: the 2026 BMC study found explanations that rejected a false claim still introduced fallacies such as "null privileging" and "ritualistic reliance on thresholds".\[13\]
2. **"p is the probability the result is due to chance."** ASA principle 2: p-values do not measure the probability that "the data were produced by random chance alone".\[1\]
3. **"You need at least 30."** No single number works; it depends on skew (Randahl, arXiv 2409.06413).\[3\] With zero failures, 30 tries only rule out rates above about 10% (1.4).\[2\]
4. **Quoting 3/n as a two-sided interval.** It is one-sided 95%; the two-sided exact upper end is ≈ 3.69/n (1.4).
5. **Control limits from tolerances, or tolerances from control limits.** Limits are "the voice of the process"; specifications are "the voice of the customer" (Wheeler 1996).\[8\]
6. **Computing XmR limits from the overall standard deviation.** NIST uses the average moving range ÷ 1.128.\[5\]
7. **Trusting limits from 6–10 points as final.** Below 10 degrees of freedom they are "very soft" (Wheeler 2015).\[7\]
8. **Averaging percentages.** 10% and 5% "average" to 7.5% when the true pooled rate is 5.05% (3.2).
9. **A percentage with no count.** "4%" from 2/50 and from 40/1,000 carry very different uncertainty (1.2, 1.4).
10. **Using statsmodels' default interval for small counts.** `method="normal"` returns 0 to 0 at zero failures (4.2).
11. **Forgetting `p=` in `binomtest`.** The default tests against 50% (SciPy docs).\[12\]
12. **Reading Excel `T.TEST` as a t statistic.** It returns a probability (Microsoft).\[22\]
13. **Peeking and stopping when it looks good.** ASA principle 4: choosing what to present based on results severely compromises interpretation.\[1\]

## 8. Sources and licenses

General rule for an Apache-2.0 repository: short quotations with attribution are normally allowed for any source (quotation/fair-dealing; jurisdiction-dependent, not legal advice); facts and methods can be paraphrased; **code** may be adapted only from sources whose licence permits it, with the licence notice kept.

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| NIST/SEMATECH e-Handbook, 6.3.2.2 | US government work per the brief; licence statement not seen on the opened page | yes, briefly | yes | formulas yes (they are facts) | "NIST/SEMATECH e-Handbook of Statistical Methods, §6.3.2.2" + URL |
| ASA Statement on p-values (The American Statistician 70:2, 2016), copy at events.gwdg.de | page shows "© American Statistical Association"; open licence not found | yes, under 15 words | yes | n/a | Wasserstein & Lazar (2016), DOI 10.1080/00031305.2016.1154108 |
| SciPy docs and news | docs show "© Copyright 2008, The SciPy community."; code licence not confirmed on an opened page | yes | yes | check SciPy's LICENSE.txt before adapting (not opened) | "SciPy v1.18.0 Manual" + URL |
| statsmodels docs and source | not confirmed on an opened page | yes | yes | check licence first (not opened) | "statsmodels 0.15.0 documentation" + URL |
| Randahl, arXiv 2409.06413 | arXiv licence not shown in fetched text | yes, briefly | yes | n/a | Randahl, D. (2024), arXiv:2409.06413 |
| Wheeler, SPC Press DJW090 / DJW240 / DJW277 | "© 1996 SPC Press, Inc." (DJW090); others SPC Press copyright | yes, briefly | yes | formulas yes | Donald J. Wheeler, Quality Digest, manuscript no. + date |
| Manheim & Garrabrant, arXiv 1803.04585 | arXiv licence not shown in fetched text | yes, briefly | yes | n/a | Manheim & Garrabrant (2018), arXiv:1803.04585 |
| Rovetta et al., BMC Med Res Methodol 26:273 (2026) | CC BY-NC-ND 4.0 (confirmed on page)\[13\] | yes, with credit and link | yes (facts) | no adapted text; no code | Rovetta, Castaldo, Mansournia (2026), doi 10.1186/s12874-026-03005-w, CC BY-NC-ND 4.0 |
| van der Bles et al., PNAS 117(14) 2020, repository copy | publisher copyright; repository notes Dutch "Taverne" self-archiving\[14\] | yes, briefly | yes | n/a | van der Bles, van der Linden, Freeman, Spiegelhalter (2020), doi 10.1073/pnas.1913678117 |
| Microsoft Support, T.TEST | Microsoft terms of use (not checked) | yes, briefly | yes | n/a | "Microsoft Support: T.TEST function" + URL |

`raw.githubusercontent.com` links: none opened; SciPy and statsmodels sources are on GitHub but raw URLs were not reached in this run.

## 9. Not found, contested, not covered

**Pages that refused or did not show their text:**
- https://pubmed.ncbi.nlm.nih.gov/6827763/ — returned an empty page; wanted Hanley & Lippman-Hand (JAMA 1983) abstract for the rule of three.
- https://amstat.tandfonline.com/doi/pdf/10.1080/00031305.2016.1154108 — bot block; used the events.gwdg.de copy instead.
- https://www2.psych.ubc.ca/~schaller/528Readings/SimmonsNelsonSimonsohn2011.pdf — client error; wanted the optional-stopping simulation figures (belief 6).\[26\]
- https://support.microsoft.com/en-us/excel/functions/t-test-function — loaded navigation only; wanted tails/type argument text.
- https://devguide.python.org/versions/ — table did not load; wanted Python end-of-life dates.
- https://www.r-project.org/ — truncated before the news item; wanted the current R release.
- https://www.statsmodels.org/stable/generated/statsmodels.stats.proportion.proportion_confint.html — truncated before the signature (the default was confirmed in the source page instead).

**Not found (no opened primary source this run):**
- Time-between-events or other rare-event methods (belief 5).
- The remedy "pair each target with a harm measure" (belief 8, second half) and named gaming cases.
- Optional stopping (belief 6) is now supported by Simmons, Nelson & Simonsohn (2011): testing after every observation from n = 10 gave a 22.1% false-positive rate, and four flexibilities combined gave 60.7%.
- Current Python versions and Python end-of-support dates (the devguide's search snippet, page table not opened, lists 3.10 "end-of-life… 2026-10-01" and 3.11 ending "2027-10" under PEP 664 — unconfirmed); R 4.6.2, released 2026-10-29, is confirmed on developer.r-project.org.
- Excel argument details for `T.TEST`, `BINOM.DIST`, `CONFIDENCE.T`; LibreOffice and Excel-for-the-web availability on Linux.
- `scipy.stats.ttest_ind` and `scipy.stats.bootstrap` defaults; `scipy.stats.fisher_exact` documentation.
- Licences of SciPy, statsmodels and arXiv items, confirmed on an opened page.
- Vendor-specific measured statistics error rates for Claude, Codex, Cursor and local models (the BMC study's Table 2 lists ChatGPT 5 mini, ChatGPT 5.2, Gemini 3, Perplexity, Microsoft Copilot and Grok 4; no Claude configuration was tested).
- How few measures a small company should watch; checks for reports with the same name; handling late data.
- Install commands verified against official pages; company-PC policy specifics (Windows Home vs Pro/Enterprise, admin rights, proxies).

**Contested:**
- The rule of 30: some sources call it a myth; Randahl's simulation finds it holds for many distribution pairs but fails when both variables are highly skewed.\[27\]\[28\] Both sides are compatible: the number is not universal.
- Wheeler "useful limits": DJW240 says six **values**; DJW277 reports Shewhart's six **degrees of freedom** (≈ 11 values).\[6\]\[7\] Not a conflict once units are kept apart.

**Not covered (not reached in depth):**
- Question 2: run-chart rules beyond points outside limits, seasons, step change against slope, interrupted time series, and studies of how well these charts work outside factories.
- Question 3: most of it beyond the worked arithmetic and Goodhart typology.
- Question 4: evidence on which uncertainty charts managers read correctly.
- A 2026 Fisher-R1 / P-Bench preprint (arXiv 2608.07437) on LLM agents' hypothesis-testing reliability was seen only in search results and not opened.\[29\]

## Sources

1. <https://events.gwdg.de/event/482/attachments/391/581/ASA_statement.pdf>
2. [Rule of Three • epidemiologysuite](https://sparrow410.github.io/Epidemiology_suite/articles/rule_of_three.html)
3. [This is not normal! (Re-) Evaluating the lower \$n\$ guidelines for regression analysis](https://arxiv.org/abs/2409.06413)
4. [Control Charts: A Complete Guide with 10 Examples (2026)](https://plotly.com/blog/control-chart-guide/)
5. [6.3.2.2. Individuals Control Charts](https://itl.nist.gov/div898/handbook/pmc/section3/pmc322.htm)
6. <https://spcpress.com/pdf/DJW240.pdf>
7. <https://www.spcpress.com/pdf/DJW277.pdf>
8. <https://www.spcpress.com/pdf/DJW090.pdf>
9. [statsmodels.stats.proportion — statsmodels 0.15.0](https://www.statsmodels.org/stable/_modules/statsmodels/stats/proportion.html)
10. [Wilson vs Clopper-Pearson vs Normal Approximation: Confidence Intervals for Proportions (2026)](https://statisticsfundamentals.com/confidence-intervals/wilson-vs-clopper-pearson-vs-normal-approximation/)
11. [scipy.stats.\_result\_classes.BinomTestResult.proportion\_ci — SciPy v1.9.0 Manual](https://docs.scipy.org/doc/scipy-1.9.0/reference/generated/scipy.stats._result_classes.BinomTestResult.proportion_ci.html)
12. [binomtest — SciPy v1.18.0 Manual](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binomtest.html)
13. [Classifying 25 misinterpretations of statistical tests: a comparison of six large language models - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13831806)
14. <https://pure.rug.nl/ws/files/131063442/7672.full.pdf>
15. <https://arxiv.org/abs/1803.04585>
16. [statsmodels.stats.proportion — statsmodels v0.10.2 documentation](https://www.statsmodels.org/v0.10.2/_modules/statsmodels/stats/proportion.html)
17. [statsmodels.stats.proportion.proportion\_confint — statsmodels 0.16.0 (+8042)](https://www.statsmodels.org/dev/generated/statsmodels.stats.proportion.proportion_confint.html)
18. [Rule of Three: Upper Bounds after Zero Failures](https://insightful-data-lab.com/2025/04/12/rule-of-three/)
19. [Control Charts Explained: X-bar and R Chart, Limits, Rules](https://axiospec.com/guides/control-charts-explained)
20. [Individuals charts and the rules for special causes · Six Sigma](https://sixsigma.business/control-charts/)
21. [Quality Digest Daily, May 1, 2013 Manuscript 255](https://www.spcpress.com/pdf/DJW255.pdf)
22. [T.TEST function](https://support.microsoft.com/en-us/excel/functions/t-test-function)
23. [proportion\_ci — SciPy v1.18.0 Manual](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats._result_classes.BinomTestResult.proportion_ci.html)
24. [Classifying 25 misinterpretations of statistical tests: a comparison of six large language models. — Draconitic Research](https://research.draconitic.com/paper/1ysxmerjpp78s)
25. [SciPy - News](https://scipy.org/news/)
26. [http://pss.sagepub.com/ Psychological Science](https://www2.psych.ubc.ca/~schaller/528Readings/SimmonsNelsonSimonsohn2011.pdf)
27. [This is not normal! (Re-) Evaluating the lower n guidelines for regression analysis](https://arxiv.org/html/2409.06413)
28. [Statistical Tests for Small Samples: What Works](https://metricgate.com/blogs/statistical-tests-for-small-samples/)
29. [Fisher-R1: Training LLM Agents for Reliable Hypothesis Testing](https://arxiv.org/pdf/2608.07437)
