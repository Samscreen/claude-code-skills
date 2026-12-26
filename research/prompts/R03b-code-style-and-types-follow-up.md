# RESEARCH RUN R03b: Code style and types, what R03 didn't reach

For the repository rmccann-hub/claude-code-skills · Prompt version 2 · Updated 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professional developers will judge it, so it must be current, precise and sourced. Today is 26 December 2026.

This run informs these modules: code-style, types, agent-context-files. They already hold PEP 8's and Google's naming rules, Google's 40-line prompt to look again, Clippy's note that its complexity lint isn't a measure, one study of names against abbreviations, `git blame` ignore files, what each strict mode turns on in TypeScript, mypy and pyright, nullable in C#, pydantic and Zod, so leave those out.

## Rules

1. Primary sources first: each language's and tool's own documentation and release notes, primary style guides, and peer-reviewed studies. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
7. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
8. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R03b · FORM: research-result v1
Save as: R03b-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Tools: | Tool | Purpose | Current version | Released | Install or run command | License | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI coding assistants make, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- .NET's Framework Design Guidelines say to name Boolean properties with an affirmative phrase, optionally prefixed with "Is", "Can" or "Has".
- Once size is controlled for, no study shows that a complexity score predicts defects by itself.
- One study (Muñoz Barón, Wyrich and Wagner, ESEM 2020) checked cognitive complexity against measured understanding and found modest correlations.
- Static types would have caught about 15% of the public bugs one study examined (Gao, Bird and Barr, ICSE 2017).
- Ruff's pydocstyle (`D`) rules are off by default, and TSDoc is still a 0.x specification.
- Code written with AI assistants holds more duplicated code than before, by a vendor's figures that no independent study has confirmed.
- A formatter run by a hook or CI makes style rules in an agent's context file unnecessary.

## Questions

### Priority

1. Names for Booleans and units: what the .NET Framework Design Guidelines, Google's style guides, Abseil's tips, the Go wiki, the Rust API Guidelines and Swift's API Design Guidelines say about `is` and `has`, negative names, and units in a name (`timeout_ms`) against a unit type such as Go's time.Duration; and any controlled study of either.
2. Function size, nesting, complexity and defects: peer-reviewed studies linking them to defects, time to understand or review quality, with work on size as a confounder (El Emam and others, 2001), Muñoz Barón and others (2020), Peitek and others (2021), and anything since. Say whether each result held once size was controlled for.
3. Duplication, over-building and dead code in AI-written code: independent studies and vendors' figures from 2024 to 2026, kept apart, on duplicated code, needless layers, unused helpers and code thrown away within weeks; and tools that find each, with versions.
4. Comments and TODOs: measured evidence on comments that drift from the code (Wen and others, ICPC 2019, and later), how long a TODO lasts and whether one linked to an issue is resolved more often, and tools that flag a stale comment or a TODO past its date.
5. Style in an agent's context file against a tool: measured evidence on how well coding agents follow written style rules, compared with a formatter or linter run by a hook or CI, and what Anthropic, GitHub, OpenAI and Cursor advise.

### Standard

6. Which tool checks doc comments: for Python, JavaScript, TypeScript, C#, PowerShell, Go, Rust and Java, the rule that requires one on a public item, whether it's on by default, how to turn it on, and the tool's version.
7. Evidence that static types catch bugs: Gao, Bird and Barr, and every repetition since for TypeScript, Python type hints or C# nullable, and studies of types' effect on AI-written code.
8. Counting escape hatches: tools that report the share of `any`, casts and ignore comments, and baselines for existing errors: type-coverage, mypy's reports, pyright's --verifytypes, basedpyright, Pyrefly and ty, with versions and dates.
9. Two style rules argued about most, from primary sources: comments that say what against why, and early return against a single exit.
