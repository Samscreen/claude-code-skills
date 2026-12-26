# Verification: R29b interfaces and consistency follow-up (2026-12-26)

The owner ran the prompt on claude.ai and attached the report on 2026-12-26. The claims that reached
`interface-text`, `design-systems`, `keyboard-and-commands` or `interface-patterns` were checked at
their sources the same day, and each has a fact row in its module. The report below is unedited.

| Claim | Status | Checked against (2026-12-26) |
|---|---|---|
| Microsoft: sentence case everywhere; contractions, never mixed with the long form; no period on buttons | verified | Microsoft Style Guide; Windows writing style |
| Apple: title style for buttons and menu items; elsewhere one style per element; OK only in an informational alert | verified | HIG alerts, buttons, menus, writing (the pages' JSON) |
| GNOME: "header" capitals for buttons, menu items, tooltips; sentence case for checkboxes and fields | verified | GNOME HIG, writing style and buttons |
| KDE: title case unless a sentence, tooltip, checkbox or field label | verified | KDE HIG, text and labels |
| KDE: "OK" and "Yes" are never acceptable button labels | contradicted: on the official page today "Yes" is the bad example and the sentence is absent; it's only on a third-party copy of the site | develop.kde.org, five HIG pages |
| Material 3: sentence case for all text, no period on single sentences | verified by hand (page needs a browser) | m3.material.io |
| GOV.UK: sentence case; no "can't"/"don't", "you're" is fine. Google says the opposite on "don't" | verified, both | GOV.UK button, style guide, Service Manual; Google developer style guide |
| Empty views: say why, give the action; never "No records" while loading | verified | NN/g 2021-09-19; Carbon; GNOME placeholder pages |
| Carbon's guidance on where the action goes is contested | contradicted: the current page allows the button inside the empty state | Carbon empty states |
| "No other platform's breakpoints were found" (our module) | contradicted: Windows publishes 640, 641 to 1007, 1008 | Microsoft Learn, breakpoints |
| 2009 inline validation test: 22 people, +22% success, checks after a field best | verified. The report's "not tested for significance" isn't in the article: not used | A List Apart 2009-09-01 |
| Our module misdescribed the 2009 test | contradicted: no skill mentioned it. Added as counter-evidence | grep of `skills/` |
| "No primary source" for empty and failed states (our module) | contradicted | NN/g, Carbon, GNOME, Primer degraded experiences |
| React `useOptimistic` layers a value and drops it when the action ends | verified | react.dev |
| GOV.UK "useful and unique", trial status; USWDS list and 45 days; Carbon's checklist; Primer's tests, staff only | verified | each system's own page |
| GOV.UK uses Percy | verified | govuk-frontend `screenshots.yml` |
| Storybook addon 11.1 is alpha | contradicted: 11.1.0 is stable, 2026-12-22 | npm; Storybook docs |
| Storybook's MCP server is React only | contradicted: docs cover Vue, Angular, Web Components. Storybook recommends skills for most setups | storybook.js.org |
| Atlassian's posts are undated | contradicted: 2026-06-02 and 2026-06-15; a later one, 2026-09-16, prefers a command-line tool to MCP | atlassian.com |
| Atlassian's 4.9%, 34%, 92% | verified as the vendor's own; one log-in screen for the 92%, no sample size | the same posts |
| Versions: ads-mcp 3.0.3, code-connect 2.1.1, @carbon/react 1.122.1 | contradicted: 3.0.8, 2.2.0, 1.123.0 (the last not used) | npm registry |
| @primer/mcp 1.1.4; Carbon MCP needs an IBMid | verified | npm; Carbon setup page |
| Figma Code Connect: template files only | verified | developers.figma.com |
| Standard keys on Windows, macOS, GNOME, KDE; Microsoft's two pages disagree on Ctrl+E | verified | each platform's page; KConfig source |
| Ctrl+K has no platform behind it and is Chrome's and Edge's search key | verified | Chrome and Edge help; HIG key table |
| Chromium keeps some keys from pages, none in app windows | verified in source; and by test, below | chromium `browser_command_controller.cc` |
| W3C's keys to avoid; WCAG 2.1.4; `aria-keyshortcuts` only describes | verified | APG, Understanding 2.1.4, WAI-ARIA 1.2 |
| NVDA and VoiceOver keys; JAWS single letters | verified; JAWS by hand (403 to a script) | vendors' guides |
| Everything else in the report | not used, or already in a module | - |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R29b · FORM: research-result v1
Save as: R29b-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R29b: Interfaces and consistency, what R29 didn't reach

Two of the six "What we believe" items are wrong and should be rewritten today. First, platform writing guides do not all ask for sentence case: Apple, GNOME and KDE all put buttons in title or header case.\[1\]\[2\]\[3\] Second, a measurement of design-system MCP servers does exist: Atlassian published one, though it is vendor-run and not peer reviewed.\[4\]\[5\] Three more items need narrowing. Microsoft does publish numeric breakpoints for Windows apps.\[6\] KDE sets a framework-wide command palette shortcut.\[7\] The 2009 validation study is an industry usability test, not a published paper.\[8\]

Read dates: everything below was read on 25 December 2026 unless the source shows its own date. Budget note: this run's search budget ran out before questions 5 (browser and screen-reader reserved keys) and 6 to 10. Those gaps are listed in section 9.

## 1. Summary

- Buttons are not sentence case everywhere. Microsoft uses sentence case. Apple puts buttons in title-style capitalization, GNOME uses header capitalization for buttons, menu items and tooltips, and KDE uses title case for anything that isn't a sentence, subtitle, tooltip or similar.\[1\]\[2\]\[3\]\[9\]
- Pick capitalization per platform, not per house style. A cross-platform web app can use sentence case, but native macOS, GNOME and KDE builds should follow their own platform.\[10\]
- GNOME and KDE disagree on tooltips: GNOME gives them header capitalization, KDE gives them sentence case.\[1\]\[3\]
- KDE forbids "OK" and "Yes" as button labels. Apple allows "OK" in purely informational alerts.\[11\]\[12\]
- Atlassian has published numbers on whether an MCP server helps an agent. With its MCP server and structured content, agents produced 4.9% more accurate code, 11% fewer errors, ran 34% faster and used 16% fewer tokens. Atlassian itself says this "is not a research paper".\[4\]\[5\]
- In Atlassian's own test, a single DESIGN.md file did worse than its MCP server for production code: about 92% more tokens, and agents tended to re-create components instead of reusing them.\[4\]
- IBM Carbon (hosted, sign in with an IBMid, public preview), GitHub Primer (`@primer/mcp`, runs locally) and Atlassian (`@atlaskit/ads-mcp`, hosted or local) each publish an official MCP server.\[13\]\[14\]\[15\]\[16\]
- Storybook's `@storybook/addon-mcp` serves component docs and story tests to agents at `/mcp` on the dev server. Chromatic can publish that server for remote use, which requires Storybook 10.3 or later and React.\[17\]\[18\]\[19\]
- Figma Code Connect now supports only template files. Its connections also feed context to Figma's MCP server.\[20\]\[21\]
- Microsoft does publish numeric window breakpoints for Windows apps: Small up to 640px, Medium 641 to 1007px, Large 1008px and up, all in effective pixels.\[6\]
- No platform guide read in this run sets Ctrl+K. KDE Frameworks sets Ctrl+Alt+I for its command bar, and Microsoft lists Ctrl+E for search.\[7\]\[22\]
- Microsoft's own Windows pages disagree about Ctrl+E: one says it launches search, another lists it as "Begin editing mode".\[22\]\[23\]
- An empty state must say why it is empty, help people learn, and offer the next action (NN/g, Kaplan, 2021).\[24\] Carbon adds that the empty state replaces the element that would normally show.\[25\]
- To undo an optimistic change the server refuses, keep the confirmed value untouched and layer the optimistic value over it. React 19's `useOptimistic` drops that layer when the action ends, but you must show the error yourself.\[26\]\[27\]
- The 2009 inline-validation evidence comes from one 22-person Etre test of six form variants, published in A List Apart. It was not tested for significance and has not been replicated in a peer-reviewed paper (secondary sources).\[8\]

## 2. Corrections

| # | What we believed | Status | Correct fact | Source |
|---|---|---|---|---|
| C1 | Microsoft's, Google's, Apple's and GNOME's writing guides all ask for sentence-case labels | **Wrong** | Only Microsoft (confirmed) asks for sentence case on UI labels. Apple: buttons use title-style capitalization. GNOME: header capitalization for buttons, switches, menu items and tooltips, and sentence capitalization for check boxes, radio buttons and field labels. KDE: title case except for sentences, subtitles, tooltips, status messages and placeholders. Google not verified this run. | Apple: https://developer.apple.com/design/human-interface-guidelines/buttons ; GNOME: https://developer.gnome.org/hig/guidelines/writing-style.html ; KDE: https://develop.kde.org/hig/text_and_labels/ ; Microsoft: https://learn.microsoft.com/en-us/style-guide/capitalization \[1\]\[2\]\[3\]\[9\] |
| C2 | Several design systems offer an MCP server or rules file, and nobody has measured how much that helps | **Half wrong** | The first half is right: Carbon, Primer and Atlassian ship official MCP servers, and Atlassian ships DESIGN.md files. The second half is wrong: Atlassian published before-and-after figures and a four-way comparison (no context, MCP, skill, DESIGN.md). These are vendor-run, with no sample size, and not independently replicated. | https://www.atlassian.com/blog/ai-at-work/teaching-ai-to-speak-our-design-language ; https://www.atlassian.com/blog/how-we-build/atlassians-design-md-is-here-what-we-learned-testing-portable-design-context-in-practice \[4\]\[5\]\[14\]\[15\]\[28\] |
| C3 | Fluent 2 and Apple's HIG publish no numeric breakpoints | **Needs narrowing** | Microsoft's Windows app design guidance does publish numbers: Small up to 640px, Medium 641–1007px, Large 1008px and up, in effective pixels (page dated 13 July 2026).\[6\] Whether the Fluent 2 site itself lists breakpoints, and the Apple claim, were not checked. | https://learn.microsoft.com/en-us/windows/apps/design/layout/screen-sizes-and-breakpoints-for-responsive-design |
| C4 | Ctrl+K for a command palette is a web-app habit that no platform guideline sets | **Confirmed, with a correction** | No guide read in this run sets Ctrl+K. GNOME's standard shortcut table, as far as it was read, has no palette entry.\[29\] Microsoft maps Ctrl+E to search.\[22\] But KDE Frameworks does ship a platform-wide command bar (KCommandBar) on Ctrl+Alt+I, which apps are told not to change.\[7\] Saying "no platform has a palette shortcut" would be wrong. | https://developer.gnome.org/hig/reference/keyboard.html ; https://docs.kdenlive.org/en/user_interface/shortcuts.html ; https://learn.microsoft.com/en-us/windows/apps/develop/input/keyboard-interactions |
| C5 | Validating when the person leaves a field beats per-keystroke or submit-only validation, per one small 2009 study | **Mostly right; correct the description** | It was not a published study. It was a usability test run by Luke Wroblewski with the agency Etre and reported in A List Apart on 1 September 2009: 22 participants aged 21–49, six versions of a registration form. The best inline version, which validated after the field, had 22% higher success, 22% fewer errors, 31% higher satisfaction and 42% faster completion than the submit-only control. Results were not tested for significance, and the design was criticised because each participant saw several forms. Edward Scott of the Baymard Institute (9 January 2024) reports that "31% of sites don't have any inline validation at all". Baymard advises against validating too early and says an error should disappear as soon as the input is fixed. | Secondary: https://lainagency.com/resources/website-forms-that-convert ; https://uxuiprinciples.com/en/principles/input-validation-timing-law ; Baymard: https://baymard.com/research-articles/inline-form-validation ; original: Wroblewski, "Inline Validation in Web Forms", A List Apart, 1 Sep 2009, https://alistapart.com/article/inline-validation-in-web-forms/ (quoted via secondary, not opened directly: "test 22 average users on six variations") |
| C6 | Carbon, Primer, Atlassian and USWDS each publish usage guidance per component | **Partly confirmed** | Carbon publishes pattern-level usage guidance, such as its empty states page. Some patterns have no exported component and are delivered as example recipes.\[30\] Primer's MCP exposes "guidance for a Primer pattern". Atlassian's schemas "cover usage, code examples, props, content standards". USWDS was not verified this run. | https://www.carbondesignsystem.com/building-blocks/core/patterns/empty-states ; https://primer.style/product/getting-started/foundations/mcp/ ; https://www.atlassian.com/blog/ai-at-work/teaching-ai-to-speak-our-design-language \[5\]\[14\]\[25\]\[31\] |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| F1 | Microsoft UI label case | Sentence case | https://learn.microsoft.com/en-us/style-guide/capitalization | "Microsoft style uses sentence-style capitalization." | read 25 Dec 2026\[9\] |
| F2 | Apple button case | Title-style | https://developer.apple.com/design/human-interface-guidelines/buttons | "Using title-style capitalization, consider starting the label with a verb…" | read 25 Dec 2026\[2\] |
| F3 | Apple: case elsewhere is a choice | Choose per element type and stay consistent | https://developer.apple.com/design/human-interface-guidelines/writing | "Adopt capitalization rules that align with your app's style…" | read 25 Dec 2026\[32\] |
| F4 | Apple alert buttons | Title-style, no ending punctuation; "OK" only in informational alerts | https://developer.apple.com/design/human-interface-guidelines/alerts | "use title-style capitalization and no ending punctuation" | read 25 Dec 2026\[11\] |
| F5 | GNOME header capitalization scope | Buttons, switches, menu items, tooltips | https://developer.gnome.org/hig/guidelines/writing-style.html | "such as button labels, switch labels, menu items and tooltips" | read 25 Dec 2026\[1\] |
| F6 | GNOME sentence capitalization scope | Check boxes, radio buttons, sliders, text entries, field labels | https://developer.gnome.org/hig/guidelines/writing-style.html | "labels that form sentences or that run on to other text" | read 25 Dec 2026\[1\] |
| F7 | GNOME button labels | Imperative verbs, header capitalization | https://developer.gnome.org/hig/patterns/controls/buttons.html | "Button labels should use imperative verbs, using header capitalization." | read 25 Dec 2026\[33\] |
| F8 | KDE default case | Title case unless the text is a sentence, subtitle, tooltip, status or placeholder | https://develop.kde.org/hig/text_and_labels/ | "Otherwise, use title case." | read 25 Dec 2026\[3\] |
| F9 | KDE "OK"/"Yes" | Banned as button labels | https://develop.kde.org/hig/text_and_labels/ (read via a mirror) | "'OK' and 'Yes' are never acceptable button labels!" | read 25 Dec 2026\[12\] |
| F10 | Windows breakpoints | Small up to 640px; Medium 641–1007px; Large 1008px and up (effective px) | https://learn.microsoft.com/en-us/windows/apps/design/layout/screen-sizes-and-breakpoints-for-responsive-design | "Medium (641px to 1007px)" | ms.date 13 Jul 2026\[6\] |
| F11 | Windows layout grid | Multiples of 4 epx | same | "should always be in multiples of 4 epx" | 13 Jul 2026 |
| F12 | Windows accelerators documentation | In menus, tooltips and Help only | https://learn.microsoft.com/en-us/windows/apps/develop/input/keyboard-interactions | "documented only in menus, tooltips, and Help" | read 25 Dec 2026\[22\] |
| F13 | Ctrl+E meaning (conflict) | "launches search" vs "Begin editing mode" | keyboard-interactions page; https://learn.microsoft.com/en-us/windows/apps/develop/input/keyboard-accelerators | "Ctrl + E key anywhere in Microsoft Edge…launches search" / "Begin editing mode" | read 25 Dec 2026\[22\]\[23\] |
| F14 | GNOME shortcuts dialog / preferences | Ctrl+? / Ctrl+, | https://developer.gnome.org/hig/reference/keyboard.html | "Opens the keyboard shortcuts dialog." | read 25 Dec 2026\[29\] |
| F15 | KDE command bar | Ctrl+Alt+I, set by KDE Frameworks | https://docs.kdenlive.org/en/user_interface/shortcuts.html | "The shortcut is defined by KDE-Framework, so do not change it." | Kdenlive 26.12 manual\[7\] |
| F16 | Atlassian MCP effect | +4.9% accuracy, −11% errors, 34% faster, −16% tokens, −26% tool calls | https://www.atlassian.com/blog/ai-at-work/teaching-ai-to-speak-our-design-language | "produced 4.9% more accurate code, generated 11% fewer errors" | undated; read 25 Dec 2026\[5\] |
| F17 | Atlassian DESIGN.md vs MCP | No context ~5% / MCP ~80% / skill ~80% / DESIGN.md ~30% design-system context; tokens 4.20M / 3.75M / 4.43M / 7.21M | https://www.atlassian.com/blog/how-we-build/atlassians-design-md-is-here-what-we-learned-testing-portable-design-context-in-practice | "required ~92% more tokens" | undated (a month after Team '26); read 25 Dec 2026\[4\] |
| F18 | Atlassian caveat | Not conclusive | same | "this blog is not a research paper" | same\[4\] |
| F19 | Carbon MCP | Hosted at mcp.carbondesignsystem.com/mcp, sign in with IBMid | https://www.carbondesignsystem.com/getting-started/carbon-mcp/onboarding-and-setup | "sign in with your IBMid when prompted" | read 25 Dec 2026\[16\] |
| F20 | Carbon MCP roadmap | Patterns context; v10→v11 agentic migration | https://carbondesignsystem.com/developing/carbon-mcp/overview/ | "Agentic Carbon migration from Carbon v10 to v11." | read 25 Dec 2026\[34\] |
| F21 | Primer MCP | Local stdio server; tools include `lint_css`, `get_pattern`, `find_tokens` | https://primer.style/product/getting-started/foundations/mcp/ | "Checks CSS for Primer token usage." | read 25 Dec 2026\[14\] |
| F22 | Primer MCP runtime | Node.js 20+; version 1.1.4 | https://www.npmjs.com/package/@primer/mcp | "Node.js 20 or newer is required." | read 25 Dec 2026\[35\] |
| F23 | Primer Brand MCP runtime | Node.js 24+ | https://primer.github.io/brand/introduction/mcp/ | "The MCP server requires Node.js 24 or later." | read 25 Dec 2026\[36\] |
| F24 | Atlassian ADS MCP | Hosted https://mcp.atlassian.com/v1/ads/public/mcp, or `npx -y @atlaskit/ads-mcp` | https://www.npmjs.com/package/@atlaskit/ads-mcp | "The official Model Context Protocol (MCP) server for the Atlassian Design System." | read 25 Dec 2026\[13\]\[28\] |
| F25 | Storybook MCP publishing | Needs Storybook 10.3+ and React | https://www.chromatic.com/docs/storybook-mcp/ | "you need to use Storybook 10.3 or later and React" | read 25 Dec 2026\[17\]\[18\] |
| F26 | Code Connect | Template files only | https://developers.figma.com/docs/code-connect/html/ | "Template files are now the only actively maintained way of using Code Connect." | read 25 Dec 2026\[20\] |
| F27 | Code Connect and MCP | Connections enrich Figma MCP context | https://developers.figma.com/docs/code-connect | "enhance the Figma MCP server's ability to guide AI agents" | read 25 Dec 2026\[21\] |
| F28 | NN/g empty states | Status, learning cues, direct pathways | https://www.nngroup.com/articles/empty-state-interface-design/ | "Totally empty states cause confusion about how and whether the system is working." | 19 Sep 2021\[24\] |
| F29 | Carbon empty states | Replace the missing element; three types | https://www.carbondesignsystem.com/building-blocks/core/patterns/empty-states | "Empty states should replace the element that would ordinarily show" | read 25 Dec 2026\[25\]\[30\] |
| F30 | Wroblewski/Etre 2009 | n=22, six variants, +22% success, −42% time | secondary: https://uxuiprinciples.com/en/principles/input-validation-timing-law ; original: https://alistapart.com/article/inline-validation-in-web-forms/ (not opened directly) | "22 participants aged 21-49 completed six versions of a registration form" | 1 Sep 2009 (original) |

## 4. Findings

### 4.1 Design systems at scale (Priority 1)

**What each holds, from what this run could verify.**

- **IBM Carbon.** Publishes pattern pages as well as components. Its empty states page covers types, layout and "in-depth" alternatives such as starter content.\[25\] Some patterns have no exported component.\[30\] A Carbon issue opened on 15 July 2026 delivers empty states as "composable example recipes" under `packages/react/src/examples/EmptyState/` rather than as package exports (https://github.com/carbon-design-system/carbon/issues/22705). \[31\] For consistency, the Carbon MCP server includes a `code_audit` tool that "Checks code against Carbon guidelines (tokens, component usage, accessibility, layout)". That tool list comes from a secondary directory (https://www.developersdigest.tech/mcp-servers/ibm-carbon-mcp); Carbon's own overview promises "Higher quality code generation".\[34\]\[37\]
- **GitHub Primer.** Its MCP server exposes component lists, patterns, token lookup and a `lint_css` token checker.\[14\] A secondary audit reports that primer/react carries a `.github/copilot-instructions.md`, and that its `.vscode/mcp.json` "pre-wires four servers (github, playwright, primer, primer-storybook)" (https://state-of-ai-in-design-systems.netlify.app/systems/primer-github, secondary).\[38\] GitHub also keeps a design-system benchmark harness, primer/agent-eval: a pull request on 5 December 2026 copies `@primer/mcp` into benchmark sandboxes (https://github.com/primer/agent-eval/pull/560). \[39\] **Its results were not found published.**
- **Atlassian.** All guidance lives as TypeScript schemas "for Atlassian Design System components, icons, tokens, lint rules, and foundational guidelines". The MCP server, the skill and the DESIGN.md files are all generated from them.\[5\] Atlassian also pairs agents with lint rules, which "enforce quality frontend coding standards for humans and agents alike with no token spend at all".\[4\]
- **USWDS and GOV.UK.** Their inventories, contribution criteria and lint and visual-test setups were not verified this run (see section 9). A subagent recalled from memory that GOV.UK's contribution bar requires evidence that a component is useful and unique. That is unverified, so it is not given as fact here.

**What goes wrong without one (published evidence).** The only direct evidence found is Atlassian's. Before structured content existed, "Agents find outdated patterns, miss accessibility requirements, or invent components that don't exist in our system".\[5\] In its test, agents given only a design summary (DESIGN.md) were "more likely to re-create components rather than use the existing system".\[4\] Independent, peer-reviewed evidence on human teams was not found.

**What a team of one to three should copy (recommendation).** Do these, in this order:
1. Write one machine-readable inventory, a single file or folder, holding each component's purpose, props, do and don't rules, and content rules. This is the core of Atlassian's "structured content" idea, scaled down.
2. Enforce tokens and component use with lint, not prose. Primer's `lint_css` and Atlassian's lint rules both show the pattern.
3. Keep a Storybook. With `@storybook/addon-mcp` it doubles as the agent's catalog.\[17\]
4. Skip a hosted MCP server unless the system is reused across repositories. Atlassian's own numbers show a skill achieving the same ~80% design-system context as its MCP, at slightly higher token cost.\[4\]

### 4.2 Keeping AI-written screens consistent (Priority 2)

| Item | What it is | Current version (unverified unless stated) | Notes |
|---|---|---|---|
| Carbon MCP | Hosted remote server, IBMid sign-in, public preview, plus a "carbon-builder" skill | issue-tracker repo v1.11.0, 2 Jul 2026 (secondary) | "Installing the skill does not configure the Carbon MCP server." Source not public, per a secondary audit.\[15\]\[16\] |
| `@primer/mcp` | Local stdio server | 1.1.4 (npm page); 1.1.2 released 23 Oct 2026 | Node 20+\[35\]\[40\] |
| `@primer/brand-mcp` | Primer Brand (marketing pages) server, with a `primer_brand_review` tool | not found | Node 24+\[36\] |
| `@atlaskit/ads-mcp` | Hosted or local server; tools such as `ads_plan` and `ads_analyze_a11y` | 3.0.3 per npm org page snippet, about late Dec 2026 (unverified) | Atlassian also publishes DESIGN.md at atlassian.design/DESIGN.md\[4\]\[41\]\[42\] |
| Storybook `@storybook/addon-mcp` | MCP server inside the Storybook dev server at `/mcp` | 11.1.0 per an npm snippet, which conflicts with core 11.1 still being alpha\[17\] | Core storybook: 10.6.11 released 17 Dec 2026; 11.0.x stable line exists (unverified); 11.1.0-alpha in progress\[19\]\[43\]\[44\]\[45\] |
| Figma Code Connect (`@figma/code-connect`) | Maps Figma components to code; CLI or in-Figma UI | 2.1.1, 23 Nov 2026 (GitHub, year inferred); a snippet suggests 2.2.0 in mid-December | 2.0.0 (18 Aug 2026) made template files the only maintained format\[46\]\[47\]\[48\] |

Storybook's MCP repository itself warns that the project is "experimental and under active development. APIs and architecture may change" (https://github.com/storybookjs/mcp). \[49\] That repository's README now says "This repository has moved to storybookjs/storybook as of Storybook v10.6.0", and GitHub marks it as a public archive. GitHub's pages give two different archive dates: 10 November 2026 on the repository page and 7 September 2026 on the releases page. **Measurement:** see C2. Atlassian's figures are the only ones found. Storybook and Chromatic claim better quality and fewer tokens, but no figures were found on their pages.\[17\]\[50\]

### 4.3 Empty, offline, partly loaded and optimistic states (Priority 3)

- **NN/g** (Kate Kaplan, 19 September 2021) gives three uses: communicate system status, give learning cues, and provide direct pathways. Its key warning: "Totally empty states cause confusion about how and whether the system is working."\[24\]
- **Carbon** sorts empty states into three types: no data, user action, and error management. It says they "should replace the element that would ordinarily show".\[25\]\[30\]\[51\]
- **Contested: should the main action sit inside the empty state?** An older Carbon experimental page said: "Don't include the primary call to action in the empty space" (https://carbon-website-git-fork-aagonzales-dialog-pattern.carbon-design-system.vercel.app/experimental/empty-state-pattern, a preview build).\[52\] NN/g recommends "direct pathways (i.e., links)" inside the empty state.\[24\] Material 1 advised against wording the tagline as a call to action (secondary: https://www.mocmallen.com/blog/designing-the-empty-state). \[51\] The current Carbon page was not read far enough to settle which side it takes now.
- **Offline and partly loaded states.** GOV.UK, Material, Apple and Carbon guidance was **not found** this run.
- **Undoing an optimistic change.** Keep the server-confirmed value as the base, apply the optimistic value as a temporary layer, and leave the base unchanged when the request fails.\[27\] In React 19, `useOptimistic` discards the layer when the action ends, but "it doesn't surface the error for you" (secondary: https://dev.to/whoffagents/react-19-useoptimistic-the-complete-guide-for-production-saas-3flf). \[26\] The rollback only works if the action actually throws or leaves the base unchanged. Returning an error object while having already updated the base leaves the screen wrong (secondary: https://www.machinelearningx.com/reactjs/react-19-useoptimistic-rollback-error). \[27\]\[53\] The official react.dev reference for `useOptimistic` (v19.3) says the optimistic state "is equal to `value` unless an Action is pending". It also has a section titled "Optimistic delete with error recovery".

### 4.4 Words on the screen (Priority 4)

| Guide | Buttons | Labels/fields | Tooltips | Other |
|---|---|---|---|---|
| Microsoft | Sentence case | Sentence case | Sentence case | Its own summary invites "contractions" (secondary: https://medium.com/ux-pulse/microsofts-writing-style-guide-simplified-for-tech-writers-2b6f947fb93c) \[9\]\[54\] |
| Apple | Title-style, starting with a verb | Your choice per element type | not found | "Title case is generally considered formal, while sentence case is more casual."\[2\]\[32\] |
| GNOME | Header capitalization, imperative verbs | Sentence capitalization | Header capitalization | Header capitalization capitalizes words of four or more letters, and verbs of any length\[1\]\[33\] |
| KDE | Title case, imperative mood | Sentence case for checkbox, radio and combobox labels (per the HIG via a KDE Discuss summary) | Sentence case | No "OK"/"Yes" buttons\[3\]\[12\]\[55\] |
| Google | not verified | not verified | not verified | not verified |
| GOV.UK | not verified | not verified | not verified | not verified |

**Where they disagree.** On case, Microsoft is on one side and Apple, GNOME and KDE on the other. GNOME and KDE also split on tooltips. Apple accepts "OK" in informational alerts, while KDE bans "OK" outright.\[1\]\[2\]\[3\]\[9\]\[11\]\[12\]

### 4.5 Keyboard-first use (Priority 5)

- **GNOME**: Ctrl+W close, Ctrl+Q quit, F1 help, F9 side pane, F10 menu, Ctrl+? shortcuts dialog, Ctrl+, preferences, and the usual edit keys.\[29\]
- **Windows**: an accelerator table that includes Ctrl+E, Ctrl+H, F2 rename, F5 or Ctrl+R refresh. Microsoft says accelerators are "intended to be memorized" and documented in menus and tooltips.\[22\]\[56\]
- **KDE**: Ctrl+Alt+I opens KCommandBar, which lists menu actions and shows each one's shortcut.\[57\]
- **Command palettes**: no platform guide read sets Ctrl+K. The Ctrl+Shift+P palette in VS Code and Windows Terminal is an app convention: a KDE bug report notes "Warp Terminal, VScode, and Windows terminal all use 'ctrl-shift-p'" (https://www.mail-archive.com/kde-bugs-dist@kde.org/msg1063714.html, secondary).\[58\]
- **Not found**: macOS standard shortcuts, and which key combinations a web page must leave to the browser or screen reader.
- **Showing shortcuts**: show them next to menu items and in tooltips (Microsoft), in a Ctrl+? dialog (GNOME), and inside the palette results (KDE).\[22\]\[29\]\[57\]

### 4.6–4.10 Standard questions

Only partly reached. Q6: Windows breakpoints (F10, F11). Q7: the Wroblewski/Etre test (C5, F30). Everything else is under section 9.

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| @primer/mcp | Primer context for agents | 1.1.4 | not verified (after 1.1.2 on 23 Oct 2026) | `npx @primer/mcp@latest` | not verified (primer/react repo) | https://www.npmjs.com/package/@primer/mcp \[14\]\[35\]\[40\] |
| @primer/brand-mcp | Primer Brand context and review | not found | not found | `npx @primer/brand-mcp@latest` | not verified | https://primer.github.io/brand/introduction/mcp/ \[36\] |
| @atlaskit/ads-mcp | Atlassian Design System context | 3.0.3 (unverified) | ~late Dec 2026 (unverified) | `npx -y @atlaskit/ads-mcp` or remote URL | not verified | https://www.npmjs.com/package/@atlaskit/ads-mcp \[13\]\[41\] |
| Carbon MCP | Carbon docs, code and audit | hosted; repo v1.11.0 (secondary) | 2 Jul 2026 (secondary) | add `https://mcp.carbondesignsystem.com/mcp` as a remote server | no license file in repo (secondary) | https://www.carbondesignsystem.com/getting-started/carbon-mcp/onboarding-and-setup \[15\]\[16\] |
| @storybook/addon-mcp | Components and story tests for agents | 11.1.0? (conflicting) | not verified | `npx storybook add @storybook/addon-mcp` | not verified | https://www.chromatic.com/docs/storybook-mcp/ \[17\]\[43\] |
| @figma/code-connect | Figma↔code mapping | 2.1.1 (2.2.0 possible) | 23 Nov 2026 | `npm install --global @figma/code-connect@latest` | not verified | https://github.com/figma/code-connect \[47\]\[59\] |
| @carbon/react | Carbon components | 1.122.1 (unverified) | ~mid-Dec 2026 | `npm i @carbon/react` | Apache-2.0 (secondary) | subagent: npm snippet\[60\] |
| @primer/react | Primer components | 38.50.0 | 16 Dec 2026 (third-party tracker) | `npm i @primer/react` | not verified | https://releasealert.dev/npmjs/@primer/react \[61\] |
| govuk-frontend | GOV.UK components | 6.6.0 (newer not checked) | 15 Oct 2026 | `npm i govuk-frontend` | not verified | https://github.com/alphagov/govuk-frontend/releases \[62\] |
| uswds | USWDS components | 3.14.0 | not captured | `npm i @uswds/uswds` (name not verified) | not verified | https://github.com/uswds/uswds/releases \[63\] |

Every version above that is not marked as read directly should be confirmed with `npm view <pkg> version time --json` before it goes into a module.

## 6. Changing in the next 12 months

- **Carbon v2.** `@carbon/react` 2.0.0-alpha.0 to alpha.3 were published from 29 September to 1 October 2026 (Snyk index, via subagent).\[64\] No stable date or v1 end-of-support date was found. **Flag: watch for a v1 to v2 migration.** Carbon MCP already lists agentic v10 to v11 migration as planned.\[34\]
- **Carbon MCP** is in public preview, so its tools and authentication may change.\[15\]\[65\]
- **GOV.UK Frontend** release notes (alphagov/govuk-frontend on GitHub) say support for @import will be deprecated "in a future 6.x release" and removed entirely "in our next major release, v.7.0". The same notes point out that Dart Sass deprecated @import in v1.88.0 and will remove it in Dart Sass v3.0.0. **Flag: move from @import to @use.**
- **Storybook 11.1** is in alpha (unverified). The MCP addon is labelled experimental.\[45\]\[49\]
- **Figma Code Connect 2.x** removed parser-based files on 17–18 August 2026. Any remaining `figma.connect()` parser files need `npx figma connect migrate`.\[66\]\[67\]
- No end-of-support dates within 12 months were found for Primer, Atlassian ADS MCP or USWDS.

## 7. Common mistakes, including those AI coding assistants make

1. **Applying sentence case to native macOS, GNOME or KDE buttons** because "all the big guides say so". See C1. Assistants trained heavily on Microsoft and Material content make this mistake by default.
2. **Re-implementing components from a design spec instead of importing them.** Atlassian found that DESIGN.md-guided agents "re-create components".\[4\]
3. **Inventing components or props.** Atlassian: agents "invent components that don't exist in our system".\[5\] Fix: give the agent an MCP server, a skill, or Storybook MCP docs.
4. **Showing an empty state while data is still loading.** NN/g's system-status guideline addresses exactly this. Show loading until the request finishes.\[68\]\[69\]
5. **Silent optimistic rollback.** The UI snaps back with no message, or a returned (not thrown) error leaves the optimistic value stuck (secondary sources in 4.3).\[53\]\[70\]
6. **Overriding standard shortcuts.** For example, reusing Ctrl+E inconsistently. Even Microsoft's own pages conflict (F13). Map your actions to the platform table first.
7. **Quoting "22% more conversions" from the 2009 form test.** It measured lab success rate on one form with 22 people, not abandonment in the wild (secondary: https://ivyforms.com/blog/the-form-validation-css-almost-nobody-uses/). \[71\]

## 8. Sources and licenses

Licenses marked "not verified" were not checked against a LICENSE file this run. Where a license is not verified, the safe default for an Apache-2.0 repository is: short quotation (under 15 words) with title, URL and date; paraphrase freely with attribution; do not copy code.

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| Microsoft Learn (Style Guide, Windows apps docs) | not verified (MicrosoftDocs repos are public on GitHub) | Yes, brief | Yes | Only after checking repo LICENSE | "Microsoft, <page title>, learn.microsoft.com, <date>" |
| Apple HIG | Apple copyright, no open license found | Yes, brief (fair use) | Yes | No | "Apple Human Interface Guidelines, <page>" |
| GNOME HIG | not verified | Yes, brief | Yes | n/a | "GNOME Human Interface Guidelines, <page>" |
| KDE HIG | not verified | Yes, brief | Yes | n/a | "KDE Human Interface Guidelines, Text and labels" |
| NN/g articles | NN/g copyright | Yes, brief | Yes | n/a | "Kate Kaplan, NN/g, 19 Sep 2021" |
| Atlassian blog posts | Atlassian copyright | Yes, brief | Yes | n/a | "Atlassian, <post title>, atlassian.com" |
| Carbon website / carbon repo | Apache-2.0 (secondary report) | Yes | Yes | Yes, keeping the NOTICE and license | "IBM Carbon Design System, Apache-2.0" |
| Carbon MCP repo | no license file (secondary) | Brief only | Yes | No | "IBM Carbon MCP docs" |
| Primer docs / @primer/mcp | not verified | Yes, brief | Yes | Only after checking LICENSE | "GitHub Primer, primer.style" |
| Storybook / Chromatic docs | not verified | Yes, brief | Yes | Only after checking LICENSE | "Storybook docs" / "Chromatic docs" |
| Figma Code Connect docs and repo | not verified | Yes, brief | Yes | Only after checking LICENSE | "Figma, Code Connect docs" |
| Kdenlive manual | not verified | Yes, brief | Yes | n/a | "Kdenlive 26.12 Manual" |
| Secondary blogs (dev.to, uxuiprinciples, lainagency, mocmallen, state-of-ai-in-design-systems) | various, not verified | Avoid; cite as secondary | Yes, labelled "secondary" | No | Name the author or site, plus the URL |

## 9. Not found, contested, not covered

**Not found (this run):**
- USWDS and GOV.UK inventories, contribution criteria, lint and visual-test setup.
- GOV.UK and Google writing rules on contractions and case. The subagent's recollections are unverified and deliberately not used.
- Offline and partly loaded state guidance from GOV.UK, Material, Apple and Carbon.
- macOS standard shortcuts.
- Which key combinations web pages must leave to browsers or screen readers.
- Whether the Fluent 2 site and Apple's HIG publish breakpoints.
- Published results from primer/agent-eval.
- Licenses for most sources.
- Exact release dates for several packages (section 5).

**Contested:**
- Whether the primary action belongs inside an empty state. Older Carbon draft and Material 1 say no; NN/g says yes, via direct pathways (4.3).\[24\]
- What Ctrl+E means on Windows: search or begin editing (F13).\[22\]\[23\]
- Tooltip case: header capitalization in GNOME, sentence case in KDE (4.4).
- The `@storybook/addon-mcp` version number (section 4.2).

**Not covered** (search budget exhausted):
- Q5, in part: browser and screen-reader reserved keys.
- Q6: Fluent, Apple, GNOME and KDE window classes beyond the Windows numbers, and dense tables.
- Q7: NN/g and Baymard on required or optional marking, error placement, one column against two.
- Q8: what's-new notices, gradual rollout, a way back to the old layout.
- Q9: sorting, filtering, bulk actions, pagination against infinite scroll.
- Q10: how NVDA, JAWS, Narrator and VoiceOver announce popovers, command-invoked `<dialog>` and `appearance: base-select`.

## Sources

1. [Writing Style - GNOME Human Interface Guidelines](https://developer.gnome.org/hig/guidelines/writing-style.html)
2. [Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons)
3. [Text and labels](https://develop.kde.org/hig/text_and_labels/)
4. <https://www.atlassian.com/blog/how-we-build/atlassians-design-md-is-here-what-we-learned-testing-portable-design-context-in-practice>
5. <https://www.atlassian.com/blog/ai-at-work/teaching-ai-to-speak-our-design-language>
6. [Screen sizes and breakpoints for responsive design - Windows apps](https://learn.microsoft.com/en-us/windows/apps/design/layout/screen-sizes-and-breakpoints-for-responsive-design)
7. [Keyboard Shortcuts — Kdenlive 26.12 Manual](https://docs.kdenlive.org/en/user_interface/shortcuts.html)
8. [Website Forms That Convert: What the Evidence Says](https://lainagency.com/resources/website-forms-that-convert)
9. [Capitalization - Microsoft Style Guide](https://learn.microsoft.com/en-us/style-guide/capitalization)
10. [Sentence Case vs Title Case in UI: What the Major Design Systems Actually Do — TYPENORM](https://typenorm.com/articles/sentence-case-vs-title-case-in-ui)
11. [Alerts](https://developer.apple.com/design/human-interface-guidelines/alerts)
12. [Text and labels](http://develop-kde-org.melissaautumn.com/hig/text_and_labels/)
13. [Atlassian Design System · State of AI in Design Systems](https://state-of-ai-in-design-systems.netlify.app/systems/atlassian-design-system)
14. [MCP server](https://primer.style/product/getting-started/foundations/mcp/)
15. [Carbon Design System · State of AI in Design Systems](https://state-of-ai-in-design-systems.netlify.app/systems/carbon-design-system)
16. [Onboarding and setup](https://www.carbondesignsystem.com/getting-started/carbon-mcp/onboarding-and-setup)
17. [Publish your Storybook MCP • Chromatic docs](https://www.chromatic.com/docs/storybook-mcp/)
18. [Storybook MCP for React](https://storybook.js.org/blog/storybook-mcp-for-react/)
19. [Storybook MCP: your components as agent context · UI Verify](https://uiverify.ai/blog/storybook-mcp)
20. [Connecting Web components](https://developers.figma.com/docs/code-connect/html/)
21. [code connect](https://developers.figma.com/docs/code-connect)
22. [Keyboard interactions - Windows apps](https://learn.microsoft.com/en-us/windows/apps/develop/input/keyboard-interactions)
23. [Keyboard accelerators - Windows apps](https://learn.microsoft.com/en-us/windows/apps/develop/input/keyboard-accelerators)
24. [Designing Empty States in Complex Applications: 3 Guidelines](https://www.nngroup.com/articles/empty-state-interface-design/)
25. [Empty states](https://www.carbondesignsystem.com/building-blocks/core/patterns/empty-states)
26. [React 19 useOptimistic: The Complete Guide for Production SaaS - DEV Community](https://dev.to/whoffagents/react-19-useoptimistic-the-complete-guide-for-production-saas-3flf)
27. [React 19 useOptimistic: Roll Back UI After an API Error](https://www.machinelearningx.com/reactjs/react-19-useoptimistic-rollback-error)
28. [@atlaskit/ads-mcp - npm](https://www.npmjs.com/package/@atlaskit/ads-mcp)
29. [Standard Keyboard Shortcuts - GNOME Human Interface Guidelines](https://developer.gnome.org/hig/reference/keyboard.html)
30. [Empty state across 3 design systems · Interfaces Institute](https://interfaces.institute/gallery/status/empty-state/)
31. [\[Empty States\] Dev implementation Products library (React and WC) · Issue #22705 · carbon-design-system/carbon · GitHub](https://github.com/carbon-design-system/carbon/issues/22705)
32. [Writing](https://developer.apple.com/design/human-interface-guidelines/writing)
33. [Buttons - GNOME Human Interface Guidelines](https://developer.gnome.org/hig/patterns/controls/buttons.html)
34. [Overview](https://carbondesignsystem.com/developing/carbon-mcp/overview/)
35. [@primer/mcp - npm](https://www.npmjs.com/package/@primer/mcp)
36. [MCP server - Primer](https://primer.github.io/brand/introduction/mcp/)
37. [Carbon MCP server: URL, Auth and Tools (2026)](https://www.developersdigest.tech/mcp-servers/ibm-carbon-mcp)
38. [Primer · State of AI in Design Systems](https://state-of-ai-in-design-systems.netlify.app/systems/primer-github)
39. [chore: copy installed Primer MCP server into benchmark sandboxes by joshblack · Pull Request #560 · primer/agent-eval · GitHub](https://github.com/primer/agent-eval/pull/560)
40. [Release @primer/mcp@1.1.2 · primer/react · GitHub](https://github.com/primer/react/releases/tag/%40primer/mcp%401.1.2)
41. [npm](https://www.npmjs.com/org/atlaskit)
42. [@atlaskit/ads-mcp](https://npm.io/package/@atlaskit/ads-mcp)
43. [@storybook/addon-mcp - npm](https://www.npmjs.com/package/@storybook/addon-mcp)
44. [storybookjs/storybook on GitHub](https://releasealert.dev/github/storybookjs/storybook)
45. [Releases · storybookjs/storybook · GitHub](https://github.com/storybookjs/storybook/releases)
46. [@figma/code-connect - npm](https://www.npmjs.com/package/@figma/code-connect)
47. [Releases · figma/code-connect · GitHub](https://github.com/figma/code-connect/releases)
48. [Code Connect](https://help.figma.com/hc/en-us/articles/23920389749655-Code-Connect)
49. [GitHub - storybookjs/mcp: 🤖 · GitHub](https://github.com/storybookjs/mcp)
50. [Supercharge Your Design System with LLMs and Storybook MCP](https://tympanus.net/codrops/2025/12/09/supercharge-your-design-system-with-llms-and-storybook-mcp/)
51. [Moc Mallen Blog](https://www.mocmallen.com/blog/designing-the-empty-state)
52. [Empty state pattern](https://carbon-website-git-fork-aagonzales-dialog-pattern.carbon-design-system.vercel.app/experimental/empty-state-pattern)
53. [React 19 useOptimistic: Build Instant UI Without Waiting for the Server - DEV Community](https://dev.to/whoffagents/react-19-useoptimistic-build-instant-ui-without-waiting-for-the-server-5a7k)
54. [Microsoft’s Writing Style Guide Simplified for Tech Writers](https://medium.com/ux-pulse/microsofts-writing-style-guide-simplified-for-tech-writers-2b6f947fb93c)
55. [KDE's HIG: Title Case in Greek Localization - Development - KDE Discuss](https://discuss.kde.org/t/kdes-hig-title-case-in-greek-localization/21216)
56. [Keyboard accelerators - Windows apps](https://docs.microsoft.com/en-gb/windows/apps/design/input/keyboard-accelerators)
57. [Find menu items in KDE apps easily with KCommandBar - Tips and Tricks - KDE Discuss](https://discuss.kde.org/t/find-menu-items-in-kde-apps-easily-with-kcommandbar/773)
58. [\[konsole\] \[Bug 505221\] New: kcommandbar shortcut is not configurable](https://www.mail-archive.com/kde-bugs-dist@kde.org/msg1063714.html)
59. [Figma Code Connect — Firefox Source Docs documentation](https://firefox-source-docs.mozilla.org/browser/components/storybook/docs/README.figma-code-connect.stories.html)
60. [@carbon/react - npm](https://www.npmjs.com/package/@carbon/react/v/1.33.0)
61. [@primer/react on NPM](https://releasealert.dev/npmjs/@primer/react)
62. [Releases · alphagov/govuk-frontend · GitHub](https://github.com/alphagov/govuk-frontend/releases)
63. [Releases · uswds/uswds · GitHub](https://github.com/uswds/uswds/releases)
64. [@carbon/react](https://security.snyk.io/package/npm/%40carbon%2Freact)
65. [Carbon: the open-source design system that shipped an MCP server](https://identityforge.io/learn/carbon-design-system)
66. [Figma Code Connect, End to End. In August 2026, Code Connect v2.0…](https://levelup.gitconnected.com/figma-code-connect-end-to-end-a5bf972d4386?gi=f47c1dd6328f)
67. [CLI reference](https://developers.figma.com/docs/code-connect/cli-reference/)
68. [Empty state — TYPENORMSchool Library — TYPENORM](https://typenorm.com/school/library/patterns/empty-state)
69. [How to Design Empty and No-Results States](https://open-design.ai/blog/empty-states-vs-no-results/)
70. [useOptimistic + useActionState: React 19 Killed 50 Lines of My Boilerplate - DEV Community](https://dev.to/vitalii_6f4b1c4e619379ee6/useoptimistic-useactionstate-react-19-killed-50-lines-of-my-boilerplate-54ee)
71. [The Form Validation CSS Almost Nobody Uses: 0.2% of Chrome Page Loads](https://ivyforms.com/blog/the-form-validation-css-almost-nobody-uses/)
