# Docs for people and agents

Read this for how long a page should be and how to split one, how much of a file an agent reads,
what long context does to a model's answers, `llms.txt`, where to break lines, and documentation
an AI wrote: how to keep it true, and what projects ask of it.

Which kind of page to write, and the tools that build and check it, are `documentation`; layout is
`markdown-format`; how a sentence reads is `writing-style`. What earns a line in `AGENTS.md` is
agent-engineering's agent-context-files, and the size limits for a repository's files are
project-bootstrap-and-audit's.

## Rules

1. **Split a page by reader and topic, not at a length.** No style guide read here sets a page
   limit (fact `dfa-lengths`). A page that answers two questions is two pages.
2. **Put the answer and the warnings first.** People scan, and agents may receive only the first
   part of a file.
3. **Open a page past about 100 lines with a contents list, or a sentence naming what it
   covers,** so a reader who got part of it knows what's missing (fact `docs-skill-toc`).
4. **Link each part directly from one index.** An agent may read only the head of a file it
   reached through another file (fact `docs-skill-toc`).
5. **Keep a file an agent must read whole under the smallest limit it will meet,** in the table
   below.
6. **Treat shorter context as a help, not a proof.** Studies show models doing worse as input
   grows; none measured how a document was split.
7. **Publish `llms.txt` for a docs site whose readers send agents to it,** generated from the
   site's own index. Expect nothing from it in search.
8. **Check every claim in a page an AI wrote against the code or the source,** and run each
   command and example, before it's merged. A person answers for it.
9. **Follow the project's own policy on AI text before contributing,** and disclose it where
   asked. Policies on documentation differ.
10. **Follow the file's own line breaks.** Never rewrap a paragraph you didn't change.

### Splitting a document

The standard sets the budgets and the recipe: *File governance*, under *Budgets*; dimension 4's
split recipe; and *Merge, delete, leave alone*. For any document:

- **Split by topic and kind of page,** never into parts 1, 2 and 3 of one topic.
- **Move a section whole,** deleting it from the old file in the same commit, and fix the links
  to it.
- **A new file names the homes it considered,** as *File governance* requires.

A title that needs an "and", or headings for different readers, is a sign to split. A reference
people search, or a tutorial read from top to bottom, can stay long.

### How much of a file an agent reads

Read from each product's documentation or source, 2026-12-26. These change often:

| Agent | What one read returns |
|---|---|
| Claude Code | Up to a token limit of 25,000 or more, then the first page with a `PARTIAL view` notice; a file over 256 KB is refused (fact `dfa-claude-read`) |
| Codex | It reads through the shell, whose output is cut in the middle past 10,000 tokens by default (fact `dfa-codex-read`) |
| Copilot in VS Code | 2,000 lines, and 2,000 characters of a line (fact `dfa-copilot-read`) |
| Gemini CLI | 2,000 lines, and 2,000 characters of a line (fact `dfa-gemini-read`) |
| Cursor | Its docs state no limit; a user reported 250 lines in 2025 (fact `dfa-cursor-read`) |
| claude.ai | A skill's file past 16,000 characters lost its middle (this catalog's test, 2026-10-26) |

Most say what they cut and can read on, at the cost of another call. About 16,000 characters fits
every documented limit here. Codex also stops at 32 KiB of `AGENTS.md` (fact `dfa-codex-read`),
and GitHub advises about 1,000 lines at most for a Copilot instruction file (fact
`dfa-copilot-read`).

### Where to break lines

This style wraps at 100 characters (`markdown-format`). In someone else's repository, theirs
holds, and they differ (fact `dfa-wrap`): Django and CPython wrap at 80. GitLab leaves it to the
writer, at the end of a clause or near 100. Kubernetes wraps by hand, such as at the end of a
sentence. rustc's development guide checks its breaks at sentences and clauses with a tool.

### Documentation an AI wrote

- **Give it the code, not the topic.** Text written from the implementation, its tests and a real
  run has something to be checked against.
- **Look up each option name, default, version, link and package,** and cut any reason nobody
  recorded. Models name packages that don't exist, which an attacker can register (fact
  `dfa-packages`).
- **Turn claims into tests.** Generating tests from a comment and running them found wrong
  comments where tools comparing text with code didn't (fact `dfa-comments`).
- **When code changes, change its docs in the same pull request.** Agents follow a stale page
  and seldom say it disagrees with the code (fact `dfa-stale-docs`).

What projects ask (facts `dfa-policy-allow`, `dfa-policy-refuse`):

| Project | Documentation written with AI |
|---|---|
| LLVM | Allowed once the contributor has checked and edited it; pull request descriptions are human-written |
| Rocky Linux's docs | Allowed, disclosed where much of it is unchanged |
| Kubernetes | Allowed and disclosed, with no AI named as co-author |
| EFF's projects | Code may be assisted; comments and documentation are written by a person |
| Gentoo | Refused, with everything else made with AI |

State your own rule in `CONTRIBUTING.md`: whether AI text is allowed, what to disclose, and that
the contributor has read and tested it.

## Mistakes

- **"Keep pages under 500 lines" quoted as evidence.** It's one vendor's limit for a skill's
  main file, not a finding about readers.
- **A long-context benchmark cited to prove a split.** It measured long input, not files.
- **Cutting a page into fragments for AI search.** Google says not to bother (fact `dfa-llms`).
- **`llms.txt` kept by hand,** so it lists pages that have gone.
- **Asking a second model whether the first one's page is right,** in place of running it.

## Audit

Severity uses the standard's status words: `BLOCKER`, `DRIFT`, `GAP`, `OVER`, `MIRROR`,
`UNVERIFIABLE-HERE`, `OK` and `N/A`.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Files agents must read | `wc -m` on context files, skills and runbooks, against the table | `DRIFT` past the limit | Split, or move detail out |
| Openings | Pages past 100 lines that don't say what they hold | `GAP` | Add a contents list |
| Chains | A page reached only through another page | `GAP` | Link it from the index |
| Docs an AI wrote | Commands, options and package names nobody ran or looked up | `BLOCKER` where following one does harm; else `DRIFT` | Run it, then fix or cut |
| A policy on AI text | `CONTRIBUTING.md`, where outsiders contribute | `GAP` | State the rule |

## Why

### No page length

A 1995 study, as GOV.UK's research notes report it, found that short pages help people find and
keep information, and that a long one gives a broader view (fact `dfa-govuk-length`). Google
wants shorter documents for newcomers, and Microsoft a way to navigate a long one. **Cost:**
judgment, where a number would be quicker to check. **Choose differently:** a file an agent reads
whole gets a number, since a tool cuts it.

### Short files for agents

Read limits are the firm reason. The studies are a softer one: 11 of 13 models fell below half
their short-input score at 32,000 tokens, one fell from 29% to 3% on code, and scores fell even
when the model had found every relevant passage (fact `dfa-long-input`). **What they don't
show:** that two files beat one holding the same text, or how today's models do. **Cost:** more
files, and links to keep.

### `llms.txt`

It's a proposed index at a site's root, for agents; Google Search ignores it (fact `dfa-llms`).
Of about 38,000 sites with one, 97% had no request for it in May 2026, and coding agents were
among the few readers (fact `dfa-llms-use`). **Cost:** little, when a build writes it.

### Text an AI wrote

About a fifth of the comments from the best model in one 2024 study were wrong, and tools
comparing them with the code didn't notice (fact `dfa-comments`). In another, people missed the
errors in answers 39% of the time (fact `dfa-answers`). Newer models may do better, and no study
found here rates AI-written guides. **Others** refuse it outright, which nobody can verify. Of 118
projects' policies, 78% allow assisted work and 51% ask for disclosure (fact `dfa-policy-count`).
**Cost:** reading each claim against its source, which can take longer than writing it.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `docs-skill-toc` | Anthropic: references one level deep, a table of contents past 100 lines, as files may be read partly | [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) | "Keep references one level deep from SKILL.md." and "For reference files longer than 100 lines, include a table of contents at the top." and "head -100" | 2026-12-26 | 2027-03-26 |
| `dfa-lengths` | Google and Microsoft: shorter for newcomers, short in general; no number of pages or words | [Google](https://developers.google.com/tech-writing/two/large-docs), [Microsoft](https://learn.microsoft.com/en-us/style-guide/scannable-content/) | "often work better as shorter documents" and "In general, keep web content short." | 2026-12-26 | 2027-06-26 |
| `dfa-govuk-length` | GOV.UK's notes on a 1995 study (Dee-Lucas) | [GOV.UK](https://www.gov.uk/government/publications/govuk-content-principles-conventions-and-research-background/govuk-content-principles-conventions-and-research-background) | "breaking down information into more, shorter pages leads to better understanding" | 2026-12-26 | 2027-12-26 |
| `dfa-claude-read` | Claude Code: a token limit of at least 25,000 a read, 256 KB a whole file | [Tools](https://code.claude.com/docs/en/tools-reference), [variables](https://code.claude.com/docs/en/env-vars) | "Whole file over 256 KB" and "which is at least 25,000 tokens" | 2026-12-26 | 2027-03-26 |
| `dfa-codex-read` | Codex: 10,000 tokens of command output; 32 KiB of `AGENTS.md` | [Shell](https://raw.githubusercontent.com/openai/codex/main/codex-rs/core/src/unified_exec/mod.rs), [defaults](https://raw.githubusercontent.com/openai/codex/main/codex-rs/config/defaults.toml) | "DEFAULT_MAX_OUTPUT_TOKENS: usize = 10_000" and "project_doc_max_bytes = 32768" | 2026-12-26 | 2027-03-26 |
| `dfa-copilot-read` | Copilot: 2,000 lines a read; instruction files to about 1,000 | [Read tool](https://raw.githubusercontent.com/microsoft/vscode/main/extensions/copilot/src/extension/tools/node/readFileTool.tsx), [GitHub Docs](https://docs.github.com/en/copilot/tutorials/use-custom-instructions) | "MAX_LINES_PER_READ = 2000" and "MAX_LINE_LENGTH = 2000" and "maximum of about 1,000 lines" | 2026-12-26 | 2027-03-26 |
| `dfa-gemini-read` | Gemini CLI: 2,000 lines a read | [Constants](https://raw.githubusercontent.com/google-gemini/gemini-cli/main/packages/core/src/utils/constants.ts) | "DEFAULT_MAX_LINES_TEXT_FILE = 2000" and "MAX_LINE_LENGTH_TEXT_FILE = 2000" | 2026-12-26 | 2027-03-26 |
| `dfa-cursor-read` | A user's report on Cursor, April 2025 | [Forum](https://forum.cursor.com/t/read-250-lines-in-agent-mode/83618) | "they still only receive the first 250 lines" | 2026-12-26 | 2027-03-26 |
| `dfa-long-input` | Longer input, worse answers: NoLiMa, LongCodeBench, and a study with retrieval perfect | [NoLiMa](https://arxiv.org/abs/2502.05167), [LongCodeBench](https://arxiv.org/abs/2505.07897), [Length alone](https://arxiv.org/abs/2510.05381) | "11 models drop below 50%" and "from 29% to 3% for Claude 3.5 Sonnet" and "performance still degrades substantially" | 2026-12-26 | 2027-12-26 |
| `dfa-llms` | `llms.txt` is a proposal, at v2.1; Google Search ignores it | [llms.txt](https://llmstxt.org/), [Google](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) | "The /llms.txt file, v2.1" and "Google Search ignores them" and "no requirement to break your content" | 2026-12-26 | 2027-06-26 |
| `dfa-llms-use` | Few `llms.txt` files are fetched (Ahrefs' customers, May 2026) | [Ahrefs](https://ahrefs.com/blog/llmstxt-study/) | "97% saw no requests for it whatsoever in May" and "in our data is coding agents." | 2026-12-26 | 2027-06-26 |
| `dfa-wrap` | Where five projects break lines | [Django](https://docs.djangoproject.com/en/dev/internals/contributing/writing-documentation/), [CPython](https://raw.githubusercontent.com/python/devguide/main/documentation/markup.rst), [GitLab](https://docs.gitlab.com/development/documentation/styleguide/text_and_formatting/), [Kubernetes](https://raw.githubusercontent.com/kubernetes/website/main/content/en/docs/contribute/style/style-guide.md), [rustc](https://raw.githubusercontent.com/rust-lang/rustc-dev-guide/main/README.md) | "at 80 characters wide" and "maximum line length is 80 characters" and "Wrapping lines is a preference, not a requirement." and "wrapping can happen at the end of a sentence" and "Check semantic line breaks" | 2026-12-26 | 2027-12-26 |
| `dfa-comments` | A fifth of the best model's comments were wrong; generated tests found them (2024) | [arXiv](https://arxiv.org/abs/2406.14836) | "roughly a fifth of its comments contained demonstrably inaccurate statements" and "no statistically significant relationship with comment accuracy" | 2026-12-26 | 2027-12-26 |
| `dfa-answers` | ChatGPT's answers in 2023: half held an error, and readers missed many | [arXiv](https://arxiv.org/abs/2308.02312) | "52% of ChatGPT answers contain incorrect information" and "39% of the time" | 2026-12-26 | 2027-12-26 |
| `dfa-packages` | Models name packages that don't exist | [arXiv](https://arxiv.org/abs/2406.10279) | "at least 5.2% for commercial models" | 2026-12-26 | 2027-12-26 |
| `dfa-stale-docs` | Agents followed docs that disagree with code, and rarely said so (preprint) | [arXiv](https://arxiv.org/abs/2612.33345) | "yet agents explicitly recognize the conflict in at most 7.54" | 2026-12-26 | 2027-06-26 |
| `dfa-policy-allow` | LLVM, Rocky Linux and Kubernetes allow it, with conditions | [LLVM](https://raw.githubusercontent.com/llvm/llvm-project/main/llvm/docs/AIToolPolicy.md), [Rocky](https://docs.rockylinux.org/guides/contribute/ai-contribution-policy/), [Kubernetes](https://raw.githubusercontent.com/kubernetes/community/main/contributors/guide/contributing.md) | "using an AI to generate documentation" and "Pull request descriptions must always be human-written." and "You MUST disclose your use of AI tools" and "Listing AI tooling as a co-author" | 2026-12-26 | 2027-06-26 |
| `dfa-policy-refuse` | EFF wants documentation from a person; Gentoo refuses all | [EFF](https://www.eff.org/deeplinks/2026/02/effs-policy-llm-assisted-contributions-our-open-source-projects), [Gentoo](https://wiki.gentoo.org/wiki/Project:Council/AI_policy) | "comments and documentation be authored by a human" and "It is expressly forbidden to contribute" | 2026-12-26 | 2027-06-26 |
| `dfa-policy-count` | 118 policies in 1,000 popular repositories | [arXiv](https://arxiv.org/abs/2605.16706) | "78% of the AI policies allow" and "51% of the AI policies require the disclosure" | 2026-12-26 | 2027-12-26 |

## Sources

Rules here are in this skill's own words; each quote is a dated fact above.

| Source | Used for | License |
|---|---|---|
| Google, GitHub, Django, Kubernetes, Rocky Linux, GitLab, GOV.UK | Length, wrapping, policy | Open licenses, attributed: short quotes |
| Codex, Gemini CLI, VS Code, LLVM, CPython's guide, rustc's guide | Read limits, wrapping, policy | Open source: short quotes |
| Microsoft, Anthropic, EFF, Gentoo, Ahrefs, Cursor's forum, llmstxt.org | Length, limits, policy, use | Their terms: short quotes, linked |
| The arXiv papers above | Measurements | Abstracts, some non-commercial: figures and short quotes |
