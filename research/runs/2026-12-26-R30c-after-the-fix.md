# Verification: R30c after the fix follow-up (2026-12-26)

The owner ran the prompt on claude.ai and attached the report on 2026-12-26. The claims that reached
`release-notes`, `screenshot-tests`, `careful-rollout` or the modules beside them were checked at
their sources the same day, and each has a fact row in its module. The report below is unedited.

| Claim | Status | Checked against (2026-12-26) |
|---|---|---|
| Google Play notes: 500 characters a language, no promotion | verified | Play Console help |
| Apple: 4,000 characters | verified | App Store Connect reference |
| Apple's review guidance on notes: "not found" | contradicted: it's guideline 2.3.12 | App Review Guidelines |
| Microsoft Store: 1,500 characters | verified | Microsoft Learn |
| AppStream: notes are for users, not developers | verified | AppStream specification |
| GNOME's own page not read | contradicted: it asks for short text for users and a fuller NEWS | GNOME handbook |
| KDE asks for user-facing notes | couldn't be checked: KDE's page asks only for version and date; left out | KDE community wiki |
| Flathub's length and "no bug fixes" rules | verified | Flathub quality guidelines |
| GOV.UK: nothing found | contradicted in part: planned downtime is covered; still nothing on release notes | Service Manual |
| Bi et al.: 32,425 notes, 1,000 projects, 314 surveyed | verified from the abstract only (via OpenAlex); paper refused | doi.org/10.1109/TSE.2020.3038881 |
| No measurement of who reads release notes | verified as not found, by one more search | search |
| Playwright: 0.2 threshold, no pixel allowance, animations and caret off | verified, and measured | Playwright docs |
| pixelmatch is what to tune by | contradicted: upstream 8.0.0 uses another color measure and 0.1 | pixelmatch README |
| Lost Pixel is closing; BackstopJS needs a maintainer | verified | both READMEs |
| Chromatic, Percy, Argos: 5,000 free a month | verified | each vendor's page |
| Knight Capital: reused flag, one of eight servers, rollback made it worse, $460 million | verified, PDF read by hand | SEC order 34-70694 |
| Microsoft's rings | verified | Microsoft Learn |
| OpenFeature can read a local file; flagd's license unknown | verified; flagd is Apache-2.0 | OpenFeature docs; flagd LICENSE |
| Unleash AGPL from version 8 | verified; its Docker images stay Apache-2.0 | Unleash docs |
| GO Feature Flag MIT; Flagsmith mostly BSD | verified | each project's page |
| How long flags last: "not found" | contradicted: arXiv 2604.15872 (preprint) | its abstract |
| .NET triage dumps leave out paths and passwords | contradicted by our test | .NET 10.0.0 on Linux |
| Tools that strip dumps: "not found" | contradicted: Breakpad, Crashpad, Sentry | Breakpad header; Sentry docs |
| Windows' minimal dump has no privacy guarantee | verified | MINIDUMP_TYPE page |
| Lint rules for text in code: "not found" | contradicted: formatjs's rule and CA1303, both run | their docs |
| Part of ICU's MessageFormat 2 still a preview | verified | ICU 79 page |
| Everything else (ICU 80 dates, distribution CVEs, tool versions, patents) | not used | - |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R30c · FORM: research-result v1
Save as: R30c-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R30c result: after the fix (release notes, strings kept out of code, screenshot tests, careful rollout, crash-dump privacy)

Five of the seven "What we believe" items need correcting or narrowing. The biggest corrections: MessageFormat 2.0 is stable as a CLDR specification, but ICU still ships it as draft or technology-preview API.\[1\]\[2\] Argos does not render pages; it only compares screenshots you upload.\[3\] A Windows "triage" dump's contents are not documented by the Win32 API at all,\[4\] while .NET's Triage dump is documented as removing paths and passwords.\[5\] Unleash's open-source server moved to AGPL-3.0 at v8.\[6\] Knight Capital's 2012 loss is confirmed by the SEC, but the SEC blames a missed server, dead code and a rollback, not only the reused flag.\[7\]

**TL;DR**
- Correct the modules now: MF2 is "stable in CLDR, not stable in ICU" (ICU 79.1, 22 Oct 2026, still marks MF2 API as technology preview). The three hosted screenshot services count different units on 5,000-item free tiers, and only Percy and Chromatic render for you. Unleash OSS is AGPL-3.0-only from v8.0.0, and its open-source Edge reaches end of life on 31 December 2026.
- For a small team with a few dozen users: put release notes in AppStream `<releases>` written for non-technical readers. Use Playwright's built-in `toHaveScreenshot` (threshold defaults to 0.2) in one pinned container before paying for a service. Use a flag that is a plain setting, or MIT-licensed GO Feature Flag / flagd, behind OpenFeature. Collect .NET crash dumps as Triage, and treat every other dump type as personal data.
- Priority questions 1–5 are answered with primary sources where they could be opened. Apple App Store, GOV.UK, KDE-specific and GNOME-specific release-note guidance, Fluent, .resx, lint rules, BackstopJS, Qt/Windows desktop screenshot testing, and Standard questions 6–8 were not reached and are listed under "Not covered".

## 1. Summary

- MessageFormat 2.0 became a Stable part of the CLDR specification with CLDR 47 (13 March 2025). ICU 79.1 (22 October 2026) still says some of its MF2 API "remains in technology preview". ICU4C's API reference lists "Message Formatting 2 (technology preview)".\[8\]\[9\]\[10\] Do not tell users MF2 is a stable ICU API.
- ICU 80 will begin phasing out cross-version Java serialization compatibility guarantees for ICU4J.\[11\] That is an announced breaking change; its release date was not found.
- GNU gettext reached 1.0 on 28–29 January 2026 (announcement dated 29 January 2026 03:42 +0100).\[12\] The 1.0 manual says that after 2027-01-01, PO files will support additional workflow flags and custom sticky flags.\[13\] Tools that parse PO files strictly should be checked within 12 months.
- i18next is at 27.2.17 (25 December 2026 per i18next.com; npm showed 27.2.16 when read) and is MIT-licensed.\[14\]\[15\] The 27.x line began on 7 November 2026 (secondary).\[16\]
- Qt's own release page lists Qt 6.12 (latest 6.12.1, standard support until 2031-09-30), Qt 6.11 (support until 2027-03-17, so **within 12 months**) and Qt 6.8 LTS (until 2029-10-08). Qt 6.10 support has ended.\[17\]
- AppStream asks for short release notes "understandable by non-technical users". Flathub rejects metainfo without a `<releases>` tag. appstreamcli can generate the releases block from a NEWS file, so "apart from the changelog" means a separate audience, not necessarily a separate hand-maintained file.\[18\]\[19\]\[20\]
- The Microsoft Store's "What's new in this version" field takes 1,500 characters and should be left blank on first submission.\[21\] Google's Play Console Help page "Prepare and roll out a release" says "You can enter release notes using up to 500 Unicode characters per language", and also forbids using release notes for promotion or to solicit user actions.
- Free tiers: Percy 5,000 screenshots a month (each browser × width counts), Argos Hobby 5,000 screenshots a month, Chromatic 5,000 billed snapshots a month on Chrome only. Chromatic's figures come from secondary sources and from Argos's July 2026 blog, a competitor, which says "Free covers 5,000 snapshots (Chrome only)". The units are not equivalent.
- Playwright's `toHaveScreenshot` threshold defaults to 0.2, and `maxDiffPixels` is unset by default.\[22\]\[23\] Start by stabilising rendering, not by loosening tolerance.\[24\]
- OpenFeature is still CNCF incubating (since 21 November 2023). Its spec v0.9.0 (29 July 2026) contains breaking changes.\[25\]\[26\]
- Self-hostable flag servers: GO Feature Flag v1.60.0 (MIT, no paid edition), flagd v0.20.0 (24 December 2026, contains a breaking change), Flagsmith v2.301.1 (core BSD-3-Clause; RBAC, SAML/SSO and audit logs closed-source), Unleash v8.4.0 (AGPL-3.0-only from v8; open-source Edge end of life 31 December 2026).\[26\]\[27\]\[28\]\[29\]\[30\]\[31\] These were read mainly from search extracts by a sub-researcher.
- The SEC's Knight Capital order (16 October 2013) confirms that a repurposed flag set off dead "Power Peg" code on one of eight servers. Knight lost over $460 million in about 45 minutes. Uninstalling the new code from the seven good servers "worsened the problem".\[7\] A code rollback that leaves a flag on is not a way back.
- Win32 `MiniDumpWithoutOptionalData` is "not a guarantee that no private information will be present". `MiniDumpFilterModulePaths` exists because module paths can contain user names.\[4\] `MiniDumpFilterTriage` is documented only as "Adds filter triage related data".\[4\]
- .NET's crash-dump default (`DOTNET_DbgMiniDumpType`) is 2, Heap, which holds nearly all memory.\[32\] Type 3, Triage, "removes personal user information, such as paths and passwords".\[5\]
- Core-dump handlers are an attack surface. Qualys's CVE-2025-5054 (Apport) and CVE-2025-4598 (systemd-coredump) let local users read dumps of privileged processes, including /etc/shadow contents (secondary reports).\[33\]\[34\]

## 2. Corrections

| # | What we believed | Status | Correct fact | Source |
|---|---|---|---|---|
| C1 | MessageFormat 2.0 is part of CLDR and ICU as a stable specification | **Wrong for ICU** | The spec is Stable in CLDR (since CLDR 47, March 2025). In ICU, MF2 is not stable: ICU 79 says "Some of the API remains in technology preview". ICU4J's core API was upgraded only to "draft". ICU4C lists MF2 as technology preview.\[2\]\[8\]\[9\]\[10\] | https://blog.unicode.org/2025/03/unicode-cldr-47-release-messageformat-2.html ; https://unicode-org.github.io/icu/download/ ; https://unicode-org.github.io/icu-docs/apidoc/dev/icu4c/ |
| C2 | Chromatic, Percy and Argos each have a free tier counted in snapshots, and all three compare images after rendering in their own browsers or yours | **Partly wrong** | All three have a 5,000-unit free tier, but the units differ. Percy counts screenshots (one per browser × width) even though its UI shows "snapshots". Argos counts screenshots. Chromatic counts billed snapshots, Chrome only on Free. Argos does not render: its own docs page "Visual testing with any test framework" says you "capture screenshots however you like and upload the folder with the Argos CLI" (`npm exec -- argos upload ./screenshots`). Percy's billing is based on screenshots it renders. Chromatic's cloud rendering was not verified on a Chromatic page this run. | https://www.browserstack.com/docs/percy/overview/plans-and-billing ; https://argos-ci.com/blog/visual-testing-pricing ; https://argos-ci.com/docs/quickstart/any-test-framework ; secondary: https://www.usagepricing.com/blueprint/chromatic |
| C3 | OpenFeature is a CNCF incubating project, and flagd, Unleash, Flagsmith and GO Feature Flag can be self-hosted | **True, needs licence caveats** | Incubating since 21 November 2023. All four can be self-hosted. Unleash's source and npm package are AGPL-3.0-only from v8.0.0 (Docker images remain Apache-2.0), and its open-source Edge is deprecated with end of life 31 December 2026. Flagsmith's RBAC, SAML/SSO and some integrations are closed-source and need a licence. GO Feature Flag is MIT with no paid edition.\[6\]\[25\]\[31\]\[35\]\[36\] flagd's licence was not verified this run. | https://presentations.cncf.io/projects/openfeature/ ; https://docs.getunleash.io/support/oss-comparison ; https://docs.flagsmith.com/support/faq/open-source-self-hosted ; https://gofeatureflag.org/product/open_source |
| C4 | Old feature flags are rarely removed, and one trading firm's 2012 loss came from reusing one | **Second half true but incomplete; first half unsourced** | The SEC found that Knight's new code "repurposed a flag" that formerly activated Power Peg. The causes it lists also include: Power Peg code left callable since 2003, a 2005 change never retested, a manual deployment that missed one of eight servers with no second reviewer, 97 ignored "Power Peg disabled" e-mails before the open, and a rollback that spread the fault to all eight servers. Loss: over $460 million.\[7\] No study on how often flags are removed was found. | https://www.sec.gov/litigation/admin/2013/34-70694.pdf |
| C5 | A Windows triage minidump leaves out most memory and can still hold a file path, a user name or an environment variable | **Contested / unverified** | Win32 documents `MiniDumpFilterTriage` only as "Adds filter triage related data".\[4\] It does not say what is kept or dropped. .NET's Triage type is documented as removing "paths and passwords".\[5\] `MiniDumpFilterModulePaths` exists to filter user names from module paths. `MiniDumpWithoutOptionalData` is "not a guarantee" against private data.\[4\] No primary source was found saying a triage dump keeps environment variables. | https://learn.microsoft.com/en-us/windows/win32/api/minidumpapiset/ne-minidumpapiset-minidump_type ; https://github.com/dotnet/docs/blob/main/docs/core/diagnostics/collect-dumps-crash.md |
| C6 | GNOME and KDE both ask for user-facing release notes in AppStream metadata, apart from a developer's changelog | **Confirmed for AppStream and Flathub; GNOME- and KDE-specific pages not read** | The AppStream spec (freedesktop.org, used by GNOME Software and KDE Discover) asks for release notes "understandable by non-technical users". Flathub requires a `<releases>` tag. AppStream also provides `appstreamcli news-to-metainfo` so a NEWS file can feed the releases block, which means the user-facing notes need not be a second hand-maintained file.\[18\]\[19\]\[20\]\[37\] | https://www.freedesktop.org/software/appstream/docs/chap-Quickstart.html ; https://www.freedesktop.org/software/appstream/docs/sect-Quickstart-Releases.html ; https://docs.flathub.org/docs/for-app-authors/metainfo-guidelines |
| C7 | Most false alarms in screenshot tests come from fonts, animation and antialiasing, so one pinned container fixes more than a tolerance does | **Not confirmed by a primary measurement** | No published measurement of false-alarm causes was found this run. Playwright's documented defaults (threshold 0.2, `maxDiffPixels` unset) and its animation handling are consistent with the advice.\[22\]\[23\]\[38\] Treat it as practice, not as a measured fact. | https://playwright.dev/docs/test-snapshots |

## 3. Facts table

One verbatim phrase per source. Rows that reuse a source paraphrase it and point to the row holding its quote. "Read" dates are 25 December 2026.

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | AppStream release notes audience | Brief, for non-technical users\[19\] | https://www.freedesktop.org/software/appstream/docs/chap-Quickstart.html | "understandable by non-technical users" | read 2026-12-25 |
| 2 | appstreamcli converts NEWS ↔ metainfo releases | `news-to-metainfo`; generated entries replace existing ones\[20\] | https://www.freedesktop.org/software/appstream/docs/sect-Quickstart-Releases.html | "To avoid maintaining the same information twice" | read 2026-12-25 |
| 3 | Flathub requires releases | `<releases>` mandatory; dates not in future; versions ordered\[18\] | https://docs.flathub.org/docs/for-app-authors/metainfo-guidelines | "Applications must supply a releases tag in their MetaInfo to pass validation." | read 2026-12-25 |
| 4 | Microsoft Store "What's new" limit | 1,500 characters; leave blank on first submission; formerly "Release notes" | https://learn.microsoft.com/en-us/windows/apps/publish/publish-your-app/pwa/add-and-edit-store-listing-info | "This field has a 1500 character limit." | read 2026-12-25\[21\] |
| 5 | Same limit for MSI/EXE apps | "What's new in this version" optional, 1,500 characters | https://learn.microsoft.com/en-us/windows/apps/publish/publish-your-app/msi/create-app-submission | "Character limit: 1,500" | read 2026-12-25\[39\] |
| 6 | Google Play release-notes limit (Play Console Help, "Prepare and roll out a release") | 500 Unicode characters per language; no promotion or calls to action | https://support.google.com/googleplay/android-developer/answer/9859348 | "up to 500 Unicode characters per language" | via enricher, read 2026-12-25 |
| 7 | Apple "What's New in this Version" limit (App Store Connect Help, "Platform version information") | 4,000 characters; not available for first version | https://developer.apple.com/help/app-store-connect/reference/platform-version-information/ | "Limited to 4000 characters." | search extract via enricher, read 2026-12-25 |
| 8 | MF2 status in CLDR | Stable since CLDR 47 / ICU 77 (13 March 2025)\[8\] | https://blog.unicode.org/2025/03/unicode-cldr-47-release-messageformat-2.html | "advanced from Final Candidate to Stable" | 2025-03-13 |
| 9 | MF2 normative home | Part of UTS #35 (LDML)\[1\] | https://github.com/unicode-org/message-format-wg | "a stable part of CLDR" | read 2026-12-25 |
| 10 | ICU current stable | ICU 79.1, released 2026-10-22, Unicode 18, CLDR 49\[10\]\[40\] | https://unicode-org.github.io/icu/download/ | "Some of the API remains in technology preview." | 2026-10-22 |
| 11 | ICU4C MF2 API status | Technology preview, no C API\[9\] | https://unicode-org.github.io/icu-docs/apidoc/dev/icu4c/ | "Message Formatting 2 (technology preview)" | read 2026-12-25 |
| 12 | ICU 80 breaking change | Java serialization cross-version guarantees phased out\[11\] | http://blog.unicode.org/2026/10/icu-79-released.html | "phase out cross-version Java serialization compatibility guarantees" | 2026-10-27 |
| 13 | GNU gettext current stable | 1.0 | https://lists.gnu.org/archive/html/info-gnu/2026-01/msg00007.html | "It is now available in version 1.0." | 2026-01-29\[12\] |
| 14 | PO format change after 2027-01-01 | Workflow flags and custom sticky flags; `#=` flag line already effective | https://www.gnu.org/software/gettext/manual/gettext.pdf | "after 2027-01-01, entries in PO files support additional workflow flags" | manual edition 2026-01-27\[13\] |
| 15 | i18next current | 27.2.17, MIT, since 2011 | https://www.i18next.com/ | "Latest release: i18next 27.2.17 on 2026-12-25." | read 2026-12-25\[14\] |
| 16 | i18next on npm when read | 27.2.16 | https://www.npmjs.com/package/i18next | "Latest version: 27.2.16" | read 2026-12-25\[15\] |
| 17 | Qt supported versions | 6.12 (6.12.1, to 2031-09-30); 6.11 (6.11.3, to 2027-03-17); 6.8 LTS (to 2029-10-08) | https://doc.qt.io/qt-6/qt-releases.html | "Since Qt 6.8 LTS, every fourth minor Qt version gets additional LTS releases." | read 2026-12-25\[17\] |
| 18 | Playwright tolerance defaults | threshold 0.2 (YIQ, 0–1); `maxDiffPixels` unset\[23\] | https://playwright.dev/docs/test-snapshots | "between 0 (strict) and 1 (lax). Defaults to 0.2." | read 2026-12-25\[22\]\[41\] |
| 19 | Percy free plan | 5,000 screenshots/month, unlimited users and projects; 2 pages × 2 browsers × 3 widths = 12 screenshots | https://www.browserstack.com/docs/percy/overview/plans-and-billing | "The free plan includes 5,000 free monthly screenshots" | read 2026-12-25\[42\] |
| 20 | Argos free plan (vendor blog) | Hobby: 5,000 screenshots/month; Pro from $100/month with 35,000\[43\] | https://argos-ci.com/blog/visual-testing-pricing | "Argos's free Hobby tier includes 5,000 screenshots per month" | July 2026 |
| 21 | Chromatic free plan (secondary) | 5,000 billed snapshots/month, Chrome only; testing pauses at cap; Starter $179\[44\]\[45\] | https://www.usagepricing.com/blueprint/chromatic | "The Free plan costs $0 a month and includes 5,000 billed snapshots" | capture 2026-11-07 |
| 22 | Lost Pixel licence | MIT (npm)\[46\] | https://www.npmjs.com/package/lost-pixel/v/3.4.0 | "License MIT" | read 2026-12-25 |
| 23 | Lost Pixel status (secondary) | Team joining Figma; repository reported archived\[47\]\[48\] | https://cossmology.com/organizations/lost-pixel | "The Lost Pixel Team Is Joining Figma" | read 2026-12-25 |
| 24 | OpenFeature CNCF status | Incubating since 2023-11-21\[25\] | https://presentations.cncf.io/projects/openfeature/ | "moved to the Incubating maturity level on November 21, 2023" | read 2026-12-25 |
| 25 | OpenFeature spec | v0.9.0, 29 July 2026, breaking changes\[26\]\[49\] | https://openfeature.dev/blog/openfeature-mid-2026-update/ | "first spec release since v0.8.0 in March 2024" | 2026 (sub-researcher) |
| 26 | Unleash licence | AGPL-3.0 from v8.0.0; Docker images Apache-2.0\[6\] | https://docs.getunleash.io/support/oss-comparison | "AGPLv3 from v8.0.0 onwards, Apache 2.0 in earlier versions" | read 2026-12-25 (sub-researcher) |
| 27 | Unleash OSS Edge | Deprecated; end of life 2026-12-31\[31\] | https://docs.getunleash.io/support/availability | "Deprecated in favor of the Enterprise edition" | read 2026-12-25 (sub-researcher) |
| 28 | Flagsmith licence | Core BSD-3-Clause; RBAC, SAML/SSO, some DB integrations licensed\[35\] | https://docs.flagsmith.com/support/faq/open-source-self-hosted | "the majority of the code is BSD 3-Clause" | read 2026-12-25 (sub-researcher) |
| 29 | GO Feature Flag licence | MIT; no paid edition\[36\] | https://gofeatureflag.org/product/open_source | "100% open source under the MIT license" | read 2026-12-25 (sub-researcher) |
| 30 | Knight Capital flag | Repurposed flag set off Power Peg on the 8th server\[7\] | https://www.sec.gov/litigation/admin/2013/34-70694.pdf | "repurposed a flag that was formerly used to activate the Power Peg code" | 2013-10-16 |
| 31 | Knight Capital scale | 212 parent orders → 4 million executions, 397 million shares, ~45 minutes, loss >$460 million\[7\] | same as row 30 | (paraphrase; quote in row 30) | 2013-10-16 |
| 32 | Knight rollback | Removing new code from 7 good servers spread the fault\[7\] | same as row 30 | (paraphrase; quote in row 30) | 2013-10-16 |
| 33 | Win32 minidump privacy | WithoutOptionalData reduces but does not guarantee removal of private data; FilterModulePaths filters user names; FilterTriage "Adds filter triage related data" | https://learn.microsoft.com/en-us/windows/win32/api/minidumpapiset/ne-minidumpapiset-minidump_type | "not a guarantee that no private information will be present" | page updated 2026-08-21\[4\] |
| 34 | .NET dump types | 1 Mini, 2 Heap, 3 Triage, 4 Full | https://github.com/dotnet/docs/blob/main/docs/core/diagnostics/collect-dumps-crash.md | "removes personal user information, such as paths and passwords" | read 2026-12-25\[5\] |
| 35 | .NET crash-dump default | `DOTNET_DbgMiniDumpType` default 2 (Heap) | https://learn.microsoft.com/en-us/dotnet/core/diagnostics/collect-dumps-crash | "Type of dump to be collected." | read 2026-12-25\[32\] |
| 36 | dotnet-dump Triage | Mini contents with PII removed | https://learn.microsoft.com/en-us/dotnet/core/diagnostics/dotnet-dump | "all stacks, and PII removed" | read 2026-12-25\[50\] |
| 37 | createdump default | "minidump" holding most memory and managed state | https://github.com/dotnet/runtime/blob/main/docs/design/coreclr/botr/xplat-minidump-generation.md | "contains the majority of the memory and managed state needed" | read 2026-12-25\[51\] |
| 38 | Linux dump-handler CVEs (secondary) | CVE-2025-5054 (Apport), CVE-2025-4598 (systemd-coredump) | https://www.bankinfosecurity.com/linux-crash-dump-flaws-expose-passwords-encryption-keys-a-28560 | "two race-condition vulnerabilities tracked as CVE-2025-5054 and CVE-2025-4598" | 2025\[33\] |
| 39 | AppStream current version (secondary) | 1.2.3, 10 November 2026\[52\] | https://en.wikipedia.org/wiki/AppStream | "1.2.3 / 10 November 2026" | read 2026-12-25 |

## 4. Findings

### 4.1 Release notes people read

**Linux (AppStream, used by GNOME Software, KDE Discover and Flathub).** The freedesktop.org AppStream quickstart says it is "very useful" to attach short notes to each `<release>` through `<description>`. It says those notes should say briefly what is new, in a way non-technical users can understand (row 1).\[19\] Flathub makes `<releases>` mandatory for validation. Flathub shows a detailed release-note link when the `<url>` tag is used, rejects future-dated releases and requires correct version order (row 3).\[18\] AppStream's own section on maintaining release information admits the cost of keeping XML "in addition to the release notes a project usually keeps". It offers `appstreamcli news-to-metainfo` and the reverse direction, reading a YAML or plain-text NEWS file. Generated entries *replace* the releases already in the metainfo file; they are not added to them (row 2).\[20\] Practical rule for the module: keep one user-facing NEWS file, generate `<releases>` from it in CI, and keep the developer CHANGELOG separate. GNOME's and KDE's own developer pages on release notes were **not read** this run.

**Microsoft Store.** "What's new in this version" is optional, plain text, up to 1,500 characters. It should be left blank on a first submission and was formerly called "Release notes" (rows 4–5).\[21\]\[39\] The Xbox game-publishing guide gives the same instruction: describe changes since the previous release.\[53\]

**Google Play and Apple App Store.** Google's Play Console Help page "Prepare and roll out a release" says "You can enter release notes using up to 500 Unicode characters per language". It also says "Do not use release notes for promotional purposes or to solicit user actions." Apple's App Store Connect Help page "Platform version information" says of What's New in this Version: "Limited to 4000 characters." It recommends detailed information, and the field is not available for a first version. The Apple text was seen in a search extract; the page fetch was cut off before that line (rows 6–7). Apple's App Review guidance on describing changes: **not found**.

**GOV.UK.** **Not found** this run.

**What's-new notices inside a program, and who reads them.** No published measurement of readership of in-app what's-new notices or release notes was found. Write "not found" in the module rather than citing vendor blog claims.

**Writing to the person whose report was fixed.** No primary guidance was found this run. The practice the repository already uses (issue forms, triage) can be extended by closing the loop on the issue itself. That is a recommendation, not a sourced fact.

### 4.2 Words kept out of code

| System | Current version (date) | Licence | Plurals | Missing translation | Changed source string | Sourcing this run |
|---|---|---|---|---|---|---|
| GNU gettext | 1.0 (announced 2026-01-29)\[12\] | not verified this run | not verified this run | not verified this run | not verified this run | Version and PO-format change verified (rows 13–14) |
| i18next | 27.2.17 (2026-12-25) | MIT (i18next.com)\[14\] | not verified this run | not verified this run | not verified this run | Version verified (rows 15–16) |
| Qt `tr()` / `.ts` | Qt 6.12.1 is the latest release; 6.11 support ends 2027-03-17\[17\] | not verified this run | not verified this run | not verified this run | not verified this run | Support dates verified (row 17) |
| MessageFormat 2.0 | Spec in CLDR 49 / LDML; ICU 79.1 (2026-10-22)\[10\]\[54\] | not verified this run | Selectors (spec) | Fallback defined in spec (secondary) | — | Status verified (rows 8–12) |
| .resx | not found | not found | not found | not found | not found | Not covered |
| Fluent | not found | not found | not found | not found | not found | Not covered |

Key points:
- **MF2:** the spec is stable in CLDR, while ICU implementations are draft or technology preview (rows 8–11).\[2\] The CLDR 49 Part 9 specification is reported as dated 21 October 2026 (secondary: edukatesg.com).\[54\] ICU 77 was the only release to carry CLDR 47, and a PHP implementer notes no Linux distribution packages ICU 77 (secondary: github.com/merakiframework/messageformat).\[55\]\[56\]
- **gettext 1.0:** new `po-fetch`, plus `msgpre` and `spit` for pre-translation through a locally installed LLM (secondary: Phoronix).\[57\] PO files in `po/` are no longer regularly updated against the POT file (primary announcement, row 13).\[58\] The PO format gains workflow flags after 2027-01-01 (row 14).\[13\]
- **Lint rules that catch a string written in code:** **not found** this run (for example eslint-plugin-i18next, Roslyn analyzers, Qt `lupdate` warnings). Not covered.

### 4.3 Screenshot tests

| Tool | Method | Noise handling | Price (free tier) | Licence | Baseline approval | Sourcing |
|---|---|---|---|---|---|---|
| Playwright `toHaveScreenshot` | Captures in your browser and compares to a stored PNG; pixelmatch-based (secondary)\[59\] | `threshold` (default 0.2), `maxDiffPixels`, `maxDiffPixelRatio`, `mask`, `animations`, `stylePath`\[23\]\[38\]\[60\] | Free | not verified this run | `--update-snapshots`, committed to git\[59\] | row 18 |
| Percy | Renders snapshots in its own browsers and widths | Not read | 5,000 screenshots/month | Proprietary service\[61\] | Web review UI | row 19 |
| Chromatic | Storybook-first cloud service; Chrome only on Free (secondary)\[3\] | Not read | 5,000 billed snapshots/month; pauses at cap (secondary)\[62\] | Proprietary service | Web review UI | row 21 |
| Argos | Compares screenshots you capture with any tool and upload with the Argos CLI (Argos docs, "Visual testing with any test framework") | Flaky detection listed on Hobby (secondary) | 5,000 screenshots/month; Pro $100 with 35,000 | Service; open-source core (secondary) | PR review UI | row 20 |
| Lost Pixel | Storybook/Ladle/page screenshots; GitHub Action\[63\]\[64\] | Masks, thresholds, retries (secondary)\[47\] | OSS free; platform free for OSS\[46\]\[65\] | MIT | Platform UI or files | rows 22–23 |
| BackstopJS, odiff, pixelmatch, Qt and Windows desktop | not covered | — | — | — | — | — |

Interpretation for a no-budget team: Playwright's built-in comparison costs nothing and keeps baselines in the repository. The paid services' free tiers are all "5,000", but a Percy page in 2 browsers × 3 widths uses 6 of them, so the tiers are not comparable.\[42\]\[66\] Lost Pixel's long-term maintenance is in doubt: secondary sources say the team is joining Figma and the repository is archived.\[47\]\[48\]\[67\] Do not adopt it for new work until that is confirmed on GitHub. Published team accounts of false-alarm rates: **not found**.

### 4.4 Careful rollout for a few dozen users

**OpenFeature.** CNCF incubating since 21 November 2023 (row 24).\[25\] Spec v0.9.0 (29 July 2026) was its first spec release since March 2024 and contains breaking changes (row 25).\[26\]\[49\]\[68\]

**Self-hostable servers** (versions read from GitHub release-page extracts by a sub-researcher on 25 December 2026; re-check before publishing):

- **flagd:** v0.20.0, 24 December 2026, with a breaking change to null resolve variants and free-form reasons.\[29\] Licence not verified.
- **GO Feature Flag:** v1.60.0, 22 December 2026, MIT. The vendor states there is no open-core and no proprietary edition (row 29).\[27\]\[36\]
- **Flagsmith:** v2.301.1, 24 December 2026. Core BSD-3-Clause; RBAC, SAML/SSO, audit logs and change requests are not open source (row 28).\[30\]\[69\]
- **Unleash:** v8.4.0, 10 December 2026. AGPL-3.0-only from v8.0.0 (row 26).\[6\]\[28\] The open-source Edge is deprecated with end of life 31 December 2026 (row 27).\[31\] Unleash's own "Resource limits" page (docs.getunleash.io/concepts/resource-limits) caps open-source instances at 1 project and 2 environments, against 500 and 50 on Enterprise, and says "The only limits that can't be changed, are projects and environments for Open Source instances." Its "Plans and billing" page also lists 5,000 active feature flags for OSS.

**A flag that is only a setting.** For a few dozen users on known PCs, a value in the existing configuration file, read through an OpenFeature file-based provider, gives rings without a server. Primary guidance specific to this was not found; this is a recommendation.

**Rings, a pilot PC and an automatic way back.** The SEC's Knight order is the best primary evidence of what goes wrong (rows 30–32):
1. Dead code stayed callable for nine years.\[7\]
2. A flag's meaning was changed instead of a new flag being added.\[7\]
3. A manual deployment reached seven of eight servers with no second check.\[7\]
4. 97 automated "Power Peg disabled" e-mails before the open were not treated as alerts.\[7\]
5. Uninstalling the new code while the flag was still being sent spread the fault to every server.\[7\]

Lessons for the module:
- Never reuse a flag name.
- Delete the code a flag guarded when the flag is removed.
- Verify that every machine in a ring runs the expected version before switching the flag on.
- Make "way back" mean turning the flag off, not only rolling back the binary.

How often flags are removed (a study): **not found**.

### 4.5 What a crash dump gives away

**Windows (Win32 `MINIDUMP_TYPE`, page updated 2026-08-21):**
- `MiniDumpNormal` holds only what is needed for stack traces.\[4\]
- `MiniDumpWithDataSegs` adds global variables.\[4\]
- `MiniDumpWithFullMemory` includes all accessible memory.\[4\]
- `MiniDumpWithPrivateReadWriteMemory` scans for read-write pages.\[4\]
- `MiniDumpWithIndirectlyReferencedMemory` adds pages referenced from the stack.\[4\]
- `MiniDumpWithTokenInformation` exists as a flag; its description was not read.
- `MiniDumpFilterMemory` strips stack memory to pointer values.\[4\]
- `MiniDumpFilterModulePaths` filters module paths "for information such as user names or important directories".\[4\]
- `MiniDumpWithoutOptionalData` reduces private data but is "not a guarantee" (row 33).\[4\]
- `MiniDumpFilterTriage` is documented only as "Adds filter triage related data".\[4\]

So the claim that a triage dump "can still hold a file path, a user name or an environment variable" cannot be confirmed from Microsoft's Win32 page (correction C5).

**.NET (createdump, dotnet-dump):**
- Mini: modules, threads, exception, stacks.\[50\]
- Heap: all memory except mapped images. This is the crash default, value 2.\[5\]\[32\]
- Triage: Mini with personal information "such as paths and passwords" removed.\[5\]
- Full: everything including module images.\[50\]
- Single-file and Native AOT apps support only Full dumps.\[5\]
- In .NET 11, `DOTNET_DbgCreateDumpToolPath` lets NativeAOT apps bring their own createdump.\[32\]

(Rows 34–37.)

**Linux core dumps.** core(5) was **not read** this run. Qualys disclosed CVE-2025-5054 (Apport, Ubuntu 16.04–24.04) and CVE-2025-4598 (systemd-coredump, RHEL 9/10, Fedora 40/41). These race conditions let a local user obtain dumps of SUID processes such as `unix_chkpwd`, exposing /etc/shadow contents.\[34\] The reported mitigation is disabling core dumps for SUID programs (secondary, row 38).\[33\]

**Published findings of secrets in dumps.** The CVEs above are the strongest found. A peer-reviewed measurement study: **not found**.

**Tools that strip dumps.** **Not found**. The only item found was a US patent describing redaction (secondary relevance; not a tool).\[70\] For .NET, the practical stripping tool is to collect Triage in the first place.\[71\]

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| appstreamcli (AppStream) | Validate metainfo; NEWS → releases | 1.2.3 (secondary)\[52\] | 2026-11-10 (secondary)\[52\] | `appstreamcli news-to-metainfo ./NEWS.yml ./app.metainfo.xml -`\[20\] | not verified | rows 2, 39 |
| GNU gettext | Extract and translate strings | 1.0 | 2026-01-28/29 | `https://ftp.gnu.org/gnu/gettext/gettext-1.0.tar.xz` \[12\]\[72\] | not verified this run | row 13 |
| i18next | JS i18n | 27.2.17 | 2026-12-25 | `npm i i18next` | MIT\[14\]\[15\] | rows 15–16 |
| ICU | Unicode, CLDR, MF2 (preview) | 79.1 | 2026-10-22 | Maven `com.ibm.icu:icu4j:79.1`\[11\] | not verified this run | row 10 |
| Qt | GUI, `tr()`/`.ts` | 6.12.1 | not found | Qt installer | not verified this run | row 17 |
| Playwright Test | Screenshot comparison | not found | not found | `npx playwright test --update-snapshots`\[59\] | not verified this run | row 18 |
| Lost Pixel | Visual regression | 3.4.0 or later (npm; latest not confirmed)\[46\] | not found | `npm i lost-pixel` | MIT | row 22 |
| flagd | OpenFeature flag daemon | v0.20.0 | 2026-12-24 | not verified | not verified | sub-researcher |
| GO Feature Flag | Flag server | v1.60.0 | 2026-12-22\[27\] | not verified | MIT | row 29 |
| Flagsmith | Flag server | v2.301.1 | 2026-12-24 | not verified | BSD-3-Clause core | row 28 |
| Unleash | Flag server | v8.4.0 | 2026-12-10\[28\] | not verified | AGPL-3.0-only (v8+) | row 26 |
| createdump / dotnet-dump | .NET dumps | ships with runtime | — | `dotnet-dump collect -p <PID> --type Triage`\[50\] | not verified this run | rows 34–37 |

## 6. Changing in the next 12 months

- **31 December 2026:** Unleash open-source Edge end of life (row 27).\[31\]
- **After 1 January 2027:** gettext PO files may carry additional workflow flags and custom sticky flags (row 14).\[13\]
- **17 March 2027:** Qt 6.11 standard support ends (row 17). Qt 6.10 has already ended.\[17\]
- **ICU 80 (date not found):** start of phase-out of cross-version Java serialization guarantees in ICU4J (row 12).\[11\]
- **flagd v0.20.0 and OpenFeature spec v0.9.0:** both contain breaking changes.\[29\]\[68\] Check provider and SDK compatibility before upgrading.
- **MF2 in ICU:** may move from draft or technology preview to stable in a coming release. No date has been announced (not found).

## 7. Common mistakes, including those AI coding assistants make

1. **Calling MessageFormat 2.0 a stable ICU API.** Only the CLDR specification is stable; ICU 79 still has technology-preview parts (rows 8–11).\[1\]\[11\]
2. **Comparing screenshot-service free tiers as equal "5,000 snapshots".** Percy bills per browser × width screenshot,\[42\] Chromatic Free is Chrome-only and pauses at the cap, and Argos does not render at all (rows 19–21; C2).\[3\]\[45\]
3. **Raising Playwright `threshold` to silence flaky diffs.** Threshold applies per pixel everywhere. Stabilise fonts and animation first; `maxDiffPixels` is unset by default (row 18).\[22\]\[23\]\[38\]\[60\]
4. **Describing Unleash as "Apache-2.0 open source".** From v8.0.0 the source is AGPL-3.0-only (row 26).\[6\]
5. **Reusing an old flag for new behaviour, or rolling back code while the flag stays on.** These are the two errors at the centre of the Knight order (rows 30–32).\[7\]
6. **Collecting .NET crash dumps with the default.** The default is Heap, not Triage (rows 35, 37).\[32\]
7. **Assuming a Win32 "triage" or "without optional data" dump is free of personal data.** Microsoft says it is not a guarantee (row 33).\[4\]
8. **Hand-maintaining AppStream `<releases>` and NEWS separately.** appstreamcli can generate one from the other, and the generated entries replace the existing ones (row 2).\[20\]

## 8. Sources and licenses

General rule used here: a short quotation with attribution (title, URL, date) is treated as permissible quotation. Paraphrase is always allowed with attribution. Code adaptation is marked "yes" only where the licence was seen this run.

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| SEC order 34-70694 | US federal government work, public domain | Yes | Yes | n/a | "U.S. SEC, Release No. 70694, 16 Oct 2013" |
| freedesktop.org AppStream docs | not checked this run | Short, attributed | Yes | Only after checking | Title + URL + date |
| Flathub docs | not checked this run | Short, attributed | Yes | Only after checking | Title + URL |
| Microsoft Learn (Win32, Store, .NET) | not checked this run | Short, attributed | Yes | Only after checking repository licence | "Microsoft Learn", URL, date |
| dotnet/docs and dotnet/runtime on GitHub | not checked this run | Short, attributed | Yes | Only after checking | Repo + path + commit or date |
| Unicode blog, ICU site and API docs | not checked this run | Short, attributed | Yes | Only after checking | "Unicode, Inc.", URL, date |
| message-format-wg (GitHub) | not checked this run | Short, attributed | Yes | Only after checking | Repo URL |
| GNU announcement and gettext manual | not checked this run | Short, attributed | Yes | Only after checking | "GNU gettext manual, ed. 1.0" |
| i18next.com / npm | Package MIT (stated on i18next.com) | Short, attributed | Yes | Yes for MIT code, keep notice | MIT notice |
| doc.qt.io | not checked this run | Short, attributed | Yes | Only after checking | "Qt documentation", URL |
| playwright.dev | not checked this run | Short, attributed | Yes | Only after checking | URL |
| BrowserStack Percy docs | Proprietary terms, not checked | Short, attributed | Yes | No | URL, date |
| Argos blog | not checked | Short, attributed | Yes | No | URL, date |
| npm lost-pixel | Package MIT | Short | Yes | Yes for MIT code, keep notice | MIT notice |
| CNCF pages | not checked | Short | Yes | n/a | URL |
| Unleash, Flagsmith, GO Feature Flag, OpenFeature docs | not checked (product licences as stated in rows 26–29) | Short | Yes | Per product licence | URL |
| Secondary: storelift, releasepad, usagepricing, dev.to, cossmology, bankinfosecurity, Wikipedia, Phoronix, edukatesg | various / not checked | Short, labelled "secondary" | Yes | No | Label "secondary" + URL |

## 9. Not found, contested, not covered

**Not found:**
- Readership measurement for release notes or in-app what's-new notices.
- GOV.UK guidance.
- Apple's App Store Connect Help page "Platform version information" was seen only in a search extract ("Limited to 4000 characters."); Google's Play Console Help limit ("up to 500 Unicode characters per language") was supplied by the enricher, not opened by this run.
- GNOME- and KDE-specific release-note pages.
- Guidance on writing to the reporter whose issue was fixed.
- A study of flag removal rates.
- A primary measurement of screenshot false-alarm causes.
- Lint rules for hard-coded strings.
- Fluent and .resx versions and behaviour.
- gettext, Qt, ICU and Playwright licences (not re-read this run).
- Playwright's current version.
- flagd's licence.
- Tools that strip secrets from dumps.
- A peer-reviewed study of secrets in dumps.
- Whether a Win32 triage dump keeps environment variables.

**Contested:**
- What a Windows "triage" dump contains. Win32 does not document it; .NET says its Triage removes paths and passwords.\[4\]\[5\]
- The current i18next version: 27.2.17 (i18next.com) against 27.2.16 (npm when read).\[14\]\[15\] The difference is probably a timing gap.
- Lost Pixel's maintenance status. Secondary sources say archived and joining Figma; the npm page shows active MIT packages but old publish dates.\[46\]\[47\]\[48\]

**Not covered (Standard questions, not reached):**
- 6 Updating a desktop program people have open.
- 7 Telling people about an outage or a known fault.
- 8 Reports from people who don't write bug reports.

**Not covered (Priority sub-items):**
- BackstopJS, odiff and pixelmatch versions.
- Qt and Windows desktop screenshot testing.
- Linux core(5) contents from the man page.

## Sources

1. [GitHub - unicode-org/message-format-wg: Developing a standard for localizable message strings · GitHub](https://github.com/unicode-org/message-format-wg)
2. [Releases · unicode-org/icu · GitHub](https://github.com/unicode-org/icu/releases)
3. [Argos CI vs Chromatic vs Cypress Cloud (December 2026): Free Visual Regression & Frontend Testing Tiers Compared - DEV Community](https://dev.to/kiyoru365/argos-ci-vs-chromatic-vs-cypress-cloud-december-2026-free-visual-regression-frontend-testing-15ee)
4. [MINIDUMP\_TYPE (minidumpapiset.h) - Win32 apps](https://learn.microsoft.com/en-us/windows/win32/api/minidumpapiset/ne-minidumpapiset-minidump_type)
5. [docs/docs/core/diagnostics/collect-dumps-crash.md at main · dotnet/docs · GitHub](https://github.com/dotnet/docs/blob/main/docs/core/diagnostics/collect-dumps-crash.md)
6. [Unleash OSS and Unleash Enterprise comparison](https://docs.getunleash.io/support/oss-comparison)
7. <https://sec.gov/litigation/admin/2013/34-70694.pdf>
8. [The Unicode Blog](http://blog.unicode.org/2025/03/unicode-cldr-47-release-messageformat-2.html)
9. [ICU4C 79: ICU4C 79](https://unicode-org.github.io/icu-docs/apidoc/dev/icu4c/)
10. [ICU 79](https://unicode-org.github.io/icu/download/79.html)
11. [The Unicode Blog: ICU 79 Released](http://blog.unicode.org/2026/10/icu-79-released.html)
12. [gettext-1.0 released \[stable\]](https://lists.gnu.org/archive/html/info-gnu/2026-01/msg00007.html)
13. [GNU gettext tools, version 1.0 Native Language Support Library and Tools](https://www.gnu.org/software/gettext/manual/gettext.pdf)
14. [i18next: your site or app in more languages](https://www.i18next.com/)
15. [i18next - npm](https://www.npmjs.com/package/i18next)
16. [i18next: JavaScript Localization Library, Versions (2026) — Zaira Labs](https://zairalabs.ai/guide/libraries/i18next/)
17. [Qt Releases | Qt 6.12](https://doc.qt.io/qt-6/qt-releases.html)
18. [MetaInfo guidelines](https://docs.flathub.org/docs/for-app-authors/metainfo-guidelines)
19. [Metadata Quickstart](https://www.freedesktop.org/software/appstream/docs/chap-Quickstart.html)
20. [Maintaining release information](https://www.freedesktop.org/software/appstream/docs/sect-Quickstart-Releases.html)
21. [Add and edit Store listing info for PWA - Windows apps](https://learn.microsoft.com/en-us/windows/apps/publish/publish-your-app/pwa/add-and-edit-store-listing-info)
22. [Screenshot Options - Dev Guides](https://camoa.github.io/dev-guides/testing/visual-regression/playwright/pw-vr-screenshot-options/)
23. [Visual comparisons](https://playwright.dev/docs/test-snapshots)
24. [How to Compare Screenshots in Playwright for Visual Regression Testing](https://www.cloudspress.com/how-to-compare-screenshots-for-automated-visual-testing/)
25. [OpenFeature](https://presentations.cncf.io/projects/openfeature/)
26. [OpenFeature Ports Your Code, Not Your Flag Data](https://stribog.com/blog/openfeature-flagsmith-unleash-self-hosted-feature-flags-runtime-control)
27. [Release v1.60.0 · thomaspoignant/go-feature-flag · GitHub](https://github.com/thomaspoignant/go-feature-flag/releases/tag/v1.60.0)
28. [Releases · Unleash/unleash · GitHub](https://github.com/Unleash/unleash/releases)
29. [Release flagd: v0.20.0 · open-feature/flagd · GitHub](https://github.com/open-feature/flagd/releases/tag/flagd/v0.20.0)
30. [Release v2.301.1 · Flagsmith/flagsmith · GitHub](https://github.com/Flagsmith/flagsmith/releases/tag/v2.301.1)
31. [Feature availability and versioning](https://docs.getunleash.io/support/availability)
32. [Collect Dumps on Crash - .NET](https://learn.microsoft.com/en-us/dotnet/core/diagnostics/collect-dumps-crash)
33. [Linux Crash Dump Flaws Expose Passwords, Encryption Keys](https://www.bankinfosecurity.com/linux-crash-dump-flaws-expose-passwords-encryption-keys-a-28560)
34. [Critical Linux Core Dump Vulnerabilities Expose Password Hashes - CinchOps, Inc.](https://cinchops.com/critical-linux-core-dumplinux-core-dump-expose-password-hashes-vulnerabilities-expose-password-hashes/)
35. [Open Source & Self-Hosted - FAQ](https://docs.flagsmith.com/support/faq/open-source-self-hosted)
36. [Open source](https://gofeatureflag.org/product/open_source)
37. [AppStream/Guidelines - Debian Wiki](https://wiki.debian.org/AppStream/Guidelines)
38. [Screenshots and Visual Testing in Playwright](https://hyperping.com/learn/playwright/playwright-screenshots-visual-testing)
39. [Create an app submission for your MSI/EXE app - Windows apps](https://learn.microsoft.com/en-us/windows/apps/publish/publish-your-app/msi/create-app-submission)
40. [Downloading ICU](https://unicode-org.github.io/icu/download/)
41. [Playwright Screenshot Tolerance: threshold, maxDiffPixels and Ratio](https://sekin.in/how-to-set-screenshot-tolerance-in-playwright/)
42. [Plans and billing](https://www.browserstack.com/docs/percy/overview/plans-and-billing)
43. [Visual Testing Pricing in 2026: Percy vs Chromatic vs Argos - Argos CI](https://argos-ci.com/blog/visual-testing-pricing)
44. [Chromatic Pricing](https://www.usagepricing.com/blueprint/chromatic)
45. [Chromatic Pricing 2026: Free, Starter and Pro Costs](https://sekin.in/chromatic-pricing-for-a-small-development-team-2026/)
46. [lost-pixel - npm](https://www.npmjs.com/package/lost-pixel/v/3.4.0)
47. [Lost Pixel - Pakrosoft](https://www.pakrosoft.com/open-source/software/lost-pixel/)
48. [Lost Pixel](https://cossmology.com/organizations/lost-pixel)
49. [OpenFeature Mid-2026 Update: Platform-Native Feature Flags, a New TC Member, and Spec v0.9.0](https://openfeature.dev/blog/openfeature-mid-2026-update/)
50. [dotnet-dump diagnostic tool - .NET CLI - .NET](https://learn.microsoft.com/en-us/dotnet/core/diagnostics/dotnet-dump)
51. [runtime/docs/design/coreclr/botr/xplat-minidump-generation.md at main · dotnet/runtime · GitHub](https://github.com/dotnet/runtime/blob/main/docs/design/coreclr/botr/xplat-minidump-generation.md)
52. [AppStream](https://en.wikipedia.org/wiki/AppStream)
53. [Configure Store listings for a game - Game Publishing Guide](https://learn.microsoft.com/en-us/gaming/game-publishing/tutorial-xbox-managed/how-to-create-a-store-listing)
54. [Master Art of Translation](https://edukatesg.com/2026/11/03/master-art-of-translation-unicode-messageformat-2-localization-variables-plurals-selectors-markup-runtime-qa/)
55. [No distribution packages ICU 77, the release MessageFormat 2 became Stable in · Issue #3 · merakiframework/messageformat · GitHub](https://github.com/merakiframework/messageformat/issues/3)
56. [GitHub - merakiframework/messageformat: Unicode MessageFormat 2 for PHP: the syntax, data model, pattern selection and default function registry, validated against the Unicode working group's own conformance suite. · GitHub](https://github.com/merakiframework/messageformat)
57. [GNU gettext Reaches Version 1.0 After 30+ Years In Development - Adds LLM Features - Phoronix](https://www.phoronix.com/news/GNU-gettext-1.0)
58. [gettext-1.0 released \[stable\]](http://www.mail-archive.com/info-gnu@gnu.org/msg03488.html)
59. [Playwright Visual Regression Testing: Setup, Thresholds, CI](https://www.testmuai.com/learning-hub/playwright-visual-regression-testing/)
60. [Playwright Visual Comparison & Screenshot Testing Guide (2026)](https://qaskills.sh/blog/playwright-visual-comparison-snapshots-guide)
61. [Visual testing and review platform](https://www.browserstack.com/percy)
62. [Chromatic Free Plan Limits: 5,000 Snapshots per Month](https://www.cloudspress.com/chromatic-free-plan-limits-for-indian-software-teams-2026/)
63. [lost-pixel - npm](https://www.npmjs.com/package/lost-pixel/v/2.24.1)
64. [Lost Pixel: Features, Pricing & Alternatives — aicoolies](https://aicoolies.com/tools/lost-pixel)
65. [Lost Pixel - holistic Visual Regression Testing cloud](https://www.lost-pixel.com/)
66. [Is Percy Worth It for a Small Team? Cost and Fit](https://www.cloudspress.com/is-percy-worth-it-for-a-small-development-team/)
67. [Lost Pixel: Open-source visual regression testing for…](https://kipfound.com/p/lost-pixel/)
68. [Release v0.9.0 · open-feature/spec · GitHub](https://github.com/open-feature/spec/releases/tag/v0.9.0)
69. [Flagsmith: Open Source Feature Flags and Remote Config Without the LaunchDarkly Bill](https://devopspack.com/flagsmith-open-source-feature-flags-remote-config/)
70. [Redacting core dumps by identifying modifiable parameters](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10671758)
71. [Analyzing a .NET crash dump with an AI agent - Meziantou's blog](https://www.meziantou.net/analyzing-a-dotnet-crash-dump-with-an-ai-agent.htm)
72. [Gettext](https://en.wikipedia.org/wiki/Gettext)
