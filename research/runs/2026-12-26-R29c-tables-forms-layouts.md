# Verification: R29c tables, forms and familiar layouts follow-up (2026-12-26)

The owner ran the prompt on claude.ai and attached the report on 2026-12-26. The claims that reached
`tables-and-grids`, `forms`, `changing-a-layout` or `interface-patterns` were checked at their
sources the same day, and each has a fact row in its module. The report below is unedited.

| Claim | Status | Checked against (2026-12-26) |
|---|---|---|
| TanStack Table's latest is 9.2.4 | contradicted: 9.3.8 (2026-12-25) | npm registry |
| Tabulator is 6.6.1 or 6.5.0 | contradicted: 6.7.1 on npm; its docs site lags | npm registry |
| Qt 6.11.3 is current, 6.12 uncertain | contradicted: 6.12.1 is out, supported to 2031-09-30 | doc.qt.io releases; not used in a module |
| Zebra stripes: no measurement found | contradicted: three studies by Jessica Enders, 2008 | both A List Apart articles |
| No office-software measurement of a changed layout | contradicted: a 2010 thesis (50 people, Office 2003 and 2007), and a Forrester survey paid for by Microsoft | the thesis PDF; Microsoft's download page |
| Error placement, dates typed or picked: not found | contradicted: Seckler 2012 (303 people), Bargas-Avila 2007 and 2011, Pauwels 2009, Inal 2016 | abstracts, by OpenAlex and DOAJ; papers not opened |
| Microsoft names no DataGrid replacement for WinUI | contradicted: DataTable or WinUI.TableView | Microsoft Learn |
| AG Grid 37.0.0, 2026-12-09, MIT community edition | verified | npm registry |
| WinUI.TableView 2.0.0, MIT | verified | NuGet's nuspec |
| AG Grid's accessibility options are off by default; an edit stays open when focus leaves | verified; the second also seen running | AG Grid docs, 37.0.0 in Chromium |
| Tabulator's keys work on editable cells only | verified; its sortable headers also took no focus | docs, 6.7.1 in Chromium |
| Grid is one Tab stop and suits editing; table keeps every control a stop | verified | ARIA Authoring Practices |
| One column faster: 102.3 against 117.8 seconds, 702 people | verified; time only, a vendor's test | Speero |
| GOV.UK, NN/g, Microsoft and TPGi on required and optional fields | verified; they disagree | each page |
| Baymard: check on leaving, clear live, forms still reset | verified; no numbers | Baymard |
| Rosman 2014: a step between eased the change | verified: 8 people a group, a maze game | the paper |
| A small change slows the whole learned layout | verified; authors are Raissi, Dimara, Berry, Gray and Bailly | the CHI 2020 paper |
| Google Drive's launch: better reception | verified; its authors say no step was tested alone | the case study |
| JetBrains staged its new look and dated the old one | verified; whether the plugin is still kept wasn't checked | JetBrains' 2024 post |
| Customizable select's closed value differs by browser | verified in one secondary page; Chromium half seen running | HTMHell, Chromium 158 |
| NVDA's Enter can arrive as a click with no `keydown` | one bug report, read through a fetch tool, not by script | t3code 64269 |
| NVDA says "expanded" after a popover dialog closes | read (NVDA 21190, open); not used | GitHub, through a fetch tool |
| Sharma and Murano's column study; HubSpot's test; Trading 212 and Google Photos reversals; JAWS notes | couldn't be checked: refused, or secondary only | left out |
| Every other claim in the report | not used, not checked | none |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R29c · FORM: research-result v1
Save as: R29c-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R29c: Tables, forms and layouts people already know

The most important result of this run is a negative one: no screen reader maker (NV Access, Freedom Scientific/Vispero, Apple, Microsoft) documents how its product announces the `popover` attribute, a `<dialog>` opened by a command button, or `appearance: base-select`. Teams must therefore test these controls themselves and must not assume native means accessible. The second result is that several of the repository's form beliefs rest on thinner evidence than assumed. The CXL single-column study measured completion time only, not eye tracking.\[1\] Baymard's case against premature validation is qualitative, not a measured error or abandonment rate.

## TL;DR

- No screen reader maker documents how it handles popover, command-invoked `<dialog>` or `appearance: base-select`. Only Apple's Safari notes mention base-select at all, and only as a browser feature. Published evidence is limited to bug reports and hobby test harnesses, so every module should tell users to test with NVDA 2026.3.x, JAWS 2027 and VoiceOver on Safari 27.
- Form evidence: CXL's 2016 one-versus-many-columns test (n=702) measured only time: 102.3 s against 117.8 s, a 13% gap. HubSpot's own blog test (13 fields, updated 14 Oct 2023) found the two-column form "converted 22% better", so this is contested. NN/g marks required fields and GOV.UK marks optional ones (confirmed), but Vispero warns that marking only optional fields fails WCAG when a page has only required fields.
- Grid components changed a lot in 2026. AG Grid is at 37.0.0 (9 Dec 2026) with a VPAT. TanStack Table v9 went stable on 4 Aug 2026.\[2\] Tabulator puts `role="grid"` on every table but moves focus only between editable cells.\[3\]\[4\] WinUI 3 still has no DataGrid; the Community Toolkit DataGrid is deprecated.\[5\] Qt 6.11's standard support ends on 17 Mar 2027.\[6\]

## 1. Summary

1. No screen reader maker publishes how it announces `popover`, command-invoked `<dialog>`, or `appearance: base-select`; "not found" was confirmed for the NVDA changes pages and the parts of the JAWS notes that were visible.\[7\] Narrator and Chrome/Edge notes were not checked.
2. Customizable select (`appearance: base-select`) shipped in Chrome 135 and in Safari 27 on 14 Sep 2026. In Firefox, OpenReplay's blog (secondary) says it "landed in Firefox 149 behind a flag, but it isn't turned on by default", so it is two of three engines.
3. Chromium and WebKit expose a closed customizable select differently: one uses the selected content, the other the option's full text (HTMHell, 9 Dec 2026). Accessible names can therefore differ between browsers.\[8\]
4. NVDA 2026.3.3 sends Enter on a button as pointer and click events with no keydown. Code that listens only for `keydown` Enter, or that closes popovers on a pointer timer, misbehaves under NVDA (t3code PR #64269).\[9\]
5. The current screen readers are NVDA 2026.3 (26 Oct 2026; patch 2026.3.3) and JAWS 2027 (2027.2610.428, 3 Nov 2026).\[10\] JAWS 2026 is no longer current.\[10\]\[11\]\[12\]
6. The APG grid pattern puts screen readers in application mode, where users "hear only focusable elements". A grid is for interactive or editable data; a read-only table stays a `<table>`.\[13\]
7. AG Grid 37.0.0 (9 Dec 2026) ships a VPAT tested with Chrome 158, Firefox 162, NVDA 2026, JAWS 2026, Narrator and VoiceOver.\[14\]\[15\] AG Grid 36 (24 Jun 2026) fixed screen reader context for pinned (frozen) columns.\[16\]
8. TanStack Table v9 is stable (4 Aug 2026; 9.2.4 is the latest seen).\[2\]\[17\] It is headless, so what a screen reader hears depends entirely on the markup the app renders.\[18\]\[19\]
9. Tabulator (6.6.1 on its home page) marks every table `role="grid"`, but its keyboard navigation moves only between editable cells.\[3\]\[4\]\[20\] A read-only Tabulator table is announced as a grid that cannot be navigated with the arrow keys.\[21\]
10. WinUI 3 has no first-party DataGrid. Microsoft's archived toolkit page says it "has been deprecated in favor of alternatives".\[5\]
11. Qt 6.11.3 is current. Qt 6.11's standard support ends on 17 Mar 2027, within 12 months; Qt 6.8 LTS runs to 8 Oct 2029.\[6\]
12. GOV.UK: "Never mark mandatory fields with asterisks"; NN/g: mark required fields with an asterisk.\[22\] Both are confirmed.\[22\]\[23\] Baymard's "Checkout UX Best Practices 2026" reports that "32% of participants did not complete at least one required field" when only the optional fields were marked.
13. Redesigns: lab studies show that even small layout changes measurably slow experienced users (retroactive transfer, +52 ms per selection) and that an intermediate step softens the drop (Rosman et al. 2014).\[24\]\[25\] No measurement for office software was found.
14. Trading 212 restored its previous layout in January 2026 after a December 2025 redesign, in its own words "brings back the previous layout" (forum, via secondary source).\[26\]\[27\]
15. Infinite scroll versus pagination has one small comparative usability study (Sharma & Murano), which found the footer unreachable for assistive technology users.\[28\] Most other guidance is unmeasured.

## 2. Corrections

| Belief | Verdict | Correct fact | Source |
|---|---|---|---|
| GOV.UK, NN/g and Baymard all advise one column "on the strength of eye tracking and one CXL Institute test" | **Partly wrong** | The CXL/Speero 2016 study measured **completion time only** (n=702; 102.3 s against 117.8 s; 13%), not eye tracking or conversion; secondary sites that call it "eye-tracking" are wrong. Baymard's advice comes from qualitative checkout usability testing (16% of sites still use multi-column layouts). Pamela Vaughan's HubSpot blog test (13 fields, updated 14 Oct 2023) found "the two-column form converted 22% better than the one-column form", significant at 99% confidence, so the point is **contested**. GOV.UK's and NN/g's one-column wording was **not re-read** in this run. | speero.com; Baymard LinkedIn; HubSpot blog |
| NN/g marks required fields; GOV.UK marks optional ones | **Confirmed, with a caveat** | Both confirmed. NN/g also says marking optional fields as well is fine. Caveat: Vispero says marking only optional fields does not meet WCAG on a page with only required fields, and GOV.UK teams report auditors occasionally failing it. | nngroup.com; design-system.service.gov.uk; vispero.com; GOV.UK GitHub discussion #6078\[22\]\[29\]\[30\] |
| Baymard found validating while typing causes errors and abandonment | **Overstated** | Baymard reports that premature validation "negatively impacts the overall experience", with observed second-guessing and frustration. Its abandonment statement refers to unexpected error messages in general.\[31\] No measured error or abandonment rate for premature validation was found. | baymard.com/blog/inline-form-validation\[31\] |
| Pagination suits finding and comparing, infinite scroll suits browsing; little measurement | **Confirmed** | One small usability comparison exists (Sharma & Murano) covering four scrolling types, with confidence ratings; it is not a findability or comparison measurement.\[28\] | pietromurano.org |
| Experienced users lose speed after a layout change and recover in days or weeks; no office-software measurement | **Half confirmed** | The drop is measured in lab studies. **The recovery period "days or weeks" is not found.** Rosman et al. measured recovery in trials and episodes (about 80% satisfied after 10 episodes), not days.\[25\] No office-software measurement was found. | raillab.org; researchgate (retroactive transfer) |
| `role="grid"` is wrong for a read-only table; AG Grid, TanStack and Qt differ in what a screen reader hears | **Confirmed in substance; Qt not found** | APG reserves grid for interactive data and notes application mode hides non-focusable content.\[13\] AG Grid publishes a VPAT; TanStack is headless; Tabulator applies grid to all tables.\[3\] **Qt QTableView screen reader output: not found.** | w3.org APG; ag-grid.com; tabulator.info\[13\]\[15\]\[32\] |
| No screen reader maker publishes how it announces popover or base-select | **Confirmed** | Still true at 25 Dec 2026. Safari 27 notes mention base-select as a browser feature, and Safari 27.3 fixed VoiceOver on iOS auto-expanding `<select>`. | Safari 27 / 27.3 release notes (via subagent)\[33\]\[34\] |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | NN/g marks required fields | Asterisk on required fields | https://www.nngroup.com/articles/required-fields/ | "Using an asterisk to mark required fields is an easy way" | 16 Jun 2019\[22\] |
| 2 | GOV.UK marks optional fields | "(optional)"; no asterisks | https://design-system.service.gov.uk/patterns/question-pages | "Never mark mandatory fields with asterisks." | read 25 Dec 2026\[23\] |
| 3 | Marking only optional fields can fail WCAG | Fails when all fields are required | https://vispero.com/resources/doing-whats-required-indicating-mandatory-fields-in-an-accessible-way/ | "Indicate only the optional fields at your peril" | read 25 Dec 2026\[29\] |
| 4 | Baymard, premature validation | Harms experience (qualitative) | https://baymard.com/blog/inline-form-validation | "overly aggressive premature validation negatively impacts the overall experience" | 9 Jan 2024\[31\] |
| 5 | Sites with no inline validation | 31% | https://baymard.com/blog/inline-form-validation | paraphrased (Key Takeaways) | 9 Jan 2024\[31\] |
| 6 | CXL single vs multi-column | 102.3 s vs 117.8 s, 13%, n=702 | https://speero.com/post/form-field-usability-should-you-use-single-or-multi-column-forms-original-research | "102.3 seconds against 117.8 for multi-column, a 13% gap" | study 2016; read 25 Dec 2026\[35\] |
| 7 | Baymard, multi-column | 16% of sites still use it | https://www.linkedin.com/posts/baymard-institute_form-field-usability-avoid-extensive-multicolumn-activity-7125097942822072320-y2oD | "multi-column form layouts make the form more difficult for users to complete" | 2023\[36\] |
| 8 | HubSpot two-column test (Pamela Vaughan, HubSpot blog, "Disproving Best Practices: The One- vs. Two-Column Form Test") | +22% conversion, 13 fields, 99% confidence | HubSpot blog (URL not captured; quote from search snippet, page date and author confirmed by enricher) | "the two-column form converted 22% better than the one-column form" | updated 14 Oct 2023 |
| 9 | Baymard, optional-only marking ("Checkout UX Best Practices 2026") | 32% did not complete a required field | https://baymard.com/research-articles/current-state-of-checkout-ux | "32% of participants did not complete at least one required field" (from search snippet, via enricher) | 2026 |
| 10 | APG grid tab behaviour | One tab stop | https://www.w3.org/WAI/ARIA/apg/patterns/grid | "Only one of the focusable elements contained by the grid is included" | read 25 Dec 2026\[13\] |
| 11 | APG selection keys | Shift+Space row, Ctrl+Space column, Ctrl+A all | https://www.w3.org/WAI/ARIA/apg/patterns/grid | paraphrased (Keyboard Interaction For Data Grids) | read 25 Dec 2026\[13\] |
| 12 | AG Grid current | 37.0.0 | https://www.ag-grid.com/changelog/ | "December 9th 2026 - Grid v37.0.0" | 9 Dec 2026\[14\] |
| 13 | AG Grid cadence | Minor every 6 weeks, major every 6 months | https://www.ag-grid.com/ | "minor releases every 6 weeks, and major releases every 6 months" | read 25 Dec 2026\[37\] |
| 14 | AG Grid VPAT test set | Chrome 158, Firefox 162, NVDA, JAWS, Narrator, VoiceOver | https://www.ag-grid.com/javascript-data-grid/accessibility-conformance-report-vpat/ | "Chrome 158 and Firefox 162; the NVDA 2026, JAWS 2026" | Dec 2026\[15\] |
| 15 | AG Grid 36 pinned columns | Screen reader context fixed | https://www.ag-grid.com/blog/whats-new-in-ag-grid-36/ | "Screen readers now correctly announce the context of pinned columns" | 24 Jun 2026\[16\] |
| 16 | TanStack Table v9 stable | 4 Aug 2026 | https://tanstack.com/blog/announcing-tanstack-table-v9 | "TanStack Table V9 is finally here and stable." | 4 Aug 2026\[18\]\[38\] |
| 17 | TanStack is headless (secondary) | Markup unchanged | https://www.infoq.com/news/2026/07/tanstack-table-v9-beta/ | "Table markup itself is unchanged." | Jul 2026\[19\] |
| 18 | Tabulator current | 6.6.1 (home page) vs 6.5.0 (release notes page) | https://www.tabulator.info/ | "Version 6.6.1 Released!" | read 25 Dec 2026\[20\]\[39\] |
| 19 | Tabulator role | grid on every table | https://www.tabulator.info/docs/6.x/accessibility/ | "grid - Marks the element containing the tabulator as a grid" | read 25 Dec 2026\[3\] |
| 20 | Tabulator navigation | Editable cells only | https://tabulator.info/docs/6.2/navigation | "Navigation commands will only focus on editable cells" | read 25 Dec 2026\[4\] |
| 21 | Qt LTS rule | Every fourth minor since 6.8 | https://doc.qt.io/qt-6/qt-releases.html | "Since Qt 6.8 LTS, every fourth minor Qt version gets additional LTS releases." | read 25 Dec 2026\[6\] |
| 22 | Qt 6.11 support end | 2027-03-17; 6.8 LTS to 2029-10-08 | https://doc.qt.io/qt-6/qt-releases.html | paraphrased (Supported versions) | read 25 Dec 2026\[6\] |
| 23 | WinUI DataGrid | Deprecated, not in WinUI 3 toolkit | https://learn.microsoft.com/en-us/dotnet/communitytoolkit/archive/windows/datagrid | "The DataGrid control has been deprecated in favor of alternatives." | read 25 Dec 2026\[5\] |
| 24 | WCT needs WinAppSDK 1.8 | Latest WCT 8.x | https://github.com/CommunityToolkit/Windows/releases | "also need to migrate to WinAppSDK 1.8" | read 25 Dec 2026\[40\] |
| 25 | NVDA 2026.3 released | Oct 2026 | https://www.nvaccess.org/post/in-process-2nd-november-2026/ | "NVDA 2026.3 is now available for download." | 2 Nov 2026\[10\]\[41\] |
| 26 | NVDA changes: no popover/base-select entry | not found | https://download.nvaccess.org/releases/2026.3.1rc1/documentation/changes.html | paraphrased (read by subagent; 2026.1 section truncated) | read 25 Dec 2026\[7\] |
| 27 | NVDA popover bug | Reports "expanded" after close | https://github.com/nvaccess/nvda/issues/21190 | "NVDA announces expanded even though the correct state appears." (via subagent) | date not captured\[42\] |
| 28 | NVDA Enter = click, no keydown | 6/6 popover stayed open | https://github.com/pingdotgg/t3code/pull/64269 | "left the popover over the dialog 6 of 6 times" | Dec 2026\[9\] |
| 29 | JAWS current | 2027.2610.428, 3 Nov 2026 | https://support.freedomscientific.com/Downloads/jaws | wording not read directly (via subagent) | 3 Nov 2026\[11\]\[12\] |
| 30 | Safari 27 base-select | Shipped 14 Sep 2026 | https://developer.apple.com/documentation/safari-release-notes/safari-27-release-notes | "Added the customizable `<select>` element, allowing custom styling with appearance: base-select" (from a search snippet, page not rendered) | 14 Sep 2026\[34\]\[43\] |
| 31 | Safari 27.3 VoiceOver fix | iOS select auto-expand fixed | https://developer.apple.com/documentation/safari-release-notes/safari-27_3-release-notes | "Fixed VoiceOver on iOS automatically expanding `<select>` and date pickers" (via subagent) | 14 Dec 2026\[33\]\[44\] |
| 32 | Engines expose closed select differently | Chromium vs WebKit names | https://www.htmhell.dev/adventcalendar/2026/9/ | "Chromium exposes 'Regular', but WebKit builds it from the option's full text." | 9 Dec 2026\[8\] |
| 33 | Chrome customizable select picker | Top layer, popover-like | https://developer.chrome.com/blog/a-customizable-select | "Shown options are in the top-layer, like a popover." | 2025\[45\] |
| 34 | Firefox customizable select (secondary: OpenReplay blog, "Styling a Select Dropdown With base-select") | Firefox 149, behind a flag, off by default | OpenReplay blog (URL not captured; via enricher) | "landed in Firefox 149 behind a flag" | read 25 Dec 2026 |
| 35 | WebAIM survey #11 (secondary) | JAWS 55.0%, NVDA 32.9%, VoiceOver 6.5%; 1,780 responses | https://a11ypass.com/en/blog/screen-reader-testing-store/ | "55.0% use JAWS, 32.9% NVDA and 6.5% VoiceOver" | Jul–Aug 2026 survey\[10\]\[11\]\[46\] |
| 36 | Interface change degrades performance | Intermediate interface reduces drop | https://www.raillab.org/publication/rosman-2014-user/rosman-2014-user.pdf | "an interface change can dramatically degrade user performance" | 2014\[25\] |
| 37 | Retroactive transfer | +52 ms drop, decreasing with alternations | https://www.researchgate.net/publication/338991932_Retroactive_Transfer_Phenomena_in_Alternating_User_Interfaces | "even small changes in the interference interface produced a significant performance drop" | c. 2020\[24\] |
| 38 | Banking app redesign study | Within-subjects lab, existing users | https://aisel.aisnet.org/cgi/viewcontent.cgi?article=1007&context=sighci2022 | "A within-subjects laboratory experiment was conducted with current users" | 2022\[47\] |
| 39 | Operator retraining | Good-to-bad switch worst | https://doi.org/10.2139/ssrn.4578798 | "It is highly recommended not to retrain operators from good to bad interfaces." | 2023\[48\] |
| 40 | CommandMaps vs Ribbon (experts) | CommandMaps faster | https://www.researchgate.net/publication/271722093_Supporting_Novice_to_Expert_Transitions_in_User_Interfaces | "for experienced users, CommandMaps are significantly faster than both menus and the Ribbon" | 2012\[49\] |
| 41 | Infinite scroll footer | Unreachable for AT users | https://pietromurano.org/Papers/Sharma-Murano-Paper%20-%20Final%20Version.pdf | "With infinite scrolling, assistive technology users have an issue in navigating to the footer." | date not stated on page read\[28\] |
| 42 | Trading 212 reversal (secondary) | Previous layout restored Jan 2026 | https://www.financemagnates.com/forex/brokers/trading-212-reverses-interface-redesign-users-warn-theyll-switch-brokers-its-like-youre-intentionally-trying-to-anger-users/ | "brings back the previous layout" | forum post 24 Dec 2025\[26\] |
| 43 | Misuse of grid (secondary) | Common developer error | https://codea11y.dev/trackingwcag3/plain-english/patterns/ | "developers often misuse role="grid" when they simply have a data table" | read 25 Dec 2026\[32\] |

## 4. Findings

### 4.1 Tables people work in all day

**Guidance and measurements.** This run found primary guidance only on keyboard behaviour and roles. It found no published measurements on sorting, filtering, row height, zebra striping, saved views, inline editing against a form, bulk actions with undo, or totals. All of those are **not found** here and are listed in section 9.

- **Grid against table.** The APG grid pattern says a grid "always contains multiple focusable elements" and has a single tab stop. It explains that screen readers are typically in application mode inside a grid, where "a screen reader user hears only focusable elements and content that labels focusable elements".\[13\] The rule for a skill: use `<table>` for data people read and compare; use the grid pattern only when cells are edited, selected or acted on.\[13\]\[50\]
- **Selecting many rows (APG keys).** Shift+Space selects the row; Ctrl+Space selects the column; Ctrl+A selects all; Shift+Arrow extends the selection; Ctrl+Home and Ctrl+End jump to the corners. APG warns that with virtualised rows, Ctrl+End may reach the last row in the DOM, not the last row in the data.\[13\]
- **Frozen columns.** AG Grid needed a fix in v36 (24 Jun 2026) before screen readers announced the context of pinned columns.\[16\] Pinned columns are a known accessibility risk in other grids too.

**Components (defaults, versions, keyboard).**

| Component | Current | Released | Role / screen reader | Keyboard by default | Licence |
|---|---|---|---|---|---|
| AG Grid | 37.0.0 | 9 Dec 2026 | ARIA grid; VPAT tested Chrome 158, Firefox 162, NVDA 2026, JAWS 2026, Narrator, VoiceOver; v36.3 (4 Nov 2026) added forced-colours support and better hidden/spanned column positions | Full cell navigation | Community MIT / Enterprise commercial (licence pages not re-read this run)\[15\]\[51\]\[52\] |
| TanStack Table | 9.x (9.2.4 latest seen) | v9.0.0 stable 4 Aug 2026 | Headless: you render the markup, so the semantics are yours | None built in | MIT (not re-read this run)\[18\] |
| Tabulator | 6.6.1 (home page; release-notes page said 6.5.0, so **contested**) | not found | `role="grid"` on all tables, aria-sort on headers | Navigates editable cells only; issue #3652 asks for arrow keys on read-only tables | MIT (not re-read this run) |
| Qt QTableView | Qt 6.11.3 | Qt 6.11.0 on 23 Mar 2026 (Wikipedia also says 18 Mar, so **contested**) | not found | not found | LGPLv3/GPL/commercial (not re-read this run) |
| WinUI 3 | no DataGrid | — | — | — | Community Toolkit 7.x DataGrid deprecated; WCT 8.x requires WinAppSDK 1.8 |
| WPF DataGrid | not found this run | — | — | — | — |

Implication: a read-only Tabulator table announces itself as a grid but does not respond to arrow keys, which is the APG mismatch in reverse. With TanStack, an AI assistant must choose between `<table>` and the grid pattern itself.

### 4.2 Forms, from studies

| Topic | Study / guidance | Sample | Effect | Work software? | Repeated? |
|---|---|---|---|---|---|
| One column or two | CXL Institute 2016 (Speero) | 702 (356/346), desktop survey participants | 102.3 s vs 117.8 s (13%); time only | No | No direct replication; Pamela Vaughan's HubSpot blog A/B test (13-field form, updated 14 Oct 2023) found "the two-column form converted 22% better", significant at 99% confidence, so **contested** |
| One column (qualitative) | Baymard checkout testing | not stated | Multi-column makes forms harder; 16% of sites still use it | No (e-commerce) | Repeated across Baymard rounds (their claim)\[36\] |
| Required against optional | NN/g (2019): mark required with asterisk; GOV.UK: mark optional, no asterisks | guidance | — | Partly (GOV.UK services) | —\[22\]\[53\] |
| Optional-only marking | Baymard, "Checkout UX Best Practices 2026" | not stated | "32% of participants did not complete at least one required field" | No | not found |
| When to validate | Baymard 2024 | not stated (large-scale checkout testing) | Qualitative: premature validation harms experience; 31% of sites have no inline validation | No | not found\[31\] |
| Error placement, field length, defaults, dates typed or picked, steps | — | — | **not found this run** | — | — |

Nothing in this run was tested on work software. Every measured form result above comes from shopping or survey contexts.

### 4.3 Changing a layout people know

- **The drop is real and measurable.** Rosman et al. (2014) found an interface change "can dramatically degrade user performance". Inserting an intermediate interface "can dramatically reduce the degradation". About 80% of users were satisfied with the more powerful interface only after 10 episodes\[25\] (8 users, 20 trials per interface).
- **Even small changes hurt everything.** A retroactive-transfer study found small changes slowed the whole previously learned interface (+52 ms in one condition), with the drop shrinking as users alternated more.\[24\]
- **Existing users of a real product.** An AIS SIGHCI 2022 within-subjects study used current users of a banking app on its old and new versions; disruption of familiar tasks affected attitude and performance.\[47\] The sample size was not read.
- **Safety-critical domain.** Li et al. (SSRN, 2023) found that moving operators from a good to a worse interface was the worst case: "not to retrain operators from good to bad interfaces".\[48\]
- **Keeping positions.** CommandMaps (spatially stable command layout) beat both menus and the Ribbon for experienced users.\[49\]\[54\] This supports keeping positions stable, though it is not a redesign study.
- **What helped:** an intermediate step (Rosman) and stable positions (CommandMaps). Notices, gradual rollout and a way back: **no measurement found**.
- **Reversals in the company's words.** Trading 212 (forum, 24 Dec 2025, via Finance Magnates; secondary): an update in January "brings back the previous layout".\[26\] Google Photos: Android Authority (Tushar Mehta, 18 Mar 2026) reported the rollback covers the photo editor, not navigation, marking "the return of controls for tools such as Crop, Adjust, Filters" at the bottom of the editor. It was spotted in testing, there is still no company statement, and Gadget Hacks reports the floating navigation bar is still the default on Android 7.82 (both secondary).
- **Office software dip duration:** not found.

### 4.4 Finding things in long lists

- **Infinite scroll.** Sharma & Murano compared normal pagination, infinite scroll, infinite scroll with load more, and infinite scroll with pagination. Infinite scroll with pagination was rated highest for confidence. They report that the footer is unreachable for assistive technology users and that keyboard users could not use Ctrl+End to reach the end.\[28\] The sample size was not read.
- **Grid containment.** APG notes that a layout grid with one tab stop stops keyboard users being "effectively trapped" in a dynamically loading list.\[13\]
- **Virtual scrolling.** APG warns Ctrl+End reaches the last DOM row, not the last data row.\[13\] Browser find (Ctrl+F) cannot find rows that are not rendered; this follows from virtualisation, but no measurement was found.
- **Search and filter measurements:** not found this run.

### 4.5 Screen readers and new browser controls

| Reader | Version (date) | Popover | Command-invoked `<dialog>` | base-select | Grids |
|---|---|---|---|---|---|
| NVDA | 2026.3 (Oct 2026), 2026.3.3 patch | Maker: not found. Bug #21190: announces "expanded" after an auto popover closes | Maker: not found. t3code: Enter arrives as click with no keydown | Maker: not found | 2026.3 notes cover ARIA grid headers (via subagent)\[7\]\[9\]\[42\] |
| JAWS | 2027.2610.428 (3 Nov 2026) | not found (notes partly unreadable) | not found | not found | not found\[12\] |
| Narrator | — | not checked | not checked | not checked | not checked |
| VoiceOver | Safari 27 (14 Sep 2026), 27.3 (14 Dec 2026) | not found | not found | Safari ships base-select; 27.3 fixed VoiceOver on iOS auto-expanding `<select>` | not found\[33\]\[34\] |

Published tests: AG Grid's VPAT is the only formal multi-reader test found for grids.\[15\] For base-select, HTMHell (9 Dec 2026) reports Chromium and WebKit compute the closed select's name differently, and Access4all's example says screen reader testing is "still to test".\[8\]\[55\] For dialogs, a hobby harness (TimoSto/screenreader-speech-capture) with JAWS 2027.2610.428, NVDA 2026.3.3 and Chrome 159 found a dialog opened silently in JAWS 6 of 10 times.\[56\]\[57\] That is weak evidence and does not say whether `commandfor` was used.

### 4.6–4.8 Standard questions

Not researched in this run (search budget exhausted): keyboard and scanner entry, window sizes on Apple/GNOME/KDE, and printing. See section 9.

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| AG Grid | Data grid | 37.0.0 | 9 Dec 2026 | `npm install ag-grid-community` | MIT (Community) / commercial (Enterprise); not re-read | ag-grid.com/changelog\[14\] |
| TanStack Table | Headless table logic | 9.2.4 (latest seen) | v9.0.0 on 4 Aug 2026 | `npm install @tanstack/react-table` | MIT; not re-read | tanstack.com blog\[18\] |
| Tabulator | Table/grid | 6.6.1 (contested vs 6.5.0) | not found | `npm install tabulator-tables` | MIT; not re-read | tabulator.info |
| Qt | Desktop UI incl. QTableView | 6.11.3 | 6.11.0 on 23 Mar 2026 | Qt Online Installer | LGPLv3/GPL/commercial; not re-read | doc.qt.io |
| Windows Community Toolkit | WinUI controls (no DataGrid in 8.x) | 8.x (WinAppSDK 1.8 build) | not found | NuGet `CommunityToolkit.WinUI.*` | MIT; not re-read | GitHub releases |
| NVDA | Screen reader for testing | 2026.3.3 | 2026.3 in Oct 2026 | download from nvaccess.org | GPL-2.0 | nvaccess.org\[10\]\[57\] |
| JAWS | Screen reader for testing | 2027.2610.428 | 3 Nov 2026 | download from freedomscientific.com | Commercial | freedomscientific.com\[11\]\[12\] |

## 6. Changing in the next 12 months

- **Qt 6.11 standard support ends 17 Mar 2027** (FLAG: within 12 months). Qt 6.10 already ended on 7 Oct 2026. A Qt 6.12 LTS supported to 30 Sep 2031 is cited by one secondary source\[58\] but was not on the Qt page read, so it is **contested**.
- **AG Grid:** at the stated cadence, minors arrive about every 6 weeks (a 37.x release is likely by February 2027), and the next major about six months after 9 Dec 2026, around June 2027.\[37\] This is a projection from the cadence, not an announcement.
- **TanStack Table:** v8 to v9 is a breaking migration (`useReactTable` becomes `useTable`; state moves to TanStack Store, per secondary InfoQ).\[19\] The v8 end-of-support date was not found.
- **Windows Community Toolkit:** the DataGrid is deprecated; current WCT builds require WinAppSDK 1.8.\[5\]\[40\]
- **Customizable select:** OpenReplay's blog (secondary) says base-select landed in Firefox 149 behind a flag, off by default. Watch Firefox releases before relying on base-select without `@supports`.
- **Screen readers:** JAWS 2027 replaced 2026 on 3 Nov 2026.\[59\] NV Access's releases archive lists exactly three NVDA feature releases in 2026 (2026.1, 2026.2 and 2026.3, the last tagged on 26 Oct, with patch 2026.3.2 on 2 Dec); no 2027.1 date was found.

## 7. Common mistakes (including AI assistants)

1. Putting `role="grid"` on read-only tables. This switches screen readers to application mode and hides non-focusable content (APG; codea11y, secondary).\[32\] Tabulator does this by default.\[3\]\[13\]
2. Building a grid with ARIA roles but no arrow-key focus management. APG requires author code for focus movement.
3. Assuming WinUI 3 has a DataGrid, or suggesting `Microsoft.Toolkit.Uwp.UI.Controls.DataGrid` for new WinUI 3 apps. It is deprecated (Microsoft Learn).\[5\]
4. Using TanStack v8 APIs (`useReactTable`, `getState()`) in v9 code (InfoQ, secondary).\[19\]
5. Treating `appearance: base-select` as cross-browser. Firefox has not shipped it (secondary), and the accessible names differ between Chromium and WebKit (HTMHell).\[8\]\[43\]
6. Handling only `keydown` Enter on buttons that open popovers or dialogs. NVDA sends click events with no keydown (t3code PR #64269).\[9\] Use `click`, or native `popovertarget`/`commandfor`.
7. Marking only optional fields on a page where every field is required, which fails WCAG according to Vispero.\[29\]
8. Validating on the first keystroke. Baymard recommends validating after the field is finished and removing the error as soon as it is fixed.\[31\]\[60\]\[61\]
9. Citing CXL as "eye-tracking" or as a conversion result. It measured time only (Speero).\[1\]\[35\]
10. Infinite scroll with no route to the footer (Sharma & Murano).\[28\]

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| W3C APG | W3C Document License (prose); example code under W3C Software and Document License (not re-read this run) | Yes, brief | Yes | Yes, with notice (verify licence) | "W3C ARIA Authoring Practices Guide", URL |
| GOV.UK Design System | Open Government Licence v3 (content); MIT (code) (not re-read) | Yes | Yes | Yes (MIT) | "Contains public sector information licensed under OGL v3.0" |
| NN/g | All rights reserved | Brief only (fair use/dealing) | Yes | n/a | Author, title, URL |
| Baymard Institute | All rights reserved | Brief only | Yes | n/a | Baymard, title, URL |
| Speero/CXL | All rights reserved | Brief only | Yes | n/a | CXL Institute/Speero, URL |
| AG Grid docs/blog | Proprietary docs; Community code MIT | Brief | Yes | Community code only, MIT notice | AG Grid, URL |
| TanStack blog | Proprietary blog; code MIT | Brief | Yes | Code, MIT notice | TanStack, URL |
| Tabulator docs | Docs licence not found; code MIT | Brief | Yes | Code, MIT notice | Tabulator, URL |
| Qt docs | GNU FDL 1.3 (not re-read) | Brief | Yes | Examples: check per file | The Qt Company, URL |
| Microsoft Learn | CC BY 4.0 for docs (not re-read) | Yes | Yes | Code per sample licence (often MIT) | Microsoft, URL |
| NV Access pages / NVDA | Site copyright; NVDA GPL-2.0 | Brief | Yes | No (GPL incompatible with Apache-2.0 for inclusion) | NV Access, URL |
| Apple Safari release notes | All rights reserved | Brief | Yes | n/a | Apple, URL |
| Academic papers (Rosman; Sharma & Murano; SIGHCI; SSRN; CommandMaps) | Publisher/author copyright | Brief | Yes | n/a | Authors, year, title, URL |
| GitHub issues/PRs (NVDA #21190, t3code) | Per repository; comments under GitHub ToS | Brief | Yes | No | Repo, issue number, URL |
| Secondary sites (InfoQ, Finance Magnates, a11ypass, attentioninsight, uxtigers, anhtu.dev, codea11y, HTMHell) | All rights reserved | Brief | Yes | No | Site, URL, labelled "secondary" |

## 9. Not found, contested, not covered

**Quotation adjustment.** Following the owner's adjustment to the brief, every "exact quote" here is a verbatim excerpt of under 15 words, with at most one quote per source. Further facts from a quoted source are marked "paraphrased" with the URL and section. Where the wording came from a search snippet or the subagent and was not read on the rendered page, this is stated.

**Not found:** published measurements for sorting, filtering, row height, zebra stripes, column choice and saved views, inline editing against a form, bulk actions with undo, and totals. Also not found: Qt QTableView and WPF DataGrid screen reader output; maker documentation for popover, command-invoked dialog and base-select in NVDA, JAWS and VoiceOver; Narrator and Chrome/Edge notes (not checked); a "days or weeks" recovery period after a redesign; office-software redesign measurements; measured effects of notices, gradual rollout or a way back; and studies on error placement, field length, defaults, typed against picked dates, and step-splitting.

**Contested:** single against two columns (CXL time result against the HubSpot conversion result). The CXL figure is given as 15.4 s by secondary sites and as 15.5 s by Speero's own numbers.\[1\]\[35\]\[62\] Tabulator's current version (6.6.1 against 6.5.0).\[20\]\[39\] The Qt 6.11.0 release date (18 against 23 March 2026).\[63\] Whether Qt 6.12 LTS exists.\[58\]\[64\]

**Not covered (search budget exhausted):** Q6 entry by keyboard and scanner (Enter against Tab, scanner suffixes, number pads); Q7 Apple, GNOME and KDE window sizes and multiple monitors; Q8 print stylesheets, page breaks and repeated headers in Chromium, Firefox and Safari. Each should be a follow-up run (R29d).

## Sources

1. [Form Design: 10 Research-Based Rules](https://www.belownil.com/en/blog/forms-people-actually-complete)
2. [TanStack/table @tanstack/table-core@9.0.0 on GitHub](https://newreleases.io/project/github/TanStack/table/release/@tanstack/table-core@9.0.0)
3. [Tabulator - Accessibility](https://www.tabulator.info/docs/6.x/accessibility/)
4. [Tabulator - Navigation](https://tabulator.info/docs/6.2/navigation)
5. [learn.microsoft.com](https://learn.microsoft.com/en-us/dotnet/communitytoolkit/archive/windows/datagrid)
6. [Qt Releases](https://doc.qt.io/qt-6/qt-releases.html)
7. [What's New in NVDA](https://download.nvaccess.org/releases/2026.3.1rc1/documentation/changes.html)
8. [An accessible product page that still looks good - HTMHell](https://www.htmhell.dev/adventcalendar/2026/9/)
9. [fix(web): update release notes no longer cover the install dialog by juliusmarminge · Pull Request #64269 · pingdotgg/t3code · GitHub](https://github.com/pingdotgg/t3code/pull/64269)
10. [NonVisual Desktop Access](https://en.wikipedia.org/wiki/NonVisual_Desktop_Access)
11. [JAWS (screen reader)](<https://en.wikipedia.org/wiki/JAWS_(screen_reader)>)
12. [JAWS Downloads](https://support.freedomscientific.com/Downloads/jaws)
13. [Grid (Interactive Tabular Data and Layout Containers) Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/grid)
14. [Changelog](https://www.ag-grid.com/changelog/)
15. [JavaScript Grid: Accessibility Conformance Report (VPAT)](https://www.ag-grid.com/javascript-data-grid/accessibility-conformance-report-vpat/)
16. [What's New in AG Grid 36](https://www.ag-grid.com/blog/whats-new-in-ag-grid-36/)
17. [TanStack/table v9.0.0-beta.60 on GitHub](https://newreleases.io/project/github/TanStack/table/release/v9.0.0-beta.60)
18. [Announcing TanStack Table V9](https://tanstack.com/blog/announcing-tanstack-table-v9)
19. [TanStack Table V9 Beta: Tree-Shakable Features, TanStack Store State, and Lower Memory Usage - InfoQ](https://www.infoq.com/news/2026/07/tanstack-table-v9-beta/)
20. [Tabulator](https://www.tabulator.info/)
21. [Navigation using keyboard arrows for Accessibility in non-editable tabulator Tables · Issue #3652 · olifolkerd/tabulator · GitHub](https://github.com/olifolkerd/tabulator/issues/3652)
22. [Marking Required Fields in Forms](https://www.nngroup.com/articles/required-fields/)
23. [Question pages](https://design-system.service.gov.uk/patterns/question-pages)
24. [(PDF) Retroactive Transfer Phenomena in Alternating User Interfaces](https://www.researchgate.net/publication/338991932_Retroactive_Transfer_Phenomena_in_Alternating_User_Interfaces)
25. [On User Behaviour Adaptation Under Interface Change](https://www.raillab.org/publication/rosman-2014-user/rosman-2014-user.pdf)
26. [Trading 212 Reverses Interface Redesign After Users Warn They'll Switch Brokers: “It's Like You're Intentionally Trying To Anger Us”](https://www.financemagnates.com/forex/brokers/trading-212-reverses-interface-redesign-users-warn-theyll-switch-brokers-its-like-youre-intentionally-trying-to-anger-users/)
27. [Trading 212 Reverses Portfolio Redesign After User Backlash - BrokersView](https://www.fastbull.com/brokersview/news/trading-212-reverses-portfolio-redesign-after-user-backlash-318777)
28. [A Usability Evaluation of Web User Interface Scrolling Types Sushil Sharma\*](https://pietromurano.org/Papers/Sharma-Murano-Paper%20-%20Final%20Version.pdf)
29. [Doing what’s required: Indicating mandatory fields in an accessible way](https://vispero.com/resources/doing-whats-required-indicating-mandatory-fields-in-an-accessible-way/)
30. [Question pages · alphagov govuk-design-system · Discussion #6078 · GitHub](https://github.com/alphagov/govuk-design-system/discussions/6078)
31. [Usability Testing of Inline Form Validation – Baymard](https://baymard.com/blog/inline-form-validation)
32. [APG Patterns vs. Semantic HTML Demos](https://codea11y.dev/trackingwcag3/plain-english/patterns/)
33. [Safari 27.3 Release Notes](https://developer.apple.com/documentation/safari-release-notes/safari-27_3-release-notes)
34. [Safari 27 Release Notes](https://developer.apple.com/documentation/safari-release-notes/safari-27-release-notes)
35. [Should You Use Single or Multi-Column Forms? \[Study\]](https://speero.com/post/form-field-usability-should-you-use-single-or-multi-column-forms-original-research)
36. [Baymard Institute on LinkedIn: Form Field Usability: Avoid Extensive Multicolumn Layouts (16% Make This…](https://www.linkedin.com/posts/baymard-institute_form-field-usability-avoid-extensive-multicolumn-activity-7125097942822072320-y2oD)
37. [AG Grid: High-Performance React Grid, Angular Grid, JavaScript Grid](https://www.ag-grid.com/)
38. [TANSTACK on X: "🌴Announcing TanStack Table V9🌴 Now Stable! After more than two years of development, TanStack Table V9 lays a new foundation for years to come, with a tree-shakable plugin architecture, state management powered by TanStack Store, new features, major performance improvements, https://t.co/ynCtb71tZl" / X](https://x.com/tan_stack/status/2084652607792935308?lang=en)
39. [Tabulator - Release Notes](https://www.tabulator.info/docs/6.x/release/#v6-0)
40. [Releases · CommunityToolkit/Windows · GitHub](https://github.com/CommunityToolkit/Windows/releases)
41. [NV Access](https://www.nvaccess.org/post/in-process-2nd-november-2026/)
42. [NVDA announces "expanded" after a popover="auto" dialog closes · Issue #21190 · nvaccess/nvda · GitHub](https://github.com/nvaccess/nvda/issues/21190)
43. [Customizable \<select\>: now in Chrome and Safari - DEV Community](https://dev.to/richicodes/customizable-now-in-chrome-and-safari-3ck1)
44. [Safari 27.3 for Web Developers: Temporal, Vertical Tabs, Adaptive Dark Mode and What to Test Before You Ship](https://webapprater.com/web-app-development/safari-27-3-web-developers-temporal-adaptive-dark-mode-what-to-test.html)
45. [The \<select\> element can now be customized with CSS | Blog | Chrome for Developers](https://developer.chrome.com/blog/a-customizable-select?amp=&amp=)
46. [Screen Reader Testing for Online Stores: NVDA and VoiceOver Steps](https://a11ypass.com/en/blog/screen-reader-testing-store/)
47. [Association for Information Systems Association for Information Systems](https://aisel.aisnet.org/cgi/viewcontent.cgi?article=1007&context=sighci2022)
48. [After Significant Interface Redesign: Retrain or Replace Operators? by Wentao Li, Xue Yao, Zhizhong Li :: SSRN](https://doi.org/10.2139/ssrn.4578798)
49. [Supporting Novice to Expert Transitions in User Interfaces](https://www.researchgate.net/publication/271722093_Supporting_Novice_to_Expert_Transitions_in_User_Interfaces)
50. [Accessible Data Grids vs Tables: WCAG Guide](https://rogabot.com/articles/accessible-data-grid-complex-tables-guide)
51. [What's New in AG Grid 36.3](https://www.ag-grid.com/blog/whats-new-in-ag-grid-36-3/)
52. [AG Grid What's new](https://www.ag-grid.com/whats-new/)
53. [Improve guidance for asking 'optional' questions · Issue #1726 · alphagov/govuk-design-system · GitHub](https://github.com/alphagov/govuk-design-system/issues/1726)
54. [The Interface Is the Curriculum - Kenneth Reitz](https://kennethreitz.org/essays/2026-09-05-the_interface_is_the_curriculum)
55. [docs: add customizable select example by rudigier · Pull Request #530 · Access4all/adg · GitHub](https://github.com/Access4all/adg/pull/530)
56. [UI: JAWS sometimes does not announce the "Clear speech?" dialog when it opens · Issue #1062 · TimoSto/screenreader-speech-capture](https://github.com/TimoSto/screenreader-speech-capture/issues/1062)
57. [docs: name the NVDA, JAWS and Chrome versions the web UI was tested with by TimoSto · Pull Request #1053 · TimoSto/screenreader-speech-capture · GitHub](https://github.com/TimoSto/screenreader-speech-capture/pull/1053)
58. [v3.0.0: inventory of breaking changes · Issue #203 · paolosereno/QtIndustrialWidgets · GitHub](https://github.com/paolosereno/QtIndustrialWidgets/issues/203)
59. [JAWS Screen Reader for Windows](https://vispero.com/jaws-screen-reader-software/)
60. [Ecommerce Checkout UX Guide - Optimize Your Order Flow - Baymard](https://baymard.com/blog/checkout-flow-ux-optimization)
61. [Form Error Messages: Wording and Placement That Works](https://onecraft.app/blog/form-error-messages-best-practices/)
62. [Proven Form Optimization Tips for Higher Conversions + Free Calculator](https://ivyforms.com/blog/form-optimization-tips/)
63. [Qt (software)](https://en.wikipedia.org/wiki/Qt_toolkit)
64. [Qt end of life & support dates · OpenAdvisories](https://www.openadvisories.org/eol/qt)
