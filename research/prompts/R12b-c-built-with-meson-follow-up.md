# RESEARCH RUN R12b: C built with Meson, what R12 didn't reach

For the repository rmccann-hub/claude-code-skills · Prompt version 2 · Updated 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professional developers will judge it, so it must be current, precise and sourced. Today is 26 December 2026.

This run informs four existing modules: c-build, c-coding, c-security and testing-patterns. It follows R12 (27 October 2026). They already cover GCC's and Clang's default C modes, sanitizers, _FORTIFY_SOURCE level 3, clang-tidy, scan-build, Cppcheck, libFuzzer, WrapDB, OpenSSF's Compiler Options Hardening Guide of 20 August 2026, safe string, number and file handling, and the 2026 CWE Top 25. C++ and Rust are covered elsewhere, so leave them out.

## Rules

1. Primary sources first: each project's own repository, documentation, release notes and advisories, the distributions' own documentation, Microsoft Learn, standards bodies and original papers. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. For every study, give the design, sample, effect size and limits, and say whether it's peer-reviewed.
7. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
8. Don't use document-sharing sites or unofficial copies of paid standards.
9. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R12b · FORM: research-result v1
Save as: R12b-RESULT.md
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

- meson test reads TAP from a test declared with protocol : 'tap', and cmocka can write TAP.
- Check and µnit have had no release since 2020.
- OSS-Fuzz takes only projects with a significant user base or critical to global IT infrastructure, and ClusterFuzzLite runs the same targets in a project's own CI.
- OpenSSF's Compiler Options Hardening Guide covers GCC and Clang, and not MSVC.
- MSVC has AddressSanitizer for C, and no equivalent of UndefinedBehaviorSanitizer.
- Studies have measured the weaknesses in C code that AI assistants write, Pearce et al. (IEEE S&P 2022) among them, but few cover current models.

## Questions

### Priority

1. Unit-test frameworks for C under Meson: cmocka, Unity, Check, Criterion and µnit: each one's latest release and date, recent activity, license, the output formats it writes, which meson test protocol reads them (exitcode, tap, gtest), mocking support, and any WrapDB entry. End with a recommendation for a small command-line program, and the reasons.
2. Fuzzing beyond libFuzzer: libFuzzer's own maintenance status; building one target for both libFuzzer and AFL++ from a Meson build; AFL++'s current release; OSS-Fuzz's acceptance criteria; and ClusterFuzzLite's status and GitHub Actions setup. Include what a fuzz target for a text or log parser should look like, from a project's own docs.
3. MSVC for C: the recommended warning level and /analyze; hardening (/GS, /guard:cf, /CETCOMPAT, /DYNAMICBASE, /HIGHENTROPYVA, /sdl, /Qspectre) and which are on by default; /fsanitize=address for C; its C17 and C23 support; and how each reaches a Meson build (b_sanitize, b_vscrt, get_supported_arguments).
4. AI assistants and C, measured: studies from 2022 to 2026 of weaknesses in AI-generated C and of memory-safety bugs AI found or fixed: models, sample size, CWE classes and rates, quoted from the papers.
5. Meson itself: releases since 1.12, with dates, notable changes and deprecations, and any security advisory for Meson, Ninja or WrapDB.

### Standard

6. Distribution hardening: the flags Ubuntu 26.04 LTS's GCC builds in, and the build flags of RHEL 10 and Fedora 45, each from its own documentation; and whether any adds -ftrivial-auto-var-init or -fzero-call-used-regs.
7. References to rely on: whether the SEI CERT C Coding Standard is still maintained, and its current edition; and C2y's status and expected date from WG14.
8. Memory safety short of a rewrite: Clang's -fbounds-safety and GCC's and Clang's counted_by attribute: status, first compiler version, and who uses them, from the compilers' own docs.
