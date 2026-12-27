# RESEARCH RUN R66: Keeping a fork that lasts

For the repository Samscreen/claude-code-skills · Prompt version 1 · Written 27 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills, an open format that Claude, Codex, GitHub Copilot, Cursor, Gemini CLI and others read: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 27 December 2026: if you run it later, use the day you run it as today.

It informs a new module, `keeping-a-fork`, on carrying your own changes to someone else's project for years. The skills already hold branching, merge strategies, rebasing and recovery, commit messages, versioning and releases, reading old code, open-source licenses and two agents reviewing each other's work, so leave those out except where a fork changes the answer.

The reader is one developer who keeps forks of open-source programs, mostly in C and Python: one with a dozen changes carried for years and releases of its own, and a few that exist to fix one bug. AI coding agents do much of the merging. They work on two kinds of PC: their own at home, where they're the administrator, and a company's, where IT controls accounts, updates and what may run. Some run Windows 11 and some run Linux (Fedora or an immutable relative such as Bazzite, Ubuntu, Debian and Arch).

## Rules

1. Primary sources first: Git's documentation, GitHub's, GitLab's and Codeberg's documentation, distribution guides on carrying patches (Debian, Fedora, Arch, openSUSE), the Linux kernel's stable and backport documentation, the documentation of long-lived forks that publish their process (such as Chromium-based browsers, LLVM and downstream kernels), the licenses' own texts and FAQs, and peer-reviewed studies of forks and merge conflicts. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. **Both systems, both places.** For every tool, command, path and recommendation, say whether it holds on Windows 11, on Linux, or on both, and give the equal where it doesn't. Say where the answer changes between a person's own PC and a company's: Windows Home against Pro and Enterprise, administrator rights, policy and updates IT controls, licenses that are free only for personal use, and company data. Write "the same on both" where you checked and it is, and "not found" where you couldn't tell.
7. **Any AI tool.** Where an answer involves an AI assistant or coding agent, give what holds for all of them first, then the differences for Claude, ChatGPT and Codex, Gemini, GitHub Copilot, Cursor, and models run on one's own PC. Don't answer for one vendor alone, and don't present one product's feature as if every tool had it.
8. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
9. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
10. Open every page you cite and copy the quote from the page itself, never from a search result's summary. In our last four runs about one checked claim in four was wrong in whole or part, mostly versions, dates and "not found" for things that exist.
11. Give a price, a limit or a speed only with its date, its plan or hardware, and what it was measured against. Label a vendor's own figures "vendor".
12. Depth over breadth. There are six questions: answer each one fully before starting the next, and list what you didn't reach under "Not covered". A quote you didn't copy from the opened page doesn't count as a source: open the page, or put the claim under "Not found".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R66 · FORM: research-result v1
Save as: R66-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match. End each with a small table: | Point | Windows 11 | Linux | Home PC | Company PC |
5. Tools: | Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about syncing forks, `git rerere`, rebasing published branches, version numbers and license notices, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Keep a clean copy of upstream's branch that nobody commits to, and put your changes on another.
- Merging upstream in keeps published history. Rebasing a stack of patches keeps the changes easy to read. A fork others build from should merge.
- Small, separate and named changes last. A change spread over many files conflicts every time.
- Taking upstream in often, in small steps, costs less in total than once a year.
- `git rerere` remembers how a conflict was settled, but only on the PC where it happened unless shared.
- The dangerous conflict is the one Git doesn't report: both sides merge cleanly and the program behaves differently.
- Sending a change upstream is the cheapest way to stop carrying it, even when it takes months.
- A fork must say it's a fork in its version output and its files, so bug reports go to the right place.
- Never use upstream's version numbers for your own builds. Add your own suffix.
- The GPL asks for changed files to be marked, with a date, and for the source of what you ship. MIT and Apache-2.0 ask for less, and Apache-2.0 also wants changed files marked.
- GitHub turns off Actions and Dependabot alerts on new forks, and a private fork of a public repository isn't possible.

## Questions

1. Whether to fork: a patch file, a plugin, a wrapper, a pinned version with a patch step, or a fork. What each costs over years, with evidence, and signs that a fork should end.
2. Structure that lasts: branches, a clean upstream copy, merge against rebase and patch-stack tools (quilt, `git format-patch`, StGit, git-branchless, topgit and what distributions use), how large forks organize their changes, a list of what's carried and why, and keeping your changes small and at the edges.
3. Taking upstream in: how often, a repeatable procedure, reading what changed before merging (options, output, file formats, dependencies), `rerere`, conflicts, and catching changes that merge cleanly and behave differently, with tests that compare the two builds.
4. Security and upkeep: hearing of upstream's fixes and advisories, taking one fix without the rest, dependency and advisory alerts on a fork, automation that opens a merge pull request, what GitHub switches off on a fork, and what happens to forks when upstream disappears, changes license or goes private.
5. Saying what a build is: version numbers, suffixes that sort correctly, build information in the program and its output, package names, trademarks and upstream's wishes on naming, where bug reports should go, and shipping builds for Windows and Linux from a fork.
6. Giving back: getting a change accepted, splitting and rewording a carried change, when upstream doesn't answer, upstreams that refuse work made with AI and how to find out, sign-off and contributor agreements, license duties when shipping a fork, and studies of what makes merges between forks go wrong, with AI agents doing the merging.
