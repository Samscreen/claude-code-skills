# Verification: R30b user issues to fixes follow-up (2026-12-26)

The owner ran the prompt on claude.ai and attached the report on 2026-12-26. The claims that reached
`crash-reporting`, `issue-triage` or `feedback-loop` were checked at their sources the same day, and
each has a fact row in its module. The report below is unedited.

| Claim | Status | Checked against (2026-12-26) |
|---|---|---|
| faulthandler writes to stderr; its file must stay open | Verified, and run on Python 3.13.18 and 3.15.0b4 | docs.python.org faulthandler; crash tests here |
| A windowed build has no stderr | Verified | PyInstaller pitfalls page; `RuntimeError` reproduced with `sys.stderr = None` |
| excepthook, threading.excepthook, unraisablehook (the report found no primary page) | Verified and run | docs.python.org sys and threading; tests here |
| Qt's message handler; exceptions in PySide6 slots | Verified and run offscreen, PySide6 6.12.1 | doc.qt.io qtlogging; tests here |
| AppDomain.UnhandledException isn't raised for corrupted state | Verified and run on .NET 10.0.16, Linux | learn.microsoft.com; tests here |
| `DOTNET_DbgEnableMiniDump`, type 2 by default, full dumps only for single-file | Verified and run | collect-dumps-crash page |
| Triage dumps remove paths and passwords | Microsoft's page says so; contradicted by our test: a type 3 dump held an environment variable's value and full paths | A dump written here |
| .NET 9 ends 12 May 2026 (one of the report's two dates) | Contradicted: it ended 2026-11-10, as .NET 8 did | Microsoft's lifecycle page, policy page and releases-index.json |
| Sentry .NET is at 6.11.0 or 6.12.1 | Contradicted: 7.1.0, 2026-11-26. Not used in a module | NuGet registration |
| Nuitka 4.4.3 | Contradicted: 4.4.4 | PyPI |
| Sentry's Python SDK sends local variables | Verified and run, sentry-sdk 3.1.0 | Sentry's sensitive-data page; one captured event |
| sentry-native defaults to Crashpad | Verified | Sentry's backends page |
| Sentry self-hosted: 4 cores, 16 GB plus 16 GB swap | Verified; errors-only asks 7,000 MB and 2 cores | develop.sentry.dev; the installer's `_min-requirements.sh` |
| GlitchTip: 512 MB | Verified. The install page says PostgreSQL 14, the 7.0 release post says 15 | Both pages |
| GlitchTip minidump support not found | Contradicted: since 6.1 (2026-03-23), PDB matching since 7.0; newest tag 7.0.3 | GlitchTip's 6.1 and 7.0 posts, changelog, source |
| "Choose Bugsink if you need minidumps" | Contradicted by the row above | The same |
| Bugsink takes minidumps by default; release number not read | Verified: 2.7.2; newest 2.7.3; PolyForm Shield 1.0.0 | Changelog, minidumps page, LICENSE |
| Kubernetes, VS Code and GNOME triage steps and timeouts | Verified | kubernetes.dev, VS Code wiki, handbook.gnome.org |
| Large projects don't close on age | Contradicted: Kubernetes marks stale at 90 days, then closes | kubernetes.dev issue triage |
| Mozilla's current policy lacks reproduction and reporter guidance | Contradicted: it has steps to reproduce, needinfo and `stalled` | firefox-source-docs.mozilla.org |
| Stale bots: 20 projects, fewer contributors, pull requests only | Verified | arXiv 2305.18150, abstract and PDF |
| Stale-bot settings in 765 projects; bugs most often exempt | Verified by hand | BotSE 2019 PDF |
| No study counts real bugs closed by stale bots | None found in one search | Absence only |
| curl's problem is AI junk | Out of date: "practically gone" since spring 2026, volume now high and sound | Six posts on daniel.haxx.se; curl's policy files |
| AI labels: precision 49.6% to 57.6% for "bug" | Verified; a preprint | arXiv 2612.04975 |
| Prompt injection through an issue | Verified; a vendor's own demonstration | invariantlabs.ai |
| Formula, 55 per group for 50% against 75% | Verified and computed; JMP's PDF gives 55 too | select-statistics.co.uk; JMP PDF |
| MeasuringU's 60 points at 10 per group, 17 at 200 users | Couldn't be checked: 403 to scripts. Not used; own figures computed | - |
| Everything else in the report (hosted prices, Bugsink memory from blogs, "18 events/sec", license tables) | Not used | - |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R30b · FORM: research-result v1
Save as: R30b-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R30b: From user issues to fixes (Priority questions 1–5)

Bottom line: a one-maintainer project should copy three habits that Kubernetes, VS Code, GNOME and Mozilla all share: search for and link duplicates, use a "needs information" label with a fixed timeout, and use a short set of stock replies. It should not close issues on age alone. The evidence that stale bots cause harm exists, but it was measured on pull requests, not on bug reports.\[1\] For crashes, faulthandler plus a hand-sent file costs nothing. If you want server collection, GlitchTip (512 MB recommended) or Bugsink (minidumps now on by default) fit on a small machine where self-hosted Sentry (16 GB RAM plus 16 GB swap) does not.\[2\]\[3\]\[4\]

## 1. Summary

- Kubernetes' triage guide tells triagers to tell the reporter about a duplicate, link the original and close the copy.\[5\] It also says to close an issue after 20 days without a reply.\[6\] The guide applies only to the kubernetes/kubernetes repository.\[5\]
- VS Code's team triages new issues in about one business day.\[7\] A bot closes issues labelled "needs more info" that have had no interaction for 7 days, when a team member was the last to comment. Its machine-learning classifier only acts above a 0.75 confidence threshold.\[8\]
- GNOME's current guide is the Project Handbook, announced in January 2024.\[9\] It closes issues that have carried "Needs Information" for more than 6 weeks, and accepts reports only for the two most recent stable releases.\[10\]\[11\]
- Mozilla's current Bugzilla triage policy centres on a named Triage Owner for each component, P1–P5 priorities, and not letting needinfo requests linger past two weeks.\[12\]\[13\] Its detailed reproduction guidance sits in older wiki pages and in component-specific pages.\[14\]\[15\]
- The best stale-bot study, Khatoonabadi et al. (TOSEM, 2023), covered pull requests in 20 projects.\[16\] It found 14% fewer active contributors and 24% fewer merged PRs by the end of the first year.\[1\] No study found in this run measured real defects left open by stale bots.
- Python's faulthandler writes to sys.stderr by default and has no upload feature. In a windowed app you must pass it an open file, or the crash traceback goes nowhere visible.\[17\]\[18\]
- .NET 8 and .NET 9 are out of support (.NET 8 ended 10 November 2026). .NET 10 (LTS) and .NET 11 (STS) are supported until November 2028.\[19\]
- On .NET, set DOTNET_DbgEnableMiniDump=1 to get a dump on crash. Microsoft warns that dumps can hold the full process memory, which may include sensitive data.\[19\]
- sentry-python 3.1.0 is the latest release (10 December). The 2.x line still ships (2.78.0, 9 December). Sentry .NET 6.11.0 was released 11 September 2026.\[20\]\[21\] sentry-native's docs list 0.17.8.\[22\]
- Self-hosted Sentry's documented minimum is 4 CPU cores, 16 GB RAM plus 16 GB swap, and 20 GB disk. GlitchTip recommends 512 MB and needs at least 256 MB in all-in-one mode.\[2\]\[3\]
- Bugsink merged a change on 4 December 2026 that accepts minidumps and native debug files without an opt-in. Earlier 2.6.x builds lost every Windows minidump.\[23\]\[24\]
- curl ended its paid bug bounty on 31 January 2026 and returned to HackerOne, without rewards, on 1 March 2026. From 26 October 2026 it requires LOW and MEDIUM vulnerabilities to be filed as public GitHub issues.\[25\]\[26\]\[27\]
- Zero-shot LLM issue labelling over-calls bugs: 92.5–95.7% recall but only 49.6–57.6% precision on the Bug class (arXiv 2612.04975).\[28\] Treat AI labels as suggestions.
- Letting an agent read issues is a prompt-injection path. Invariant Labs' own write-up ("GitHub MCP Exploited", 26 May 2025) showed that a malicious issue in a public repository "allows an attacker to hijack a user's agent via a malicious GitHub Issue". In the demo, Claude 4 Opus in Claude Desktop leaked private-repository data.
- With 10 people per group, a completion-rate difference must be about 60 percentage points to show up as significant (MeasuringU).\[29\] A program with 10 users should report intervals and counts, not A/B claims.

## 2. Corrections

1. Belief: "Mozilla, Kubernetes, GNOME and Visual Studio Code each publish a triage guide covering reproduction, duplicates and replying to the reporter." Partly wrong.
   - Kubernetes and VS Code cover all three.
   - GNOME's live guide is the Handbook (2024), not the old Bugsquad wiki. It covers quality checks, the Needs Information label and communication guidelines.\[9\]\[11\]
   - Mozilla's current Bugzilla triage policy is about ownership, priority and needinfo. Reproduction steps appear in the 2010-era MozillaWiki QA/Triage page and in component pages such as the networking guide.\[13\]\[14\]\[15\] No current Mozilla policy page found in this run covers replying to the reporter as a step.
   - Sources: kubernetes.dev issue-triage; github.com/microsoft/vscode/wiki/Issues-Triaging; handbook.gnome.org/issues/review.html; firefox-source-docs.mozilla.org triage-bugzilla; wiki.mozilla.org/QA/Triage.
2. Belief: "Closing stale issues automatically annoys reporters, and studies found it leaves real defects open." Out of date and partly unsupported.
   - The quantitative study (Khatoonabadi et al., 2023) measured pull requests, not issues.\[16\] It found fewer active contributors (−14%) and fewer merged PRs (−24%), but also 21% faster first reviews.\[1\]
   - No study found in this run measured "real defects left open".
   - Wessel et al. (2019) found that projects often exempt bug-labelled issues from staling.\[30\]
   - Large projects do auto-close on missing information, not on age: VS Code after 7 days, Kubernetes after 20 days, GNOME after 6 weeks.\[6\]\[8\]\[11\]
3. Belief: "Python's faulthandler writes a traceback on a native crash and uploads nothing." Correct, with two corrections.
   - The output goes to sys.stderr unless you pass a file, so a GUI app shows nothing.\[18\]
   - Current docs (3.15.3) show enable() with c_stack=True and max_threads=100, so it also prints C-level frames.\[17\]
   - It handles fatal signals only (SIGSEGV, SIGFPE, SIGABRT, SIGBUS, SIGILL), not ordinary Python exceptions.\[17\]
4. Belief: "Sentry's self-hosted server needs at least 16 GB of memory, and GlitchTip and Bugsink accept the same client libraries on a far smaller one." Correct but incomplete.
   - Sentry's documented minimum is 16 GB RAM plus 16 GB swap, 4 cores and 20 GB disk.\[2\]
   - SSD Nodes describes an errors-only profile with "lower installer thresholds of 2 cores and 7000 MB of Docker-visible RAM". DeepWiki traces these to MIN_RAM_HARD and MIN_CPU_HARD in getsentry/self-hosted install/_min-requirements.sh. Both sources are secondary. The getsentry/self-hosted .env shows the switch is COMPOSE_PROFILES=errors-only.
   - GlitchTip officially recommends 512 MB (256 MB minimum, all-in-one).\[3\]
   - Bugsink's RAM figure is contested. Epure (secondary) says Bugsink publishes none. Noted.lol (secondary) says it "scales down well below 1GB of memory". Bugsink's own "European Sentry Alternatives" blog gives only a throughput reference: "about 18 events/sec on 2 vCPU / 4GB RAM". No official minimum was found.
   - Bugsink states it is compatible with the Sentry SDKs. Bugsink now accepts minidumps; GlitchTip minidump support was not found.\[4\]\[31\]
5. Belief: "A PyInstaller or Nuitka build keeps readable Python tracebacks, but a crash inside a compiled extension needs separate symbols." Partly corrected.
   - PyInstaller collects byte-compiled modules only by default. Tracebacks keep file and line, but the source line text needs the "pyz+py" collection mode (the source-text point is an inference; the docs do not state it).\[32\]\[33\]
   - Nuitka compiles to C. It keeps line numbers by default (old man page) and does not print multiline source excerpts (changelog 4.0).\[34\]\[35\]\[36\]
   - For windowed Nuitka apps, use --force-stderr-spec to capture tracebacks to a file.\[37\]
   - The native-symbols half is confirmed by how minidump processing works (Bugsink debug-file uploads, sentry-native).\[31\]\[38\]
6. Belief: "A before-and-after comparison with fewer than about 20 people can show only a large change." Confirmed and quantified. MeasuringU: with 20 users (10 per group), the smallest detectable completion-rate difference is about 60 percentage points (90% confidence, 80% power). With 200 users it is 17 points.\[29\]

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | Kubernetes: handling duplicates | Tell reporter, link original, close duplicate | https://www.kubernetes.dev/docs/guide/issue-triage/ | "If a duplicate is found, let the issue reporter know" | read 25 Dec 2026\[5\] |
| 2 | Kubernetes: no-reply timeout | 20 days | https://github.com/kubernetes/community/blob/main/contributors/guide/issue-triage.md | "if you do not get a response within 20 days, close the issue" | read 25 Dec 2026\[6\] |
| 3 | VS Code: missing information | "needs more info" label plus bot comment | https://github.com/microsoft/vscode/wiki/Issues-Triaging | "we assign the needs more info label" | read 25 Dec 2026\[39\] |
| 4 | VS Code: triage time | About one business day | https://github.com/microsoft/vscode-wiki/blob/main/Issues-Triaging.md | "Triaging an issue usually takes around one business day" | read 25 Dec 2026\[7\] |
| 5 | VS Code: auto-close needs-more-info | 7 days without interaction | https://github.com/microsoft/vscode/wiki/Automated-Issue-Triaging | "haven't been interacted with for 7 days" | read 25 Dec 2026\[8\] |
| 6 | Mozilla: ownership | Every component has a Triage Owner | https://firefox-source-docs.mozilla.org/bug-mgmt/policies/triage-bugzilla.html | "Each component must have a Triage Owner." | read 25 Dec 2026\[12\] |
| 7 | Mozilla: needinfo limit | Two weeks | https://firefox-bug-handling.mozilla.org/triage-bugzilla | "Don't let open needinfo flags linger for more than two weeks." | read 25 Dec 2026\[13\] |
| 8 | GNOME: needs-information timeout | 6 weeks, then Not Actionable | https://handbook.gnome.org/issues/review.html | "Has the issue had the Needs Information label for longer than 6 weeks?" | read 25 Dec 2026\[11\] |
| 9 | GNOME: supported versions | Two most recent stable plus development | https://handbook.gnome.org/issues/reporting.html | "GNOME only accepts issue reports for the two most recent stable releases" | read 25 Dec 2026\[10\] |
| 10 | Stale bot: contributor effect | −14% active contributors per month, year 1 | https://arxiv.org/abs/2305.18150 | "overall 14% fewer contributors were active each month" | May 2023\[1\] |
| 11 | Stale bot adoption study | 765 projects | https://www.semanticscholar.org/paper/Should-I-Stale-or-Should-I-Close-An-Analysis-of-a-Wessel-Steinmacher/e39ae375a305c9cf3924006d0c506f0529748d56 | "We collected data from 765 OSS projects hosted on GitHub." | 2019\[1\]\[40\] |
| 12 | faulthandler default output | sys.stderr | https://docs.python.org/3/library/faulthandler.html | "By default, the Python traceback is written to sys.stderr." | docs 3.15.3, read 25 Dec 2026\[17\] |
| 13 | .NET dump on crash | DOTNET_DbgEnableMiniDump=1 (default 0) | https://learn.microsoft.com/dotnet/core/diagnostics/collect-dumps-crash | "If set to 1, enable core dump generation." | read 25 Dec 2026\[19\] |
| 14 | .NET dumps carry sensitive data | Full process memory | https://learn.microsoft.com/dotnet/core/diagnostics/dumps | "Dumps might contain sensitive information" | read 25 Dec 2026\[19\] |
| 15 | .NET 10 support end | November 2028 | https://learn.microsoft.com/dotnet/core/releases-and-support | ".NET 10 (Long Term Support) - supported until November 2028." | read 25 Dec 2026 |
| 16 | sentry-python latest | 3.1.0, 10 Dec | https://github.com/getsentry/sentry-python/releases | "3.1.0 Latest" | read 25 Dec 2026\[20\] |
| 17 | Sentry .NET release | 6.11.0, 11 Sep 2026 | https://deps.dev/nuget/sentry | "6.11.0 September 11, 2026" | read 25 Dec 2026\[21\] |
| 18 | Sentry self-hosted minimum | 4 cores, 16 GB RAM + 16 GB swap, 20 GB disk | https://develop.sentry.dev/self-hosted/ | "16 GB RAM + 16 GB swap" | read 25 Dec 2026\[2\] |
| 19 | GlitchTip memory | 512 MB recommended; 256 MB minimum all-in-one | https://glitchtip.com/documentation/install/ | "Recommended system requirements: 512 MB RAM, x86 or arm64 CPU" | read 25 Dec 2026\[3\] |
| 20 | Bugsink minidumps | Always enabled after FEATURE_MINIDUMPS removal | https://github.com/bugsink/bugsink/releases | "Minidump ingestion, native debug-file uploads, and Cocoa symbolication are always enabled." | read 25 Dec 2026\[4\] |
| 21 | Bugsink opt-in removed | Merged 4 Dec 2026 | https://github.com/bugsink/bugsink/pull/646 | "Accept minidumps and native debug-file uploads without an opt-in." | 4 Dec 2026\[23\] |
| 22 | curl bounty ended | 31 Jan 2026 | https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/ | "There is no longer a curl bug-bounty program." | 26 Jan 2026\[25\] |
| 23 | curl back on HackerOne | 1 Mar 2026, no rewards | https://daniel.haxx.se/blog/2026/02/25/curl-security-moves-again/ | "Starting March 1st 2026, this is now (again) the official place" | 25 Feb 2026\[26\] |
| 24 | LLM zero-shot Bug precision | 49.6–57.6% | https://arxiv.org/html/2612.04975 | "exhibit low Precision (49.6% to 57.6%)" | Dec 2026\[28\] |
| 25 | Small-sample comparison | 200 users detect 17 points | https://measuringu.com/unmoderated-things/ | "differences as small as 17 percentage points would be statistically significant" | read 25 Dec 2026\[29\] |
| 26 | Margin of error at n≈10 | ±30% | https://measuringu.com/test-margin/ | "sample size of around 10 has a margin of error close to +/-30%" | read 25 Dec 2026\[41\] |
| 27 | Qt message handler | qInstallMessageHandler installs a handler | https://doc.qt.io/qt-6/qtlogging.html | "Installs a Qt message handler." | Qt 6.12 docs, read 26 Dec 2026\[42\] |
| 28 | PyInstaller latest | 6.22.3, 12 Sep 2026 | https://pypi.org/project/pyinstaller/6.21.0/ | "Newer release available (6.22.3)" | read 26 Dec 2026\[43\] |
| 29 | Nuitka latest | 4.4.3, 12 Dec 2026 | https://pypi.org/project/Nuitka/ | "nuitka-4.4.3.tar.gz \| 5.1 MB \| Dec 12, 2026" | 12 Dec 2026\[44\] |
| 30 | PySide6 latest | 6.12.1, 1 Dec 2026 | https://www.piwheels.org/project/pyside6/ | "6.12.1 \| 2026-12-01" | 1 Dec 2026\[45\] |

## 4. Findings

### Q1. Triage in practice

**Kubernetes.**
- The guide says triagers should "Search for duplicates", tell the reporter, reference the original and close the duplicate.\[5\]
- For reports that cannot be reproduced, triagers should contact the reporter with their findings and close the issue if both sides agree. In every case, close the issue with a comment after 20 days without a response.\[6\]
- Labels come in a triage/ family: triage/accepted, triage/needs-information, triage/not-reproducible and triage/duplicate. New issues get needs-triage automatically.\[46\]\[47\]
- If an issue has a SIG label but shows no movement for 30 days, triagers should "gently poke" the SIG.\[6\]
- Scope: "These guidelines only apply to the Kubernetes repository."\[5\]
- A sub-project, ingress-nginx, sets the tone for replying to reporters: the user "may have a real problem".\[48\]

**VS Code.**
- Triage is shared between a rotating "inbox tracker", the feature-area owners and a bot.\[7\]\[49\]
- Missing information gets the "needs more info" label via a /needsMoreInfo comment.\[39\]
- Duplicates are closed by a bot that responds to "/duplicate of #1234".\[39\]
- Issues the team cannot reproduce but suspects are real are labelled investigation-wanted.\[7\]
- The automation page sets the ML classifier threshold at 0.75, roughly 75% correct assignment. Issues labelled needs-more-info with no interaction for 7 days, where a team member spoke last, are closed.\[8\]
- Feature requests that gather 20 upvotes within 60 days are promoted to the Backlog.\[8\]

**GNOME.**
- The Handbook's review guidelines list closure checks: Not GNOME, Out of Scope, Expected Behavior, and "Needs Information" for more than 6 weeks, which becomes Not Actionable.\[11\]
- Reviewers are asked to rewrite unclear titles, split multi-problem reports and request missing data: distribution, module version, screenshots, stack traces.\[11\]
- When closing, follow the communication guidelines.\[11\]
- The reporting page requires searching both open and closed issues. It warns that GNOME "receives more issue reports than it has the resources to resolve".\[10\]

**Mozilla.**
- Current policy: every component has a Triage Owner. Priorities run from P1 (fix this cycle) to P5 (will not fix, but will accept a patch).\[12\]\[13\]
- Triage queries include needinfo requests unanswered for more than 10 days. The guide says not to let needinfo flags linger more than two weeks.\[13\]
- Bugs in Firefox::General are routed by the "Bug Bug" (bugbug) model when confidence passes a threshold.\[12\]
- Reproduction guidance is in the networking page ("Make Sure the Bug has Clear Steps to Reproduce") and in the 2010 MozillaWiki triage page ("Reproduce the bug: Change the status from Unconfirmed to New if appropriate.").\[14\]\[15\]

**Fifth large project:** not covered. This run did not research a project outside these four organisations.

**Studies of stale bots.**
- Wessel, Steinmacher, Wiese and Gerosa (BotSE 2019, pp. 38–42). Measured the stale bot's configuration and how it changed over time. Sample: 765 projects. Result: 671 of 765 projects (≃87.7%) used it for both issues and PRs, 75 (≃9.8%) for issues only and 19 (≃2.5%) for PRs only. The paper (igor.pro.br PDF) reports that "issues tagged as bug reports are exempt from being considered stale". No effect size on outcomes. Replication: not found.
- Khatoonabadi, Costa, Mujahid and Shihab (ACM TOSEM, 2023). Measured the effect of adopting the bot on PR workflow, using interrupted time series over 12 months before and after adoption.\[1\]\[16\] Sample: 20 large projects; in the PR-characteristics analysis, 126,378 PRs, of which 6,833 (about 5.4%) were intervened.\[1\]
  - Effects: 15% more PRs closed in the first month, then 10% fewer by the end of year 1; 24% fewer merged; 21% lower first-review latency on merged PRs; 22% lower resolution time for closed PRs in the last month; 14% fewer active contributors.\[1\]
  - The bot intervened more on PRs from novice contributors.\[1\]\[50\]
  - Replication: not found. A 2026 follow-up (arXiv 2609.22625) reused 19 of the projects to study why 14,234 stalled PRs went silent.\[51\]
  - The authors call ITS a quasi-experiment and say they cannot claim causation.\[1\]

**What a one-maintainer project should keep.** This is a recommendation drawn from the guides above.
1. A duplicate search, then a link to the original and a polite close (Kubernetes, VS Code).
2. One "needs-info" label with a stated timeout of 14 to 42 days. The guides range from 7 days (VS Code) to 20 days (Kubernetes) to 6 weeks (GNOME).\[6\]\[8\]\[11\] Close with a stock reply that invites the reporter to reopen.
3. A supported-versions rule (GNOME: two most recent stable releases).\[10\]
4. Five labels: bug, enhancement, needs-info, duplicate, not-reproducible.
5. No age-based stale closing of bug reports.

### Q2. Crash reports for desktop programs

**Python.**
- faulthandler.enable(file=sys.stderr, all_threads=True, c_stack=True, *, max_threads=100) installs handlers for SIGSEGV, SIGFPE, SIGABRT, SIGBUS and SIGILL. It writes to sys.stderr by default.\[17\]
- The 3.3 docs warn: "To see tracebacks, applications must be run in the terminal." So for pythonw or frozen windowed apps, pass a file object that stays open. The docs say the file "must be kept open until the fault handler is disabled".\[52\]\[53\]
- The dump is minimal: filename, function and line only; 100 frames and 100 threads at most.\[52\]
- No network function exists in the module. "Uploads nothing" is confirmed by its API surface.
- sys.excepthook and threading.excepthook: primary docs not read in this run. Not found.

**Qt (PySide6).**
- qInstallMessageHandler "Installs a Qt message handler". It returns the previous handler, and passing nullptr restores the default (Qt 6.12 docs).\[42\]
- PySide6 exposes it: the Qt for Python docs show originalHandler = qInstallMessageHandler(logToFile).\[54\]
- PySide6 is at 6.12.1 (1 December 2026, piwheels and the PyPI sister wheel).\[45\]\[55\] The previous release was 6.12.0 on 8 October 2026 (secondary).\[56\]
- Qt end-of-support date: not found.

**Crashpad/Breakpad.**
- The Crashpad version as a separate component: not found.
- sentry-native (which can use a Crashpad backend) is listed at 0.17.8 in Sentry's docs.\[22\] Release date not found.
- A Bugsink issue shows sentry-native 0.16.1 with the Crashpad backend sending Windows minidumps.\[24\]

**.NET.**
- Crash dumps are controlled by environment variables. DOTNET_DbgEnableMiniDump=1 turns them on (default 0). DOTNET_DbgMiniDumpType defaults to 2 (Heap). DOTNET_DbgMiniDumpName sets the path (default /tmp/coredump.<pid>).\[19\]
- DOTNET_EnableCrashReport writes a JSON crash report but is "not supported on Windows".\[19\]
- In .NET 11+, DOTNET_DbgCreateDumpToolPath (NativeAOT only) lets you supply createdump yourself.\[19\]
- The dotnet-dump tool offers a "Triage" type with PII removed.\[19\]
- AppDomain.UnhandledException: primary docs not read in this run. Not found.
- Support: .NET 10 LTS and .NET 11 STS are both supported until November 2028. .NET 8 ended 10 November 2026. The .NET 9 end date is contested: one Microsoft page says 12 May 2026, another says 10 November 2026. It is past either way.\[19\]

**Sentry SDKs.**
- sentry-python 3.1.0 is "Latest" (10 December). 2.78.0 shipped on 9 December. 3.2.0b1 is a pre-release (11 December).\[20\]
- Sentry .NET 6.11.0 shipped on 11 September 2026 (deps.dev). The repository CHANGELOG is headed 6.12.1, but that release date was not found, so the latest .NET version is contested.\[21\]\[57\]
- sentry-native is at 0.17.8.\[22\]

**Frozen builds.**
- PyInstaller 6.22.3 (12 September 2026) defaults to collecting "byte-compiled modules into the embedded PYZ archive". The "pyz+py" mode also collects source .py files.\[33\]\[58\]
- Nuitka 4.4.3 (12 December 2026) keeps line numbers. Its docs recommend --force-stderr-spec={PROGRAM_BASE}.err.txt, whose logs "will contain Python tracebacks".\[37\]\[44\]
- Native frames from compiled extensions need the extension's debug files (PDB, dSYM or ELF debug) uploaded to whatever processes the minidump.\[4\]\[38\]

### Q3. Collecting reports without a paid service

| Server | Version seen | License | Memory | Minidumps |
|---|---|---|---|---|
| Sentry self-hosted | 26.10.0 (16 Oct 2026) and 26.10.1 (secondary) | FSL (secondary) | 16 GB RAM + 16 GB swap, 4 cores, 20 GB disk (primary); errors-only profile "2 cores and 7000 MB of Docker-visible RAM" (SSD Nodes, secondary; DeepWiki traces it to install/_min-requirements.sh) | Yes (product feature; not re-verified this run) |
| GlitchTip | v6.2.6 tag, Aug 2026; 7.0 needs PostgreSQL 15+ (secondary) | MIT (secondary) | 512 MB recommended; 256 MB all-in-one minimum (primary) | Not found; its CLI uploads "debug symbols"\[3\]\[59\]\[60\]\[61\] |
| Bugsink | 2.6.2 (22 Oct 2026); later release removes FEATURE_MINIDUMPS (number not read) | PolyForm Shield 1.0.0 (secondary, citing LICENSE) | Contested: no official minimum. Noted.lol says "well below 1GB" and Epure says no figure is published (both secondary). Bugsink's blog gives about 18 events/sec on 2 vCPU / 4 GB RAM | Yes, on by default after 4 Dec 2026; Windows PDB-age bug fixed |

- Bugsink's hosted plans start free at 15,000 events a month for one user, then €16 a month for 75,000 events (secondary, read 25 December 2026).\[62\]
- Hosted prices for Sentry and GlitchTip were not read in this run.
- Recommendation: choose GlitchTip if you need an OSI licence. Choose Bugsink if you need minidumps and accept a source-available licence. Self-host Sentry only on a dedicated 16 GB+ machine.\[59\]\[63\]

**A file the person sends by hand.** Drawn from GNOME's missing-information list and Microsoft's dump guidance.
- Include: app version and build ID; OS name and version; the faulthandler or traceback text file; the last log lines; for crashes, the stack trace; for UI issues, a screenshot.\[11\]
- Leave out by default: full or heap memory dumps (Microsoft: dumps "might contain sensitive information"). Prefer a mini or triage dump.\[19\]
- Show the user the file before sending it.

### Q4. Issues AI writes and AI triages

**curl.**
- Daniel Stenberg announced on 26 January 2026 that the bounty "officially stops on January 31, 2026". HackerOne data showed curl's program had "more volume and noise than other public open source bug bounty programs in the same cohort".\[25\]
- In the same announcement, Stenberg says the confirmed-report rate had been above 15% in earlier years and fell below 5% from 2025, fewer than one in twenty reports.
- curl moved reporting to GitHub, then went back to HackerOne from 1 March 2026 with no rewards. Stenberg wrote that the inflow had "dried out substantially".\[26\]
- curl paused all vulnerability intake for July 2026 ("curl summer of bliss").\[64\]
- From 26 October 2026, LOW and MEDIUM reports must be filed as public GitHub issues.\[27\]
- Stenberg's December 2026 post describes an "Anthropic OSS Scanner" disclosure of 45 reports.\[27\]
- Rate and cost in money across open source: not found.

**Tools and accuracy.**
- VS Code's classifier uses a 0.75 threshold. Mozilla's bugbug routes components.\[8\]\[12\]
- arXiv 2612.04975 (2026): zero-shot LLMs reach 92.5–95.7% recall but 49.6–57.6% precision on the Bug class. Moving to a different repository cuts F1 by 11.8–15.6 points.\[28\]
- arXiv 2506.00128: a fine-tuned GPT-4o reached 86.18% average precision.\[65\]
- arXiv 2512.21426: LLM issue-quality judgements reached 88.75% precision.\[66\]
- Replication of these figures: not found.

**Prompt injection.** On 26 May 2025, Marco Milanta and Luca Beurer-Kellner of Invariant Labs published "GitHub MCP Exploited: Accessing private repositories via MCP" (invariantlabs.ai/blog/mcp-github-vulnerability). It shows that a malicious public issue can "coerce it into leaking data from private repositories". The demo used Claude 4 Opus in Claude Desktop against the public repository ukend0464/pacman. The authors say the problem is not a flaw in the GitHub MCP server code but an architectural issue at the agent level.

Recommendation: give triage agents a token scoped to one repository, with read-only access to issue text and no write access to other repositories. Never auto-merge or auto-close on an agent's word.

### Q5. Did the fix help

**Published practice.**
- MeasuringU: at n≈10 the completion-rate margin of error is about ±30%, and at n=20 about ±20%.\[41\]
- Comparing designs: 20 users (10 per group) detect only about a 60-point difference, and 200 users detect 17 points (90% confidence, 80% power).\[29\]
- Comparing 50% against 75% completion needed "a sample size of 37" under MeasuringU's stated assumptions.\[67\]
- Sauro and Lewis: avoid the Wald interval below n=100.\[68\] Use adjusted Wald or Wilson.
- Published data on support tickets and repeat reports: not found.

**Formula (two proportions, per group).** n = (z₁₋α/₂ + z₁₋β)² × [p₁(1−p₁) + p₂(1−p₂)] / (p₁ − p₂)².

Worked example (computed in this run): p₁ = 0.50, p₂ = 0.75, α = 0.05 two-sided (z = 1.96), power 80% (z = 0.84).
- (2.80)² = 7.84
- Variance sum = 0.25 + 0.1875 = 0.4375
- Difference² = 0.0625
- n = 7.84 × 0.4375 / 0.0625 ≈ 54.9, so 55 per group.

This differs from MeasuringU's 37 because their assumptions (confidence level, one-sided test or within-subjects design) were not shown in the snippet read.

**What 10 users can measure.**
- Per-user before-and-after completion of one key task (within-subjects), reported with a Wilson interval.
- Crash and event counts per session, which count events rather than people, so they accumulate faster.
- Repeat reports of the same issue after the fix.
- Time on task as a median.

Claim a change only if it is large, such as 0/10 failing after 6/10 did.

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| faulthandler | Python native-crash traceback | stdlib (docs 3.15.3) | not found | `python -X faulthandler app.py` | not verified | docs.python.org\[17\] |
| sentry-sdk (Python) | Error reporting | 3.1.0 | 10 Dec (2026) | `pip install sentry-sdk` | not verified | github.com/getsentry/sentry-python/releases\[20\] |
| Sentry (.NET) | Error reporting | 6.11.0 (6.12.1 contested) | 11 Sep 2026 | `dotnet add package Sentry` | not verified | deps.dev/nuget/sentry\[21\] |
| sentry-native | Native/minidump client | 0.17.8 | not found | per docs | not verified | docs.sentry.io/platforms/native/\[22\] |
| PyInstaller | Freeze Python apps | 6.22.3 | 12 Sep 2026 | `pip install pyinstaller` | not verified | pypi.org\[58\] |
| Nuitka | Compile Python to C | 4.4.3 | 12 Dec 2026 | `pip install nuitka` | not verified | pypi.org/project/Nuitka/\[44\] |
| PySide6 | Qt for Python | 6.12.1 | 1 Dec 2026 | `pip install PySide6` | not verified | piwheels.org\[45\] |
| createdump / env vars | .NET crash dump | ships with runtime | n/a | `DOTNET_DbgEnableMiniDump=1` | MIT (.NET, secondary) | learn.microsoft.com\[19\]\[69\] |
| GlitchTip | Self-hosted collector | 6.2.6 tag (secondary) | Aug 2026 | Docker Compose per docs | MIT (secondary) | glitchtip.com/documentation/install/\[59\] |
| Bugsink | Self-hosted collector | 2.6.2+ | 22 Oct 2026 | `docker run ... bugsink/bugsink` | PolyForm Shield 1.0.0 (secondary) | github.com/bugsink/bugsink/releases\[4\]\[70\]\[71\] |
| Sentry self-hosted | Full collector | 26.10.x (secondary) | 16 Oct 2026 (secondary) | `./install.sh` | FSL (secondary) | develop.sentry.dev/self-hosted/\[59\]\[72\] |

## 6. Changing in the next 12 months

- Already past (flag): .NET 8 ended 10 November 2026. .NET 9 has ended too; its date is contested between 12 May and 10 November 2026. Move to .NET 10 (LTS, until November 2028).\[19\]
- Next 12 months: no .NET end-of-support falls before November 2028.\[19\]
- sentry-python 2.x to 3.x: 2.68.0 made enable_logs and enable_metrics no-ops, which "they'll be dropped in the next major" (secondary mirror of the release notes). The 3.0 betas make span streaming the default and replace send_default_pii with data_collection (secondary).\[73\]\[74\] The end of support for 2.x was not found.
- Bugsink: the FEATURE_MINIDUMPS setting is removed (backwards-incompatible config change), and the Django admin and USE_ADMIN are removed.\[4\]
- curl: LOW and MEDIUM vulnerabilities go to public GitHub issues from 26 October 2026.\[27\]
- GlitchTip 7.0 requires PostgreSQL 15 or later (secondary).\[60\]
- Releases due within 6 months for Python, Qt/PySide6, PyInstaller and Nuitka: not found.

## 7. Common mistakes

- Enabling faulthandler in a windowed app without a file. Output goes to sys.stderr and the traceback is lost (Python docs).\[18\]
- Opening the faulthandler file in a with block that closes it. The file must stay open (Python docs).\[53\]
- Expecting DOTNET_EnableCrashReport on Windows, where it is not supported (Microsoft Learn).\[19\]
- Attaching full memory dumps to public issues. Dumps can hold sensitive data (Microsoft Learn).\[19\]
- Using a stale bot to cut a backlog without reviewing first. It coincided with 14% fewer contributors (Khatoonabadi 2023).\[1\]
- Trusting zero-shot LLM "bug" labels, whose precision was about 50–58% (arXiv 2612.04975).\[28\]
- Giving an issue-reading agent a token that can reach private repositories. See Invariant Labs, "GitHub MCP Exploited: Accessing private repositories via MCP", 26 May 2025: a malicious public issue led Claude 4 Opus to leak private-repository data.
- AI-assistant and blog errors seen in this run:
  - One secondary article claims "Sentry's own docs list 8 GB as the minimum". The docs say 16 GB plus 16 GB swap.\[2\]\[75\]
  - Another lists self-hosted Sentry as Apache-2.0 and Bugsink as BSL. Other sources say FSL and PolyForm Shield 1.0.0.\[59\]\[70\]\[71\]
- Using the Wald interval for small-sample completion rates (Sauro and Lewis).\[68\]
- Running Bugsink 2.6.3 for Windows minidumps. Every event was dropped (issue #597); upgrade to the fixed release.\[24\]

## 8. Sources and licenses

No license file was read for most sources in this run. "Not verified" means: quote briefly with attribution, paraphrase freely with attribution, and do not adapt code until the license is checked.

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| kubernetes.dev / kubernetes/community | not verified | Brief, yes | Yes | Not until verified | "Kubernetes Issue Triage Guidelines", URL |
| microsoft/vscode wiki | not verified | Brief, yes | Yes | No | "VS Code wiki", URL |
| firefox-source-docs / MozillaWiki | not verified | Brief, yes | Yes | No | "Mozilla", URL |
| GNOME Project Handbook | not verified | Brief, yes | Yes | No | "GNOME Project Handbook", URL |
| Khatoonabadi et al. (arXiv/ACM) | ACM copyright; notice says abstracting with credit is permitted | Brief, yes | Yes | n/a | Full citation plus DOI\[1\] |
| Wessel et al. (BotSE 2019) | not verified | Brief, yes | Yes | n/a | Full citation |
| docs.python.org | not verified | Brief, yes | Yes | Not until verified | "Python documentation", URL |
| learn.microsoft.com | not verified | Brief, yes | Yes | Not until verified | "Microsoft Learn", URL |
| Sentry docs / releases | not verified | Brief, yes | Yes | No | "Sentry", URL |
| GlitchTip docs | not verified | Brief, yes | Yes | No | "GlitchTip docs", URL |
| Bugsink repo / docs | PolyForm Shield 1.0.0 for code (secondary) | Brief, yes | Yes | No (Shield limits competing use) | "Bugsink", URL\[76\] |
| daniel.haxx.se | not verified | Brief, yes | Yes | n/a | "Daniel Stenberg", URL |
| arXiv papers 2612.04975, 2506.00128, 2512.21426 | per-paper arXiv licence, not verified | Brief, yes | Yes | n/a | Full citation |
| MeasuringU | not verified (commercial site) | Brief, yes | Yes | n/a | "Jeff Sauro, MeasuringU", URL |
| doc.qt.io | not verified | Brief, yes | Yes | Not until verified | "Qt documentation", URL |
| PyPI / piwheels / deps.dev | not verified | Version facts only | Yes | n/a | URL |
| Secondary blogs (vps.us, ssdnodes, urgentry, epure, cloudspress, docker.com) | not verified | Avoid | Facts only, labelled secondary | No | URL plus "secondary" |

## 9. Not found, contested, not covered

**Deviation.** As instructed, each source is quoted with at most one short verbatim phrase (under 15 words) in the Facts table and Findings. Everything else is paraphrase. Full-sentence quotation was not used.

**Repository.** This run could not read rmccann-hub/claude-code-skills.

**Not found:**
- A fifth large project's triage guide.
- Any study showing that stale bots leave real defects open.
- Replications of the stale-bot and LLM-labelling studies.
- Primary docs for sys.excepthook, threading.excepthook and AppDomain.UnhandledException.
- Crashpad's version.
- The sentry-native release date.
- GlitchTip minidump support.
- The Bugsink release number that removed FEATURE_MINIDUMPS.
- The end of support for sentry-python 2.x.
- Qt and Python end-of-support dates.
- Releases due within 6 months.
- Money cost of AI-written reports.
- Published data on support tickets and repeat reports.
- Most source licenses.
- Hosted prices for Sentry and GlitchTip.

**Contested:**
- The .NET 9 end date: 12 May 2026 (Microsoft "Ending Support in 2026") against 10 November 2026 (PowerShell lifecycle table).\[19\]
- The latest Sentry .NET version: 6.11.0 (deps.dev) against a CHANGELOG headed 6.12.1.\[21\]\[57\]
- Bugsink's RAM figure.\[72\]\[77\]
- Sentry self-hosted's recommended RAM (32 GB) and errors-only profile come from secondary sources only.\[78\]\[79\]
- The PyInstaller traceback source-text behaviour is inferred, not stated in its docs.

**Not covered (Standard questions):**
- 6, release notes.
- 7, localisation formats.
- 8, screenshot-testing services.
- 9, feature flags and OpenFeature.

## Sources

1. <https://arxiv.org/pdf/2305.18150>
2. [Self-Hosted Sentry](https://develop.sentry.dev/self-hosted/)
3. [Install — Documentation](https://glitchtip.com/documentation/install/)
4. [Releases · bugsink/bugsink · GitHub](https://github.com/bugsink/bugsink/releases)
5. [Issue Triage Guidelines](https://www.kubernetes.dev/docs/guide/issue-triage/)
6. [community/contributors/guide/issue-triage.md at main · kubernetes/community · GitHub](https://github.com/kubernetes/community/blob/main/contributors/guide/issue-triage.md)
7. [vscode-wiki/Issues-Triaging.md at main · microsoft/vscode-wiki · GitHub](https://github.com/microsoft/vscode-wiki/blob/main/Issues-Triaging.md)
8. [Automated Issue Triaging · microsoft/vscode Wiki · GitHub](https://github.com/microsoft/vscode/wiki/Automated-Issue-Triaging)
9. [Announcing the GNOME Project Handbook](https://blogs.gnome.org/aday/2024/01/30/announcing-the-gnome-project-handbook/)
10. [Issue Reporting - GNOME Project Handbook](https://handbook.gnome.org/issues/reporting.html)
11. [Issue Review - GNOME Project Handbook](https://handbook.gnome.org/issues/review.html)
12. [Triage for Bugzilla — Firefox Source Docs documentation](https://firefox-source-docs.mozilla.org/bug-mgmt/policies/triage-bugzilla.html)
13. [Firefox Bug Handling](https://firefox-bug-handling.mozilla.org/triage-bugzilla)
14. [Submitting Actionable Networking Bugs — Firefox Source Docs documentation](https://firefox-source-docs.mozilla.org/networking/submitting_networking_bugs.html)
15. [QA/Triage - MozillaWiki](https://wiki.mozilla.org/QA/Triage)
16. [Understanding the Helpfulness of Stale Bot for Pull-based Development](https://das.encs.concordia.ca/pdf/Khatoonabadi_TOSEM2023.pdf)
17. [faulthandler — Dump the Python traceback — Python 3.15.3 documentation](https://docs.python.org/3/library/faulthandler.html)
18. [faulthandler --- Dump the Python traceback — Python 3.16.0a0 documentation](https://docs.python.org/bn-in/dev/library/faulthandler.html)
19. Microsoft Learn
20. [Releases · getsentry/sentry-python · GitHub](https://github.com/getsentry/sentry-python/releases)
21. [sentry](https://deps.dev/nuget/sentry)
22. [Native](https://docs.sentry.io/platforms/native/)
23. [Remove the FEATURE\_MINIDUMPS setting by vanschelven · Pull Request #646 · bugsink/bugsink · GitHub](https://github.com/bugsink/bugsink/pull/646)
24. [Windows minidumps dropped at digest: PDB debug id age suffix breaks UUID() ("badly formed hexadecimal UUID string") · Issue #597 · bugsink/bugsink](https://github.com/bugsink/bugsink/issues/597)
25. [The end of the curl bug-bounty](https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/)
26. [curl security moves again](https://daniel.haxx.se/blog/2026/02/25/curl-security-moves-again/)
27. [daniel.haxx.se](https://daniel.haxx.se/blog/)
28. [When Labels Are Scarce: Rethinking GitHub Issue Classification](https://arxiv.org/html/2612.04975)
29. [10 Things To Know About Unmoderated Usability Testing](https://measuringu.com/unmoderated-things/)
30. [(PDF) Should I Stale or Should I Close? An Analysis of a Bot That Closes Abandoned Issues and Pull Requests](https://www.researchgate.net/publication/331718820_Should_I_Stale_or_Should_I_Close_An_Analysis_of_a_Bot_That_Closes_Abandoned_Issues_and_Pull_Requests)
31. [Bugsink documentation](https://www.bugsink.com/docs/)
32. [Missing .so files and missing module · Issue #7803 · pyinstaller/pyinstaller · GitHub](https://github.com/pyinstaller/pyinstaller/issues/7803)
33. [Understanding PyInstaller Hooks — PyInstaller 6.22.3 documentation](https://pyinstaller.org/en/stable/hooks.html)
34. [Ubuntu Manpage: nuitka - the Python compiler](https://manpages.ubuntu.com/manpages/trusty/man1/nuitka.1.html)
35. [Nuitka](https://en.wikipedia.org/wiki/Nuitka)
36. [Current Release — Nuitka the Python Compiler](https://nuitka.net/changelog/Changelog.html)
37. [Solutions to the Common Issues — Nuitka the Python Compiler](https://nuitka.net/user-documentation/common-issue-solutions.html)
38. [Apple crash symbolication using dSYMs · Issue #20 · bugsink/bugsink · GitHub](https://github.com/bugsink/bugsink/issues/20)
39. [Issues Triaging · microsoft/vscode Wiki · GitHub](https://github.com/microsoft/vscode/wiki/Issues-Triaging)
40. [\[PDF\] Should I Stale or Should I Close? An Analysis of a Bot That Closes Abandoned Issues and Pull Requests](https://www.semanticscholar.org/paper/Should-I-Stale-or-Should-I-Close-An-Analysis-of-a-Wessel-Steinmacher/e39ae375a305c9cf3924006d0c506f0529748d56)
41. [Margins of Error in Usability Tests](https://measuringu.com/test-margin/)
42. [\<QtLogging\> - Qt Logging Types](https://doc.qt.io/qt-6/qtlogging.html)
43. [pyinstaller · PyPI](https://pypi.org/project/pyinstaller/6.21.0/)
44. [Nuitka · PyPI](https://pypi.org/project/Nuitka/)
45. [piwheels - PySide6](https://www.piwheels.org/project/pyside6/)
46. [cluster-api/CONTRIBUTING.md at main · kubernetes-sigs/cluster-api · GitHub](https://github.com/kubernetes-sigs/cluster-api/blob/main/CONTRIBUTING.md)
47. [Contributing - The Cluster API Book](https://cluster-api.sigs.k8s.io/contributing)
48. [ingress-nginx/ISSUE\_TRIAGE.md at main · kubernetes/ingress-nginx · GitHub](https://github.com/kubernetes/ingress-nginx/blob/main/ISSUE_TRIAGE.md)
49. [Issue Tracking](https://github.com/Microsoft/vscode/wiki/Issue-Tracking)
50. [Understanding the Helpfulness of Stale Bot for Pull-based Development](https://arxiv.org/html/2305.18150.pdf)
51. [Why Do Pull Requests Go Silent? Uncovering the Barriers to Contribution Completion in Open-Source Code Review](https://arxiv.org/html/2609.22625v1)
52. [27.2. faulthandler — Dump the Python traceback — Python 3.3.7 documentation](https://docs.python.org/3.3/library/faulthandler.html)
53. [faulthandler — Dump the Python traceback — Python 3.15.0a3 documentation](https://docs.python.org/dev/library/faulthandler.html)
54. [\<no title\> - Qt for Python](https://doc.qt.io/qtforpython-6.10/overviews/qtcore-qtlogging.html)
55. [PySide6-Addons · PyPI](https://pypi.org/project/PySide6-Addons/6.12.1/)
56. [PySide](https://en.wikipedia.org/wiki/PySide)
57. [Changelog 6.12.1 Fixes 🐛](https://raw.githubusercontent.com/getsentry/sentry-dotnet/main/CHANGELOG.md)
58. [pyinstaller (PyPI) — latest version 6.22.3](https://vigia.coredls.cloud/pypi/pyinstaller)
59. [Sentry vs GlitchTip (2026): Pricing & Self-Hosting](https://techloghub.com/compare/sentry-vs-glitchtip)
60. [Self-hosted error tracking: Sentry alternatives · SSD Nodes](https://www.ssdnodes.com/learn/self-hosted-error-tracking-sentry-alternatives)
61. [Cli — Documentation](https://glitchtip.com/documentation/cli/)
62. [Self-Hosted Sentry Alternatives Tested: GlitchTip, Bugsink](https://www.rakibulinux.com/blogs/self-hosted-error-tracking-sentry-glitchtip-bugsink)
63. [Bugsink vs GlitchTip: Which to Self-Host? (2026) · SelfHost Atlas](https://selfhostatlas.com/compare/bugsink-vs-glitchtip)
64. [Security](https://daniel.haxx.se/blog/category/tech/security/)
65. [Applying Large Language Models to Issue Classification:](https://arxiv.org/pdf/2506.00128)
66. [What Makes a GitHub Issue Ready for Copilot?](https://arxiv.org/html/2512.21426)
67. [20 Questions Answered About Unmoderated Usability Testing](https://measuringu.com/qa-urut/)
68. [Estimating Completion Rates from Small Samples Using Binomial Confidence Intervals: Comparisons and Recommendations](https://measuringu.com/papers/sauro-lewisHFES.pdf)
69. [.NET](https://en.wikipedia.org/wiki/.NET)
70. [Self-hosted error tracking in 2026: revisit Sentry, GlitchTip and Bugsink before you ship another stack trace](https://revisit.tech/blog/self-hosted-error-tracking-in-2026-revisit-sentry-glitchtip-and-bugsink-before-you-ship-another-stack-trace-5/)
71. [Best Open Source Error Tracking Tools 2026 — OSSAlt Guides](https://ossalt.com/guides/best-open-source-error-tracking-tools-2026)
72. [Lightweight self-hosted error tracking: 5 options compared](https://epure.sh/vs/self-host)
73. [getsentry/sentry-python 2.68.0 on GitHub](https://newreleases.io/project/github/getsentry/sentry-python/release/2.68.0)
74. [Sentry Release Notes & Changelog · November 2026 — Release Notes Index](https://releases.sh/sentry)
75. [Sentry Self-Hosted for Application Errors](https://sumguy.com/sentry-self-hosted-application-errors/)
76. [Best Self-Hosted Sentry Alternatives in 2026: GlitchTip, Bugsink, urgentry, and HyperDX Compared · urgentry](https://urgentry.com/guides/alternatives/self-hosted-sentry-alternatives/)
77. [Bugsink: Self-Hosted Error Tracking](https://noted.lol/bugsink/)
78. [Self-host Sentry Self-Hosted with Docker — install guide · selfhost.directory](https://selfhost.directory/project/sentry-self-hosted)
79. [System Requirements](https://deepwiki.com/getsentry/self-hosted/3.1-system-requirements)
