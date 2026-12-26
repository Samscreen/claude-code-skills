# Verification: R02b documentation and Markdown follow-up (2026-12-26)

The owner ran prompt version 2 on claude.ai and attached the report on 2026-12-26. The claims that
reached `markdown-linting`, `docs-for-people-and-agents`, `documentation` or `markdown-format` were
checked at their sources the same day, and each has a fact row in its module. The report below is
unedited.

| Claim | Status | Checked against (2026-12-26) |
|---|---|---|
| markdownlint-cli2 0.25.0 is current, of 2026-12-18 | verified | npm registry, changelog |
| It carries markdownlint library 0.40.0 | contradicted: it's 0.42.2 | npm registry; the tool's own banner |
| Floor for the denial-of-service fixes | verified as 0.24.0 | markdownlint changelog 0.42.0 (npm: markdownlint-cli2 0.24.0 is the first with it and with markdown-it 15.0.3) |
| Still open: markdown-it 15.2.1 (2026-12-23) fixes more slow parsing; 0.25.0 pins 15.0.3 | verified | markdown-it changelog, npm |
| Node 22 needed | verified | npm `engines` |
| markdownlint-cli2 runs `.cjs`/`.mjs` configuration it finds; `--no-modules` stops it | verified, and run both ways | README; a planted module |
| The report's rule numbers for each house rule | verified, each planted | Rules.md, runs |
| The VS Code extension turns MD013 off by default | verified; not used | its README |
| MD013's URL exemption is "by design" | contradicted in part: only an overflow with no space after it, or a line that's all link | Rules.md, runs |
| Nothing built in checks sentence case, heading depth or list depth | verified for markdownlint; rumdl has MD063 for heading case (not tried on house rules) | Rules.md, `rumdl rule` |
| rumdl is at 0.4.1 or 0.4.2 with 95 rules | contradicted: 0.4.4 of 2026-12-23, 96 rules | PyPI, README |
| rumdl below 0.4.4 could delete files outside the repository | verified (the report missed it) | rumdl changelog, GHSA-295v-wm9h-qg3w |
| lychee 0.24.2, its action 2.9.0 | verified | `git ls-remote` |
| GFM spec is 0.29, 2019-04-06, without alerts | verified | github.github.com/gfm |
| GitHub: no nested alerts, one or two an article | verified | GitHub Docs |
| GitLab draws alerts since 17.10, with custom titles | verified | docs.gitlab.com |
| VS Code's preview draws no alerts; pull request 354150 proposes a setting, off by default | verified: open, not merged | the pull request, by hand; VS Code's source at main has no such setting |
| Pandoc: on for `gfm`, off for `markdown` | verified, and run on 3.15 | changelog 3.1.10. Pandoc 3.1.3 draws none |
| MyST-Parser 5.1.0 added `alert` | verified, and run on 5.2.1 | its docs |
| Zensical draws them with `callouts: true` | verified in docs; not built | zensical.org |
| Material for MkDocs | not in its docs; Python-Markdown with `pymdownx.quotes` drew them | its page, a run |
| Docusaurus needs a plugin for them | its docs give only `:::`; the plugin wasn't checked | docusaurus.io |
| Bitbucket Data Center lists no alerts and escapes HTML | verified for 10.4 | Atlassian's guide |
| Bitbucket Cloud | couldn't be checked: its syntax page answers 404 | - |
| Claude Code's limits aren't documented by Anthropic | contradicted: token limit of at least 25,000, 256 KB, `PARTIAL view` | code.claude.com, tools reference and environment variables |
| Claude Code reads 2,000 lines by default | not used: from copied prompts, and the docs now give tokens | - |
| Codex: 10,000 tokens of output, 32 KiB of `AGENTS.md` | verified | openai/codex source |
| Copilot in VS Code: 2,000 lines, 2,000 characters a line; about 1,000 lines for instructions | verified | microsoft/vscode source, GitHub Docs |
| Gemini CLI: 2,000 lines | verified in source; its docs page no longer says so | google-gemini/gemini-cli source |
| Cursor's limit | none stated in its docs; a user reported 250 lines in April 2025 | cursor.com, its forum |
| NoLiMa, LongCodeBench, arXiv 2510.05381 | verified from the abstracts | arXiv |
| Kang (a fifth of comments wrong), Kabir (52%, 39%), Spracklen (5.2%) | verified from the abstracts; Kang's doesn't name the model | arXiv |
| 2612.33345: agents follow docs that disagree with the code | verified from the abstract; a preprint | arXiv |
| 2605.16706: 118 policies, 78% allow, 51% ask for disclosure | verified from the abstract | arXiv |
| Google and Microsoft set no page length | verified on the pages read | Google's technical writing course, Microsoft's style guide |
| GOV.UK's research favors short pages | verified; it's their summary of a 1995 study, not opened | GOV.UK |
| `llms.txt` is at v2.1; Google Search ignores it | verified | llmstxt.org, Google Search docs |
| 97% of `llms.txt` files got no request in May 2026 | verified as Ahrefs' own claim about its customers | ahrefs.com |
| Wrapping: Django and CPython 80, GitLab a preference, Kubernetes by hand, rustc's guide semantic | verified | each project's guide |
| LLVM, Rocky Linux, Kubernetes, EFF and Gentoo policies | verified | each policy |
| `CITATION.cff` shows on GitHub's page; `preferred-citation` overrides | verified | GitHub Docs |
| MADR 4.0.0 is the latest | verified; already in architecture-and-design | `git ls-remote` |
| Everything else in the report | not used | - |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R02b · FORM: research-result v1
Save as: R02b-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R02b result: Markdown linting, alerts outside GitHub, agent reading limits, page length and AI-written docs

markdownlint can enforce most of the house rules, but not sentence case, a four-level heading cap or a two-level nesting cap. Of the "What we believe" items, the one most clearly wrong is VS Code: its built-in Markdown preview does not render GitHub alerts by default, while GitLab does.

## TL;DR

- markdownlint (library v0.40.0; markdownlint-cli2 0.25.0, released 18 December 2026) covers one H1 (MD025), no skipped levels (MD001), dash bullets (MD004), two-space bullet indents (MD007), blank lines around headings, fences, lists and tables (MD022/MD031/MD032/MD058), fence languages (MD040), and a 100-character limit that skips tables and code, with URLs exempt by design (MD013). Nothing built in covers sentence case, heading depth, nesting depth or three-space indents under ordered lists.
- GitHub-style alerts render in GitLab (17.10 and later), in Pandoc when it reads `gfm`, and in Sphinx with MyST-Parser 5.1.0 or later once the `alert` extension is on. In VS Code's built-in preview and in stock Docusaurus they show up as a plain blockquote that opens with the literal text `[!NOTE]`.
- On agents, the partial-read evidence for chained files is still the vendor's own (Anthropic: keep references "one level deep" and add a contents list to files over 100 lines). Independent, peer-reviewed benchmarks (NoLiMa at ICML 2025, LongCodeBench at COLM 2025) show accuracy falling sharply as context grows. That backs short, directly linked files, but the benchmarks do not measure partial reads.

## 1. Summary

- markdownlint's built-in rules check heading increments (MD001), a single top-level heading (MD025), list-marker style (MD004), unordered-list indent (MD007), line length (MD013), blank lines around headings, fences, lists and tables (MD022, MD031, MD032, MD058) and fence languages (MD040).\[1\]
- None of its rules checks sentence case, a maximum heading depth or a maximum list-nesting depth. MD043 enforces only a fixed heading list, and MD044 only the spelling of names you list.\[1\]
- MD007 applies to a sublist only when every parent list is unordered. A house rule of three-space indents under ordered lists therefore can't be enforced with MD007.\[1\]
- MD013 defaults to 80 characters. Set `line_length: 100`, `tables: false` and `code_blocks: false`. Long URLs are already exempt when there is no whitespace past the limit, and so are link-only lines and reference definitions.\[1\]
- The VS Code markdownlint extension turns MD013 off by default, so a repository that wants the 100-character limit must set it explicitly.\[2\]
- markdownlint-cli2 0.25.0 is the current release (18 December 2026, per a release tracker). Release 0.23.0 dropped Node 20, and 0.22.0 added TOML configuration and `--configPointer`.\[3\]\[4\]
- rumdl is an actively maintained Rust alternative with "95 lint rules" and "broad markdownlint configuration compatibility". Version 0.4.1 was released on 8 December, and the README pins 0.4.2.\[5\]\[6\]
- GitLab renders `> [!note]` alerts and lets you set a custom title on the marker line. GitHub does not support custom titles.\[7\]\[8\]
- VS Code's built-in preview does not render alerts. A pull request proposes an opt-in `markdown.preview.githubAlerts` setting, defaulting to false.\[7\]\[9\] I saw only a search snippet of it and could not confirm whether it has merged.
- Pandoc's `alerts` extension is on when reading `gfm` but off in Pandoc's own Markdown.\[7\]\[10\] MyST-Parser added an `alert` extension in 5.1.0.\[11\] Docusaurus needs a remark plugin.\[12\]\[13\]
- Claude Code's Read tool reads 2,000 lines by default and truncates lines longer than 2,000 characters. Gemini CLI documents a similar default of about 2,000 lines.\[14\]\[15\] The Claude Code figures come from copies of its tool prompt and are secondary.
- Anthropic's skill guide says Claude "might use commands such as head -100" on files reached through another reference file. It recommends a SKILL.md body under 500 lines and a contents list on any reference file over 100 lines.\[16\]\[17\]
- GOV.UK's research background cites evidence that more, shorter pages help people find and keep information, while a longer page gives a broader view. GOV.UK presents this as a trade-off, not a fixed limit.\[18\]
- AI-written text: a 2024 CHI study found "52% of ChatGPT answers contain incorrect information". A 2024 preprint (Kang, Milliken and Yoo, arXiv:2406.14836) found that even for the best of three LLMs (GPT-4), "roughly a fifth of its comments contained demonstrably inaccurate statements"; the abstract gives no exact percentage. Disclosure-penalty studies show readers mark down text labelled as AI-written, but none of them tested technical documentation.
- MADR 4.0.0 (17 September 2024) is still the latest MADR release. The Citation File Format example in GitHub's docs is `cff-version: 1.2.0`, and `preferred-citation` changes what "Cite this repository" shows.\[19\]\[20\]

## 2. Corrections

| # | What we believed | Verdict | Correct fact and source |
|---|---|---|---|
| C1 | GitLab and VS Code's Markdown preview render GitHub's alert syntax as alerts. | **Half wrong.** | GitLab: yes ("You can use alerts in any text box that supports Markdown.", GitLab docs `doc/user/markdown.md` at v18.3.6-ee). VS Code: **no** by default. A secondary test reports "VS Code’s built-in Markdown preview doesn’t render alerts." (markdown.land). Pull request microsoft/vscode#354150 proposes an opt-in setting: "Adds markdown.preview.githubAlerts (default false)."\[7\]\[8\]\[9\] I saw only a search snippet and could not confirm whether it merged. |
| C2 | markdownlint checks heading order, list markers, line length, blank lines around blocks and fence languages, but not sentence case or nesting depth. | **Confirmed, with three refinements.** | (a) "Blank lines around blocks" covers headings, fences, lists and tables (MD022/031/032/058), but **not blockquotes**. MD028 only flags blank lines *inside* a blockquote. (b) MD007 checks indentation only for sublists whose parents are all unordered. (c) No rule caps heading depth either, so "at most four levels" can't be enforced. Source: markdownlint `doc/Rules.md` (main).\[1\] |
| C3 | Alerts and footnotes are not in the GFM spec, last version 0.29-gfm (2019). | **Partly confirmed; the version is unverified.** | Secondary sources agree that alerts are "not in CommonMark or in the GFM spec" (markdown.land) and that footnotes are "a GitHub platform feature rather than a formal GFM guarantee" (glukhov.org).\[7\]\[21\] I could not open the spec page, so "0.29-gfm, 2019" is **not verified** in this run. |
| C4 | Neither Google's nor Microsoft's developer style guide sets a page-length limit. | **Not confirmed (not found).** | I found no page-length limit, but I could not open either guide's relevant pages. Google's separate *Markdown* style guide (google/styleguide `docguide`) sets an 80-character **line** limit and a `[TOC]` convention, not a page limit.\[22\]\[23\] Treat C4 as unverified. |
| C5 | MADR 4.0.0 (17 September 2024) is still the latest MADR release. | **Confirmed.** | The GitHub releases page marks "4.0.0 Latest", and adr.github.io says "2024-09-17: Release of MADR 4.0.0."\[19\]\[24\] |
| C6 | Coding agents may read only part of a long file, and the evidence is mostly the vendors' own notes. | **Confirmed, and sharpened.** | The partial-read statement is Anthropic's own and is hedged ("might").\[16\] Tool read limits come from vendor docs (Gemini CLI) or from copies of tool prompts and issue reports (Claude Code, secondary). Independent peer-reviewed work (NoLiMa, LongCodeBench) measures how accuracy drops with context length, not partial reads.\[25\] |
| C7 | (Implicit in R02 module text) MyST treats GitHub alerts as limited to three types. | **Out of date in MyST's own docs.** | The mystmd guide still says the GitHub syntax "only works for note, important or warning". GitHub supports five types, and MyST-Parser 5.1.0 has an `alert` extension.\[11\]\[26\] Do not copy the mystmd claim. |

## 3. Facts table

All "read" dates are 2026-12-25 unless a source date is given.

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | MD013 default line length | 80 | https://github.com/DavidAnson/markdownlint/blob/main/doc/Rules.md | "(default: 80 characters)"\[1\] | read 2026-12-25 |
| 2 | MD013 lets long URLs pass | No-whitespace-beyond-limit exception | same | "This allows you to include items such as long URLs"\[1\] | read 2026-12-25 |
| 3 | MD013 can skip tables, code, headings | `tables`, `code_blocks`, `headings` = false | same | "You have the option to exclude this rule for code blocks, tables, or headings."\[1\] | read 2026-12-25 |
| 4 | MD007 default indent | 2 spaces | same | "not indented by the configured number of spaces (default: 2)"\[1\] | read 2026-12-25 |
| 5 | MD007 scope | Only sublists under all-unordered parents | same | "applies to a sublist only if its parent lists are all also unordered"\[1\] | read 2026-12-25 |
| 6 | MD004 can force one marker | `style: dash` | same | "can ensure all list styling is a specific symbol"\[1\] | read 2026-12-25 |
| 7 | MD025 single H1 | `level` default 1 | same | "there can not be more than one title for the document"\[1\] | read 2026-12-25 |
| 8 | MD001 no skipped levels | On by default | same | "nested headings should increase by only one level at a time"\[1\] | read 2026-12-25 |
| 9 | MD040 fence language | On; `allowed_languages` default `[]` | same | "fenced code blocks are used, but a language isn't specified"\[1\] | read 2026-12-25 |
| 10 | MD058 tables need blank lines | On | same | "Tables should be surrounded by blank lines"\[1\] | read 2026-12-25 |
| 11 | MD043 is a fixed structure, not a depth cap | `headings` list | same | "enforce a standard heading structure for a set of files"\[1\] | read 2026-12-25 |
| 12 | markdownlint-cli2 current | 0.25.0, 18 Dec 2026 (secondary tracker) | https://releasealert.dev/npmjs/_/markdownlint-cli2 | "Latest version: 0.25.0, last published: December 18, 2026"\[3\] | read 2026-12-25 |
| 13 | markdownlint-cli2 dropped Node 20 | In 0.23.0 (secondary digest of release notes) | https://unstale.sh/npm/markdownlint-cli2/ | "Removes support for end-of-life Node 20."\[4\] | checked 2026-12-21 |
| 14 | markdownlint library latest tag seen | v0.40.0, 4 Dec 2025 | https://github.com/DavidAnson/markdownlint/tags | "Update to version 0.40.0."\[27\] | 2025-12-04 |
| 15 | VS Code extension disables MD013 by default | Extension default | https://marketplace.visualstudio.com/items?itemName=DavidAnson.vscode-markdownlint | "all rules are enabled except MD013/line-length"\[2\] | read 2026-12-25 |
| 16 | rumdl rule count | 95 | https://github.com/rvben/rumdl | "95 lint rules covering common Markdown issues"\[5\] | read 2026-12-25 |
| 17 | rumdl config compatibility | markdownlint-compatible | same | "broad markdownlint configuration compatibility"\[5\] | read 2026-12-25 |
| 18 | rumdl release | v0.4.1, 8 Dec (year shown as current) | https://github.com/rvben/rumdl/releases/tag/v0.4.1 | "released this 08 Dec 21:56"\[6\] | 2026-12-08 |
| 19 | GitLab renders alerts | Yes | https://gitlab.com/gitlab-org/gitlab/-/blob/v18.3.6-ee/doc/user/markdown.md | "You can use alerts in any text box that supports Markdown."\[8\] | read 2026-12-25 |
| 20 | GitLab custom alert title | Text after marker | same | "To override an alert block's title, enter any text on the same line."\[8\] | read 2026-12-25 |
| 21 | GitLab version that added alerts | 17.10 (secondary) | https://markdific.com/docs/markdown/alerts-callouts/ | "GitLab Flavored Markdown added alerts in GitLab 17.10."\[28\] | read 2026-12-25 |
| 22 | VS Code proposed opt-in alerts | `markdown.preview.githubAlerts`, default false; merge status unknown (snippet only) | https://github.com/microsoft/vscode/pull/354150 | "Adds markdown.preview.githubAlerts (default false)."\[9\] | read 2026-12-25 |
| 23 | VS Code built-in preview and alerts | Not rendered (secondary test) | https://markdown.land/markdown-alerts | "VS Code’s built-in Markdown preview doesn’t render alerts."\[7\] | read 2026-12-25 |
| 24 | Pandoc alerts extension | Exists | https://pandoc.org/MANUAL.pdf | "Supports GitHub-style Markdown alerts, like"\[29\] | read 2026-12-25 |
| 25 | Pandoc alerts default | On for `gfm`, `commonmark_x`; off for `markdown` (secondary, tested 3.9) | https://markdown.land/markdown-alerts | "on by default when you read gfm or commonmark_x"\[7\] | read 2026-12-25 |
| 26 | Pandoc alerts to .docx | Becomes plain "Note" paragraph (secondary, Pandoc 3.12.1) | https://miaoyan.app/blog/markdown-to-word/ | "-f gfm turns the callout into a paragraph reading Note"\[10\] | read 2026-12-25 |
| 27 | MyST-Parser alerts | `alert` extension, added 5.1.0 | https://myst-parser.readthedocs.io/en/latest/syntax/optional.html | "you can use GitHub-style alerts (also known as callouts)" | read 2026-12-25\[11\] |
| 28 | Docusaurus with remark-gfm only | Literal marker in blockquote | https://github.com/openchoreo/openchoreo.github.io/pull/825 | "the marker showed up as literal text at the start of a plain blockquote"\[12\] | read 2026-12-25 |
| 29 | Claude Code Read default | 2,000 lines (secondary: tool-prompt copy) | https://gist.github.com/armstrongl/7320839f0da33308c6335fee905f1d42 | "it reads up to 2000 lines starting from the beginning of the file" | read 2026-12-25\[15\] |
| 30 | Claude Code line truncation | 2,000 characters (secondary) | same | "Any lines longer than 2000 characters will be truncated" | read 2026-12-25\[15\] |
| 31 | Claude Code token cap on reads | 25,000 tokens (user bug report) | https://github.com/anthropics/claude-code/issues/6910 | "an error of > 25,000 tokens" | read 2026-12-25\[30\] |
| 32 | Gemini CLI read_file default | About 2,000 lines | https://google-gemini.github.io/gemini-cli/docs/tools/file-system.html | "reads a default maximum (e.g., 2000 lines) or the entire file if feasible" | read 2026-12-25\[14\] |
| 33 | Gemini CLI limits in code | 2,000 lines × 2,000 chars; 20 MiB file cap (issue) | https://github.com/google-gemini/gemini-cli/issues/14991 | "truncates text file read tool calls to 2000 lines of 2000 chars max" | read 2026-12-25\[31\] |
| 34 | Anthropic: nested references get previewed | `head -100` | https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices | "Claude might use commands such as head -100 to preview content" | read 2026-12-25\[16\] |
| 35 | Anthropic: contents list on long files | Over 100 lines | same | "include a table of contents at the top" | read 2026-12-25\[32\] |
| 36 | Anthropic: SKILL.md size | Under 500 lines | same | "SKILL.md body is under 500 lines" | read 2026-12-25\[16\] |
| 37 | NoLiMa degradation | Current arXiv abstract (v3, revised 9 Jul 2025): 11 of 13 models below 50% at 32K; the repo abstract's 10 of 12 is the older count | https://github.com/adobe-research/NoLiMa | "At 32K, for instance, 10 models drop below 50%" | 2025 |
| 38 | LongCodeBench degradation | Claude 3.5 Sonnet 29% → 3% | https://arxiv.org/pdf/2505.07897v3 | "drops from 29% to 3% when increasing context length from 32K to 256K" | 2025 (COLM)\[33\] |
| 39 | GOV.UK: shorter pages and understanding | Trade-off, Dee-Lucas 1995 | https://www.gov.uk/government/publications/govuk-content-principles-conventions-and-research-background/govuk-content-principles-conventions-and-research-background | "breaking down information into more, shorter pages leads to better understanding" | read 2026-12-25\[18\] |
| 40 | GOV.UK: longer page benefit | Broader view | same | "a longer page can provide users with a wide range of content" | read 2026-12-25\[18\] |
| 41 | GOV.UK contents list | For long content | https://design-guide.publishing.service.gov.uk/components/content-list/ | "a list of links when content is long and needs to be broken up" | read 2026-12-25\[34\] |
| 42 | GOV.UK contents list research | 10 → 5 items, May 2024 | same | "streamline the content list from 10 items down to 5" | 2024-05\[34\] |
| 43 | GOV.UK guide format splits pages | Multi-page guides | https://design-guide.publishing.service.gov.uk/frontend-templates/guide/ | "breaking them up into separate pages" | read 2026-12-25\[35\] |
| 44 | Google Markdown guide line limit | 80 chars; exceptions links, tables, headings, code blocks | https://github.com/google/styleguide/blob/gh-pages/docguide/style.md | "Exceptions to the 80-character rule include:" | read 2026-12-25\[23\] |
| 45 | Semantic Line Breaks rule | No change to rendered output | https://sembr.org/ | "A semantic line break MUST NOT alter the final rendered output of the document." | read 2026-12-25\[36\] |
| 46 | MADR latest | 4.0.0, 17 Sep 2024 | https://adr.github.io/madr/ | "2024-09-17: Release of MADR 4.0.0." | 2024-09-17\[19\] |
| 47 | MADR 4.0.0 disables MD013 for ADRs | Release note | https://github.com/adr/madr/releases | "Disable markdown-lint's MD013 - line length for the ADR files." | 2024-09-17\[24\] |
| 48 | MADR licence | MIT or CC0-1.0 | https://libraries.io/npm/madr | "Licenses: MIT/CC0-1.0" | read 2026-12-25\[37\] |
| 49 | GitHub "Cite this repository" trigger | CITATION.cff on default branch | https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-citation-files | "a link is automatically added to the repository landing page in the right sidebar" | read 2026-12-25\[20\] |
| 50 | GitHub honours preferred-citation | Override | same | "you can use the preferred-citation override in CFF" | read 2026-12-25\[20\] |
| 51 | ChatGPT answer error rate | 52% of 517 answers | https://arxiv.org/abs/2308.02312 | "52% of ChatGPT answers contain incorrect information and 77% are verbose"\[38\] | 2024 (CHI) |
| 52 | LLM code-comment accuracy | About 1/5 inaccurate (GPT-4, Java) | https://arxiv.org/abs/2406.14836 | "roughly a fifth of its comments contained demonstrably inaccurate statements"\[39\] | 2024-06 |
| 53 | Package hallucination | ≥5.2% commercial, 21.7% open models | https://arxiv.org/abs/2406.10279 | "at least 5.2% for commercial models and 21.7% for open-source models"\[40\] | 2025 (USENIX Sec.) |

## 4. Findings

### 4.1 What markdownlint can check

**Versions.** The latest markdownlint library tag I found is v0.40.0 (4 December 2025), the version markdownlint-cli2 v0.20.0 bundled.\[27\]\[41\] Later cli2 releases list "Update dependencies (including markdownlint)",\[42\] so a newer library release may exist, but I did not verify it. markdownlint-cli2 is at 0.25.0 (18 December 2026), after 0.24.2 (20 November), 0.24.1 (12 November) and 0.24.0 (21 October 2026).\[3\] Fedora's packaging of 0.24.0 tied it to fixes for markdown-it denial-of-service CVEs (CVE-2026-111766 and related),\[43\] so pin 0.24.0 or later. Release 0.23.0 removed Node 20 support and added an `overrides` option. Release 0.22.0 added `--configPointer` and TOML configuration.\[4\] Neither project publishes an end-of-support policy ("not found"). Both are 0.x and release roughly monthly.

**Config files.** The VS Code extension, which runs markdownlint-cli2, reads `.markdownlint.jsonc`, `.markdownlint.json`, `.markdownlint.yaml`, `.markdownlint.yml`, `.markdownlint.cjs` and `.markdownlint.mjs` "in any directory of a project".\[2\]\[44\] markdownlint-cli2 also reads its own `.markdownlint-cli2.jsonc`, `.markdownlint-cli2.yaml` and JavaScript variants, which add globs, ignores, custom rules and markdown-it plugins on top of `config`.\[44\] From 0.22.0 it can take a TOML file through `--config`, and `--configPointer` can point into `package.json` or `pyproject.toml`.\[4\]\[45\] The changelog also records the removal of the old `markdownlint-cli2-config` and `markdownlint-cli2-fix` entry points; use `markdownlint-cli2 --config` and `--fix`.\[46\]

**House rules mapped to rules.**

| House rule | Rule ID (alias) | Default | Config to set it | Covered? |
|---|---|---|---|---|
| One `#` heading per file | MD025 (`single-h1`); MD041 (`first-line-heading`) also requires the first line to be an H1 | On; `level: 1`; front-matter `title` counts as the H1 | `"MD025": { "level": 1 }` | Yes |
| No skipped levels | MD001 (`heading-increment`) | On | `"MD001": true` | Yes |
| At most four levels | none (MD043 only matches a fixed list of headings) | — | — | **No** |
| Sentence case | none (MD044 only fixes listed proper names) | — | — | **No** |
| `-` bullets | MD004 (`ul-style`) | `consistent` | `"MD004": { "style": "dash" }` | Yes |
| Two-space bullet indent | MD007 (`ul-indent`) | `indent: 2` | `"MD007": { "indent": 2 }` | Yes, for unordered parents only |
| Three-space indent under ordered lists | none. MD007 skips sublists under ordered parents, MD005 checks only consistency, MD030 sets spaces after the marker | MD030 `ol_single: 1` | — | **No** |
| Two nesting levels at most | none | — | — | **No** |
| Blank lines around blocks | MD022 headings, MD031 fences, MD032 lists, MD058 tables | All on | `"MD031": { "list_items": true }` etc. | Yes, except blockquotes |
| Language on each fence | MD040 (`fenced-code-language`) | On; any language accepted | `"MD040": { "allowed_languages": [...], "language_only": true }` | Yes |
| Wrap at 100 except tables, URLs, code | MD013 (`line-length`) | 80; tables, code and headings included; `strict: false` | `"MD013": { "line_length": 100, "tables": false, "code_blocks": false }` | Yes for a **maximum**. It cannot require reflow up to 100 |

Notes on MD013. With `strict: false`, the default, a line passes if there is no whitespace past the limit, which is how URLs get through. Lines holding only a link or image, and link reference definitions, are "always exempted ... (even in `strict` mode)". `stern: true` reports long lines that could be fixed while still letting unbreakable ones pass.\[1\] MD013 checks a maximum only. It won't object to short lines, so it does not enforce a "wrap at" style.

**Suggested `.markdownlint.jsonc` for the house rules:**

```jsonc
{
  "default": true,
  "MD004": { "style": "dash" },
  "MD007": { "indent": 2 },
  "MD013": { "line_length": 100, "tables": false, "code_blocks": false },
  "MD025": { "level": 1 },
  "MD040": { "language_only": true }
}
```

**Alternatives.** rumdl (rvben/rumdl) is a Rust linter and formatter with 95 rules, markdownlint-compatible configuration, a GitHub Action (`rvben/rumdl@v0`) and pre-commit hooks.\[5\] Its releases are frequent: v0.3.11 on 5 December, v0.4.0 on 8 December and v0.4.1 on 8 December, and the README pins 0.4.2.\[5\]\[6\]\[47\]\[48\] Its MD013 can reflow text, including an "opt-in sentence-pack reflow" (v0.2.79),\[49\] which markdownlint cannot do. Release v0.4.0 has a breaking change for Rust library callers of `MD060Config`.\[47\] I did not verify whether rumdl has a sentence-case or depth rule. Also seen: mdlint.dev, a third implementation with a compatibility matrix.\[50\] I did not assess it.

**What nothing built in covers:** sentence case (use Vale, covered in R02), maximum heading depth, maximum list depth, ordered-list child indentation, and blank lines around blockquotes. Each needs a custom markdownlint rule (the library supports custom rules) or a script.

### 4.2 Alerts, footnotes and task lists outside GitHub

| Renderer | Alerts `> [!NOTE]` | Footnotes `[^1]` | Task lists `- [ ]` | What a reader sees without support |
|---|---|---|---|---|
| GitLab | **Yes**, five types in lower or upper case, custom title after the marker, also in `>>>` multiline quotes (GitLab docs; 17.10 and later per secondary)\[8\]\[28\]\[51\] | Yes (secondary)\[52\] | Yes (secondary)\[53\] | —\[7\] |
| Bitbucket | not found | not found | not found | not found |
| VS Code built-in preview | **No** by default. Opt-in setting proposed in PR #354150, status unconfirmed | No (secondary) | No (secondary) | A plain blockquote whose first line is the literal `[!NOTE]`; literal `[x]` brackets; footnote markers as plain text (secondary, dev.to)\[7\]\[54\] |
| Pandoc | **Yes** with `-f gfm` or `commonmark_x`. With Pandoc's own `markdown` it stays a quote. Pandoc also renders an alert inside a list item, which GitHub doesn't (secondary)\[7\] | Yes (`footnotes`)\[29\] | Yes (`task_lists`)\[29\] | In .docx output, a plain paragraph "Note" with no box (secondary, Pandoc 3.12.1)\[10\] |
| Docusaurus | **No** with stock remark-gfm. Projects add a remark plugin that maps alerts to `:::note` admonitions (openchoreo PR #825, cloudposse/atmos PR #3631)\[12\]\[13\] | Yes via remark-gfm (secondary)\[55\]\[56\] | Yes via remark-gfm (secondary)\[55\] | A literal marker at the start of a plain blockquote\[12\] |
| Sphinx + MyST-Parser | **Yes** from 5.1.0 with `myst_enable_extensions = ["alert"]`, rendered as admonition nodes | Yes (core MyST) | Via the `tasklist` extension (not re-verified) | A plain blockquote\[11\] |
| Zensical | not found | not found | not found | not found |

Interpretation: alerts degrade gracefully into a readable quote, though the reader sees the stray `[!NOTE]` token.\[7\] Footnotes degrade worse, because the bare `[^1]` and the orphaned definition line both show. For files read in several renderers, keep alerts to text that still reads correctly as a plain quote, and don't put alerts inside lists. GitHub doesn't render them there, even though Pandoc does.\[7\]

### 4.3 How agents read long or chained documents

**Documented read limits.**

| Agent | Default read size | Line truncation | Other caps | Source quality |
|---|---|---|---|---|
| Claude Code (Read tool) | 2,000 lines from line 1; `offset`/`limit` to page | 2,000 characters | About 25,000-token cap on a read (bug report #6910: reading a 20,010-line file failed with a 59,038-token error) | Secondary (tool-prompt copies, issue). I found no first-party docs page\[15\]\[30\] |
| Gemini CLI (`read_file`) | "e.g., 2000 lines" or the whole file "if feasible" | Line-length truncation noted | 20 MiB file-size cap; 2,000 × 2,000 in code (issue #14991) | Vendor docs plus issue\[14\]\[31\] |
| Codex CLI, GitHub Copilot agent, Cursor | not found | not found | not found | — |

**Chained files.** The only direct statement is Anthropic's: Claude "might partially read files when they’re referenced from other referenced files" and "might use commands such as head -100 to preview content". Its recommendations are to link reference files from SKILL.md one level deep, to start any reference file over 100 lines with a contents list, and to keep the SKILL.md body under 500 lines.\[16\]\[17\] This is vendor guidance, hedged, with no measurement published.

**Independent evidence (2024–2026).**

| Study | Design | Sample / models | Effect | Peer-reviewed? | Limits |
|---|---|---|---|---|---|
| NoLiMa (Modarressi et al., arXiv:2502.05167) | Needle-in-a-haystack with minimal lexical overlap between question and needle | 13 models in the current arXiv abstract (v3, revised 9 Jul 2025), all claiming ≥128K context; the repo abstract's 12 is an older count | At 32K, "11 models drop below 50%" of their short-context baselines (arXiv v3; the repo's 10 of 12 is older). Llama 3.3 70B's effective length is 8K | Yes (ICML 2025) | Synthetic retrieval, not code; earlier versions report different counts |
| LongCodeBench (Rando et al., arXiv:2505.07897) | Code QA and repair with the repository placed in the prompt, at 32K–1M tokens | Models ranging "from Qwen2.5 14B Instruct to Google's flagship Gemini model" (arXiv v3 abstract) | 32K → 256K: Claude 3.5 Sonnet 29% → 3%, Qwen2.5 70.2% → 40% | Yes (COLM 2025) | Static repository dumps, not agent transcripts; older models |
| "Context Length Alone Hurts LLM Performance Despite Perfect Retrieval" (arXiv:2510.05381) | — | — | Title found only; effect not extracted | Preprint | Not covered |

What this means: no peer-reviewed study measures partial reads or link-following across files by coding agents.\[25\] The benchmark evidence shows that more context costs accuracy even when nothing is truncated. Short files, linked directly, with a contents list at the top, are the defensible design on both counts. The subagent found a further lead, arXiv:2612.33345 (2026), reporting that agents noticed code–documentation inconsistencies in at most 7.54% of affected runs.\[57\] I did not verify it.

### 4.4 Page length and splitting for people

- **GOV.UK** gives the only measured evidence I found, and frames it as a trade-off. Its research background cites Dee-Lucas (1995): "breaking down information into more, shorter pages leads to better understanding", but "a longer page can provide users with a wide range of content", with similar retention overall. It advises that a writer "must weigh these tradeoffs". In practice GOV.UK uses multi-page **guides** for "complicated and long subjects" (the guide format works by "breaking them up into separate pages"), a **contents list** component for long content, and **step by step navigation** for multi-step journeys. Its May 2024 travel-advice research cut a contents list from 10 items to 5, which led to "less confusion, fewer places to look".\[18\]\[34\]\[35\]\[58\]
- **Google**: the developer documentation style guide's page-length guidance was not found in this run. The separate Google *Markdown* style guide (docguide) prescribes an H1 title, a 1–3 sentence introduction, `[TOC]` after the introduction where the host supports it, and H2 for the rest, but gives no page-length figure.\[22\]\[23\]
- **Microsoft Writing Style Guide, Write the Docs, Diátaxis**: not found in this run (search budget exhausted). C4 stays unverified.
- **Where they disagree:** I could not establish this beyond GOV.UK's stated trade-off.

Recommendation: split by user task, not by line count. Give any page that needs scrolling past several screens a contents list. Add next and previous links only for sequences, as GOV.UK reserves step by step navigation for multi-step journeys.\[58\]

### 4.5 Text an AI wrote

Studies below were found by the subagent and checked against arXiv, ACL, ACM or APA pages unless marked.

| Study | Design | Sample | Effect (quote) | Peer-reviewed? | Limits |
|---|---|---|---|---|---|
| Kabir et al., "Is Stack Overflow Obsolete?" | Manual grading of GPT-3.5 answers plus a user study | 517 questions | "52% of ChatGPT answers contain incorrect information and 77% are verbose"; users missed the misinformation 39% of the time\[38\] | Yes (CHI 2024) | Old model; small user study |
| Kang, Milliken, Yoo, "Identifying Inaccurate Descriptions in LLM-generated Code Comments via Test Execution" | Manual accuracy labels on Java method comments from 3 LLMs | 540 comments | Best model (GPT-4): "roughly a fifth of its comments contained demonstrably inaccurate statements"\[59\] | Preprint (2024) | Java only; 2024 models |
| Spracklen et al., "We Have a Package for You!" | 16 code LLMs; generated imports checked against PyPI and npm | 576,000 samples | "at least 5.2% for commercial models and 21.7% for open-source models"; 205,474 unique invented names\[40\] | Yes (USENIX Security 2025) | 2024 models; checks only that packages exist |
| Russell, Karpinska, Iyyer, "People who frequently use ChatGPT ... are accurate and robust detectors" | Expert annotators against detectors | 300 articles; 5 experts | Majority vote "misclassifies only 1 of 300 articles"; experts rely on "AI vocabulary"\[60\] | Yes (ACL 2025) | Non-fiction only; tiny expert panel |
| Kobak et al., "Delving into LLM-assisted writing ... excess vocabulary" | Excess-word frequency against counterfactual trend | >15 million PubMed abstracts | "at least 13.5% of 2024 abstracts were processed with LLMs"\[61\] | Yes (Science Advances 2025) | Lower bound; corpus-level only |
| Liang et al., "Mapping the Increasing Use of LLMs in Scientific Papers" | Corpus-level maximum-likelihood estimate | 950,965 papers | "largest and fastest growth observed in Computer Science papers (up to 17.5%)"\[62\] | Preprint on arXiv | Population estimates only |
| Liang et al., "Monitoring AI-Modified Content at Scale" | Same method applied to peer reviews | ICLR, NeurIPS, CoRL, EMNLP reviews | "between 6.5% and 16.9% of text submitted as peer reviews" | Yes (ICML 2024 Oral; PMLR 235:29575–29620) | Correlational |
| Li, Liang, Peng, Yin, "How Does the Disclosure of AI Assistance Affect the Perceptions of Writing?" | Raters judge essays and stories, with or without disclosure | Size not extracted | Disclosure "decreases the average quality ratings for both argumentative essays and creative stories"\[63\] | Yes (EMNLP 2024) | Not technical text |
| Raj, Berg, Seamans, "The Artificial Intelligence Disclosure Penalty: Humans Persistently Devalue AI-Generated Creative Writing" | 16 preregistered experiments, March 2023–June 2024; only the label varies | N = 27,491 | About 6.2% lower ratings on average (press release, secondary) | Yes (Journal of Experimental Psychology: General, 155(4), 896–915, April 2026; doi:10.1037/xge0001889) | Creative writing only; other 2026 work finds smaller or no penalty (contested) |

**Habits that mark AI text.** Corpus studies find spikes in style words after ChatGPT ("delves", "showcasing", "underscores" in abstracts; "commendable", "meticulous", "intricate" in reviews). The subagent noted that it did not confirm those exact word lists on the fetched pages. Expert human detectors lean on "AI vocabulary", formality and a lack of originality.\[60\]

**Gap.** No 2024–2026 study I found measures how developers rate AI-written *technical documentation* specifically. Applying the disclosure-penalty results to docs is an extrapolation.

**Open-source project policies on AI-written docs:** not found in this run (search budget exhausted).

### 4.6 Line wrapping

- **Semantic Line Breaks (sembr.org)**: authored by Mattt and modelled on SemVer, it uses RFC 2119 keywords. Its core rule: "A semantic line break MUST NOT alter the final rendered output of the document." I found no version number or formal status, so status beyond "published, maintained website and spec repository" is not found. Tooling now includes agent skills (`npx skills add https://sembr.org`) and formatters such as panache's `semantic` wrap mode.\[36\]\[64\]
- **Fixed width**: Google's Markdown style guide uses 80 characters, with exceptions for links, tables, headings and code blocks.\[23\]
- **No limit for some files**: MADR 4.0.0 disables MD013 for ADR files.\[24\]
- Kubernetes, Rust, Python, GitLab and other large-project choices with quoted reasons: not found in this run.

### 4.7 Decision records

- **MADR**: 4.0.0 (17 September 2024) is still the latest release. It added "bare" and "minimal" templates, YAML front matter, "Neutral" arguments, and a markdownlint config that disables MD013 for ADRs. Its licence is MIT or CC0-1.0. MADR plans after 4.0.0: not found. A secondary source notes commits to `develop` as recently as 28 August 2026.\[19\]\[24\]\[37\]\[65\]
- Nygard's 2011 format as published, and guidance from adr.github.io, AWS, Microsoft and the UK government on one file per decision and on marking supersession: **not found in this run**.

### 4.8 Citation files

- GitHub's docs example uses `cff-version: 1.2.0`. When a `CITATION.cff` is on the default branch, "a link is automatically added to the repository landing page in the right sidebar" labelled "Cite this repository", offering APA and BibTeX output. A `preferred-citation` block overrides the software citation, for example to point at a paper. GitHub also links some other citation files without parsing them (secondary, quoting GitHub docs).\[20\]\[66\]\[67\] I did not verify whether a CFF version newer than 1.2.0 exists.

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | License | Source |
|---|---|---|---|---|---|---|
| markdownlint (library) | Markdown rules engine | v0.40.0 (latest verified; newer possible) | 2025-12-04 | `npm install markdownlint` | not verified this run | github.com/DavidAnson/markdownlint/tags |
| markdownlint-cli2 | CLI for markdownlint | 0.25.0 | 2026-12-18 | `npx markdownlint-cli2 "**/*.md"` | not verified this run | releasealert.dev (secondary) |
| markdownlint-cli2-action | GitHub Action | v22.0.0 seen (Dec 2025); a later "25.0.0" appears in a mirror\[41\]\[45\] | not confirmed | `uses: DavidAnson/markdownlint-cli2-action@v22` | not verified | github.com/davidanson/markdownlint-cli2-action/releases |
| vscode-markdownlint | Editor linting through cli2 | not found | not found | Marketplace `DavidAnson.vscode-markdownlint` | not verified | VS Marketplace |
| rumdl | Rust linter and formatter | v0.4.1 (README pins 0.4.2) | 2026-12-08 | `mise use rumdl@0.4.2` or `uses: rvben/rumdl@v0` | not verified this run | github.com/rvben/rumdl |
| Pandoc | Conversion; `alerts`, `footnotes`, `task_lists` | 3.12.1 seen in a secondary source; current version not verified | not found | `pandoc -f gfm in.md -o out.html` | not verified | pandoc.org/MANUAL.pdf |
| MyST-Parser | Sphinx Markdown; `alert` extension | ≥5.1.0 needed for alerts | not found | `pip install "myst-parser>=5.1"` | not verified | myst-parser.readthedocs.io\[11\] |
| MADR | ADR templates | 4.0.0 | 2024-09-17 | `npm i madr` or copy the template | MIT or CC0-1.0 | adr.github.io/madr; libraries.io\[37\]\[68\] |

## 6. Changing in the next 12 months

- **markdownlint-cli2**: dropped Node 20 in 0.23.0, so CI images on Node 20 must upgrade.\[4\] Releases arrive roughly monthly, and no end-of-support policy was found.
- **VS Code**: an opt-in alert setting for the built-in preview is proposed (PR #354150). If it merges, alerts will still be **off by default**.\[9\]
- **rumdl**: v0.4.0 changed `MD060Config` for Rust library callers.\[47\] Pre-1.0 version numbers mean more breaking changes are possible.
- **MD013 `code_blocks: false`**: no deprecation of this key appears in the current Rules.md. (The Ruby `markdownlint/markdownlint` docs say a related setting is deprecated there. That is a different project, so don't mix the two.)\[69\]
- **Material for MkDocs end of life (2027)**: already covered in R02 and not re-checked here.
- No other end-of-support dates within 12 months were found for the tools above.

## 7. Common mistakes

- **Assuming VS Code shows alerts.** Its built-in preview shows a plain blockquote (markdown.land, secondary; PR #354150 confirms alerts are off by default).\[7\]\[9\]
- **Lower-case alert markers on GitHub: contested.** docs-md.com says "GitHub requires [!NOTE]; [!note] renders as text", while markdown.land's tests show `> [!note]` renders as an alert.\[7\]\[51\] Write upper case, which works everywhere.
- **Putting an alert inside a list item.** GitHub doesn't render it there; Pandoc does (markdown.land).\[7\]
- **Copying mystmd's claim that GitHub alerts support only three types.** Out of date (C7).\[26\]
- **Expecting MD007 `indent: 3` to check ordered-list children.** MD007 ignores sublists under ordered parents.\[1\]
- **Turning off MD013 for long URLs.** That isn't needed, because unbreakable URLs are exempt by default.\[1\]
- **Claiming "GitHub does not render footnotes".** guidest.com says so; markdowntools.com says GitHub has rendered them since September 2021.\[52\]\[56\] Both are secondary; trust the GitHub rendering.
- **AI-specific: chains of references in skills.** An agent may only preview with `head -100` (Anthropic).\[16\]
- **AI-specific: invented package names in generated install docs.** At least 5.2% of commercial-model samples did this (Spracklen et al.).\[40\] Check every package name in generated docs against the registry.
- **AI-specific: inaccurate generated comments and docstrings.** About a fifth of GPT-4's Java comments were inaccurate (Kang et al.). Existing consistency checkers did not detect them.\[59\]
- **AI-specific: telltale style words** ("delve", "showcasing", "intricate", "commendable"). Expert readers spot them (Russell et al.; Kobak et al.).\[60\]\[61\]

## 8. Sources and licenses

Facts themselves aren't copyrightable, so paraphrasing facts with attribution is always safe. "Not verified" means I did not confirm the licence this run; follow the conservative path of a short quote with attribution and no copied code.

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| markdownlint Rules.md | not verified this run | Short excerpts | Yes | Config snippets only, after checking the licence | "markdownlint by David Anson" plus URL |
| markdownlint-cli2 changelog / trackers | not verified | Short | Yes | No | Project name plus URL |
| rumdl README / releases | not verified | Short | Yes | No (unverified) | "rumdl by rvben" plus URL |
| GitLab docs (markdown.md) | not verified this run | Short | Yes | No | "GitLab documentation" plus URL |
| GitHub Docs (citation files) | not verified this run | Short | Yes | Example YAML after checking the licence | "GitHub Docs" plus URL |
| Pandoc manual | not verified | Short | Yes | No | "Pandoc User's Guide" plus URL |
| MyST-Parser / mystmd docs | not verified | Short | Yes | No | Project plus URL |
| Anthropic skill best practices | not verified (vendor docs) | Short | Yes | No | "Anthropic, Skill authoring best practices" plus URL |
| GOV.UK pages | not verified this run (GOV.UK normally states its own licence on each page; check before reuse) | Short | Yes | No | "GOV.UK" plus URL |
| Google styleguide docguide | not verified | Short | Yes | No | "Google Markdown style guide" plus URL |
| sembr.org | not verified | Short | Yes | No | "Semantic Line Breaks, Mattt" plus URL |
| MADR | MIT or CC0-1.0 | Yes | Yes | Yes (CC0 needs no attribution; MIT keeps the notice) | "MADR, adr/madr" plus licence line\[37\] |
| Russell et al. (arXiv:2501.15654) | CC0 1.0 (subagent-confirmed)\[60\] | Yes | Yes | n/a | Citation courtesy |
| Liang et al. (arXiv:2404.01268) | CC BY-NC-ND 4.0 (subagent-confirmed)\[62\] | Short, with attribution | Yes | No derivatives | Full citation |
| Spracklen et al. (arXiv:2406.10279) | CC BY-NC-SA 4.0 (subagent-confirmed)\[40\] | Short, with attribution | Yes | Don't adapt into Apache-2.0 (NC/SA conflict) | Full citation |
| Kabir; Kang; Kobak; Liang (reviews) arXiv pages | not verified | Short | Yes | n/a | Full citation |
| NoLiMa repo, LongCodeBench PDF | not verified | Short | Yes | No | Full citation |
| Secondary blogs (markdown.land, markdific, docs-md, miaoyan, glukhov, unstale, releasealert) | not verified | Short, labelled secondary | Yes | No | Site name plus URL |

## 9. Not found, contested, not covered

**Not found (this run):** GFM spec current version and date; Bitbucket and Zensical rendering of alerts, footnotes and task lists; first-party Claude Code docs for Read limits; Codex CLI, Copilot agent and Cursor read limits; Microsoft, Write the Docs and Diátaxis guidance on page length, single topics, contents lists and next or previous links; Google developer style guide page-length text; large projects' line-wrapping choices with reasons; Nygard's 2011 format text; MADR roadmap; adr.github.io, AWS, Microsoft and UK government guidance on one file versus a log and on supersession; whether a CFF version newer than 1.2.0 exists; licences for most tools; open-source project policies on AI-written docs; any study of how readers rate AI-written *technical documentation*.

**Contested:** whether GitHub accepts lower-case alert markers (docs-md.com against markdown.land); the size of the AI disclosure penalty (Raj et al. 2026 against other 2026 work finding small or no penalty, per the subagent, secondary). NoLiMa's headline count is resolved rather than contested: the current arXiv abstract (2502.05167v3, revised 9 Jul 2025) evaluates 13 models and says "11 models drop below 50%" at 32K, so the repo's "10 of 12" is the older count.

**Unconfirmed status:** VS Code PR #354150 (open or merged).

**Not covered:** everything in R02's scope (Vale, Diátaxis basics, Mermaid, site generators, generated docs, tested examples) and AGENTS.md/CLAUDE.md content.

## Sources

1. [markdownlint/doc/Rules.md at main · DavidAnson/markdownlint](https://github.com/DavidAnson/markdownlint/blob/main/doc/Rules.md)
2. [markdownlint - Visual Studio Marketplace](https://marketplace.visualstudio.com/items?itemName=DavidAnson.vscode-markdownlint)
3. [markdownlint-cli2 on NPM](https://releasealert.dev/npmjs/_/markdownlint-cli2)
4. [markdownlint-cli2 changes by version: breaking changes, deprecations, new APIs · unstale](https://unstale.sh/npm/markdownlint-cli2/)
5. [GitHub - rvben/rumdl: Fast Markdown linter and formatter written in Rust · GitHub](https://github.com/rvben/rumdl)
6. [Release v0.4.1 · rvben/rumdl · GitHub](https://github.com/rvben/rumdl/releases/tag/v0.4.1)
7. [GitHub Markdown Alerts: Note & Warning Boxes, Tested](https://markdown.land/markdown-alerts)
8. [doc/user/markdown.md · v18.3.6-ee · GitLab.org / GitLab · GitLab](https://gitlab.com/gitlab-org/gitlab/-/blob/v18.3.6-ee/doc/user/markdown.md)
9. [Markdown preview: add opt-in setting for GitHub style alerts by Valentina17varela · Pull Request #354150 · microsoft/vscode · GitHub](https://github.com/microsoft/vscode/pull/354150)
10. [Markdown to Word: Pandoc, reference.docx and MiaoYan exports · MiaoYan Blog](https://miaoyan.app/blog/markdown-to-word/)
11. [Syntax Extensions](https://myst-parser.readthedocs.io/en/latest/syntax/optional.html)
12. [fix(ecosystem): render GitHub alerts as admonitions by Mirage20 · Pull Request #825 · openchoreo/openchoreo.github.io · GitHub](https://github.com/openchoreo/openchoreo.github.io/pull/825)
13. [feat(website): render GitHub-style alerts as admonitions by osterman · Pull Request #3631 · cloudposse/atmos · GitHub](https://github.com/cloudposse/atmos/pull/3631)
14. [Gemini CLI file system tools](https://google-gemini.github.io/gemini-cli/docs/tools/file-system.html)
15. [Tools and system prompt of Claude Code · GitHub](https://gist.github.com/armstrongl/7320839f0da33308c6335fee905f1d42)
16. [Skill authoring best practices - Claude Platform Docs](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
17. [AI-Research-SKILLs/anthropic\_official\_docs/best\_practices.md at main · Orchestra-Research/AI-Research-SKILLs · GitHub](https://github.com/Orchestra-Research/AI-research-SKILLs/blob/main/anthropic_official_docs/best_practices.md)
18. [GOV.UK content principles: conventions and research background - GOV.UK](https://www.gov.uk/government/publications/govuk-content-principles-conventions-and-research-background/govuk-content-principles-conventions-and-research-background)
19. [About MADR](https://adr.github.io/madr/)
20. [About CITATION files - GitHub Docs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-citation-files)
21. [GFM vs CommonMark vs Pandoc Markdown: Syntax Compared - Rost Glukhov](https://www.glukhov.org/documentation-tools/markdown/gfm-vs-commonmark-vs-pandoc-markdown/)
22. [styleguide/docguide/style.md at 3591b2e540cbcb07423e02d20eee482165776603 · google/styleguide · GitHub](https://github.com/google/styleguide/blob/3591b2e540cbcb07423e02d20eee482165776603/docguide/style.md)
23. [styleguide/docguide/style.md at gh-pages · google/styleguide · GitHub](https://github.com/google/styleguide/blob/gh-pages/docguide/style.md)
24. [Releases · adr/madr · GitHub](https://github.com/adr/madr/releases)
25. [Context rot: what long-context research says, and how it should shape an agent session — Oleg Chursin](https://olegchursin.com/notes/context-rot)
26. [Callouts & Admonitions - MyST Markdown](https://mystmd.org/guide/admonitions)
27. [Tags · DavidAnson/markdownlint · GitHub](https://github.com/DavidAnson/markdownlint/tags)
28. [Markdown Alerts and Callouts: \[!NOTE\], Admonitions](https://markdific.com/docs/markdown/alerts-callouts/)
29. [Pandoc User’s Guide](https://pandoc.org/MANUAL.pdf)
30. [\[BUG\] Read tool does not limit itself to 2000 lines by default · Issue #6910 · anthropics/claude-code · GitHub](https://github.com/anthropics/claude-code/issues/6910)
31. [Feature: ginormous file read calls succeed undesirably — context poison and confident continuation · Issue #14991 · google-gemini/gemini-cli · GitHub](https://github.com/google-gemini/gemini-cli/issues/14991)
32. [--- title: Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices.md)
33. [(PDF) LongCodeBench: Evaluating Coding LLMs at 1M Context Windows](https://www.researchgate.net/publication/391707124_LongCodeBench_Evaluating_Coding_LLMs_at_1M_Context_Windows)
34. [Contents list - GOV.UK Publishing Design Guide](https://design-guide.publishing.service.gov.uk/components/content-list/)
35. [Guide - GOV.UK Publishing Design Guide](https://design-guide.publishing.service.gov.uk/frontend-templates/guide/)
36. [Semantic Line Breaks](https://sembr.org/)
37. [madr 4.0.0 on npm - Libraries.io - security & maintenance data for open source software](https://libraries.io/npm/madr)
38. [Is Stack Overflow Obsolete? An Empirical Study of the Characteristics of ChatGPT Answers to Stack Overflow Questions](https://arxiv.org/abs/2308.02312v4)
39. [Identifying Inaccurate Descriptions in LLM-generated Code Comments via Test Execution](https://arxiv.org/html/2406.14836)
40. [We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs](https://arxiv.org/abs/2406.10279v3)
41. [Releases · DavidAnson/markdownlint-cli2-action · GitHub](https://github.com/davidanson/markdownlint-cli2-action/releases)
42. [Changelog 0.23.3 - Update dependencies 0.23.2 - Update dependencies 0.23.1](https://raw.githubusercontent.com/DavidAnson/markdownlint-cli2/HEAD/CHANGELOG.md)
43. [Fedora 45 markdownlint-cli2 DoS Fixes FEDORA-2026-8f8cd892e5](https://linuxsecurity.com/advisories/fedora/fedora-45-markdownlint-cli2-2026-111766)
44. [vscode-markdownlint/CHANGELOG.md at main · DavidAnson/vscode-markdownlint · GitHub](https://github.com/DavidAnson/vscode-markdownlint/blob/main/CHANGELOG.md)
45. [actions/markdownlint-cli2-action - markdownlint-cli2-action - PSI GIT Service](https://gitea.psi.ch/actions/markdownlint-cli2-action/src/branch/dependabot/npm_and_yarn/markdownlint-cli2-0.25.0)
46. [markdownlint-cli2/CHANGELOG.md at main · DavidAnson/markdownlint-cli2 · GitHub](https://github.com/DavidAnson/markdownlint-cli2/blob/main/CHANGELOG.md)
47. [Release v0.4.0 · rvben/rumdl · GitHub](https://github.com/rvben/rumdl/releases/tag/v0.4.0)
48. [Release v0.3.11 · rvben/rumdl · GitHub](https://github.com/rvben/rumdl/releases/tag/v0.3.11)
49. [Release v0.2.79 · rvben/rumdl · GitHub](https://github.com/rvben/rumdl/releases/tag/v0.2.79)
50. [Rules - mdlint](https://mdlint.dev/rules/)
51. [Markdown Alerts — GitHub \[!NOTE\] Callout Syntax](https://docs-md.com/guides/markdown-alerts)
52. [Markdown Extensions: Complete Guide to GFM, Pandoc, MultiMarkdown (2026)](https://guidest.com/markdown/extensions/)
53. [Markdown Cheat Sheet: Syntax, Examples and Free PDF](https://markdific.com/resources/markdown-cheat-sheet/)
54. [Your README Renders Differently on GitHub and in VS Code: What Works Where - DEV Community](https://dev.to/typefire/your-readme-renders-differently-on-github-and-in-vs-code-what-works-where-4jfe)
55. [Docusaurus Markdown: Syntax Beyond Standard GFM - Markdown Editor Online](https://markdowneditoronline.com/blog/docusaurus-markdown)
56. [Markdown Footnotes Across Platforms: Where They Actually Render](https://www.markdowntools.com/blog/markdown-footnotes-across-platforms)
57. [Same Code, Different Behavior: A Controlled Mutation Study of Code–Documentation Inconsistency in Coding Agents](https://arxiv.org/html/2612.33345v1)
58. [Organise and group GOV.UK content - GOV.UK content and publishing guidance](https://www.gov.uk/guidance/content-design/organising-and-grouping-content-on-gov-uk)
59. <https://arxiv.org/pdf/2406.14836>
60. [People who frequently use ChatGPT for writing tasks are accurate and robust detectors of AI-generated text](https://arxiv.org/abs/2501.15654)
61. [Delving into LLM-assisted writing in biomedical publications through excess vocabulary](https://arxiv.org/abs/2406.07016)
62. [Mapping the Increasing Use of LLMs in Scientific Papers](https://arxiv.org/abs/2404.01268)
63. <https://aclanthology.org/2024.emnlp-main.279.pdf>
64. [GitHub - jolars/specification: Semantic Line Breaks Specification · GitHub](https://github.com/jolars/specification)
65. [MADR template: Markdown architectural decision records](https://hysenlabs.com/projects/adr-madr)
66. [CITATION.cff · Issue #3170 · KeYProject/key · GitHub](https://github.com/KeYProject/key/issues/3170)
67. [Sharing Research Software: Reproducible, Citable, and Discoverable: Adding a CITATION.cff File](https://ucospo.net/research-software-citable-discoverable/instructor/adding-citation-file.html)
68. [madr - npm](https://www.npmjs.com/package/madr?activeTab=versions)
69. [markdownlint/docs/RULES.md at main · markdownlint/markdownlint · GitHub](https://github.com/markdownlint/markdownlint/blob/main/docs/RULES.md)
