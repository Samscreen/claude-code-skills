# Verification: R27b user experience follow-up (2026-12-26)

The owner ran prompt version 2 on claude.ai and attached the report on 2026-12-26. The claims that
reached `testing-with-people`, `progress-and-notifications`, `gui-testing`, `windows-and-dialogs` or
`usability-review` were checked at their sources the same day, and each has a fact row in its
module. The report below is unedited.

| Claim | Status | Checked against (2026-12-26) |
|---|---|---|
| KDE: progress past 1 s; determinate where countable; no staying in the tray | verified | develop.kde.org/hig/simple_by_default |
| KDE: no completion or notification guidance found | contradicted | develop.kde.org/hig/status_changes: foreground rule, three urgency levels, progress on the task manager |
| GNOME: about 3 s, a bar past 30 s; may pause at 100%; progress windows not recommended | verified | GNOME HIG, Spinners and Progress bars |
| GNOME: the current HIG has no cancel rule | contradicted | GNOME HIG, Progress bars: consider pause or cancel for destructive or heavy work |
| GNOME: a notification's title alone tells it | verified | GNOME HIG, Notifications |
| Microsoft: 2 s, busy pointer then a bar at 5 s, no early 100%, Cancel or Stop, time left every 5 s, sound past 2 minutes | verified; a Windows 7 guide, and the module says so | Win32 UX guide, Progress bars |
| Microsoft, current: spinner at 1 to 3 s, loading UI in 100 to 200 ms, dialog with an estimate or a toast past 10 s | verified | Learn, Responsive apps |
| Taskbar progress for long tasks; flashing marks completion | first part verified; flashing for completion contradicted | Win32 UX guide, Taskbar |
| Microsoft's rule on confirmations (a gap in the report) | verified, gap filled | Win32 UX guide, Confirmations |
| Apple: determinate when possible, even pace; show something at once; none while in front | verified | Apple HIG data: progress-indicators, loading, notifications |
| Holding off sleep: SetThreadExecutionState | verified (not in the report) | Learn, winbase |
| appium-windows-driver deprecated, fails on Appium 4; WinCore replaces it | verified | Driver README, npm, Appium's 3-to-4 guide |
| WinCore's current version is 4.1.x | contradicted: 6.2.5 | registry.npmjs.org |
| Appium 4's release date not found | contradicted: 4.0.0 on 2026-11-15 | registry.npmjs.org |
| Mac2 5.6.2 is newest; which major needs Appium 4 not found | contradicted: 5.7.0; 5.0.0 on | npm, driver README |
| pywinauto 0.6.9 stable, 1.0.0b1 pre-release; FlaUI.UIA3 5.0.0 | verified | PyPI, NuGet |
| Hosted windows-11-arm is non-interactive | contradicted by a maintainer: interactive, no foreground; first-logon windows still an open issue | runner-images issues 14049, 14069, read through Exa |
| GitHub documents an interactive desktop on hosted runners | not found | GitHub's runner reference page: no statement |
| L = 31%; 84% at five people; several small rounds | verified | NN/g, two articles; arithmetic redone |
| Faulkner: 55% to 99% at five; 80% at ten; 95% at twenty | verified (ten: 80% in the abstract, 82% in the table) | Full text of the paper |
| Think-aloud lowers task performance (a gap in the report) | verified, gap filled | van den Haak and others, 2003 |
| Evaluator effect, 5% to 65%, eleven studies | verified | Hertzum and Jacobsen, 2001 |
| Cognitive walkthrough: four questions, learnability only | verified | NN/g; Wharton and others, 1993 |
| SUS: items mean nothing alone; mean 68; 12 people to compare | first verified; 68 not re-read (page answers 403, so its 2026-11-10 check stands); 12 is secondary, through Lewis and Sauro | Brooke; Lewis and Sauro, 2009 |
| Consent: separate choices, a copy, withdrawal | verified | NN/g, consent |
| AI review against experts: 21.2% overlap, 27 of 111 false | verified | arXiv 2506.16345 |
| AI review finding 73% and 77%, above five experts | verified; the issue list includes the AI's own finds, preprint | arXiv 2507.02306 |
| No study compares an AI review with observed users | contradicted: precision 0.61 to 0.66, recall 0.35 to 0.38 | arXiv 2411.00634 (ICSE 2025) |
| The rest of the report: Virzi, Woolrych and Cockton, Boren and Ramey, Spencer's shorter walkthrough, security-warning click rates | not used | Spencer, Akhawe and Felt, and Boren's abstract were read; the others weren't opened |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R27b · FORM: research-result v1
Save as: R27b-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R27b: Progress and notifications, testing with people, desktop GUI drivers, window readiness, and measured AI evaluation

The biggest change since R27 is Appium's Windows path. The old Appium Windows driver, which ran through WinAppDriver, is now officially deprecated and won't run on Appium 4.\[1\] Its replacement is appium-wincore-driver, which drives UI Automation directly.\[2\] So "Windows GUI tests go through FlaUI or pywinauto" is incomplete. Two of the five "What we believe" items also need rewording: the five-user figure and window readiness.

**TL;DR**
- Windows automation: install `appium-wincore-driver`, not `appium driver install windows`. The old driver is deprecated and fails on Appium 4. Mac2 is very active (v5.6.2, 23 Dec 2026). Whether hosted Windows runners give a desktop session is contested: no GitHub document was found, community probes disagree, and the ARM image is reported non-interactive.
- Progress and notification thresholds differ by platform: KDE about 1 s, Microsoft 2 s, GNOME about 3 s. All four platforms prefer determinate progress. Microsoft and GNOME send completion of long background work to system notifications, and GNOME requires the window itself to repeat what a notification says. Apple says to show placeholder content at once rather than wait for content. No platform found says "don't show the window until it's ready".
- "Five users find 85%" is a model output that assumes a 31% per-user discovery rate, not a law. Faulkner (2003) found that random sets of five found between 55% and 99% of problems. LLM heuristic evaluation reports more issues than experts but also more non-problems. The overlap with expert findings can be as low as 21%.

## 1. Summary

1. `appium-windows-driver` is deprecated and incompatible with Appium 4. Its official replacement is `appium-wincore-driver` (v3.x for Appium 3, v4.x for Appium 4), which uses UI Automation and needs no WinAppDriver.\[1\]\[2\]
2. Appium 4 is out of beta: the WinCore maintainers said so on 16 Nov 2026.\[3\] `appium driver install windows` no longer works on it, so use `appium driver install wincore`.\[4\]
3. WinAppDriver's last stable release is v1.2.1, released 5 Nov 2020. Microsoft's GitHub releases page lists it as "WinAppDriver v1.2.1 Latest" and lists "WinAppDriver v1.3 Release Candidate 1 (1.2.99)" (1 July) as the only later build. Appium's README says it "has not been maintained by Microsoft for years."\[5\] No Microsoft deprecation notice was found.
4. pywinauto's stable release is still 0.6.9 (6 Jan 2025); 1.0.0b1 is a pre-release (15 Oct 2026).\[6\] FlaUI's latest release is 5.0.0 (25 Feb 2025, secondary); 5.1 has been prepared but not released.\[7\]\[8\]
5. Appium Mac2 is very active: v5.6.2 shipped on 23 Dec 2026, after several releases a week in December.\[9\]\[10\]
6. Hosted-runner desktop sessions are contested. Several community probes found that x64 `windows-latest`/`windows-2025` jobs run in an interactive console session at 1024×768.\[11\]\[12\]\[13\] Others assert session 0.\[14\] The `windows-11-arm` image has a known first-logon privacy screen that blocks GUI tests.\[15\] No GitHub documentation statement was found.\[16\]\[17\]
7. Progress thresholds: KDE asks for progress on tasks over a second, Microsoft (Win32 guide) treats 2 s or more as lengthy, and GNOME sets about three seconds.\[18\]\[19\]\[20\] GNOME and Microsoft both say not to flash an indicator for very short work.\[19\]
8. All four platforms prefer determinate progress. GNOME says to avoid activity mode "wherever possible".\[21\] Microsoft says to use determinate progress for any bounded operation, even when the duration can't be predicted.\[20\]\[21\]\[22\]
9. Canceling: Apple asks for Cancel when interrupting is harmless, Pause as well when interrupting loses work, and an alert when canceling would lose progress.\[23\] Microsoft documents Cancel/Stop patterns, and Microsoft's responsiveness page asks for a cancel option in loading UI.\[20\]\[24\]
10. Telling someone who has switched away: Microsoft says background work over two minutes should use a notification,\[22\] and progress or completion must not steal focus.\[20\] GNOME uses system notifications for finished long work while the person is in other apps, and the window must repeat the notification's content.\[25\]
11. The Microsoft Win32 UX guide carries a banner saying it was written for Windows 7 and not updated.\[24\] Cite it as old but still referenced, not as current Fluent guidance.\[20\]\[26\]
12. Window readiness: Apple's "Loading" page says "Show something as soon as possible" and suggests placeholders.\[27\] No guideline was found on placeholders mistaken for data, on stale data shown as current, or on a window whose file or device is gone.
13. Think-aloud: NN/g still calls it possibly "the single most valuable usability engineering method." Boren and Ramey (2000) showed that practice diverges from the Ericsson and Simon theory it cites.\[28\]\[29\]
14. AI heuristic evaluation is measured but not settled. One study (preprint) found that GPT-4 covered 73–77% of a master issue set against 57–63% for five experts, but it also reported more non-problems. Another found GPT-4o matched only 21.2% of expert-found issues.\[30\]\[31\]
15. Confirmation habituation is measured. Akhawe and Felt (USENIX Security 2013) studied "25,405,944 warning impressions in Google Chrome and Mozilla Firefox in May and June 2013." They found click-through rates of 9–23% on malware and phishing warnings and 33.0% on Firefox SSL warnings. GNOME's guidelines prefer undo for this reason.\[32\]

## 2. Corrections

**Belief 1: "Five users find about 85% of a design's usability problems (Nielsen and Landauer, 1993), and later studies found that five users' yield varies widely by product and task."** Partly wrong in framing.
- The 85% is a model output, not an observed constant. NN/g: "The typical value of L is 31%, averaged across a large number of projects we studied" (https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/, read 2026-12-25).\[33\]
- NN/g itself now adds: "The 31% number was based on an average across several projects run in the early 90s" (https://www.nngroup.com/articles/5-test-users-qual-quant/, read 2026-12-25).\[34\]
- At L = 0.31 the formula gives 84.4% for five users (our calculation: 1 − 0.69⁵).
- The variation is real but is also sampling variance, not only variation "by product and task". In Faulkner's study, random sets of five drawn from 60 users of one product "found 99% of the problems; other sets found only 55%" (https://link.springer.com/content/pdf/10.3758/BF03195514.pdf, 2003).\[35\]
- The second half is confirmed and should be widened to include sampling luck.

**Belief 2: "Thinking aloud while working is the method NN/g recommends for most qualitative usability tests."** Confirmed. Add a nuance.
- NN/g: "Thinking aloud may be the single most valuable usability engineering method" and it "should be the first tool in your UX toolbox" (https://www.nngroup.com/articles/thinking-aloud-the-1-usability-tool/, read 2026-12-25).\[28\]
- NN/g's definition is concurrent: participants "use the system while continuously thinking out loud."\[28\]
- Nuance: Boren and Ramey (2000) show that practitioners' prompting diverges from the Ericsson and Simon theory they cite.\[29\] The module should not claim that usability think-aloud is "Ericsson and Simon protocol analysis".

**Belief 3: "Microsoft no longer maintains WinAppDriver, so Windows GUI tests go through UI Automation libraries such as FlaUI or pywinauto."** Out of date and incomplete.
- WinAppDriver is unmaintained in practice. Appium's driver README says it "has not been maintained by Microsoft for years" (https://www.npmjs.com/package/appium-windows-driver, read 2026-12-25).\[5\] No Microsoft deprecation notice was found.
- The WebDriver/Appium route did not die with WinAppDriver. The Appium README says: "This driver is deprecated and is not compatible with Appium 4 and later, since the WinAppDriver server only speaks the legacy JSONWP protocol. Its official replacement is the Appium WinCore Driver, which is compatible with both Appium 3 and 4" (https://github.com/appium/appium-windows-driver, read 2026-12-25).\[1\]
- WinCore "does not need WinAppDriver" (https://github.com/appium/appium-wincore-driver, read 2026-12-25).\[2\]
- Correct statement: Windows GUI tests go through UI Automation, either directly (FlaUI, pywinauto's `uia` backend) or through Appium's WinCore driver.

**Belief 4: "No platform guideline says a window shouldn't show before its content is ready. We suspect one does."** The suspicion is not supported. The guidelines that do address this point the other way.
- Apple: "**Show something as soon as possible.** If you make people wait for loading to complete before displaying anything, they can interpret the lack of content as a problem with your app or game. Instead, consider showing placeholder text, graphics, or animations as content loads" (https://developer.apple.com/design/human-interface-guidelines/loading.md, change log latest June 9, 2025).\[27\]
- Microsoft says the loading UI "should appear within the Fast interaction class" (100–200 ms) (https://learn.microsoft.com/windows/apps/develop/performance/responsive, read 2026-12-25).\[24\]
- Rewrite the belief as: "No guideline found says to hold a window back until it's ready. Apple and Microsoft say to show something (placeholder or loading UI) at once."

**Belief 5: "GNOME keeps notifications for events a person should see while in another app, and toasts for brief notices inside the app."** Confirmed but incomplete.
- GNOME: "Because they are shown by the system, notifications are a useful way of communicating with users while they are using other apps. If a message is only relevant while the sender app is being used, toasts are a better option" (https://developer.gnome.org/hig/patterns/feedback/notifications.html, read 2026-12-25).\[25\]
- Missing rule 1: "The app window should independently communicate all the information contained in notifications."\[25\]
- Missing rule 2: toasts are for "individual events, as opposed to ongoing states. The latter are better served by banners" (https://developer.gnome.org/hig/patterns/feedback/toasts.html). \[36\]

## 3. Facts table

"Read" means the date we read the page (2026-12-25) when the page shows no date of its own.

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | GNOME: what notifications are for | Events the person needs to see while using other apps | https://developer.gnome.org/hig/patterns/feedback/notifications.html | "Because they are shown by the system, notifications are a useful way of communicating with users while they are using other apps. If a message is only relevant while the sender app is being used, toasts are a better option."\[25\] | Read 2026-12-25 (no page date) |
| 2 | GNOME: notifications must not be the only channel | The window must repeat the content | same | "The app window should independently communicate all the information contained in notifications."\[25\] | Read 2026-12-25 |
| 3 | GNOME: completion as a notification example | A long operation finishing | same | "when a download or other long-running operation has finished"\[25\] | Read 2026-12-25 |
| 4 | GNOME: toasts against banners | Toasts for events, banners for states | https://developer.gnome.org/hig/patterns/feedback/toasts.html | "Toasts are transient and are therefore best suited to communicating individual events, as opposed to ongoing states. The latter are better served by banners."\[36\] | Read 2026-12-25 |
| 5 | GNOME: progress threshold | About 3 s | https://developer.gnome.org/hig/patterns/feedback/spinners.html | "Progress needs to be indicated whenever an operation takes more than around three seconds."\[19\] | Read 2026-12-25 |
| 6 | GNOME: delay the spinner | Show only after time has elapsed | same | "If an operation can vary in how long it takes, consider only showing the spinner after a period of time has elapsed."\[19\] | Read 2026-12-25 |
| 7 | GNOME: when to use a progress bar | Tasks over about 30 s | https://developer.gnome.org/hig/patterns/feedback/progress-bars.html | "as a rule of thumb, tasks that take over 30 seconds"\[21\] | Read 2026-12-25\[21\] |
| 8 | GNOME: indeterminate (activity) mode | Avoid | same | "Activity mode should be avoided wherever possible, particularly for long periods of time."\[21\] | Read 2026-12-25\[21\] |
| 9 | GNOME (old HIG, superseded): cancel near the bar | Pause and/or cancel | https://developer-old.gnome.org/hig/stable/progress-bars.html.en | "If the operation in progress is potentially destructive or resource intensive, consider placing a pause and/or cancel button close to the progress bar."\[37\] | Old HIG, archived; read 2026-12-25 |
| 10 | GNOME: undo over confirmation | Undo preferred | https://developer.gnome.org/hig/patterns/feedback/dialogs.html | "Since users will often habitually click through confirmation dialogs without fully reading or considering them, undo is typically a better option than a confirmation dialog."\[32\] | Read 2026-12-25 |
| 11 | KDE: progress threshold | Over 1 s | https://develop.kde.org/hig/simple_by_default/ | "Display a progress indicator for tasks that take longer than a second."\[18\] | Modified 2026-08-29 |
| 12 | KDE: determinate preferred | When the count or time is known | same | "Prefer determinate progress indication when an exact count of remaining tasks or time is known."\[18\] | Modified 2026-08-29 |
| 13 | KDE: undo against destructive action | Passive notification vs InlineMessage | same | "A Kirigami.InlineMessage does not disappear automatically and is better for truly destructive actions such as deleting files."\[18\] | Modified 2026-08-29 |
| 14 | Microsoft Win32: lengthy threshold | 2 s | https://learn.microsoft.com/en-us/windows/win32/uxguide/progress-bars | "you should consider operations that take two seconds or longer to complete to be lengthy and in need of some type of progress feedback."\[20\] | ms.date 2020-10-20\[20\] |
| 15 | Microsoft: short or variable operations | Busy pointer, then bar after 5 s | same | "If the operation usually takes five seconds or less but sometimes takes more, start with a busy pointer and convert to a progress bar after five seconds."\[20\] | 2020-10-20\[20\] |
| 16 | Microsoft: long background work | Notification after 2 min | same | "Is the operation a very lengthy (longer than two minutes) background task for which users are more interested in completion than progress? If so, use a notifications instead."\[22\] | 2020-10-20\[20\] |
| 17 | Microsoft: determinate rule | Any bounded operation | same | "Use determinate progress bars for operations that require a bounded amount of time, even if that amount of time cannot be accurately predicted." | 2020-10-20\[20\] |
| 18 | Microsoft: focus on completion | Never steal focus | same | "Don't steal input focus to show a progress update or completion." | 2020-10-20\[20\] |
| 19 | Microsoft: completion sound | Only for long, infrequent, important work | same | "Play a sound effect at the completion of an operation only if it is very lengthy (longer than two minutes), infrequent, and important." | 2020-10-20\[20\] |
| 20 | Microsoft: guide status | Frozen at Windows 7 | same | "This design guide was created for Windows 7 and has not been updated for newer versions of Windows."\[24\] | 2020-10-20\[20\] |
| 21 | Microsoft: success notifications | Only if the person is waiting | https://learn.microsoft.com/en-gb/windows/win32/uxguide/mess-notif | "Notify users of successful actions only if they are likely to be waiting for completion, or after recent failures." | ms.date 2020-10-20\[26\] |
| 22 | Microsoft: critical event in an inactive app | Flash the taskbar button | same | "If the program isn't active, you can draw attention to the critical information by flashing the program's taskbar button three times and leaving it highlighted until the program is active." | 2020-10-20\[26\] |
| 23 | Microsoft (current Windows apps): progress inside a notification | Supported | https://learn.microsoft.com/tr-tr/windows/apps/design/shell/tiles-and-notifications/toast-ux-guidance | "By adding a progress bar, the user doesn’t have to check back in your app for updates."\[38\] | Read 2026-12-25 |
| 24 | Microsoft: loading UI timing | Within 100–200 ms, with cancel | https://learn.microsoft.com/windows/apps/develop/performance/responsive | "A "loading UI" is displayed – where possible, include a "cancel" option for the user. The loading UI should appear within the Fast interaction class."\[24\] | Read 2026-12-25 (via subagent) |
| 25 | Apple: determinate preferred | Yes | https://developer.apple.com/design/human-interface-guidelines/progress-indicators.md | "When possible, use a determinate progress indicator."\[23\] | Change log 2023-09-12 |
| 26 | Apple: cancel and pause | Cancel; also Pause if work would be lost | same | "If people can interrupt a process without causing negative side effects, include a Cancel button."\[23\] | 2023-09-12 |
| 27 | Apple: confirm a costly cancel | Alert | same | "When canceling a process results in lost progress, it’s helpful to provide an alert that includes an option to confirm the cancellation or resume the process."\[23\] | 2023-09-12 |
| 28 | Apple (macOS): background status | Spinner | same | "Prefer an activity indicator (spinner) to communicate the status of a background operation or when space is constrained."\[23\] | 2023-09-12 |
| 29 | Apple: show content early | Placeholders | https://developer.apple.com/design/human-interface-guidelines/loading.md | "Instead, consider showing placeholder text, graphics, or animations as content loads, replacing these elements as content becomes available."\[27\] | Change log 2025-06-09 |
| 30 | Nielsen and Landauer model parameter | L = 31% | https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/ | "The typical value of L is 31%, averaged across a large number of projects we studied." | Read 2026-12-25\[33\] |
| 31 | NN/g on where 31% comes from | Early-1990s projects | https://www.nngroup.com/articles/5-test-users-qual-quant/ | "The 31% number was based on an average across several projects run in the early 90s." | Read 2026-12-25\[34\] |
| 32 | Faulkner 2003: spread with five users | 55–99%, mean 85.55% | https://link.springer.com/content/pdf/10.3758/BF03195514.pdf | "Some of the randomly selected sets of 5 participants found 99% of the problems; other sets found only 55%." | 2003\[35\] |
| 33 | Virzi 1992 (secondary) | 80% with 4–5 users | https://www.researchgate.net/publication/9032126_Beyond_the_five-user_assumption_Benefits_of_increased_sample_sizes_in_usability_testing | "80% of the usability problems are detected with four or five subjects" | Read 2026-12-25\[39\] |
| 34 | NN/g on think-aloud | Top method | https://www.nngroup.com/articles/thinking-aloud-the-1-usability-tool/ | "Thinking aloud may be the single most valuable usability engineering method." | Read 2026-12-25\[28\] |
| 35 | Boren and Ramey 2000 | Practice diverges from theory | https://www.semanticscholar.org/paper/Thinking-aloud:-reconciling-theory-and-practice-Boren-Ramey/d644b0fe1c37f7f350fdf70d4d14505695dc2e93 | "the descriptions of this practice in the usability literature and the work habits of practitioners do not conform to the theoretical basis most often cited for it" | 2000-09-01\[29\] |
| 36 | Appium Windows driver | Deprecated | https://github.com/appium/appium-windows-driver | "This driver is deprecated and is not compatible with Appium 4 and later"\[1\] | Read 2026-12-25 |
| 37 | Last Appium Windows driver release | 6.3.1 | https://github.com/appium/appium-windows-driver/releases/tag/v6.3.1 | "6.3.1 (2026-10-08)"\[40\] | 2026-10-08 |
| 38 | Appium 4 install shortcut | `wincore` replaces `windows` | https://github.com/appium/appium/pull/22917 | "BREAKING CHANGE: `appium driver install windows` is no longer supported, use `appium driver install wincore` instead."\[4\] | Merged 2026-10-08 |
| 39 | Appium 4 status | No longer beta | https://github.com/appium/appium-wincore-driver/pull/153 | "The current docs state that Appium 4 is still in beta, which is no longer the case."\[3\] | 2026-11-16 |
| 40 | WinCore and Appium versions | v4+ needs Appium 4, v3 for Appium 3 | https://github.com/appium/appium-wincore-driver | "Since major version 4.0.0, this driver is only compatible with Appium 4."\[2\] | Read 2026-12-25 |
| 41 | WinAppDriver last stable | v1.2.1, 5 Nov 2020; v1.3 RC1 is build 1.2.99 | https://github.com/microsoft/WinAppDriver/releases | "WinAppDriver v1.2.1 Latest"; "WinAppDriver v1.3 Release Candidate 1 (1.2.99)" | v1.2.1 2020-11-05; RC1 1 July (via enricher) |
| 42 | Mac2 driver current version | v5.6.2 | https://github.com/appium/appium-mac2-driver/releases/tag/v5.6.2 | "5.6.2 (2026-12-23)"\[9\] | 2026-12-23 |
| 43 | pywinauto stable and pre-release | 0.6.9; 1.0.0b1 | https://pypi.org/project/pywinauto/1.0.0b1/ | "Stable release available (0.6.9)"\[6\] | 1.0.0b1 2026-10-15; 0.6.9 2025-01-06 |
| 44 | FlaUI latest (secondary) | 5.0.0 | https://github.com/amruthvvkp/flaui-uiautomation-wrapper/issues/162 | "FlaUI 5.0.0, which NuGet still lists as the latest"\[7\] | 2026-11-26 |
| 45 | Hosted x64 runner session (community probe) | Session 2, interactive, 1024×768 | https://github.com/viell-dev/slop-calc-sheet-manager/issues/114 | "the job runs as `runneradmin` in session 2, the **active console session**"\[11\] | Read 2026-12-25 |
| 46 | Opposing community claim | Session 0 | https://github.com/agents-demo/hopa/pull/171 | "GitHub-hosted runners are session 0: no interactive desktop"\[14\] | 2026-11-24 |
| 47 | ARM runner GUI blocker | First-logon privacy screen | https://github.com/actions/runner-images/issues/14069 | "This first experience isn't suppressed in the windows-11-arm image."\[15\] | Opened 2025-08-08\[16\] |
| 48 | LLM heuristic evaluation coverage | 73% and 77% vs 57% and 63% | https://arxiv.org/abs/2507.02306 | "our evaluation identified 73% and 77% of usability issues, which exceeded the performance of 5 experienced human evaluators (57% and 63%)" | 2025-07\[41\] |
| 49 | GPT-4o overlap with experts (secondary listing) | 21.2% | https://www.researchgate.net/publication/392917656_Can_GPT-4o_Evaluate_Usability_Like_Human_Experts_A_Comparative_Study_on_Issue_Identification_in_Heuristic_Evaluation | "only 21.2% of the issues identified by human experts were also identified by GPT-4o, despite it found 27 new issues" | 2025-06\[30\] |
| 50 | Warning click-through (field) | 9–23%; 33.0% | https://www.usenix.org/system/files/conference/usenixsecurity13/sec13-paper_akhawe.pdf | "Click-through rates for the two browsers' malware and phishing warnings ranged from 9% to 23%, and users clicked through 33.0% of Mozilla Firefox's SSL warnings."\[42\] | 2013-08 (via subagent, snippet) |

## 4. Findings

### 4.1 Progress, status and notifications on each platform

**Thresholds (how long before progress shows).**
- GNOME: about 3 s. "If an operation takes less than three seconds, it isn’t necessary to indicate progress." Use a spinner below about 30 s and a progress bar above.\[19\]\[21\]
- KDE: over 1 s ("Display a progress indicator for tasks that take longer than a second").\[18\]
- Microsoft Win32: 2 s or more counts as lengthy. Under about 5 s, use an activity indicator. For work that is variable, "start with a busy pointer and convert to a progress bar after five seconds."\[20\]\[22\]
- Apple: no number in the progress page. The Loading page says "for situations where loading takes more than a moment or two" to use progress indicators.\[27\]
- What this means: a module can't state one number. Write per-platform thresholds, and use "don't flash an indicator for sub-second work" as the shared rule (GNOME: "consider only showing the spinner after a period of time has elapsed").\[19\]

**Determinate against indeterminate.**
- All four prefer determinate.
- Apple: "When possible, use a determinate progress indicator"; switch indeterminate to determinate when the duration becomes known; "Don’t switch from the circular style to the bar style."\[23\]
- Microsoft is the strictest: determinate for any bounded operation "even if that amount of time cannot be accurately predicted," and "Use an indeterminate progress bar only if a determinate progress bar would cause users to conclude incorrectly that the operation has locked up."\[20\]\[22\]
- GNOME: avoid activity mode and keep "the number of progress bar mode changes … to an absolute minimum."\[21\]
- KDE: determinate "when an exact count of remaining tasks or time is known."\[18\]

**Honesty of progress.**
- Microsoft: "Don't let a progress bar go to 100 percent unless the operation has completed"; "Don't restart progress"; "Don't back up progress."\[20\]
- Apple: "Showing 90 percent completion in five seconds and the last 10 percent in 5 minutes can make people wonder if your app is still working and can even feel deceptive."\[23\]
- GNOME: overestimates "can be handled by having progress pause at 100%, and showing explanatory text such as 'Almost done'."\[21\]
- Note the conflict: GNOME allows pausing at 100% while the bar waits; Microsoft forbids 100% before the work is done.\[20\]\[21\] This is **contested**, and modules should name the platform.

**Canceling.**
- Apple: Cancel when interruption has no side effects; Pause as well when it would lose work; an alert to confirm a cancel that loses progress.\[23\]
- Microsoft: "Modal determinate progress bars with a Cancel or Stop button — Allow users to halt the operation."\[20\] The responsiveness page asks for a cancel option in loading UI.\[24\]
- GNOME, current HIG: the Progress Bars page we read has no cancel rule in the part fetched.\[21\] The superseded old HIG said "consider placing a pause and/or cancel button close to the progress bar."\[37\] The current statement is not found in the sections read (Progress Bars: The Bar, Progress Text, Task Stages, Subtasks).
- KDE: not found (read: Simple by default; Kirigami progress-bar docs).

**Announcing that work is done, and telling a person who has switched away.**
- Microsoft: background work over two minutes, where people care more about completion than progress, should use a notification.\[22\] "Don't steal input focus to show a progress update or completion." A completion sound only if the work is over two minutes, infrequent and important.\[20\]
- Microsoft notifications: success only "if they are likely to be waiting for completion, or after recent failures." For critical events in an inactive app, flash the taskbar button three times.\[26\]
- Microsoft (current Windows apps): a notification can carry a progress bar so the person "doesn’t have to check back in your app," and "It's important to keep Notification Center tidy by clearing out old notifications" (https://learn.microsoft.com/en-us/windows/apps/develop/notifications/app-notifications/app-notifications-ux-guidance, read 2026-12-25).\[38\]\[43\]
- GNOME: notifications for events such as "when a download or other long-running operation has finished," because they reach people "while they are using other apps." Remove notifications that are no longer valid, and the window must repeat their content.\[25\]
- Apple: the progress page makes no statement about notifying someone who has switched away. Not found. Pages read: Progress indicators (.md) and Loading (via subagent). The Apple Notifications HIG page was not read in this run.
- KDE: not found. Pages read: Simple by default; Kirigami progress components.

### 4.2 Testing with people

**How many participants.**
- Nielsen and Landauer (1993): problems found = N(1 − (1 − L)ⁿ), with L about 31% averaged across early-1990s projects (NN/g). The study design is a model fitted to past project data, not one experiment. Peer-reviewed: yes (INTERCHI '93). Effect size: 5 users give 84.4% at L = 0.31 (calculation). Limits: assumes one user group, one task set, and every problem equally likely to be found. NN/g itself says the parameter changes with the interface.\[33\]\[34\]
- Virzi (1992), secondary only (abstract quoted in a ResearchGate page): "80% of the usability problems are detected with four or five subjects … the most severe usability problems are likely to have been detected in the first few subjects."\[39\] Peer-reviewed: yes (Human Factors). The primary text was not read, so sample and design details are not found here.
- Faulkner (2003), Behavior Research Methods, Instruments, & Computers 35(3):379–383. Peer-reviewed. Design: 60 users tested on one web application; 100 random samples drawn at each sample size.\[35\]
  - 5 users: mean 85.55% (SD 9.30), minimum 55%.\[35\]
  - 10 users: minimum 82% in the table, though the abstract (secondary snippet) says 80%. That discrepancy sits inside the paper.\[35\]\[39\]
  - 20 users: minimum 95%.\[35\]
  - Limits: one product, and "total problems" means those found by the 60 users, not all problems that exist.
- Woolrych and Cockton (secondary PDF listing) argue the formula "can fail spectacularly to calculate the required number of test users for a realistic web-based test."\[44\]
- Later meta-analysis: not found. Pages read: the Faulkner PDF and listings; NN/g's 5-users and qual-quant articles; Woolrych and Cockton listing. Hwang and Salvendy is often cited for "10±2", but we didn't read it, so it is **not found** here.

**Think-aloud during against after the task.**
- NN/g's current method is concurrent ("continuously thinking out loud").\[28\]
- Boren and Ramey (2000, IEEE TPC 43(3):261–278, DOI 10.1109/47.867942, peer-reviewed) is a theory and practice review, not an experiment. It found practice doesn't conform to Ericsson and Simon and proposed a speech-communication framework instead.\[29\]\[45\]
- Ericsson and Simon's primary text: not read, so not found.
- A measured comparison of concurrent against retrospective think-aloud: not found in this run. Pages read: NN/g think-aloud article and study guide; Boren and Ramey abstract; the Tilburg comparison paper listing (a study comparing Ericsson and Simon with Boren and Ramey protocols exists, but we didn't extract its numbers).\[46\]

**Writing task scenarios.** Not found beyond NN/g's study-guide headings ("Why we need to write usability-testing tasks carefully; What makes a good task; How to write and order good tasks"). The underlying articles weren't read.\[47\]

**Testing a first run.** Not found.

**What a team of one or two can do with two or three coworkers (our inference, labeled).**
- At L = 0.31 the formula gives about 52% of problems with two people and about 67% with three (calculation).
- Coworkers break the model's key assumption. NN/g's advice is about recruiting "representative customers," and coworkers know the jargon and the product's history.\[33\]
- Practical rule: use coworkers to find show-stopping problems such as flows that can't be completed, invisible controls, or misleading labels. Run concurrent think-aloud with fixed tasks, and fix and retest in small rounds ("Spend this budget on 3 studies with 5 users each!").\[33\]
- What such a test can't show:
  - frequency or severity across the real population (Faulkner's spread shows even five strangers can miss 45%);\[35\]
  - quantitative measures such as completion rate or time on task (NN/g: five is "okay in a qualitative study, but not in a quantitative one");\[48\]
  - problems tied to domain knowledge coworkers already have;
  - first-run comprehension, because coworkers aren't first-time users.

### 4.3 Driving Windows and macOS programs by machine

**WinAppDriver.**
- Microsoft's GitHub releases page (https://github.com/microsoft/WinAppDriver/releases) lists "WinAppDriver v1.2.1 Latest", released 5 Nov 2020. It also lists "WinAppDriver v1.3 Release Candidate 1 (1.2.99)", released 1 July and still a pre-release, described as "the first build with support for all three commonly-used Windows architectures: x86, x64 and ARM64."
- The "1.2.99" that one secondary source (Katalon) names is therefore the v1.3 RC's build number, not a separate release. The sources do not conflict.
- No Microsoft deprecation notice was found. The statement that it is unmaintained comes from Appium.\[5\]

**Appium Windows drivers.**
- `appium-windows-driver` is deprecated. Its last release is 6.3.1 (2026-10-08), and npm says "This package is no longer maintained. Please use appium-wincore-driver instead."\[5\]\[40\]
- Replacement: `appium-wincore-driver`, UI Automation based, for UWP, WinForms, WPF, Win32 and IE. v3.x is for Appium 3 and v4.x for Appium 4.\[2\]\[49\]
- Migration path from Appium's guide (https://appium.io/docs/en/latest/guides/migrating-3-to-4/):
  1. Install `appium-wincore-driver@3` on Appium 3.
  2. Migrate the tests.
  3. Uninstall `windows`.
  4. Upgrade to Appium 4.
  5. Run `appium driver update wincore --unsafe`.\[50\]
- Testland reports that the cross-major update can fail with npm `ERESOLVE` and recommends a clean reinstall (secondary, https://testland.io/blog/appium-4-migration). \[51\]
- Current WinCore version is **contested**: npm.io mirror 4.1.4; Testland pins 4.1.3; one aggregator lists 6.2.0.\[49\]\[51\]\[52\] Check with `npm view appium-wincore-driver version` before pinning.
- NovaWindows Driver (community) was the interim recommendation in the old README. Latest 1.4.5 (Aug 2026), secondary.\[5\]\[53\]

**FlaUI.**
- .NET, MIT (secondary).\[8\]
- Latest 5.0.0 (25 Feb 2025, secondary). Last push to the default branch 2026-08-13, with a "chore: Prepare release" commit, but 5.1 is unreleased as of 26 Nov 2026 (secondary).\[7\]\[8\]
- Activity: slow release cadence.\[8\]
- Robot Framework wrapper `robotframework-flaui` 7.0.0, 10 Nov 2026 (PyPI).\[54\]

**pywinauto.**
- BSD-3-Clause. Stable 0.6.9 (6 Jan 2025); 1.0.0b1 pre-release (15 Oct 2026).\[6\]\[55\]
- Activity: low-moderate. A 1.0 final release could fall within 6 months, but no date has been announced.

**macOS.**
- Appium Mac2 driver (XCTest-based) is at v5.6.2 (2026-12-23), with releases v5.0.4 to v5.6.2 between 18 Nov and 23 Dec 2026.\[9\]\[10\] Very active.
- A Python client package for Mac2, v1.0.0-beta.1, shipped on 2026-12-19.\[56\]
- The old README says "Since major version 3.0.0, this driver is only compatible with Appium 3".\[57\] Which Mac2 major targets Appium 4 is not found.
- XCUITest (Apple's XCTest UI testing) version and release notes were not read, so not found.

**Do GitHub-hosted runners give a desktop session?**
- No GitHub documentation page (docs.github.com or the runner-images README) was read that states it, so a primary quote is not found.
- Community evidence is **contested**:
  - Probes on `windows-2025`/`windows-latest` x64 found an interactive console session (session 2, Explorer running, 1024×768 at 96 DPI, SendInput working) (issue #114; shattered-islands issue #26; pyjab PR #142, which "Corrects the claim that GitHub runners have no interactive desktop session").\[11\]\[12\]\[13\]
  - Other projects assert "session 0: no interactive desktop" (hopa PR #171, 24 Nov 2026).\[14\]
- On `windows-11-arm`, issue #14069 shows a first-logon privacy screen taking focus.\[16\]\[17\] Reports cite runner-images #14049 ("Environment is configured as non-interactive/headless", closed as not planned) via secondary references only.\[15\]\[58\]
- macOS runners: not found.
- Recommendation: add a session probe step (session ID, foreground window test, screen size) before GUI tests. Don't encode either claim as fact.

### 4.4 A window before it's ready, and after its subject is gone

- **Before ready:**
  - Apple says show something at once, with placeholders, because a blank wait reads as a fault. On watchOS, "it's better to display a loading indicator than a blank screen" (Loading .md, via subagent).\[27\]
  - Microsoft asks that loading UI appear within 100–200 ms.\[24\]
  - KDE offers `Kirigami.LoadingPlaceholder`.\[18\]
  - No guideline found tells developers to hold a window back until content is ready.
- **Placeholder mistaken for real data:** not found. The closest text is Apple's widget guidance, which allows "realistic simulated data" in gallery previews and so pushes the other way (subagent, snippet only).\[59\]
- **Stale data shown as current:** not found. Microsoft lists "display cached search results" only as a timing example.\[24\]
- **A window whose file or device has gone:** not found.
- Pages read for the three "not found" items: Apple Loading, Widgets (snippet), Text fields (snippet); KDE Simple by default; GNOME Placeholder Pages, Spinners, Progress Bars, Windows (snippet); Microsoft responsiveness page and Win32 Progress Bars.
- Inference for the module, labeled as ours: GNOME's banner pattern ("Working offline", "document is read-only") is the closest sanctioned way to label a stale or orphaned view. GNOME reserves banners for "persistent states".\[60\]

### 4.5 AI in usability work, measured

- **Zhong, McDonald and Hsieh (2025), arXiv 2507.02306.** Preprint; peer-review status not found.\[41\]
  - Design: GPT-4 prompted with screenshots and Nielsen's heuristics, compared with five experienced UX practitioners on two mobile apps. Master sets had 133 and 113 issues.\[61\]
  - Result: synthetic coverage 73% (97/133) and 77% (87/113), against 57% and 63% for the five experts pooled. Individual experts averaged 18% and 17%.\[31\]\[61\]
  - False positives: the model "also found more non usability problems."\[31\]
  - Limits: two apps; the master set is the union of AI and human findings (a reviewer calls this "a circular benchmark", secondary); trouble interpreting UIs.\[31\]\[61\]
- **Guerino et al. (2025), "Can GPT-4o Evaluate Usability Like Human Experts?", arXiv 2506.16345.** Peer-reviewed: the arXiv page says "Paper accepted at the 20th IFIP TC13 International Conference on Human-Computer Interaction (INTERACT) 2025" (DOI 10.1007/978-3-032-05005-2_20).
  - Design: GPT-4o was given "a set of screenshots from a web system" and Nielsen's heuristics.
  - Result: GPT-4o found only 21.2% of the issues human experts found, plus 27 new issues. It also "generated several false positives due to hallucinations and attempts to predict issues." Sample details were not extracted.
- **"Humans Vs. AI: Who's the Better Usability Evaluator?"** Venue not found.\[62\]
  - Compared GPT-4.5 Preview, Gemini 1.5 Pro and GPT-o4-mini with experts and participants, using heuristic evaluation, think-aloud simulation and SUS.\[62\]
  - The LLMs reported more weaknesses. GPT-o4-mini assigned "the maximum of five weaknesses to each heuristic", which signals quota-filling, not discovery.\[62\]
- **Standing in for participants and driving interfaces.** UXAgent (Lu et al. 2025) and Maalej's "Does GenAI Make Usability Testing Obsolete?" (ICSE 2025, peer-reviewed) were found only as citations; their numbers were not found.\[63\]\[64\]
- What this means: no study gives a validated true-problem rate for LLM findings against observed user problems. The baseline is always expert inspection. Treat LLM heuristic passes as a cheap first screen that over-reports, not as evidence a problem exists.

### 4.6 Cognitive walkthrough and the evaluator effect
Not covered in this run (see section 9).

### 4.7 Where settings live
Not covered in this run (see section 9).

### 4.8 Undo against confirmation (partial)

- GNOME: destructive actions need either a confirmation or an undo, and undo is "typically a better option" because people "habitually click through confirmation dialogs." Toasts carry the undo.\[32\]
- KDE: a passive notification with undo where losing undo "is not catastrophic"; an InlineMessage "for truly destructive actions such as deleting files"; "Move files to the trash, don't delete them immediately" (via subagent).\[18\]
- Apple: alert to confirm a cancel that loses progress (progress page).\[23\]
- Microsoft's confirmation rule: not read, so not found.
- Measured evidence:
  - Akhawe and Felt (USENIX Security 2013, peer-reviewed). Field telemetry, which the paper (§4) says collects "pseudonymous data from end users who opt in to statistics reporting", covered "25,405,944 warning impressions in Google Chrome and Mozilla Firefox in May and June 2013."
  - Click-through was 9–23% for malware and phishing warnings and 33.0% for Firefox SSL warnings. The paper's abstract confirms that "users continued through 70.2% of Google Chrome's SSL warnings." "Users clicked through 49% of untrusted issuer warning impressions within 1.7s."
  - The authors read this as warning fatigue. Limit: opted-in users may click through more.\[42\]
  - Anderson et al. (CHI 2015, peer-reviewed, DOI 10.1145/2702123.2702322) found polymorphic warnings "resulted in both reduced habituation… and slower habituation". Study 1 (fMRI): "Twenty-five participants were recruited from the university community… 21 were male and 4 were female… mean age of 23.68 years." Study 2 (mouse tracking) had 76 analyzable participants, per a ResearchGate snippet only (secondary).

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| appium-wincore-driver | Appium driver for Windows via UI Automation | 4.1.x (contested: 4.1.3/4.1.4/6.2.0 reported) | Not confirmed | `appium driver install wincore` (Appium 4); `appium driver install --source=npm appium-wincore-driver@3` (Appium 3)\[49\] | Apache-2.0 (npm.io listing) | https://github.com/appium/appium-wincore-driver |
| appium-windows-driver | Deprecated WinAppDriver bridge | 6.3.1 | 2026-10-08 | Do not use for new work | Apache-2.0 (secondary) | https://github.com/appium/appium-windows-driver |
| WinAppDriver | Microsoft WebDriver server (legacy) | 1.2.1 stable; 1.3 RC1 (build 1.2.99) | 2020-11-05; 1 July (RC1) | Not recommended | Not verified | https://github.com/microsoft/WinAppDriver/releases |
| Appium Mac2 driver | macOS app automation via XCTest | 5.6.2 | 2026-12-23 | `appium driver install mac2` | Apache-2.0 (not verified on page) | https://github.com/appium/appium-mac2-driver |
| FlaUI | .NET UI Automation wrapper | 5.0.0 | 2025-02-25 (secondary) | `dotnet add package FlaUI.UIA3` | MIT (secondary) | https://hysenlabs.com/projects/flaui-flaui |
| robotframework-flaui | Robot Framework keywords over FlaUI | 7.0.0 | 2026-11-10 | `pip install robotframework-flaui` | Not verified | https://pypi.org/project/robotframework-flaui/ |
| pywinauto | Python Windows GUI automation | 0.6.9 stable; 1.0.0b1 pre-release | 2025-01-06; 2026-10-15 | `pip install pywinauto` | BSD-3-Clause (pypistats) | https://pypi.org/project/pywinauto/1.0.0b1/ |
| NovaWindows Driver | Community Appium Windows driver | 1.4.5 | Aug 2026 (secondary) | `appium driver install --source=npm appium-novawindows-driver` (not verified) | Not verified | secondary: testmuai.com |

## 6. Changing in the next 12 months

- **Appium 4 (out of beta by 16 Nov 2026):** removes the `windows` driver shortcut and JSONWP internals and requires Node 22.22+ and ESM (Appium migration guide).\[50\] Any module text or script using `appium driver install windows` breaks.
- **appium-windows-driver:** deprecated; npm says no longer maintained.\[5\] Expect no fixes.
- **FlaUI 5.1:** release prepared (Aug 2026 commit) but not shipped.\[7\] No announced date (secondary).
- **pywinauto 1.0:** beta since 15 Oct 2026; final release date not announced.
- **Mac2 driver:** fast-moving major versions (v4 to v5 in Nov 2026). Pin versions in examples.
- **GitHub `windows-11-arm` image:** a fix to suppress the first-logon privacy screen is proposed (runner-images PR #14673, and #15364 per secondary references). Not confirmed shipped.\[16\]\[17\]
- **Microsoft Win32 UX guide:** stays frozen at Windows 7 (banner).\[20\] No end-of-life date announced.

## 7. Common mistakes, including AI coding assistants'

1. **Telling people to run `appium driver install windows` or install WinAppDriver.** It fails on Appium 4: Testland reports "Could not resolve driver". Use WinCore (Appium PR #22917; https://testland.io/blog/appium-4-migration). \[4\]\[51\]
2. **Stating that GitHub-hosted Windows runners have no desktop**, or the reverse, as fact. pyjab PR #142 records an agent instruction file (AGENTS.md) that said runners had no interactive desktop; a probe disproved it on x64.\[13\] ARM behaves differently (#14069).\[15\]\[17\]
3. **Quoting "5 users find 85%" as a guarantee.** Faulkner found 55% in the worst five-user set, and NN/g says the 31% comes from early-1990s projects.\[34\]\[35\]
4. **Citing the Win32 UX guide as current Microsoft design guidance** without its Windows 7 banner.\[20\]\[24\]
5. **Defaulting to indeterminate spinners for bounded work.** Microsoft and GNOME both say to use determinate where you can.\[20\]\[21\]
6. **Stealing focus or popping a dialog when background work finishes.** Microsoft forbids it,\[20\] and GNOME says "Never pop up a dialog window unexpectedly" (dialogs page).\[32\]
7. **Using a notification as the only record of an event.** GNOME requires the window to carry the same information.\[25\]
8. **Taking an LLM heuristic pass as a list of real problems.** The studies show over-reporting: more non-problems, and quota-filling such as "maximum of five weaknesses to each heuristic".\[31\]\[62\]
9. **Holding a window blank until data arrives.** Apple says this reads as a fault and to show placeholders.\[27\]
10. **Confirmation dialogs for every destructive action.** GNOME prefers undo because of habitual click-through,\[32\] and Akhawe and Felt measured click-through and sub-2-second dismissals.\[65\]

## 8. Sources and licenses

Rule applied: Apache-2.0 doesn't change the source's license. Brief quotation with attribution is fair use or fair dealing in most places. Paraphrase is fine with credit. Code may be adapted only under compatible licenses. "Not verified" means we didn't see the license on the page.

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| GNOME HIG (developer.gnome.org/hig) | Not verified in this run (check page footer) | Brief, yes | Yes | No code read | "GNOME Human Interface Guidelines, The GNOME Project", URL, date read |
| KDE HIG (develop.kde.org/hig) | Not verified | Brief, yes | Yes | No | "KDE Human Interface Guidelines", URL |
| Microsoft Learn (Win32 UX guide, Windows apps docs) | Not verified on page (docs repos are public on GitHub) | Brief, yes | Yes | Samples: check repo license first | "Microsoft Learn", page title, URL, ms.date |
| Apple HIG | "Copyright © 2026 Apple Inc. All rights reserved." (page footer)\[27\] | Brief only | Yes | No | "Apple Human Interface Guidelines", page, URL |
| NN/g articles | Not verified (commercial site; assume all rights reserved) | Brief only | Yes | n/a | Author, title, Nielsen Norman Group, URL |
| Faulkner 2003 (Springer/Psychonomic Society) | Publisher copyright | Brief only | Yes | n/a | Full citation and DOI 10.3758/BF03195514 |
| Boren and Ramey 2000 (IEEE) | Publisher copyright | Brief only | Yes | n/a | Full citation and DOI 10.1109/47.867942 |
| arXiv preprints (2507.02306, 2506.16345) | Per-paper license not checked | Brief only | Yes | No | Authors, title, arXiv ID |
| Akhawe and Felt 2013 (USENIX) | Not verified (USENIX papers are open access) | Brief only | Yes | n/a | Full citation |
| Appium projects (WinCore, Windows driver, Mac2, docs) | Apache-2.0 (npm.io and secondary) | Yes | Yes | Yes, with NOTICE kept | Project name, URL, Apache-2.0 notice |
| FlaUI | MIT (secondary) | Yes | Yes | Yes, keep MIT notice | Copyright line and MIT text |
| pywinauto | BSD-3-Clause | Yes | Yes | Yes, keep BSD notice | Copyright line and BSD text |
| GitHub issues and PRs (community evidence) | Content owned by authors under GitHub ToS | Brief only | Yes | No | Repo, issue number, author, date |
| Secondary blogs (Katalon, TestGuild, Testmu, Testland, robonito, hysenlabs, qapick) | All rights reserved (assumed) | Brief only, labeled "secondary" | Yes | No | Site, title, URL |

## 9. Not found, contested, not covered

**Not found** (pages read are listed in the relevant Findings section):
- Apple guidance on notifying a person who switched away from a long task.
- KDE guidance on canceling and on notifying completion.
- The current GNOME HIG cancel rule (the old HIG had one).
- A primary GitHub documentation statement on desktop sessions for hosted runners.
- macOS runner desktop behavior.
- XCUITest version.
- Which Mac2 major supports Appium 4.
- The Appium 4.0.0 release date.
- Microsoft's own WinAppDriver deprecation notice.
- A later meta-analysis on sample size.
- Primary texts for Ericsson and Simon and for Virzi.
- A measured concurrent vs retrospective think-aloud comparison.
- Guidance on writing task scenarios and testing a first run.
- Guidelines on placeholders mistaken for data, stale data, and windows whose file or device is gone.
- Numbers for LLMs standing in for participants or driving interfaces.
- Microsoft's confirmation rule.
- Licenses for the GNOME, KDE and Microsoft Learn pages.

**Contested:**
1. Hosted Windows runner session. Session 2 interactive (issues #114 and #26, PR #142) against session 0 (PR #171);\[11\]\[12\]\[13\]\[14\] ARM non-interactive (#14049, secondary).
2. WinAppDriver's last version: resolved, not contested. Microsoft's releases page shows v1.2.1 (5 Nov 2020) as the latest stable release, and "1.2.99" (named by Katalon) is the build number of "WinAppDriver v1.3 Release Candidate 1 (1.2.99)".
3. Current appium-wincore-driver version: 4.1.3 (Testland), 4.1.4 (npm.io), 6.2.0 (inspect.software).\[49\]\[51\]\[52\]
4. Faulkner's 10-user minimum: 82% in the table against 80% in the abstract.\[35\]\[66\]
5. Progress at 100%: GNOME allows a pause at 100% with "Almost done"; Microsoft says don't reach 100% before completion.\[20\]\[21\]

**Not covered (next run):**
- Q6: cognitive walkthrough (Wharton et al. 1994; Spencer 2000) and the evaluator effect (Hertzum and Jacobsen 2001, and replications).
- Q7: where settings live (all four platforms), one setting reachable from two places, and instant apply against an Apply button.
- Q8: Microsoft's confirmation guidance, and confirming the Anderson et al. Study 2 sample size (76, currently from a secondary snippet) against the paper.
- Primary-source checks on the FlaUI and NovaWindows versions.

## Sources

1. [GitHub - appium/appium-windows-driver: Appium's interface to WindowsAppDriver provided by Microsoft · GitHub](https://github.com/appium/appium-windows-driver)
2. [GitHub - appium/appium-wincore-driver: Appium driver for Windows desktop UI automation — supports UWP, WinForms, WPF, and Win32 apps via Windows UI Automation APIs. · GitHub](https://github.com/appium/appium-wincore-driver)
3. [docs: update installation instructions by eglitise · Pull Request #153 · appium/appium-wincore-driver · GitHub](https://github.com/appium/appium-wincore-driver/pull/153)
4. [feat(appium)!: replace obsolete windows driver with appium-wincore-driver by mykola-mokhnach · Pull Request #22917 · appium/appium · GitHub](https://github.com/appium/appium/pull/22917)
5. [appium-windows-driver - npm](https://www.npmjs.com/package/appium-windows-driver)
6. [pywinauto · PyPI](https://pypi.org/project/pywinauto/1.0.0b1/)
7. [build(deps): bump bundled FlaUI DLLs to 5.1 when it is released · Issue #162 · amruthvvkp/flaui-uiautomation-wrapper · GitHub](https://github.com/amruthvvkp/flaui-uiautomation-wrapper/issues/162)
8. [FlaUI: .NET UI automation for Windows apps](https://hysenlabs.com/projects/flaui-flaui)
9. [Release v5.6.2 · appium/appium-mac2-driver · GitHub](https://github.com/appium/appium-mac2-driver/releases/tag/v5.6.2)
10. [Release v5.0.4 · appium/appium-mac2-driver · GitHub](https://github.com/appium/appium-mac2-driver/releases/tag/v5.0.4)
11. [Run real-input Windows desktop checks on GitHub-hosted runners · Issue #114 · viell-dev/slop-calc-sheet-manager · GitHub](https://github.com/viell-dev/slop-calc-sheet-manager/issues/114)
12. [Run the window e2e tests on GitHub Actions · Issue #26 · frandev94/shattered-islands · GitHub](https://github.com/frandev94/shattered-islands/issues/26)
13. [Run the GUI suite in CI on a hosted Windows runner by gaozhao1989 · Pull Request #142 · gaozhao1989/pyjab · GitHub](https://github.com/gaozhao1989/pyjab/pull/142)
14. [ci(windows): add a real-desktop UIA runner by michaelatamuk · Pull Request #171 · agents-demo/hopa · GitHub](https://github.com/agents-demo/hopa/pull/171)
15. [Windows-11-arm GUI system tests can fail due to privacy settings taking focus · Issue #14069 · actions/runner-images · GitHub](https://github.com/actions/runner-images/issues/14069)
16. [\[Windows\] Disable the first-logon privacy experience on ARM64 images by EDM115 · Pull Request #14673 · actions/runner-images · GitHub](https://github.com/actions/runner-images/pull/14673)
17. [Ship the methods for Windows on ARM64 by felipecrs · Pull Request #80 · felipecrs/ssoxy · GitHub](https://github.com/felipecrs/ssoxy/pull/80)
18. [Simple by default](https://develop.kde.org/hig/simple_by_default/)
19. [Spinners - GNOME Human Interface Guidelines](https://developer.gnome.org/hig/patterns/feedback/spinners.html)
20. [Progress Bars - Win32 apps](https://learn.microsoft.com/en-us/windows/win32/uxguide/progress-bars)
21. [Progress Bars - GNOME Human Interface Guidelines](https://developer.gnome.org/hig/patterns/feedback/progress-bars.html)
22. [progress bars](https://learn.microsoft.com/th-th/windows/win32/uxguide/progress-bars)
23. <https://developer.apple.com/design/human-interface-guidelines/progress-indicators.md>
24. Microsoft Learn
25. [Notifications - GNOME Human Interface Guidelines](https://developer.gnome.org/hig/patterns/feedback/notifications.html)
26. [Notifications (Design basics) - Win32 apps](https://learn.microsoft.com/en-gb/windows/win32/uxguide/mess-notif)
27. <https://developer.apple.com/design/human-interface-guidelines/loading.md>
28. [Thinking Aloud: The #1 Usability Tool - NN/G](https://www.nngroup.com/articles/thinking-aloud-the-1-usability-tool/)
29. [\[PDF\] Thinking aloud: reconciling theory and practice](https://www.semanticscholar.org/paper/Thinking-aloud:-reconciling-theory-and-practice-Boren-Ramey/d644b0fe1c37f7f350fdf70d4d14505695dc2e93)
30. [(PDF) Can GPT-4o Evaluate Usability Like Human Experts? A Comparative Study on Issue Identification in Heuristic Evaluation](https://www.researchgate.net/publication/392917656_Can_GPT-4o_Evaluate_Usability_Like_Human_Experts_A_Comparative_Study_on_Issue_Identification_in_Heuristic_Evaluation)
31. [Synthetic Heuristic Evaluation: A Comparison between AI- and Human-Powered Usability Evaluation](https://arxiv.org/pdf/2507.02306)
32. [Dialogs - GNOME Human Interface Guidelines](https://developer.gnome.org/hig/patterns/feedback/dialogs.html?highlight=message)
33. [Why You Only Need to Test with 5 Users - NN/G](https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/)
34. [Why 5 Participants Are Okay in a Qualitative Study, but Not in a Quantitative One - NN/G](https://www.nngroup.com/articles/5-test-users-qual-quant/)
35. [Behavior Research Methods, Instruments, & Computers 2003, 35 (3), 379-383](https://link.springer.com/content/pdf/10.3758/BF03195514.pdf)
36. [Toasts - GNOME Human Interface Guidelines](https://developer.gnome.org/hig/patterns/feedback/toasts.html)
37. [Progress bars](https://developer-old.gnome.org/hig/stable/progress-bars.html.en)
38. [Notifications design basics - Windows apps](https://learn.microsoft.com/tr-tr/windows/apps/design/shell/tiles-and-notifications/toast-ux-guidance)
39. [(PDF) Beyond the five-user assumption: Benefits of increased sample sizes in usability testing](https://www.researchgate.net/publication/9032126_Beyond_the_five-user_assumption_Benefits_of_increased_sample_sizes_in_usability_testing)
40. [Release v6.3.1 · appium/appium-windows-driver · GitHub](https://github.com/appium/appium-windows-driver/releases/tag/v6.3.1)
41. [\[2507.02306\] Synthetic Heuristic Evaluation: A Comparison between AI- and Human-Powered Usability Evaluation](https://arxiv.org/abs/2507.02306)
42. [Open access to the Proceedings of the 22nd USENIX Security Symposium is](https://www.cs.umd.edu/class/fall2022/cmsc614/papers/alice-in-warningland.pdf)
43. [Notifications design basics - Windows apps](https://learn.microsoft.com/en-us/windows/apps/develop/notifications/app-notifications/app-notifications-ux-guidance)
44. [(PDF) Why and when five test users aren't enough](https://www.researchgate.net/publication/200553185_Why_and_when_five_test_users_aren%27t_enough)
45. [Ted Boren & Judith Ramey (2000)](https://www.textbookofusability.com/references/boren2000.html)
46. [(PDF) Thinking About Thinking Aloud: A Comparison of TwoVerbal Protocols for Usability Testing](https://www.researchgate.net/publication/3230315_Thinking_About_Thinking_Aloud_A_Comparison_of_TwoVerbal_Protocols_for_Usability_Testing)
47. [Qualitative Usability Testing: Study Guide - NN/G](https://www.nngroup.com/articles/qual-usability-testing-study-guide/)
48. [Why test with 5 users, and when a usability test needs more](https://www.onoffgroup.com/article/why-test-with-5-users-and-when-a-usability-test-needs-more)
49. [appium-wincore-driver](https://npm.io/package/appium-wincore-driver)
50. [Migrating to Appium 4 - Appium Documentation](https://appium.io/docs/en/latest/guides/migrating-3-to-4/)
51. [Appium 4 Migration Guide: What Breaks and How to Fix It](https://testland.io/blog/appium-4-migration)
52. [appium/appium-wincore-driver — health index 91/100, Excellent — inspect.software](https://inspect.software/software/appium/appium-wincore-driver)
53. [How to Automate Desktop Apps Using WinAppDriver in 2026](https://www.testmuai.com/blog/how-to-automate-desktops-apps-using-winappdriver/)
54. [robotframework-flaui · PyPI](https://pypi.org/project/robotframework-flaui/)
55. [PyPI Download Stats](https://pypistats.org/packages/pywinauto)
56. [Release mac2-driver-v1.0.0-beta.1 · appium/python-client · GitHub](https://github.com/appium/python-client/releases/tag/mac2-driver-v1.0.0-beta.1)
57. [GitHub - appium/appium-mac2-driver: Appium driver for macOS apps, based on Apple XCTest · GitHub](https://github.com/appium/appium-mac2-driver)
58. [UI test suite: egui\_kittest and UIA end-to-end smoke · Issue #71 · nobuddyorg/PeekBuddy · GitHub](https://github.com/nobuddyorg/PeekBuddy/issues/71)
59. [Widgets](https://developer.apple.com/design/human-interface-guidelines/widgets)
60. [Banners - GNOME Human Interface Guidelines](https://developer.gnome.org/hig/patterns/feedback/banners.html)
61. [Synthetic Heuristic Evaluation: A Comparison between AI- and Human-Powered Usability Evaluation · Pith](https://pith.science/paper/2507.02306)
62. [(PDF) Humans Vs. AI: Who’s the Better Usability Evaluator?](https://www.researchgate.net/publication/408063811_Humans_Vs_AI_Who's_the_Better_Usability_Evaluator)
63. [Towards LLM-Based Usability Analysis for Recommender User Interfaces](https://arxiv.org/pdf/2511.14359)
64. [UXBench: Measuring the Actionability of LLM-Generated UX Critiques](https://arxiv.org/pdf/2606.16262)
65. [Open access to the Proceedings of the 22nd USENIX Security Symposium](https://www.usenix.org/system/files/conference/usenixsecurity13/sec13-paper_akhawe.pdf)
66. [How Many Users to Test? The 5-User Rule](https://ux.center/en/guides/how-many-users-to-test/)
