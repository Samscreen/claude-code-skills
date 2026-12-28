# Verification: R21b (2026-11-30)

Checked by the receiving session on 2026-11-30. Like R24, R21b feeds the planned
`supply-chain-security` and `keeping-current` modules and the standard's fewest-dependencies
rule, none of them written yet, so most of it waits to be checked until they are
(`research/README.md`). Checked now: each claim that confirms or contradicts a shipped file.

| Claim | Status | Checked against |
|---|---|---|
| C/§4.3: .NET library guidance now starts from modern .NET, with `netstandard2.0` only for broad compatibility | verified, and newer than the report: the live page says "DO start with including a net11.0 (STS) or net10.0 (LTS) target for new libraries", not ".NET 8 or later", and "CONSIDER including a netstandard2.0 target if you need broad compatibility or .NET Framework support". `csharp-coding` already agrees; nothing changes | [Cross-platform targeting](https://learn.microsoft.com/en-us/dotnet/standard/library-guidance/cross-platform-targeting) |
| §4.1: Scorecard runs "18 security checks" | **contradicted:** Scorecard's own generated check list has 20 headings, none marked experimental. The report's source is a paper describing one configuration. The standard says nineteen, so it is one short (F171) | [Scorecard checks.md](https://raw.githubusercontent.com/ossf/scorecard/main/docs/checks.md) |
| Summary 7: across 145K npm packages, Scorecard practice adoption is associated with 5.2 fewer vulnerabilities | verified: "aggregated adoption of security practices is associated with 5.2 fewer vulnerabilities, 216.8 days faster MTTR, and 52.3 days faster MTTU". The standard says published work "found no clean correlation" (F171) | [arXiv 2504.14026](https://arxiv.org/abs/2504.14026) |
| §4.4: the commands that list what's behind | verified on 2026-12-28 for `keeping-current`: npm's, uv's, Go's and Cargo's run here on small projects; .NET's and PowerShell's read at Microsoft. **Cargo's is incomplete as reported:** without `--verbose`, `--dry-run` only counts the versions held back | Each tool's documentation, and the runs |
| §4.6: Renovate has an `endoflife-date` datasource, "not found" | **contradicted:** it exists | [Renovate's datasource page](https://docs.renovatebot.com/modules/datasource/endoflife-date/) |
| §4.5: Cox et al. 2015, four times as likely to have vulnerable dependencies | verified on 2026-12-28; the abstract says "security issues" | [The paper](https://ericbouwers.github.io/papers/icse15.pdf) |
| §4.5: Kula et al., 81.5% keep outdated dependencies and 69% unaware | verified on 2026-12-28 | [arXiv 1709.04621](https://arxiv.org/abs/1709.04621) |
| Everything else in the report | not yet checked | checked when `supply-chain-security`, `keeping-current` and the fewest-dependencies rule are written |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R21b · FORM: research-result v1
Save as: R21b-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed. If you lack context, the owner will attach a file whose first line starts HANDOFF-FOR: rmccann-hub/claude-code-skills.

# R21b: Choosing, judging, testing, pruning and refreshing dependencies (read 30 November 2026)

Before adding a dependency, ask whether you need it at all. The OpenSSF Concise Guide now opens with "Consider Necessity", Cox advises copying when "you only need a tiny fraction", and Chromium requires approval and a written freshness plan for every new dependency.\[1\] After that, judge the package against the restructured OpenSSF checklist (revised 2025, not 2023), and never let an AI agent choose version numbers from memory.

## TL;DR

- **Adding:** Four primary sources (the OpenSSF Concise Guide, Cox 2019, Chromium and Kubernetes) all put necessity first. Copying beats depending only when you need a small, finished piece of code and accept owning its maintenance. Chromium writes freshness into policy: no minor or patch update left waiting 3+ months, no major left waiting a year, and an upstream release within 2 years.
- **Evidence:** Signals predict outcomes only weakly. Cox et al. 2015 found low-freshness systems four times as likely to have vulnerable dependencies (correlation only). Zahan et al. measured the effect of Scorecard adoption in two studies: on a small sample (2,422 packages) it came out the "wrong" way, and on 145K npm packages it meant 5.2 fewer vulnerabilities. No study found here links a signal to later *compromise*.
- **Agents:** In a May 2026 study of 10 LLMs, the versions models chose lagged their knowledge cutoff by 9–31 months, and 36.70–55.70% of tasks included a version with a known CVE. Natural-language instructions gave "no meaningful improvement", while external version anchoring "substantially reduces" exposure. The skills should therefore require a version-lookup step, not just a prose rule.

## 1. Summary

1. The OpenSSF "Concise Guide for Evaluating Open Source Software" is dated 2025-03-28 on its page. Its version history lists a 2025-04-23 "Refactor structure". It is now roughly 30 rules in 7 tables, so calling it a one-page 2023 checklist is out of date.\[2\]
2. The guide's first rule is **Consider Necessity**: "Evaluate whether the dependency can be avoided by utilizing existing components."\[2\]
3. Russ Cox (23 January 2019) lists nine inspection headings, not eight. **Licensing** is the one the belief file leaves out. He then adds test, abstract, isolate, avoid, upgrade and watch.\[3\]
4. Chromium requires sign-off from Chrome's Technical Steering Council and Chrome Security before any new `//third_party` library. The request must cover motivation, security, maintenance and weight.\[4\]\[5\] Chromium also defines "fresh" in numbers: 3 months, 1 year, 2 years.\[1\]
5. Kubernetes asks "Could this be done without adding a new dependency?" A dependency must bring value because "there is a maintenance overhead".\[6\]
6. Cox et al. (ICSE 2015) found systems with low dependency freshness "four times as likely to have security issues". The thesis behind the paper says "more than four times" and states that "no claims of causation could be made."\[7\]\[8\]
7. Zahan, Rahman and Williams (2025, 145K npm packages) found that aggregated Scorecard practice adoption was associated with 5.2 fewer vulnerabilities, 216.8 days faster MTTR and 52.3 days faster MTTU. Their earlier 2,422-package study had found a counterintuitive positive association.\[9\]\[10\]
8. SPEC 0 drops Python versions 3 years after release and core packages 2 years after. As of today Python 3.12 is out of window (dropped 2026-10-01), and NumPy 2.2.0 leaves the window on 2026-12-08.\[11\]
9. The Node.js Package Maintenance Working Group asks libraries to test "all supported Node.js 'long-term support' (LTS) versions, as well as the Current stable release".\[12\]
10. .NET library guidance has changed. Current text: "For new libraries, targeting modern .NET (such as .NET 8 or later)…" and "CONSIDER including a `netstandard2.0` target if you need broad compatibility or .NET Framework support." The old rule was "DO start with including a netstandard2.0 target".\[13\]\[14\]
11. .NET 10 **added** the noun-first `dotnet package list --outdated`\[15\] as an alias. It did not replace `dotnet list package --outdated`, which "continue[s] to work".\[15\]\[16\]
12. `uv tree --outdated` shows the whole tree with latest versions annotated. Use `uv pip list --outdated` to list only outdated packages.\[17\]\[18\]\[19\]
13. The endoflife.date v1 API is still "currently in Beta, and breaking changes can happen". The v0 API is deprecated.\[20\]\[21\]
14. Go 1.26 (released 10 February 2026) rewrote `go fix` around "a couple dozen 'modernizers'". These rewrite code to current idioms (for example `interface{}`→`any`) without a person.\[22\]\[23\]
15. PinTrace (arXiv 2605.06279, May 2026) is the strongest measured evidence that models choose stale, vulnerable versions. It also finds that prompt instructions do not fix this, and external version anchoring does.\[24\]

## 2. Corrections

| Belief | Verdict | Correct fact and source |
|---|---|---|
| Cox's essay lists design, code quality, testing, debugging, maintenance, usage, security and dependencies | **Incomplete** | The "Inspect the dependency" section also has **Licensing** ("Is the code properly licensed? Does it have a license at all?"). The essay goes beyond inspection to test, abstract, isolate, avoid, upgrade and watch the dependency. Source: https://research.swtch.com/deps \[3\] |
| The OpenSSF Concise Guide is a one-page checklist last revised in 2023 | **Wrong / out of date** | The page is dated "2025-03-28". Version history: "2023-11-21 Initial document version", "2025-04-23 Refactor structure". It now has 7 tabled sections (Initial Assessment; Maintenance & Sustainability; Security Practices; Usability & Security; Adoption & Licensing; Practical Testing; Code Evaluation).\[2\] An earlier prose version dated 2022-09-01 also exists.\[25\] The page's own header date and history date disagree (2025-03-28 vs 2025-04-23). Source: https://best.openssf.org/Concise-Guide-for-Evaluating-Open-Source-Software.html |
| Cox, Bouwers, van Eekelen and Visser (ICSE 2015) found low-freshness systems four times as likely to have security issues | **Confirmed, with nuance** | Abstract: "systems using outdated dependencies four times as likely to have security issues as opposed to systems that are up-to-date". The thesis it builds on: "systems which score less than three stars are more than four times as likely to have vulnerable dependencies" and "no claims of causation could be made."\[7\]\[8\] Sources: https://www.semanticscholar.org/paper/Measuring-Dependency-Freshness-in-Software-Systems-Cox-Bouwers/e47f2a9c5820668ffc1c19861cd7bbbd06d19b22 ; https://www.cs.ru.nl/masters-theses/2014/J_Cox___Measuring_dependency_freshness_in_software_systems.pdf |
| `uv tree --outdated`, `npm outdated`, `go list -m -u all` and `dotnet list package --outdated` each list dependencies behind their newest release | **Partly wrong** | `uv tree --outdated` lists *all* packages and annotates the latest version ("Show the latest available version of each package in the tree"). The list-only-outdated command is `uv pip list --outdated` ("List outdated packages."). The other three are correct. Sources: https://docs.astral.sh/uv/reference/cli/ ; https://docs.npmjs.com/cli/v8/commands/npm-outdated/ ; https://go.dev/ref/mod \[17\]\[26\]\[27\] |
| .NET 10 replaced `dotnet list package --outdated` with `dotnet package list --outdated` | **Wrong** | The noun-first form was *added as an alias*: "While the verb-first forms continue to work, it's better to use the noun-first forms".\[16\] Source: https://github.com/dotnet/docs/blob/main/docs/core/whats-new/dotnet-10/sdk.md ; https://learn.microsoft.com/en-us/dotnet/core/tools/dotnet-package-list |
| e18e module-replacements sorts entries into "native", "micro-utilities" and "preferred" lists | **Confirmed** | README: "Native replacements", "Micro utility replacements", "Preferred replacements", plus an "All" manifest. Files: `native.json`, `micro-utilities.json`, `preferred.json`.\[28\] Source: https://github.com/e18e/module-replacements |
| The endoflife.date v1 API is still in beta | **Confirmed (30 Nov 2026)** | "The API is currently in Beta, and breaking changes can happen."\[21\] The v0 API "is currently deprecated".\[20\]\[21\] Sources: https://github.com/endoflife-date/endoflife.date ; https://endoflife.date/docs/api |
| (Implicit in R21/R05 .NET advice) start every library with `netstandard2.0` | **Out of date** | Current guidance: "For new libraries, targeting modern .NET (such as .NET 8 or later) provides access to the latest APIs…" and "CONSIDER including a `netstandard2.0` target if you need broad compatibility or .NET Framework support."\[13\]\[14\] Source: https://github.com/dotnet/docs/blob/main/docs/standard/library-guidance/cross-platform-targeting.md (changed in dotnet/docs PR #48052) |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | OpenSSF guide date | 2025-03-28 (header) | https://best.openssf.org/Concise-Guide-for-Evaluating-Open-Source-Software.html | "by the Open Source Security Foundation (OpenSSF) Best Practices Working Group, 2025-03-28" | read 2026-11-30\[2\] |
| 2 | OpenSSF guide history | 2023-11-21 initial; 2025-04-23 refactor | same | "2025-04-23 \| Refactor structure" | read 2026-11-30\[2\] |
| 3 | First OpenSSF rule | Consider Necessity | same | "Evaluate whether the dependency can be avoided by utilizing existing components. Every new dependency increases the attack surface" | read 2026-11-30\[2\] |
| 4 | OpenSSF maintenance thresholds | 12 months for activity and releases | same | "Confirm that the last release was issued within the previous 12 months." | read 2026-11-30\[2\] |
| 5 | OpenSSF on deps.dev | check Scorecard score and vulns | same | "Examine information on https://deps.dev, including its OpenSSF Scorecards score and any known vulnerabilities." | read 2026-11-30\[2\] |
| 6 | Cox on copying | copy a tiny fraction | https://research.swtch.com/deps | "If you only need a tiny fraction of a dependency, it may be simplest to make a copy of what you need (preserving appropriate copyright and other legal notices, of course)." | 2019-01-23\[3\] |
| 7 | Cox on upgrades | delay is usually riskier | same | "in most cases, delaying an upgrade is riskier than upgrading quickly." | 2019-01-23\[3\] |
| 8 | Chromium approval | TSC + Chrome Security | https://chromium.googlesource.com/chromium/src/+/HEAD/docs/adding_to_third_party.md | "you should first obtain approval from Chrome's Technical Steering Council and Chrome Security"\[1\] | read 2026-11-30 |
| 9 | Chromium freshness | 3 months / 1 year / 2 years | same | "There is no newer minor or patch version that has been available for 3+ months."\[1\] | read 2026-11-30 |
| 10 | Kubernetes necessity | value vs. maintenance | https://github.com/kubernetes/community/blob/main/contributors/devel/sig-architecture/vendor.md | "Importing a new dependency should bring a certain degree of value as there is a maintenance overhead for maintaining dependencies into the future."\[6\] | search snippet, read 2026-11-30 |
| 11 | Cox et al. 2015 effect | ~4× | https://www.semanticscholar.org/paper/Measuring-Dependency-Freshness-in-Software-Systems-Cox-Bouwers/e47f2a9c5820668ffc1c19861cd7bbbd06d19b22 | "systems using outdated dependencies four times as likely to have security issues"\[7\] | 2015-05-16 |
| 12 | Cox et al. 2015 sample | 75 systems | https://arxiv.org/html/1811.12874.pdf | "Cox et al. [6] analyzed 75 software systems" (secondary description)\[29\] | 2018 |
| 13 | Zahan 2025 effect | 5.2 fewer vulns | https://arxiv.org/abs/2504.14026 | "aggregated adoption of security practices is associated with 5.2 fewer vulnerabilities, 216.8 days faster MTTR, and 52.3 days faster MTTU"\[10\] | v2 2025-08-02 |
| 14 | Scorecard Maintained forecast | >0.95 / 0.79 accuracy | https://arxiv.org/abs/2601.18344 | "accuracies above 0.95 and 0.79"\[30\] | 2026-01 |
| 15 | SPEC 0 rule | Python 3 y, core 2 y | https://scientific-python.org/specs/spec-0000/ | "Support for Python versions be dropped 3 years after their initial release."\[11\] | read 2026-11-30 |
| 16 | SPEC 0 Python window | 3.12 ended 2026-10-01; 3.13 to 2027-10-07 | same | "3.12 : 2023-10-02,2026-10-01"\[11\] | read 2026-11-30 |
| 17 | Node PMWG CI advice | all LTS + Current | https://nodejs.medium.com/choosing-the-node-js-versions-for-your-ci-tests-hint-use-lts-89b67f68d7ca | "make sure their Continuous Integration (CI) setup includes all supported Node.js 'long-term support' (LTS) versions, as well as the Current stable release"\[12\] | undated (read 2026-11-30) |
| 18 | .NET modern target | .NET 8+ for new libraries | https://github.com/dotnet/docs/blob/main/docs/standard/library-guidance/cross-platform-targeting.md | "For new libraries, targeting modern .NET (such as .NET 8 or later) provides access to the latest APIs"\[13\] | read 2026-11-30 |
| 19 | .NET 10 CLI | noun-first alias | https://learn.microsoft.com/en-us/dotnet/core/tools/dotnet-package-list | "The 'noun first' form was introduced in .NET 10."\[15\] | read 2026-11-30 |
| 20 | endoflife.date API | v1 Beta | https://github.com/endoflife-date/endoflife.date | "The API is currently in Beta, and breaking changes can happen." | read 2026-11-30 |
| 21 | go fix | rewritten in Go 1.26 | https://go.dev/blog/go1.26 (quoted secondarily at https://medium.com/@cassius.paim/go-fix-in-go-1-26-automatic-modernization-analysis-infrastructure-and-production-implications-e213c66c7deb) | "The go fix command has been completely rewritten to use the Go analysis framework, and now includes a couple dozen 'modernizers'"\[22\] | 2026-02-10 |
| 22 | PinTrace version lag | 9–31 months | https://arxiv.org/abs/2605.06279 | "version choices concentrate on a narrow band of popular releases that lags each model's knowledge cutoff by 9 to 31 months"\[24\] | 2026-05-07 |
| 23 | PinTrace CVE exposure | 36.70–55.70% | same | "36.70%–55.70% of tasks contain at least one known CVE"\[24\] | 2026-05-07 |
| 24 | PinTrace mitigation | prompts fail; anchoring works | same | "natural-language safety instructions yield no meaningful improvement, while external version anchoring substantially reduces vulnerability exposure"\[24\] | 2026-05-07 |
| 25 | Agent reproducibility | 68.3% run; 13.5× gap | https://arxiv.org/abs/2512.22387 | "only 68.3% of projects execute out-of-the-box"\[31\] | 2025-12-26 |
| 26 | `go mod tidy` removal | removes unused requirements | https://go.dev/ref/mod | "it removes requirements on modules that don't provide any relevant packages." | read 2026-11-30\[32\] |
| 27 | cargo update dry run | shows updates | https://doc.rust-lang.org/cargo/commands/cargo-update.html | "--dry-run: Displays what would be updated, but doesn't actually write the lockfile." | read 2026-11-30\[33\] |
| 28 | deptry DEP002 scope | dev deps excluded | https://deptry.com/rules-violations/ | "Development dependencies are not considered for this rule"\[34\] | read 2026-11-30 |

## 4. Findings

### 4.1 Deciding whether to add a dependency

**OpenSSF Concise Guide (dated 2025-03-28; restructured 2025-04-23).** Its "Initial Assessment" table starts with necessity ("Every new dependency increases the attack surface (a subversion of the new dependency, or its transitive dependencies, may subvert the system)"), then authenticity ("Check its name and the project website for the link. Verify the fork relation on GitHub/GitLab."). The "Practical Testing" table adds "Dependency Impact": "Does it add unexpected or unnecessary indirect dependencies in production? … Every new dependency is a potential support problem or supply chain attack, so it's wise to eliminate unnecessary ones."\[2\]

**Russ Cox, "Our Software Dependency Problem" (2019-01-23).** Cox opens with "Adding a package as a dependency outsources the work of developing that code—designing, writing, testing, debugging, and maintaining—to someone else on the internet". His inspection headings are Design, Code Quality, Testing, Debugging, Maintenance, Usage, Security, Licensing and Dependencies. After inspection: "Test the dependency", "Abstract the dependency" ("the wrapper should include only what your project needs from the dependency"), "Isolate", "Avoid", "Upgrade" and "Watch". He is candid about practice: "I doubt there are any developers who actually make the effort to do this for every possible new dependency."\[3\]

**Chromium, "Adding third_party Libraries".** Before you start, send an email covering:
- "Motivation: … Are there alternatives you considered, either dependencies we already include, or other libraries we could have chosen?"\[1\]
- "Security: Is the library written in a memory-safe language? Does it process untrusted input?"\[1\]
- "Maintenance: … Third party dependencies must be kept up to date, so you'll need a plan to autoroll it."\[1\]\[4\]
- "Weight: What is the expected build time and binary size impact?"\[1\]

Two named OWNERS are required, and they are expected to "Remove the dependency when/if it is no longer needed". Binaries and minified code are "strongly discouraged".\[1\]\[35\] New Rust crates "do not require security approval" because a rotation rolls them.\[1\]\[4\]

**Kubernetes (sig-architecture `vendor.md`).** The page refused automated fetches, so these quotes are from search snippets of the primary file. It says: "Importing a new dependency should bring a certain degree of value as there is a maintenance overhead for maintaining dependencies into the future." It asks "Could this be done without adding a new dependency?" and "Does the dependency have a license that is compatible with the Kubernetes project?" It also says "All new dependency licenses should be reviewed by @kubernetes/dep-approvers".\[6\] The full criteria list could not be read; see section 9.

**What a maintainer can check in minutes.** OpenSSF tells you to look at deps.dev for "its OpenSSF Scorecards score and any known vulnerabilities".\[2\] Scorecard runs 18 automated checks per repository (described in https://arxiv.org/html/2508.03856 as "default configuration (for 18 security checks)"). These include Maintained, Code-Review, Branch-Protection, Security-Policy, Dependency-Update-Tool, Pinned-Dependencies and Signed-Releases, each scored 0–10, with -1 meaning inconclusive.\[36\]\[37\] deps.dev's own field list could not be fetched; see section 9.

**Copying vs. depending.**
- *Copying wins:* Cox says to copy "if you only need a tiny fraction" ("A little copying is better than a little dependency"), and that "a tiny package would be easier to reimplement". OpenSSF's "Consider Necessity" and Kubernetes' "Could this be done without adding a new dependency?" both point the same way.\[2\]\[3\]
- *Copying loses:* Chromium says "Using third party code can save time and is consistent with our values - no need to reinvent the wheel!"\[1\] It reserves vendored snapshots for when you are "effectively taking on maintenance of an unmaintained project".\[1\] Cox warns that a copy makes you "responsible for fixing bugs, maintenance", and notes that some code (`escape-string-regexp`) "really is 'done'".\[3\]
- **Position:** copy only small, finished code with a compatible licence, keep its notices, and record its origin as Chromium does with README.chromium and CPEPrefix. Otherwise depend on it and automate updates.

### 4.2 Judging a package before adding it

The OpenSSF maintenance thresholds are the most concrete in any primary source:
- "significant recent activity (e.g., commits) has occurred within the previous 12 months"
- "the last release was issued within the previous 12 months"
- "more than one maintainer, ideally from different organizations"\[2\]

The guide hedges the last one itself: "note that many widely-used projects have one maintainer". It also flags version strings that "begin with '0', include 'alpha' or 'beta'".\[2\]

**Measurements linking signals to outcomes.**
- Zahan et al., ICSE-SEIP 2023 (2,422 npm/PyPI packages): found "a counterintuitive positive association between security practices and vulnerabilities" and put it down to the small dataset (as summarised in arXiv 2504.14026). The same work named Maintained, Code Review, Branch Protection and Security Policy as the most important practices for vulnerability count (https://par.nsf.gov/biblio/10516081-do-software-security-practices-yield-fewer-vulnerabilities). \[9\]\[38\]
- Zahan, Rahman and Williams 2025 (145K npm packages, 11 Scorecard metrics, regression plus causal analysis): aggregated adoption was associated with "5.2 fewer vulnerabilities, 216.8 days faster MTTR, and 52.3 days faster MTTU". Results were better for repositories that are "mature, actively maintained, large in size, have many contributors, few dependencies, and high download volumes".\[10\]
- Tsakpinis et al. 2026 (GitHub repos linked to PyPI) could forecast the future Scorecard Maintained score bucket with ">0.95" accuracy and trend type with "0.79" accuracy.\[30\] Maintenance today therefore predicts maintenance tomorrow, which is a proxy for abandonment.
- **Not found:** any study linking maintainer count, release cadence or Scorecard score to later *compromise* (account takeover or malicious release).
- **Position:** treat Scorecard as a hygiene screen.\[39\] The evidence supports "practices correlate with faster fixes" but not "a high score means safe".

### 4.3 Which runtime versions to test

- **SPEC 0 (current table, read 2026-11-30).** Python windows: 3.12 to 2026-10-01 (expired), 3.13 to 2027-10-07, 3.14 to 2028-10-06, 3.15 (released 2026-10-09) to 2029-10-08. NumPy: 2.2.0 to 2026-12-08, 2.3.0 to 2027-06-07, 2.5.0 (2026-06-21) to 2028-06-20. pandas: 2.3.0 to 2027-06-05, 3.0.0 to 2028-01-21. SPEC 0 lets projects "delay the removal of support of an older Python version until your package fully works on the newly released Python". Endorsers: ipython, matplotlib, networkx, numpy, scikit-image, scipy, xarray, zarr. Its stated motive bears directly on test matrices: "Combinations of packages need to be tested, which impacts also on continuous integration times".\[11\]
- **NumPy:** it endorses SPEC 0 (endorsement list).\[40\] NumPy's own policy page was not read. **Django:** support policy not found in this run.
- **Node.js Package Maintenance WG:** test "all supported Node.js 'long-term support' (LTS) versions, as well as the Current stable release". For libraries, "we'd like to encourage you to include the Current version … as this can serve as an advance warning".\[12\] (Secondary: Node.js moves to one major per year from 27.x, per https://www.cloudsoftzone.com/blog/which-node-js-version-to-use-october-2026.) \[41\]
- **.NET libraries:** "CONSIDER targeting .NET implementations in addition to .NET Standard", "CONSIDER adding a target for `net462` when you're also targeting `netstandard2.0`", and "DO NOT publish for netstandard2.0 if your project or dependencies multi-target".\[42\]
- **Middle-version failures when both ends pass:** no data found.
- **Fixed-runtime platforms (Windows PowerShell 5.1, PEP 668 system Python):** not covered in this run; see section 9.
- **Position:** libraries should test every supported version for Node (few lines) and every SPEC 0 Python version, plus the newest pre-release. Because no data shows that a middle version can be skipped safely, do not skip one.

### 4.4 Finding what to remove and what is behind

**Unused-dependency tools**

| Ecosystem | Tool | Version / date | Status | Documented false positives |
|---|---|---|---|---|
| JS/TS | knip | 6.49.0 (npm, "published 3 days ago" on 2026-11-30); 6.48.0 2026-11-22\[43\]\[44\] | Active; 1 maintainer (Socket)\[45\] | Not read in primary docs |
| Python | deptry | 0.25.1, 2026-03-18 | Active (repo moved to osprey-oss) | Dev deps ignored for DEP002; must run inside the project environment (a `uvx deptry` run reported 228 issues against 3 in-env, per issue Jebel-Quant/rhiza-claude#230); tests/ excluded by default\[34\]\[46\]\[47\]\[48\]\[49\]\[50\] |
| Rust | cargo-machete | 0.10.1, 2026-11-15 | Active | "Used in code generated by build.rs output, which cargo-machete cannot check"; renamed crates without `--with-metadata`\[51\]\[52\] |
| Rust | cargo-udeps | 0.1.61, 2026-04-29 | Active; needs nightly | Doc-test-only usage (secondary: rustprojectprimer.com)\[53\]\[54\]\[55\]\[56\] |
| Rust | Cargo built-in `unused_dependencies` lint | Cargo 1.100 (secondary only: nesbitt.io, 2026-05-22)\[57\] | Unverified | Feature-activation-only deps; dev-dependencies skipped\[57\] |
| Go | `go mod tidy` | ships with Go (1.27.4, 2026-11-10) | Built in | None documented; "-v … print information about removed modules"\[32\]\[58\] |
| .NET | — | not found | — | — |
| PowerShell | — | not found | — | — |

**Outdated-listing commands (from each tool's docs)**
- uv: `uv pip list --outdated` ("List outdated packages.") or `uv tree --outdated` (annotates the whole tree)\[17\]
- npm: `npm outdated` ("check the registry to see if any (or, specific) installed packages are currently outdated"); add `--all` for meta-dependencies\[26\]
- Go: `go list -m -u all` ("The -u flag adds information about available upgrades"); for tools, `go list -m -u -json all`\[27\]\[59\]
- Cargo: `cargo update --dry-run` ("Displays what would be updated"); cargo-outdated 0.19.0 (2026-04-14) is third-party\[33\]\[60\]
- .NET: `dotnet package list --outdated` (.NET 10+) or `dotnet list package --outdated`\[15\]\[16\]
- PowerShell PSResourceGet: there is no single cmdlet. Compare `Get-InstalledPSResource` with `Find-PSResource` ("returns the highest non-prerelease version"), or run `Update-PSResource -WhatIf`.\[61\] This workflow is inferred, not quoted.

### 4.5 Freshness metrics and evidence

- **Cox et al. 2015 (ICSE):** defines a system-level "dependency freshness" rating benchmarked against industry systems. Sample: 75 systems (as described secondarily), Java/Maven context. Effect: low-rated (under 3 stars) systems were more than four times as likely to have vulnerable dependencies. Correlation only.\[8\]\[29\]\[62\]
- **Zerouali, Decan, Mens et al. (technical lag):**
  - The 2019 formal framework (J. Softw. Evol. Process) analysed "more than 500K packages with about 4M package releases over a seven‐year period". It found that "technical lag induced by direct dependencies is increasing over time" and that GitHub applications lag more than npm packages.\[63\]\[64\]
  - Decan, Mens and Constantinou (ICSME 2018) covered "1.4M releases of 120K packages and 8M dependencies".\[63\]
  - Zerouali et al. (EMSE 2021) applied five lag measures (time-lag, version-lag and others) to Debian-based Docker images, with the ConPan tool.\[65\]\[66\]
  - Effect sizes linking lag to vulnerabilities in these papers were not extracted.
- **Prevalence:** Kula, German, Ouni, Ishio and Inoue, "Do developers update their library dependencies?" (Empirical Software Engineering 23(1), 2018; DOI 10.1007/s10664-017-9521-5), studied "over 4,600 GitHub software projects and 2,700 library dependencies" in Java/Maven. They found "81.5% of the studied systems still keep their outdated dependencies", and "69% of the interviewees claimed to be unaware of their vulnerable dependencies."
- **Tools computing libyear today:** not found.
- **Position:** freshness correlates with fewer known-vulnerable dependencies, and the evidence is old (2015) and correlational. Chromium's numeric freshness policy is the most usable rule to adopt.

### 4.6 Tools that find and fix what's behind

- **endoflife.date:** v1 API in Beta; v0 deprecated.\[20\]\[21\]
- **Renovate `endoflife-date` datasource:** not found (not reached).
- **`go fix` (Go 1.26+):** "completely rewritten to use the Go analysis framework". It runs modernizers such as `interface{}`→`any`, `min`/`max`, `strings.Cut` and loop-variable cleanup, plus a `//go:fix inline` inliner that library authors can use to migrate deprecated APIs. Run `go fix ./...`; it rewrites files with no prompt (secondary descriptions; release-notes quote via secondary).\[22\]\[23\]\[67\]\[68\]
- **Ruff `UP`, pyupgrade, `cargo fix --edition`, .NET Upgrade Assistant:** not covered.

### 4.7 Packages the platform now replaces

- **e18e module-replacements:** manifests are "Native replacements" ("modules which can now be replaced by native functionality"), "Micro utility replacements" ("very small utilities which could possibly be replaced with native equivalents or removed entirely") and "Preferred replacements" ("very opinionated"), plus "All". The project notes that "very newly available native features are unlikely to join the list". It is consumed by `eslint-plugin-depend`.\[69\] Current release number: not found.
- **Python backports (`tomli`, `backports.zoneinfo`, `importlib-metadata`, `typing_extensions`, `mock`, `six`):** not covered.
- **.NET built-ins (System.Text.Json, `TimeProvider`):** not covered.

### 4.8 Agents and dependencies

- **Stale and vulnerable versions:** PinTrace (Wang et al., arXiv 2605.06279, 7 May 2026) tested 10 LLMs on 1,000 Stack Overflow Python tasks.\[24\]
  - Models specified versions for 26.83%–95.18% of references when asked inline, and 6.45%–59.19% when writing a manifest.\[24\]
  - Chosen versions lag the knowledge cutoff by 9–31 months.\[24\]
  - 36.70%–55.70% of tasks include at least one version with a known CVE; 62.75%–74.51% of those are rated Critical or High.\[24\]
  - "In 72.27%–91.37% of cases, the associated CVEs were publicly disclosed before the model's knowledge cutoff."\[24\]
  - All models "converge on the same small set of risky release versions".\[24\]
  - The paper also cites an industry analysis of 36,870 LLM-assisted upgrade recommendations in which "27.76% of version suggestions were hallucinations".\[24\]
- **Mitigations tested:** "natural-language safety instructions yield no meaningful improvement, while external version anchoring substantially reduces vulnerability exposure. RAG-augmented grounding provides marginal additional compatibility gains". The authors conclude that "version-selection risk is addressable only through external tooling, not through model-level prompting."\[24\]
- **Missing and expanded dependencies:** arXiv 2512.22387 (26 Dec 2025) ran Claude Code, Codex and Gemini over 300 projects. "only 68.3% of projects execute out-of-the-box" (Python 89.2%, Java 44.0%), with "a 13.5× average expansion from declared to actual" dependencies.\[31\]\[70\] This measures under-declaration, not unneeded additions.
- **Deprecated APIs:** the primary paper is Wang et al., "LLMs Meet Library Evolution: Evaluating Deprecated API Usage in LLM-based Code Completion" (ICSE 2025; arXiv 2406.09834). It evaluated "seven advanced LLMs, 145 API mappings from eight popular Python libraries, and 28,125 completion prompts", and proposed the mitigations "REPLACEAPI and INSERTPROMPT". The 25–38% and 70–90% rates reported by tianpan.co (2 July 2026) are not in the abstract and remain unverified.
- **Agents adding dependencies a task doesn't need:** no measured evidence found.
- **Position:** skills must make a registry lookup (for example `npm view <pkg> version`, `uv pip list --outdated`, `go list -m -u`) mandatory before any version is written. A context-file sentence alone is shown not to work for versions.

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | Config file | Source |
|---|---|---|---|---|---|---|
| uv | Python env/deps; outdated listing | 0.13.10 | 2026-11-24 | `uv pip list --outdated`; `uv tree --outdated` | `pyproject.toml`, `uv.toml` | https://github.com/astral-sh/uv/releases/tag/0.13.10 \[17\]\[71\]\[72\] |
| npm | JS deps; outdated listing | 12.2.3 (11.21.3 on v11 line) | 2026-11-18 (12.2.3) | `npm outdated` | `package.json` | https://github.com/npm/cli/releases/tag/v12.2.3 \[73\]\[74\]\[75\] |
| Go toolchain | outdated, tidy, fix | go1.27.4; go1.26.11 (both "released 2026-11-10" per go.dev) | 2026-11-10 | `go list -m -u all`; `go mod tidy -v`; `go fix ./...` | `go.mod` | https://go.dev/doc/devel/release |
| .NET SDK | outdated listing | not found | not found | `dotnet package list --outdated` | `*.csproj`, `Directory.Packages.props` | https://learn.microsoft.com/en-us/dotnet/core/tools/dotnet-package-list |
| PSResourceGet | PowerShell modules | not found | not found | `Get-InstalledPSResource`; `Find-PSResource`; `Update-PSResource -WhatIf` | — | https://learn.microsoft.com/powershell/module/microsoft.powershell.psresourceget/update-psresource?view=powershellget-3.x \[61\] |
| knip | unused JS/TS deps, exports, files | 6.49.0 | ~2026-11-27 (npm "3 days ago") | `npx knip` | `knip.json` | https://www.npmjs.com/package/knip |
| deptry | unused/missing Python deps | 0.25.1 | 2026-03-18 | `uv run --with deptry deptry src`\[49\] | `[tool.deptry]` in `pyproject.toml` | https://github.com/fpgmaas/deptry/releases \[47\]\[76\] |
| cargo-machete | unused Rust deps (text scan) | 0.10.1 | 2026-11-15 | `cargo install cargo-machete && cargo machete --with-metadata` | `[package.metadata.cargo-machete]`\[52\] | https://github.com/bnjbvr/cargo-machete \[51\]\[77\] |
| cargo-udeps | unused Rust deps (compile) | 0.1.61 | 2026-04-29 | `cargo +nightly udeps --all-targets` | `[package.metadata.cargo-udeps.ignore]`\[56\] | https://github.com/est31/cargo-udeps/releases \[53\]\[55\] |
| cargo-outdated | outdated Rust deps | 0.19.0 | 2026-04-14 | `cargo outdated` | — | https://crates.io/crates/cargo-outdated \[60\]\[78\] |
| endoflife.date API | EOL data | v1 (Beta)\[21\] | not found | `https://endoflife.date/docs/api/v1/` | — | https://github.com/endoflife-date/endoflife.date |
| module-replacements | JS native/micro/preferred replacements | not found | not found | `npm i -S module-replacements`\[28\] | — | https://github.com/e18e/module-replacements |

## 6. Changing in the next 12 months

Items marked ⚠ reach end of support or leave a policy window within 12 months.

- ⚠ **SPEC 0 / NumPy 2.2.0** leaves the window 2026-12-08. matplotlib 3.10.0 leaves 2026-12-14 and scikit-learn 1.6.0 leaves 2026-12-09. SciPy 1.15.0 and xarray 2025.1.0 leave 2027-01-03.\[11\]
- ⚠ **SPEC 0 / pandas 2.3.0 and NumPy 2.3.0** leave June 2027. **Python 3.13** leaves the SPEC 0 window 2027-10-07.\[11\]
- ⚠ **Node.js 22** reaches end of life 2027-04-30 (secondary: pkgpulse.com, citing the Release WG schedule). Node.js 26 has been Active LTS since 2026-10-28 and moves to maintenance 2027-10-20 (secondary).\[41\]\[79\]\[80\]
- ⚠ **Go 1.26:** a Go 1.28 release is expected around February 2027 on Go's six-month cadence ("version 1.26, arrives in February 2026, six months after Go 1.25").\[81\] Go's Release Policy says "Each major Go release is supported until there are two newer major releases" (go.dev/doc/devel/release). Go 1.27.0 shipped 2026-08-19, so Go 1.26 support ends when Go 1.28 ships.
- **endoflife.date v1** may still make breaking changes ("Beta"); v0 is deprecated, with no removal date found.\[20\]\[21\]
- **deptry:** legacy flags "we do plan to remove them in a future 1.0.0 release" (changelog 0.12.0).\[82\] No date announced.
- **Node.js release model:** one major release per year from 27.x (secondary).\[41\]

## 7. Common mistakes (including AI assistants)

1. **Letting the model choose versions.** Version choices lag the cutoff by 9–31 months and often carry known CVEs. Writing "use latest versions" in a context file did not help in PinTrace (arXiv 2605.06279).\[24\]
2. **Reading `uv tree --outdated` as a filtered list.** It annotates every package; use `uv pip list --outdated` (uv CLI reference; uv issue #2150).\[17\]\[18\]
3. **Claiming .NET 10 removed `dotnet list package`.** It added an alias; both work (.NET 10 SDK what's-new).\[16\]
4. **Running deptry outside the project environment** (`uvx deptry`). It then reports nearly every import as missing (issue Jebel-Quant/rhiza-claude#230).\[49\]
5. **Trusting cargo-machete hits on build-script dependencies.** It "cannot check" build.rs-generated code (cargo-machete README).\[52\]
6. **Shipping only `netstandard2.0` when dependencies multi-target.** Microsoft: "DO NOT publish for netstandard2.0 if your project or dependencies multi-target."\[42\]
7. **Treating a high Scorecard score as proof of safety.** The evidence is correlational and mixed (Zahan 2023 vs. 2025).\[10\]\[39\]
8. **Typosquat blindness.** OpenSSF: "Check if a similar name is more popular - that could indicate a typosquatting attack."\[2\]
9. **Auto-merging upgrades without tests.** Cox: "upgrades should not be completely automatic."\[3\]
10. **Under-declaring dependencies.** Agent projects showed a 13.5× gap between declared and actual dependencies (arXiv 2512.22387).\[31\]

## 8. Sources and licences

The licence column was checked only where stated. "Not verified" means: assume all rights reserved, quote briefly with attribution, paraphrase freely, and don't copy code.

| Source | Licence | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| OpenSSF Concise Guide (best.openssf.org) | Not verified (site says "This site is open source"; repo licence not read) | Yes, brief | Yes | No code present | "OpenSSF Best Practices WG, Concise Guide for Evaluating OSS, 2025-03-28" + URL\[2\] |
| Russ Cox, research.swtch.com/deps | Not stated | Yes, brief | Yes | No (the 8-line JS sample is from escape-string-regexp, a third-party package) | Author, title, date, URL\[3\] |
| Chromium docs (googlesource) | Not verified | Yes, brief | Yes | No | "Chromium Authors" + URL |
| Kubernetes community repo | Not verified | Yes, brief | Yes | No | "Kubernetes SIG Architecture" + URL |
| SPEC 0 (scientific-python.org) | Not verified | Yes, brief | Yes | Badge snippet only if licence confirmed | SPEC 0 authors + URL |
| Microsoft Learn / dotnet/docs | Not verified in this run | Yes, brief | Yes | Not until licence confirmed | "Microsoft, .NET docs" + URL |
| Go docs (go.dev) | Not verified in this run | Yes, brief | Yes | Not until licence confirmed | "The Go Authors" + URL |
| uv, npm, Cargo docs | Not verified | Yes, brief | Yes | Commands are facts; reuse freely | Tool name + URL |
| cargo-machete README | Not verified | Yes, brief | Yes | Not until licence confirmed | Project + URL |
| deptry docs | Not verified | Yes, brief | Yes | Not until licence confirmed | Project + URL |
| e18e module-replacements | Not verified | Yes, brief | Yes | Not until licence confirmed | e18e + URL |
| arXiv papers (2605.06279, 2504.14026, 2601.18344, 2512.22387) | Per-paper licence not read; PinTrace PDF carries an ACM copyright notice\[24\] | Yes, brief | Yes | No | Authors, title, arXiv ID |
| Cox et al. 2015 (IEEE) | IEEE copyright | Yes, brief | Yes | No | Full citation, DOI 10.1109/ICSE.2015.140\[62\] |
| Secondary blogs (Medium, nesbitt.io, tianpan.co, pkgpulse, cloudsoftzone) | Not verified | Avoid | Yes, labelled "secondary" | No | Name + URL |

## 9. Not found, contested, not covered

**Contested**
- **OpenSSF guide revision date:** the page header says 2025-03-28 and its own history table says 2025-04-23 "Refactor structure". Both appear on the same page.\[2\]
- **Scorecard and vulnerabilities:** Zahan 2023 (2,422 packages) found a positive association between practices and vulnerabilities; Zahan 2025 (145K packages) found 5.2 fewer vulnerabilities.\[9\]\[10\]
- **knip latest:** npm shows 6.49.0; npmx shows 6.48.0 (2026-11-22).\[43\]\[44\] Take npm as authoritative.
- **Go 1.27.4 date (resolved):** go.dev/doc/devel/release states "go1.27.4 (released 2026-11-10)", the same day as go1.26.11.

**Not found**
- Kubernetes' full dependency criteria (page blocked to fetch; snippets only).
- deps.dev's own signal documentation.
- Django's runtime support policy; NumPy's own policy page.
- Data on middle-version failures when both ends pass.
- .NET and PowerShell unused-dependency tools.
- libyear tool versions.
- Technical-lag-to-vulnerability effect sizes.
- Renovate `endoflife-date` datasource docs.
- e18e release number.
- Evidence of agents adding dependencies a task does not need.
- Studies linking signals to later compromise.

**Not covered (out of room)**
- Windows PowerShell 5.1 and PEP 668 maintainer guidance (Q3).
- Ruff `UP`/pyupgrade, `cargo fix --edition`, .NET Upgrade Assistant (Q6).
- Python backports made redundant by 3.9–3.15 and .NET built-ins such as System.Text.Json and `TimeProvider`, with introducing versions (Q7).
- Current .NET SDK and PSResourceGet versions.
- Whether R24/R25 findings have changed (not re-checked).

## Sources

1. [Chromium Docs - Adding third\_party Libraries](https://chromium.googlesource.com/chromium/src/+/HEAD/docs/adding_to_third_party.md)
2. [Concise Guide for Evaluating Open Source Software](https://best.openssf.org/Concise-Guide-for-Evaluating-Open-Source-Software.html)
3. [research!rsc: Our Software Dependency Problem](https://research.swtch.com/deps)
4. [chromium/docs/adding\_to\_third\_party.md at main · chromium/chromium · GitHub](https://github.com/chromium/chromium/blob/main/docs/adding_to_third_party.md)
5. [Nudle-Browser/docs/adding\_to\_third\_party.md at master · Nudle-Inc/Nudle-Browser · GitHub](https://github.com/Nudle-Inc/Nudle-Browser/blob/master/docs/adding_to_third_party.md)
6. [community/contributors/devel/sig-architecture/vendor.md at main · kubernetes/community · GitHub](https://github.com/kubernetes/community/blob/main/contributors/devel/sig-architecture/vendor.md)
7. [\[PDF\] Measuring Dependency Freshness in Software Systems](https://www.semanticscholar.org/paper/Measuring-Dependency-Freshness-in-Software-Systems-Cox-Bouwers/e47f2a9c5820668ffc1c19861cd7bbbd06d19b22)
8. [Measuring dependency freshness in software systems](https://www.cs.ru.nl/masters-theses/2014/J_Cox___Measuring_dependency_freshness_in_software_systems.pdf)
9. [Prioritizing Security Practice Adoption: Empirical Insights on Software Security Outcomes in the npm Ecosystem](https://arxiv.org/html/2504.14026v1)
10. [Assumptions to Evidence: Evaluating Security Practices Adoption and Their Impact on Outcomes in the npm Ecosystem](https://arxiv.org/abs/2504.14026)
11. [Scientific Python - SPEC 0 — Minimum Supported Dependencies](https://scientific-python.org/specs/spec-0000/)
12. [Choosing the Node.js versions for your CI tests (hint: use LTS)](https://nodejs.medium.com/choosing-the-node-js-versions-for-your-ci-tests-hint-use-lts-89b67f68d7ca)
13. [docs/docs/standard/library-guidance/cross-platform-targeting.md at main · dotnet/docs · GitHub](https://github.com/dotnet/docs/blob/main/docs/standard/library-guidance/cross-platform-targeting.md)
14. [github.com](https://github.com/dotnet/docs/pull/48052/files)
15. [dotnet package list command - .NET CLI](https://learn.microsoft.com/en-us/dotnet/core/tools/dotnet-package-list)
16. [docs/docs/core/whats-new/dotnet-10/sdk.md at main · dotnet/docs · GitHub](https://github.com/dotnet/docs/blob/main/docs/core/whats-new/dotnet-10/sdk.md)
17. [Commands](https://docs.astral.sh/uv/reference/cli/)
18. [Add \`pip list --outdated\` · Issue #2150 · astral-sh/uv · GitHub](https://github.com/astral-sh/uv/issues/2150)
19. [Python uv cheat sheet - A code to remember - Copdips.com](https://copdips.com/2025/08/python-uv-cheat-sheet.html)
20. [endoflife.date API Documentation -](https://endoflife.date/docs/api)
21. [GitHub - endoflife-date/endoflife.date: Informative site with EoL dates of everything · GitHub](https://github.com/endoflife-date/endoflife.date)
22. [Go fix in Go 1.26: Automatic Modernization, Analysis Infrastructure, and Production Implications](https://medium.com/@cassius.paim/go-fix-in-go-1-26-automatic-modernization-analysis-infrastructure-and-production-implications-e213c66c7deb)
23. [Go 1.26's go fix got a lot better - now an automatic code modernization tool](https://lilting.ch/en/articles/go-fix-go-126-modernize-code)
24. <https://arxiv.org/pdf/2605.06279>
25. [wg-best-practices-os-developers/docs/Concise-Guide-for-Evaluating-Open-Source-Software.md at 8f805e7d4adf73df0fbd059e0a27cae542f53b91 · ossf/wg-best-practices-os-developers · GitHub](https://github.com/ossf/wg-best-practices-os-developers/blob/8f805e7d4adf73df0fbd059e0a27cae542f53b91/docs/Concise-Guide-for-Evaluating-Open-Source-Software.md)
26. [npm-outdated](https://docs.npmjs.com/cli/v8/commands/npm-outdated/)
27. [list](https://michaelcurrin.github.io/dev-cheatsheets/cheatsheets/go/commands/list.html)
28. [GitHub - e18e/module-replacements: A manifest of JS modules and their more modern/active replacements · GitHub](https://github.com/e18e/module-replacements)
29. [On The Relation Between Outdated Docker Containers, Severity Vulnerabilities and Bugs](https://arxiv.org/html/1811.12874.pdf)
30. [\[2601.18344\] Forecasting the Maintained Score from the OpenSSF Scorecard: A Study of GitHub Repositories Linked to PyPI Packages](https://arxiv.org/abs/2601.18344)
31. [(PDF) AI-Generated Code Is Not Reproducible (Yet): An Empirical Study of Dependency Gaps in LLM-Based Coding Agents](https://www.researchgate.net/publication/399175912_AI-Generated_Code_Is_Not_Reproducible_Yet_An_Empirical_Study_of_Dependency_Gaps_in_LLM-Based_Coding_Agents)
32. [Go Modules Reference - The Go Programming Language](https://go.dev/ref/mod)
33. [cargo update - The Cargo Book](https://doc.rust-lang.org/cargo/commands/cargo-update.html)
34. [Rules and Violations - deptry](https://deptry.com/rules-violations/)
35. [Adding third\_party Libraries](https://chromium.googlesource.com/chromium/src/+/ad73a32908a8abbceb426c52e5fafb86818af1fc/docs/adding_to_third_party.md)
36. [Evaluating Software Supply Chain Security in Research Software](https://arxiv.org/html/2508.03856)
37. [On Categorizing Open Source Software Security Vulnerability Reporting Mechanisms on GitHub](https://arxiv.org/pdf/2502.07395)
38. [Do Software Security Practices Yield Fewer Vulnerabilities?](https://par.nsf.gov/biblio/10516081-do-software-security-practices-yield-fewer-vulnerabilities)
39. [OpenSSF Scorecard](https://rywalker.com/research/openssf-scorecard)
40. [Scientific Python - Scientific Python Ecosystem Coordination](https://scientific-python.org/specs/)
41. [Which Node.js version to use in October 2026](https://www.cloudsoftzone.com/blog/which-node-js-version-to-use-october-2026)
42. [Cross-platform targeting for .NET libraries - .NET](https://learn.microsoft.com/en-us/dotnet/standard/library-guidance/cross-platform-targeting)
43. [knip - npm](https://www.npmjs.com/package/knip)
44. [knip - npmx](https://npmx.dev/package/knip)
45. [knip - npm Package Security Analysis - Socket](https://socket.dev/npm/package/knip)
46. [chore(deps): update pep621 dependencies by renovate\[bot\] · Pull Request #2920 · Giskard-AI/giskard-oss · GitHub](https://github.com/Giskard-AI/giskard-oss/pull/2920)
47. [Releases · osprey-oss/deptry · GitHub](https://github.com/fpgmaas/deptry/releases)
48. [piwheels - deptry](https://www.piwheels.org/project/deptry/)
49. [/quality: deps rung-2 runs deptry outside the project env, producing mass false positives · Issue #230 · Jebel-Quant/rhiza-claude · GitHub](https://github.com/Jebel-Quant/rhiza-claude/issues/230)
50. [ci: check dependencies with deptry by marcusschiesser · Pull Request #181 · introspection-org/introspection-python-sdk · GitHub](https://github.com/introspection-org/introspection-python-sdk/pull/181)
51. [chore(ci): bump bnjbvr/cargo-machete from 0.10.0 to 0.10.1 in the actions-all group by dependabot\[bot\] · Pull Request #672 · DLC-link/decentralization-manager · GitHub](https://github.com/DLC-link/decentralization-manager/pull/672)
52. [GitHub - bnjbvr/cargo-machete: Remove unused Rust dependencies with this one weird trick! · GitHub](https://github.com/bnjbvr/cargo-machete)
53. [cargo-udeps — Cargo add-on // Lib.rs](https://lib.rs/crates/cargo-udeps)
54. [cargo-udeps 0.1.61 - Docs.rs](https://docs.rs/crate/cargo-udeps/latest)
55. [Releases · est31/cargo-udeps · GitHub](https://github.com/est31/cargo-udeps/releases)
56. [Unused Dependencies - Rust Project Primer](https://rustprojectprimer.com/checks/unused.html)
57. [Dependency Pruning](https://nesbitt.io/2026/05/22/dependency-pruning.html)
58. [Go (programming language)](<https://en.wikipedia.org/wiki/Go_(programming_language)>)
59. [// Copyright 2011 The Go Authors. All rights reserved.](https://go.dev/src/cmd/go/internal/list/list.go?m=text)
60. [cargo-outdated 0.19.0 - Docs.rs](https://docs.rs/crate/cargo-outdated/latest)
61. Microsoft Learn
62. [Measuring Dependency Freshness in Software Systems](https://doi.org/10.1109/ICSE.2015.140)
63. [\[PDF\] A formal framework for measuring technical lag in component repositories — and its application to npm](https://www.semanticscholar.org/paper/A-formal-framework-for-measuring-technical-lag-in-%E2%80%94-Zerouali-Mens/701f9c201894b82539a327b0030480b512d95d5a)
64. [Received: 00 Month 0000](https://decan.lexpage.net/files/jsep-2019.pdf)
65. [Technical Lag as Latent Technical Debt: A Rapid Review](https://dl.acm.org/doi/10.1145/3794915.3795784)
66. [Noname manuscript No. (will be inserted by the editor) A multi-dimensional](https://decan.lexpage.net/files/EMSE-2021.pdf)
67. [Modernizing Go code with go fix and Droids](https://factory.com/articles/go-modernization-gofix)
68. [Go 1.26: Language Changes, Green Tea GC and more - HunCoding](https://huncoding.com/go-1-26-whats-new/)
69. [module replacements](https://github.com/es-tooling/module-replacements)
70. [AI-Generated Code Is Not Reproducible (Yet): An Empirical Study of Dependency Gaps in LLM-Based Coding Agents](https://arxiv.org/html/2512.22387v3)
71. [Release 0.13.10 · astral-sh/uv · GitHub](https://github.com/astral-sh/uv/releases/tag/0.13.10)
72. [fix: update astral-sh/uv to 0.13.10 by rust84-bot\[bot\] · Pull Request #2323 · rust84/dotfiles · GitHub](https://github.com/rust84/dotfiles/pull/2323)
73. [Release v12.2.3 · npm/cli · GitHub](https://github.com/npm/cli/releases/tag/v12.2.3)
74. [Npm](https://en.wikipedia.org/wiki/Npm)
75. [Releases · npm/cli · GitHub](https://github.com/npm/cli/releases)
76. [deptry - PyPI Package Security Analysis - Socket](https://socket.dev/pypi/package/deptry)
77. [cargo-machete - crates.io: Rust Package Registry](https://crates.io/crates/cargo-machete/)
78. [cargo-outdated - crates.io: Rust Package Registry](https://crates.io/crates/cargo-outdated)
79. [Node.js LTS Versions: Which One to Run in Production](https://seahawkmedia.com/development/nodejs-lts-versions/)
80. [Node 22 vs Node 24: LTS Support and Upgrade Checks — PkgPulse Guides](https://www.pkgpulse.com/guides/nodejs-22-vs-nodejs-24-2026)
81. [Go 1.26 Just Dropped — And It’s a Big One 🚀](https://medium.com/@rahulreza920/go-1-26-just-dropped-and-its-a-big-one-82370ca4d309)
82. [deptry Changelog](https://data.safetycli.com/packages/pypi/deptry/changelog?page=4)
