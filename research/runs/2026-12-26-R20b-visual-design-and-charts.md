# Verification: R20b visual design and charts follow-up (2026-12-26)

The owner ran the prompt on claude.ai and attached the report on 2026-12-26. The claims that reached
`dark-mode`, `type-and-fonts`, `choosing-charts`, `readable-charts-and-dashboards` or
`data-visualization` were checked at their sources the same day, and each has a fact row in its
module. The report below is unedited.

| Claim | Status | Checked against (2026-12-26) |
|---|---|---|
| Material, Apple and Fluent each recommend dark gray | contradicted: Apple's base is drawn on black, Fluent's lowest background is `#000000`, Material 2 said `#121212`, Material 3 uses `#141218` | Apple HIG; Fluent `darkColor.ts`; Material 2 dark theme (by hand); Material Components `tokens.xml` |
| Material 3 surfaces (the report couldn't read them) | verified, now sourced | m3.material.io in a browser, `tokens.xml`, `Dark.md` |
| Fluent, GNOME and KDE dark values (not found by the report) | verified, now sourced | Fluent tokens; libadwaita CSS variables and GNOME HIG; `BreezeDark.colors` and KDE HIG |
| Saturated colors vibrate on dark surfaces | verified as Material 2's advice; no study cited there | Material 2, by hand |
| Dark on light reads better (Piepenbrock) | verified | PubMed 23654206, 25141597 |
| Repeats come only from the same laboratory | contradicted: Dobres and others 2016 and 2017 | PubMed 26727912, 28166901 |
| Some low-vision readers read better light on dark | verified, five of 19 in 1989 | PubMed 2788957 |
| Less eye strain isn't proved | verified: a 2025 trial found no significant difference in fatigue, though dry-eye symptoms differed; a 28-study review favored dark on light | PubMed 40283833, 37744537 (abstracts) |
| WCAG 3 has no contrast algorithm yet; APCA isn't named in it | verified, both drafts | TR draft of 2026-09-10; editor's draft of 2026-12-09 |
| `apca-w3` 0.1.9's release date not found | contradicted: 2022-07-04 | npm registry |
| APCA's license is restricted | verified | `LICENSE.md` |
| Javed 2010: more series, more errors and time | verified; two, four and eight tested, 16 people, no break at four | The paper, by hand |
| Isenberg 2011 tested the two-y-axis chart | contradicted: the tested chart overlaid two x scales on one y axis; its two-y-axis figure is an illustration | HAL abstract and full paper |
| Borkin 2016 supports finding-style titles | verified in part: the abstract says titles should convey the message; title styles weren't compared as a controlled test | PubMed 26390488 and the paper |
| Bullet graph beats a gauge | verified in one 40-person study, no effect size in the abstract | Springer abstract, by hand |
| Clinical dashboards help | verified as limited and mixed | PubMed 35689652 (abstract); 25453274 read, not used |
| OFL: bundling, Reserved Font Names, subsetting | verified; the FAQ adds that a name may stay when the result is functionally equivalent, which it calls hard | OFL 1.1; OFL-FAQ 1.1-update8 |
| Aptos: Office cloud font, separate download, not in Windows 11's list | verified | Microsoft Learn font pages and download page |
| Metric overrides, `font-display`, `ch`, WCAG 1.4.8 and 1.4.12 | verified | web-features, MDN, CSS Values 4, W3C |
| Line length: 55 characters read best in one study | verified from the abstract | ScienceDirect, by hand |
| Letter spacing helps reading | contradicted as a general rule: helped in one study, slowed reading in another | PubMed 22665803, 32172467 (abstracts) |
| PRESCRIBE and EQUIPPED dashboard trials | couldn't be checked: papers not located | - |
| Everything else in the report | not used | - |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R20b · FORM: research-result v1
Save as: R20b-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R20b: Visual design and charts, what R20 didn't reach

Four of the seven "What we believe" items need correcting before they go into the modules. Apple does not recommend dark gray over black. The #121212 surface is Material 2, not Material 3. Aptos is now a free Microsoft download, but it still cannot be self-hosted on the web.\[1\] And neither the 2011 Isenberg study nor the 2016 Borkin study shows what the modules currently say it shows.

Method note: the search budget ran out after 18 searches. Quotes marked [page] were checked on a page I opened. Quotes marked [extract] come from the search tool's extract of the primary page itself, not from a third-party article; check them on the live page before filing. Read date for every source: 25 December 2026, unless the source gives its own date.

## 1. Summary

**TL;DR**
- Dark mode: Apple layers dimmer "base" and brighter "elevated" backgrounds, and its base can be black. The #121212 gray is Material 2. Light-on-dark text still loses to dark-on-light in proofreading and acuity studies.
- WCAG 3 is still a Working Draft. Its text-contrast requirement holds a placeholder, "@@[contrast measure to be determined]", and the draft does not name APCA. The APCA reference code is under a "Limited W3 License", not an open-source license, so an Apache-2.0 repository must not vendor it.
- The chart and dashboard rules are mostly house rules. Studies show performance drops as you add series (Javed and others, 2010) and that attention and working memory are limited to about four items (Luck and Vogel, 1997). No study validates "four lines" or "five slices", and none tests single-screen dashboards or data-age labels.

**Other points**
- Apple HIG: brighter elevated backgrounds make foreground interfaces "appear to advance". Darken white-background images slightly so they don't glow. Keep contrast at 4.5:1 or more, and aim for 7:1 with custom colors.\[2\]
- Material 3 replaced elevation overlays with tone-based surface roles.\[3\]\[4\] The M3 page needs JavaScript and could not be read, so the M3 wording is unverified.
- Fluent 2, GNOME and KDE: no primary wording on dark surfaces was retrieved in this run (see section 9).
- Positive polarity (dark text on light) gives better proofreading and acuity in younger and older adults, and the advantage grows as text gets smaller (Piepenbrock and others, 2013 and 2014).\[5\]\[6\] It has been repeated by the same lab, not by an independent one.
- WCAG 3's current Working Draft is dated 10 September 2026 (secondary sources agree on the date). The draft assumes the future contrast method will include a size and weight factor.\[7\]\[8\]
- Aptos 4.40 is on the Microsoft Download Center, published June 2024, for local installation. The license text in the font allows creating, displaying and printing content. Web and app use need a separate license.\[1\]\[9\]\[10\]\[11\]
- OFL: a subset or a reformatted font is a Modified Version. It cannot use a Reserved Font Name and must stay under the OFL. The OFL-FAQ is at version 1.1-update8 (November 2026).\[12\]\[13\]\[14\]
- Isenberg 2011 tested "dual-scale" focus-and-context charts. One of them, the "superimposed" chart, uses two y-axes, and it did worst. Whether that result covers every dual-axis chart is contested.\[15\]\[16\]\[17\]
- Borkin 2016 (33 participants, 393 charts) measured what people look at and recall. It did not compare finding titles with descriptive titles. Kong and others (2018, 2019) show that a title's slant changes how people read the chart.\[18\]\[19\]
- Bullet graph against gauge: one eye-tracking study with 40 subjects found bullet graphs were read more efficiently.\[20\] It has not been repeated.\[21\] No study of sparklines against plain numbers was found.
- Clinical dashboards give small, inconsistent improvements, usually only when paired with something else such as peer comparison (two systematic reviews, 2015 and 2022).\[22\]\[23\]

## 2. Corrections

| Belief | Verdict | Correct fact | Source |
|---|---|---|---|
| Material, Apple and Fluent each recommend dark gray rather than pure black, with lighter raised layers | **Partly wrong** | Apple: raised layers are brighter ("elevated"), but Apple does not recommend gray over black. Its HIG diagram shows the base colors "on top of a black background". Material: "#121212" is Material 2 guidance.\[2\]\[24\] Material 3 uses tone-based surface roles.\[25\] Fluent: not verified. | developer.apple.com/design/human-interface-guidelines/dark-mode; m2.material.io/design/color/dark-theme.html |
| Dark mode is not proven to reduce eye strain; dark-on-light is read a little faster | **Confirmed, with a narrower claim** | The measured advantage is in proofreading accuracy, visual acuity and (in one study) reading rate. It grows as characters get smaller.\[5\]\[6\]\[26\] No study retrieved here shows dark mode reducing eye strain. | pubmed.ncbi.nlm.nih.gov/23654206/; Piepenbrock and others, 2014 |
| WCAG 3 is a draft with no agreed contrast method; APCA isn't part of it | **Confirmed; update the date** | The Working Draft of 10 September 2026 has a placeholder contrast measure and an editor's note that the algorithm is "yet to be determined". APCA was in the 2021 first draft (secondary) and is not named now.\[7\]\[8\] | w3.org/TR/wcag-3.0/ |
| Aptos may be used on the web only under a separate license, and isn't installed without Microsoft 365 | **Out of date (second half)** | Anyone can install Aptos locally from the Microsoft Download Center (version 4.40, June 2024). Web use still needs a separate license. No Microsoft source says Windows ships it (secondary).\[1\]\[10\] | microsoft.com/en-ie/download/details.aspx?id=106087 |
| OFL lets a font be bundled and subset, but a changed version can't keep a reserved name | **Confirmed for subsetting; bundling not re-verified** | Subsetting and "optimizing" make a Modified Version, which cannot use the Reserved Font Names and must stay under the OFL. Unchanged data that is only WOFF-compressed may keep the name.\[12\]\[14\] | openfontlicense.org/ofl-faq/ |
| Limits of four lines, four stack parts and five slices are house rules with no test behind the number | **Confirmed, with nuance** | No test validates those exact numbers. Javed and others (2010) tested 2, 4 and 8 lines and found the number of series had a significant main effect.\[27\]\[28\] Visual working memory holds about four items (Luck and Vogel, 1997).\[29\] Nothing found for slices or stack parts. | cs.au.dk/~elm/pdf/multilinevis.pdf; nature.com/articles/36846 |
| A title stating the finding is remembered better than one naming the axes (Borkin and others, 2016) | **Overstated** | Borkin measured eye fixations and recall across 393 existing charts. Titles drew attention and helped people recall the message, but finding titles were never compared with axis-naming titles. Treat the claim as an inference.\[19\]\[30\] | pubmed.ncbi.nlm.nih.gov/26390488 |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | Apple dark mode layering | Dimmer base, brighter elevated backgrounds | https://developer.apple.com/design/human-interface-guidelines/dark-mode.md | "The base colors are dimmer, making background interfaces appear to recede" [page]\[2\] | HIG change log: 6 August 2024 |
| 2 | Apple images in dark mode | Darken white-background images slightly | same | "consider slightly darkening the image to prevent the background from glowing" [page]\[2\] | 6 August 2024 |
| 3 | Apple contrast in dark mode | 4.5:1 minimum; 7:1 for custom colors | same | "make sure the contrast ratio between colors is no lower than 4.5:1" [page]\[2\] | 6 August 2024 |
| 4 | Material 2 dark surface | #121212 dark gray | https://m2.material.io/design/color/dark-theme.html | "The recommended dark theme surface color is #121212." [extract]\[24\] | read 25 Dec 2026 |
| 5 | Material 3 dark surfaces changed | Tone-based surfaces; dark surface roles slightly darkened | https://m3.material.io/styles/color/system/overview | "Slightly darkened surface roles in dark theme" [extract; page needs JavaScript]\[4\] | read 25 Dec 2026 |
| 6 | WCAG 3 contrast method | Not decided | https://www.w3.org/TR/wcag-3.0/ | "The contrast algorithm used in WCAG 3 is yet to be determined." [extract]\[8\] | WD 10 Sep 2026 (secondary date) |
| 7 | APCA reference code license | Limited W3 License (package apca-w3 0.1.9) | https://github.com/Myndex/apca-w3/blob/master/LICENSE.md | "Files in this Repository are licensed to the W3.org under their cooperative license agreement(s)" [extract]\[31\] | read 25 Dec 2026 |
| 8 | APCA main repository license | Temporary; stated to expire end of 2022, extendable | https://github.com/Myndex/SAPC-APCA/blob/master/documentation/LICENSE.md | "existing licenses shall expire December 31st 2022" [extract]\[32\] | read 25 Dec 2026 |
| 9 | Aptos free local download | Version 4.40, 2.8 MB, June 2024 | https://www.microsoft.com/en-ie/download/details.aspx?id=106087 | "for use in applications that do not have access to the Office Font Service" [extract]\[10\] | 4 June 2024\[1\] |
| 10 | Aptos embedded license | Create, display, print; nothing else | https://office-watch.com/2023/aptos-microsoft-fonts-legally-do/ (secondary, quoting the font file) | "You may use this font to create, display, and print content" [extract]\[9\] | 2023\[1\] |
| 11 | Aptos designer | Steve Matteson, for Microsoft | https://learn.microsoft.com/en-us/typography/font-list/aptos | "Type designer Steve Matteson designed Aptos for Microsoft" [extract]\[33\] | read 25 Dec 2026 |
| 12 | OFL modified versions | Must stay under OFL; RFN rules apply | https://openfontlicense.org/ofl-faq/ | "a Modified Version of the font it must be under the OFL" [extract] | FAQ 1.1-update8, Nov 2026\[12\] |
| 13 | Positive polarity, all ages | Better acuity and proofreading | https://pubmed.ncbi.nlm.nih.gov/23654206/ | "Dark characters on light background lead to better legibility" [extract]\[5\] | 2013 |
| 14 | Polarity and character size | Advantage grows as text shrinks | https://www.semanticscholar.org/paper/c3496d9f1c9006bb2fd116e9a6b7b41c8659b237 | "the positive polarity advantage linearly increased with decreasing character size" [extract]\[6\] | 2014 |
| 15 | Isenberg 2011 result | Cut-out charts best; superimposed worst | https://www.lri.fr/~isenberg/publications/papers/Isenberg_2011_ASO.pdf | "cut-out charts which include collocated full context and focus are the best alternative" [page] | Dec 2011\[17\] |
| 16 | Javed 2010 number of lines | Tested 2, 4, 8; shared space suits small spans | https://www.cs.au.dk/~elm/pdf/multilinevis.pdf | "more efficient for comparisons over smaller visual spans" [page] | Nov 2010\[28\] |
| 17 | Borkin 2016 | 33 participants, 393 charts; titles carry the message | https://pubmed.ncbi.nlm.nih.gov/26390488 | "titles and supporting text should convey the message of a visualization" [extract] | Jan 2016\[19\]\[34\] |
| 18 | Kong 2018 on titles | Title effects were under-studied before it | https://experts.illinois.edu/en/publications/frames-and-slants-in-titles-of-visualizations-on-controversial-to/ | "the impact of titles on visualization interpretation remains underexplored" [extract] | April 2018\[18\] |
| 19 | Bullet graph against gauge | 40 subjects; bullet read more efficiently | https://link.springer.com/chapter/10.1007/978-3-319-94947-5_74 | "the bullet graph provides more efficient reading than gauges graphs" [extract] | 28 June 2018\[21\] |
| 20 | Working memory capacity | About four simple items | https://www.nature.com/articles/36846 | "retain information about only four colours or orientations" [subagent]\[29\] | 1997 |
| 21 | Clinical dashboards, 2015 review | 11 studies; some improvement | https://pubmed.ncbi.nlm.nih.gov/25453274/ | "may help improve patient outcomes" [subagent]\[22\] | 2015 |
| 22 | Clinical dashboards, 2022 review | 11 RCTs; limited evidence | https://pubmed.ncbi.nlm.nih.gov/35689652/ | "There is limited evidence that dashboards integrated into electronic medical record systems" [subagent]\[23\] | 2022 |
| 23 | Dashboards that fit one screen | 44% of 144 dashboards (descriptive)\[35\]\[36\] | https://arxiv.org/pdf/2205.00757 | not quoted (subagent paraphrase) | 2022 |

## 4. Findings

### 4.1 Dark mode by platform

**Apple (primary, page opened).**
- The Dark Mode palette "includes dimmer background colors and brighter foreground colors", and these colors "aren't necessarily inversions" of the light ones.\[2\]
- On iOS and iPadOS, the system uses base and elevated background sets. Elevated colors are brighter, "making foreground interfaces appear to advance". The system switches to elevated automatically for popovers and modal sheets. Apple advises "Prefer the system background colors", because custom backgrounds hide these system distinctions.\[2\]
- The diagram descriptions show base colors "on top of a black background" and elevated colors on "a nearly black background".\[2\] So Apple's base is black, not dark gray. That corrects the belief.
- Saturated colors: no specific Apple rule found. Apple says to use semantic colors and to give custom Color Sets bright and dim variants.\[2\]
- Images: use separate light and dark icons where needed, adjust illustrations, and slightly darken white-background images.\[2\]
- Shadows: the page says nothing about shadows.
- Contrast: 4.5:1 minimum, and strive for 7:1 with custom colors.\[2\]
- Dark Mode isn't supported in visionOS or watchOS.\[2\]
- Change log: last changed 6 August 2024.\[2\]

**Material.**
- Material 2 (secondary-grade until the page is opened):
  - #121212 surface.\[24\]
  - Elevated surfaces get lighter.\[24\]
  - Primary colors are desaturated to keep 4.5:1.\[24\]
  - Large surfaces use limited color accents.\[24\]
- Material 3: replaced elevation overlays with tone-based surface roles. The Android developer docs say dark theme elevation overlays became "tonal color overlays" coming from the primary color [extract].\[3\] The M3 color overview lists "Slightly darkened surface roles in dark theme" [extract].\[4\] The M3 site needs JavaScript and returned no content when fetched, so the wording is unverified.
- Practical point: cite #121212 as Material 2. For M3, cite the surface and surface-container roles, not hex values.

**Fluent 2, GNOME, KDE.**
- Not found in primary sources this run.
- libadwaita (the GNOME library) documents the light and dark styles and says all standard GTK and libadwaita widgets support both [extract, GitHub mirror of the libadwaita docs].\[37\]\[38\] It gives no surface or elevation rules.
- Third-party "Fluent 2 skill" pages list token values, but they are not Microsoft sources. Do not use them.

**Measured effects.**
- Piepenbrock, Mayr, Mund and Buchner (Ergonomics, 2013) found a positive polarity advantage in acuity and proofreading for younger and older adults.\[5\]\[39\]
- Piepenbrock, Mayr and Buchner (Human Factors, 2014) found the advantage grows as characters get smaller.\[6\]
- The same lab's pupil-size study found smaller pupils, better proofreading accuracy and a higher reading rate with positive polarity. The authors attribute this to display luminance.\[26\]
- Samples, from the authors' own PDFs on hhu.de (enricher, not reopened by me):
  - Piepenbrock and others, Ergonomics 56(7):1116–1124 (2013): "Participants were 85 older and 84 younger adults." The advantage was smaller for older than for younger participants.
  - Piepenbrock, Mayr and Buchner, Human Factors 56(5):942–951 (2014): N = 160 participants, text at 8, 10, 12 and 14 pt. The study was powered to detect a medium interaction effect (f = 0.15).
  - The pupil-size study, Ergonomics 57:1670–1677 (2014): 35 volunteers (26 women). Proofreading accuracy rose as pupil size fell (b = -0.24, SE = 0.04).
- Repeats: by the same lab only. A secondary blog mentions a 2025 follow-up, but it was not verified.\[40\]
- Eye strain: no study retrieved shows dark mode reduces it.
- What this means: light mode should stay the default for long reading. Dark mode should be offered and should follow the system setting, which Apple explicitly asks for ("Avoid offering an app-specific appearance setting").\[2\]

### 4.2 Contrast beyond WCAG 2.2

**WCAG 3.**
- Status: W3C Working Draft. Several secondary sources agree it is dated 10 September 2026 and that the one before it was dated 3 March 2026.\[7\]\[41\] W3C's own page was seen only as an extract.
- Text contrast: the core requirement reads "The default visual presentation of text meets @@[contrast measure to be determined]."\[8\]
- An editor's note says the algorithm is "yet to be determined". It also says the draft assumes the algorithm will include a size and weight factor.\[8\]
- The glossary entry "contrast ratio test" carries the same note.\[8\]
- No mention of APCA appears in the extract. Secondary sources (lavawall.com, includdy.com) say the September 2026 draft does not name APCA, and that the January 2021 first draft used it.\[7\]\[42\]
- includdy.com (secondary) says an Editor's Draft of 20 November 2026 still has the algorithm "yet to be determined".\[42\]

**APCA.**
- The canonical code is the npm package apca-w3, version 0.1.9 in package.json; its release date was not found.\[43\]\[44\]
- The license field reads "Limited W3 License". The license grants rights to W3C under a cooperative agreement "subject to the further limitations".\[31\]\[44\]
- It forbids use of the APCA logo and trademark without written consent.\[31\]
- A third-party issue (secondary) summarizes the license as limited to web content, with other uses falling under AGPL v3.\[45\] Not verified on the license page.
- The main SAPC-APCA repository says its files are pre-release with no permanent license, and that existing licenses "shall expire December 31st 2022" unless extended.\[32\]
- Adoption: no law or platform was found that accepts APCA in place of WCAG 2.x. Secondary sources say current laws reference WCAG 2.x.\[46\] No primary legal text was checked, so a full survey is "not found".

### 4.3 Type

**Aptos.**
- Microsoft's Download Center lists "Microsoft Aptos Fonts.zip", version 4.40, 2.8 MB, published 4/6/2024 on the en-ie page. Legacy Update first archived it on 14 June 2024, which supports June 2024, not April.\[10\]\[11\]
- Supported systems: Windows 10, Windows 11 and macOS.\[47\]
- The download exists for apps "that do not have access to the Office Font Service".\[1\]\[10\]
- The license text in the font (quoted by Office Watch, secondary) allows creating, displaying and printing, plus embedding as the font's flags allow.\[1\]\[9\]
- Web and app licenses are sold separately. That claim comes from secondary sources (findfont.co names Monotype's MyFonts) and was not verified on a Microsoft page.\[1\]

**SIL Open Font License.**
- The OFL-FAQ is at version 1.1-update8 (November 2026).\[12\]
- Subsetting and web "optimizing" produce Modified Versions. These must follow OFL renaming rules, so a Reserved Font Name cannot be used (FAQ 2.5–2.6, seen in a mirror copy).\[14\]
- A WOFF file may keep the name only if the font data is unchanged apart from compression and the metadata is carried over intact (FAQ 2.2).\[12\]\[48\]
- A copyright holder may grant a Reserved Font Name for a modified version by separate written agreement (FAQ 5.8).\[49\]
- Bundling terms were not re-read in this run.

**Not covered this run:** system font stacks, variable fonts, font-display, measure and leading, and tabular figures (section 9).

### 4.4 Charts: open points

**Lines, slices, stacked parts.**
- Javed, McDonnel and Elmqvist (IEEE TVCG 16(6), 2010) varied the number of series (2, 4, 8) across simple line graphs, small multiples, stacked graphs, horizon graphs and braided graphs.\[28\]
  - The number of series had a significant main effect on time and correctness.\[27\]\[50\]
  - Shared-space line graphs suit comparisons over small visual spans. Split-space techniques suit large spans.\[28\]
  - Sample: 16 participants (11 male, 5 female, average age 23), recruited from the authors' university student pool (§4.2 of the paper).
  - It identifies no breakpoint at four.
- Haroz and Whitney (IEEE TVCG 18(12):2402–2410; Best Paper, InfoVis 2012) concluded that "the severe capacity limits of attention strongly modulate the effectiveness of information visualizations", particularly the ability to detect unexpected information. Sample: not found. No direct repeat was found.
- Luck and Vogel (Nature, 1997) found visual working memory holds about four simple items. This is widely repeated (Vogel, Woodman and Luck, 2001).\[29\]\[51\] The claim that capacity counts objects regardless of their features is disputed. Its use for dashboards is an extrapolation.
- Pie slices and stack parts: no study testing a count limit was found.

**Isenberg and others, 2011.**
- Published in IEEE TVCG 17(12), December 2011.\[52\]\[53\]
- What it compared: "Dual-Scale" charts, meaning any chart with two scales. These included cut-out, bifocal, broken and superimposed charts, tested on Cleveland's elementary tasks (length, position, slope).\[17\]
- Its Fig. 1(b) superimposed example is an Excel chart with left and right y-axes.\[17\]
- Result: cut-out charts were best, and superimposed charts "should be avoided".\[17\]
- Sample: the paper itself reports "Fifteen participants (10 male, 5 female)", recruited from the authors' research institute (seen in a search extract of the lri.fr PDF).
- Contested: Uncharted Software's "Why Two Y-Axes" paper (secondary) argues the study used multiple x-axes and over-generalizes to dual-y correlation tasks.\[16\] The paper's own Fig. 1(b) partly contradicts that reading.\[17\]
- Direct repeat: not found.

**Finding titles against descriptive titles.**
- Borkin and others (IEEE TVCG 22(1), 2016; 393 charts, 33 eye-tracked participants) found titles were fixated and drove recall. The authors present the result as supporting the guideline that titles should convey the message.\[19\]\[34\]\[54\] It did not manipulate title style.
- Kong, Liu and Karahalios (CHI '18, Paper No. 438, pp. 1–12, published 21 April 2018, DOI 10.1145/3173574.3174012) showed that slanted titles shift interpretation. Their CHI 2019 follow-up found that misaligned titles affect trust and recall.
- Sample sizes and effect sizes: not found in opened pages.
- No controlled study of a "finding title" against an "axis title" was found.

**Bullet graphs, sparklines.**
- Wu, Guo, Fang and Mou (AHFE 2018) ran an eye-tracking study with 40 subjects. The bullet graph "provides more efficient reading than gauges graphs". A secondary article adds that vertical bullet graphs gave the lowest cognitive load.\[21\]\[55\] Effect size: not found. Repeat: not found.
- Sparklines against plain numbers: not found.

### 4.5 Dashboards: evidence only

**Changed a decision or result.**
- Dowding and others (Int J Med Inform 84(2), 2015) reviewed 11 studies from 1996 to 2012. They found "some evidence" that dashboards with immediate access improve guideline adherence and "may help improve patient outcomes".\[22\]\[56\]
- Xie and others (JAMIA 29(10), 2022) reviewed 11 randomized trials. Results were mixed: conflicting effects on antibiotic prescribing, and none on statins.\[23\]\[57\]
- The PRESCRIBE trial (Patel and others, JAMA Network Open 2018; 96 physicians, 4,774 patients) found a modest gain only when the dashboard was combined with peer comparison.\[58\]\[59\]
- EQUIPPED (Vaughan and others, Academic Emergency Medicine 2023; 8 VA emergency departments) found in-person academic detailing beat dashboards.\[60\]
- These findings are repeated across trials: gains are small, inconsistent and depend on context.

**How many figures at a glance.** About four simple items (Luck and Vogel, 1997).\[29\] This has not been tested on dashboards.

**One screen against scrolling.**
- No controlled dashboard study was found.
- Bach and others (2022) report 44% of 144 dashboards fit one screen.\[35\]\[36\] This is descriptive only.
- A web survey experiment (Peytchev and others, 2006) found few differences between scrolling and paging. Scrolling took longer and had more skipped items.\[61\]\[62\]\[63\] That is a different task from monitoring a dashboard.

**Showing the age of the data.** No peer-reviewed study was found.

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| apca-w3 | APCA contrast calculation | 0.1.9 (package.json)\[44\] | not found | `npm i apca-w3`\[43\] | Limited W3 License (not OSI)\[44\] | https://github.com/Myndex/apca-w3 |
| Microsoft Aptos Fonts | Local Aptos install | 4.40 | June 2024 | Download the ZIP, extract, install\[11\] | Proprietary Microsoft font license | https://www.microsoft.com/en-ie/download/details.aspx?id=106087 \[1\] |
| libadwaita | GNOME widgets and dark style | not found | not found | not checked | not checked | https://gnome.pages.gitlab.gnome.org/libadwaita/doc/1-latest/styles-and-appearance.html |

## 6. Changing in the next 12 months

- **WCAG 3:** lavawall.com (secondary) projected another Working Draft in December 2026.\[7\] includdy.com (secondary) found no new draft after 10 September 2026, and found no approval of the proposed AG Working Group charter.\[42\] Watch whether the contrast placeholder is filled.
- **APCA licensing:** the main repository's licenses were stated to expire on 31 December 2022, "extended on an as needed basis".\[32\] Treat any non-W3 APCA code as having no stable license.
- **Apple HIG Dark Mode:** last changed 6 August 2024.\[2\] No announced change was found.
- **Aptos:** no end-of-support date was found.
- **End of support within 12 months:** none found for the products in this run.

## 7. Common mistakes, including those AI coding assistants make

How often AI assistants make each mistake was not measured in this run. The mistakes themselves are documented against the sources above.

1. **Citing #121212 as a Material 3 value.** It is Material 2 guidance. Use the M3 surface roles instead.\[24\]\[25\]
2. **Saying Apple recommends dark gray over black.** Apple's base background is black, and its elevated background is brighter.\[2\]
3. **Claiming WCAG 3 uses APCA, or that APCA is "the new standard".** The September 2026 draft leaves the method to be determined.\[7\]
4. **Vendoring apca-w3 into an Apache-2.0 project.** Its license is a "Limited W3 License" with trademark restrictions.\[31\]\[44\]
5. **Self-hosting Aptos with @font-face.** The license in the font covers creating, displaying and printing content only.\[1\] Add a fallback stack instead.
6. **Subsetting an OFL font and keeping its Reserved Font Name.** The subset is a Modified Version and must be renamed.\[14\]\[48\]
7. **Claiming dark mode reduces eye strain or speeds reading.** The evidence favors dark text on light for reading.\[5\]\[26\]
8. **Citing Isenberg 2011 as a blanket ban on dual axes, or citing Borkin 2016 as proof that finding titles are remembered better.** Neither study tested those exact claims.\[16\]
9. **Stating "max four lines" or "max five slices" as evidence-based.** Present them as house rules supported by general capacity limits.

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| Apple HIG | © Apple, all rights reserved | Brief only (fair use) | Yes | No | "Apple Human Interface Guidelines, Dark Mode" + URL |
| Material Design (m2/m3) | Not verified | Brief only | Yes | Code samples not checked | "Google, Material Design" + URL |
| W3C WCAG 3 Working Draft | W3C Document License | Yes, brief, with notice | Yes | n/a | "W3C, WCAG 3.0 Working Draft, 10 Sep 2026" + URL |
| apca-w3 | Limited W3 License | Brief only | Yes | **No** | "Myndex/Andrew Somers, APCA" |
| Microsoft Download Center and Learn pages | © Microsoft | Brief only | Yes | n/a | Page title + URL |
| Aptos font files | Proprietary | n/a | n/a | **Do not bundle** | n/a |
| OFL-FAQ (openfontlicense.org) | Site license not found | Brief only | Yes | n/a | "SIL, OFL-FAQ 1.1-update8" + URL |
| IEEE, ACM, Springer, Nature and journal papers | Publisher copyright | Brief only (one sentence at most) | Yes | No | Authors, title, venue, year, DOI |
| PubMed abstract pages | Publisher copyright | Brief only | Yes | n/a | Authors, journal, year, PMID |
| Secondary sources (Office Watch, Datawrapper, findfont, lavawall, includdy, Uncharted) | Copyright of owners | Brief only | Yes, labeled "secondary" | No | Site + URL |

## 9. Not found, contested, not covered

**Not found**
- Platform guidance:
  - Fluent 2, GNOME HIG and KDE HIG wording on dark surfaces, raised layers, saturated colors, images and shadows.
  - Apple wording on shadows and saturated colors.
  - Verified Material 3 wording (the site needs JavaScript).
- Study details:
  - Sample sizes for Haroz and Whitney 2012 and Kong 2018, and effect sizes for most of the chart studies. The Piepenbrock (85 + 84, 160 and 35), Javed (16) and Isenberg (15) samples are now sourced in section 4.
- Missing studies:
  - Any study of a count limit for slices or stack parts.
  - Sparklines against plain numbers.
  - Single-screen against scrolling dashboards.
  - Showing the age of the data.
- Legal and product details:
  - Any law or platform accepting APCA.
  - The release date of apca-w3 0.1.9.
  - Microsoft's own page on Aptos web licensing.

**Contested**
- **Does Isenberg 2011 cover dual y-axis charts?**
  - Yes: Datawrapper (secondary), and the paper's own Fig. 1(b) superimposed Excel example with two y-axes.\[15\]\[17\]
  - No, or only partly: the Uncharted "Why Two Y-Axes" paper (secondary).\[16\]
- **Aptos download date.** The page shows "4/6/2024" with no locale stated. The archive's first sighting (14 June 2024) supports 4 June 2024.\[10\]\[11\]

**Not covered**
- Priority question 3 in part: system font stacks per platform, variable fonts, font-display, text size and spacing, and tabular figures.
- Standard question 6: Office themes from tokens.
- Standard question 7: AI-made chart faults.
- Standard question 8: accessible charts, sonification and library support.

## Sources

1. [12 Free Fonts Like Aptos (Is Aptos Free to Use?)](https://www.findfont.co/learn/best-free-aptos-font-alternatives)
2. <https://developer.apple.com/design/human-interface-guidelines/dark-mode.md>
3. [Material Design 3 in Compose | Jetpack Compose | Android Developers](https://developer.android.google.cn/develop/ui/compose/designsystems/material3)
4. [Color - Material Design 3 - Create personal color schemes](https://m3.material.io/styles/color/system/overview)
5. [Positive display polarity is advantageous for both younger and older adults - PubMed](https://pubmed.ncbi.nlm.nih.gov/23654206/)
6. [Positive Display Polarity Is Particularly Advantageous for Small Character Sizes](https://www.semanticscholar.org/paper/Positive-Display-Polarity-Is-Particularly-for-Small-Piepenbrock-Mayr/c3496d9f1c9006bb2fd116e9a6b7b41c8659b237)
7. [WCAG 3 readiness: what the draft says and how to prepare](https://lavawall.com/wcag-3-readiness/)
8. [W3C Accessibility Guidelines (WCAG) 3.0](https://www.w3.org/TR/wcag-3.0/)
9. [Microsoft Fonts Legal Limitations: What You Need To Know - Office Watch](https://office-watch.com/2023/aptos-microsoft-fonts-legally-do/)
10. [Download Microsoft Aptos Fonts from Official Microsoft Download Center](https://www.microsoft.com/en-ie/download/details.aspx?id=106087)
11. [Microsoft Aptos Fonts - Microsoft Download Center Archive · Legacy Update](https://legacyupdate.net/download-center/download/106087/microsoft-aptos-fonts)
12. [OFL-FAQ](https://openfontlicense.org/ofl-faq/)
13. [SIL Open Font License (interim page) - SIL Language Technology](https://software.sil.org/oflt/)
14. [slab-no1/Open Font License FAQ.markdown at master · andreasnymark/slab-no1 · GitHub](https://github.com/andreasnymark/slab-no1/blob/master/Open%20Font%20License%20FAQ.markdown)
15. [Why not to use two axes, and what to use instead](https://blog.datawrapper.de/dualaxis)
16. [Why Two Y-Axes (Y2Y): A Case Study for Visual Correlation with Dual Axes](https://uncharted.software/assets/WhyTwoYAxes_Y2Y.pdf)
17. <https://www.lri.fr/~isenberg/publications/papers/Isenberg_2011_ASO.pdf>
18. [Frames and slants in titles of visualizations on controversial topics - Illinois Experts](https://experts.illinois.edu/en/publications/frames-and-slants-in-titles-of-visualizations-on-controversial-to/)
19. [Beyond Memorability: Visualization Recognition and Recall](https://vcg.seas.harvard.edu/publications/20150101-beyond-memorability-visualization-recognition-and-recall)
20. [(PDF) Dashboard Design for at-a-glance monitoring](https://www.academia.edu/39421755/Dashboard_Design_for_at_a_glance_monitoring)
21. [Bullet Graph Versus Gauges Graph: Evaluation Human Information Processing of Industrial Visualization Based on Eye-Tracking Methods](https://link.springer.com/chapter/10.1007/978-3-319-94947-5_74)
22. [Dashboards for improving patient care: review of the literature - PubMed](https://pubmed.ncbi.nlm.nih.gov/25453274/)
23. [Effectiveness of clinical dashboards as audit and feedback or clinical decision support tools on medication use and test ordering: a systematic review of randomized controlled trials - PubMed](https://pubmed.ncbi.nlm.nih.gov/35689652/?dopt=Abstract)
24. [Dark theme - Material Design](https://m2.material.io/design/color/dark-theme.html)
25. [Building a dark mode design system: tokens, surfaces, contrast](https://www.pegasusdesignsystem.com/blog/dark-mode-design-system)
26. [Smaller pupil size and better proofreading performance with](https://www.psychologie.hhu.de/fileadmin/redaktion/Oeffentliche_Medien/Fakultaeten/Mathematisch-Naturwissenschaftliche_Fakultaet/Psychologie/AAP/Publikationen/in_press/Piepenbrock-in_press-Smaller_pupil_size_and_better.pdf)
27. [(PDF) Graphical Perception of Multiple Time Series](https://www.researchgate.net/publication/47544563_Graphical_Perception_of_Multiple_Time_Series)
28. [Graphical Perception of Multiple Time Series Waqas Javed, Student Member, IEEE,](https://www.cs.au.dk/~elm/pdf/multilinevis.pdf)
29. [The capacity of visual working memory for features and conjunctions](https://www.nature.com/articles/36846)
30. [519](https://vcg.seas.harvard.edu/publications/20150101-beyond-memorability-visualization-recognition-and-recall/paper)
31. [apca-w3/LICENSE.md at master · Myndex/apca-w3 · GitHub](https://github.com/Myndex/apca-w3/blob/master/LICENSE.md)
32. [SAPC-APCA/documentation/LICENSE.md at master · Myndex/SAPC-APCA · GitHub](https://github.com/Myndex/SAPC-APCA/blob/master/documentation/LICENSE.md)
33. [Aptos - Typography](https://learn.microsoft.com/en-us/typography/font-list/aptos)
34. [Beyond Memorability: Visualization Recognition and Recall - PubMed](https://pubmed.ncbi.nlm.nih.gov/26390488)
35. [Dashboard Design Patterns](https://arxiv.org/pdf/2205.00757)
36. [Drillboards: Adaptive Visualization Dashboards for Dynamic Personalization of Visualization Experiences](https://arxiv.org/pdf/2410.12744)
37. [libadwaita/doc/styles-and-appearance.md at main · GNOME/libadwaita · GitHub](https://github.com/GNOME/libadwaita/blob/main/doc/styles-and-appearance.md)
38. [Adw](https://gnome.pages.gitlab.gnome.org/libadwaita/doc/1-latest/styles-and-appearance.html)
39. [\[PDF\] Positive display polarity is advantageous for both younger and older adults](https://www.semanticscholar.org/paper/Positive-display-polarity-is-advantageous-for-both-Piepenbrock-Mayr/1605c4f7d561f6cca0fcce6062f788562ccbae6f)
40. [Does Dark Mode Reduce Eye Strain? What Research Shows](https://darkifywp.com/does-dark-mode-reduce-eye-strain/)
41. [Accessibility Testing 2026: WCAG 3.0 Standards, Tools, Stack](https://www.vervali.com/blog/wcag-3-0-accessibility-testing-compliance-2026-standards-timeline-tools-and-how-to-prepare-your-stack)
42. [WCAG 3.0 release date and W3C working draft status](https://includdy.com/en/blog/wcag-3-release-date)
43. [GitHub - Myndex/apca-w3: The APCA version, to be licensed for use with guidelines: W3/AGWG. · GitHub](https://github.com/Myndex/apca-w3)
44. [apca-w3/package.json at master · Myndex/apca-w3 · GitHub](https://github.com/Myndex/apca-w3/blob/master/package.json)
45. [v4 Phase 3.2: add APCA as a supplemental contrast model · Issue #43 · johno/get-contrast · GitHub](https://github.com/johno/get-contrast/issues/43)
46. [WCAG 3.0 Explained: What Changes & When It's Actually Required (2026)](https://www.webability.io/blog/wcag-3-0-explained)
47. [Download Microsoft Aptos Fonts from Official Microsoft Download Center](https://www.microsoft.com/en-my/download/details.aspx?id=106087)
48. [Sil](https://scripts.sil.org/cms/scripts/render_download.php?format=file&media_id=OFL-FAQ_plaintext&filename=OFL-FAQ.txt)
49. [chunk/Open Font License FAQ.markdown at master · theleagueof/chunk · GitHub](https://github.com/theleagueof/chunk/blob/master/Open%20Font%20License%20FAQ.markdown)
50. [(PDF) Graphical perception of multiple time series](https://www.academia.edu/2600731/Graphical_perception_of_multiple_time_series)
51. [(PDF) Storage of features, conjunctions, and objects in visual working memory](https://www.researchgate.net/publication/12083345_Storage_of_features_conjunctions_and_objects_in_visual_working_memory)
52. [Dual-Scale Data Charts - AVIZ](http://www.aviz.fr/dualscalecharts/)
53. [Lri](https://www.lri.fr/~isenberg/publications/publications.html)
54. [519](http://olivalab.mit.edu/Papers/07192646.pdf)
55. [Gauge & Bullet Charts. Why & How, Storytelling with Gauges](https://towardsdatascience.com/gauge-bullet-charts-cfe171ca3094?gi=fbd622feea41)
56. [Dashboards for improving patient care: review of the literature - Research Explorer The University of Manchester](https://research.manchester.ac.uk/en/publications/dashboards-for-improving-patient-care-review-of-the-literature/)
57. [Publications: Xuan Xie](https://researchpublications.qmul.ac.uk/publications/staff/50986.html)
58. [Effect of an Automated Patient Dashboard Using Active Choice and Peer Comparison Performance Feedback to Physicians on Statin Prescribing: The PRESCRIBE Cluster Randomized Clinical Trial](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2688535)
59. [Effect of an Automated Patient Dashboard Using Active Choice and Peer Comparison Performance Feedback to Physicians on Statin Prescribing: The PRESCRIBE Cluster Randomized Clinical Trial](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6324300/)
60. [A cluster‐randomized trial of two implementation strategies to deliver audit and feedback in the EQUIPPED medication safety program - Vaughan - 2023 - Academic Emergency Medicine - Wiley Online Library](https://onlinelibrary.wiley.com/doi/10.1111/acem.14697)
61. [Public Opinion Quarterly, Vol. 70, No. 4, Winter 2006, pp. 596–607](https://scispace.com/pdf/web-survey-design-paging-versus-scrolling-40fkarrz7f.pdf)
62. [MOBILE WEB SURVEY DESIGN: SCROLLING VERSUS PAGING, SMS VERSUS E-MAIL](https://publications.hse.ru/pubs/share/folder/nssh3n1258/164995078.pdf)
63. [Effects of Design in Web Surveys](https://academic.oup.com/poq/article/72/5/985/1832820?guestAccessKey=)
