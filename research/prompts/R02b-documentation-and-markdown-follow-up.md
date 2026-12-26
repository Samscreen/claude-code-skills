# RESEARCH RUN R02b: Documentation and Markdown, what R02 didn't reach

For the repository rmccann-hub/claude-code-skills · Prompt version 2 · Updated 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professional developers and writers will judge it, so it must be current, precise and sourced. Today is 26 December 2026.

This run informs three existing modules: writing-style, prose-check and documentation. It follows R02 (23 September 2026). They already cover plain words, Vale and its packages, Diátaxis, Mermaid on GitHub, documentation site tools (MkDocs, Material's end of life in 2027, Zensical, Sphinx, Docusaurus), docs generated from code, and tested examples. What belongs in AGENTS.md or CLAUDE.md is covered elsewhere, so leave it out.

## Rules

1. Primary sources first: specifications, official documentation, published style guides, original papers, and each project's own release notes. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. For every study, give the design, sample, effect size and limits, and say whether it's peer-reviewed. Label a vendor's own figures as the vendor's.
7. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
8. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R02b · FORM: research-result v1
Save as: R02b-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Tools: | Tool | Purpose | Current version | Released | Install or run command | License | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI writing and coding assistants make, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- markdownlint's built-in rules check heading order, list markers, line length, blank lines around blocks and a language on each fence, but not sentence case or how deeply lists nest.
- GitHub's alerts (> [!NOTE] and four others) and footnotes are not in the GitHub Flavored Markdown spec, whose last version is 0.29-gfm from 2019.
- GitLab and VS Code's Markdown preview render GitHub's alert syntax as alerts.
- Neither Google's nor Microsoft's developer style guide sets a page-length limit.
- MADR 4.0.0 (17 September 2024) is still the latest MADR release.
- Coding agents may read only part of a long file, and the evidence for that is mostly the vendors' own notes.

## Questions

### Priority

1. What markdownlint can check: for each of these house rules, the markdownlint rule ID, its default and the config key that sets it: one # heading per file, no skipped levels, at most four levels, sentence case, - bullets, two-space and three-space list indents, two nesting levels at most, blank lines around blocks, a language on each fence, and wrapping at 100 characters except tables, URLs and code. Give current versions of markdownlint and markdownlint-cli2, the config files each reads, any well-kept alternative such as rumdl, and the rules nothing covers.
2. Alerts, footnotes and task lists outside GitHub: whether GitLab, Bitbucket, VS Code, Pandoc, Docusaurus, Sphinx with MyST, and Zensical each render them, and what a reader sees when one doesn't.
3. How agents read long or chained documents: papers and benchmarks from 2024 to 2026 on agents reading long files, partial reads, and links followed through several files, with the model, date and effect size; and each coding agent's documented size limits for files it reads.
4. Page length and splitting for people: what Google's, Microsoft's, Write the Docs', GOV.UK's and Diátaxis's guidance say about page length, one topic per page, tables of contents and next or previous links, with exact quotes and where they disagree. Add any measured evidence on long pages against split pages.
5. Text an AI wrote: published guidance and studies from 2024 to 2026 on how readers judge AI-written documentation, which habits mark it, how often its technical claims are wrong, and what large open-source projects require when a contributor uses it for docs.

### Standard

6. Line wrapping: the Semantic Line Breaks spec's status, and which large projects' docs guides choose one sentence per line, a fixed width or no wrapping, with the reasons each gives, quoted.
7. Decision records: Nygard's 2011 format as he published it, MADR's plans, and guidance from adr.github.io, AWS, Microsoft and the UK government on one file per decision against a single log, and on marking a decision superseded.
8. Citation files: the current Citation File Format version, and what GitHub's "Cite this repository" reads from it.
