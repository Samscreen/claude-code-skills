# RESEARCH RUN R17: Legacy languages and modernization

For the repository rmccann-hub/claude-code-skills · Prompt version 3 · Updated 24 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professional developers will judge it, so it must be current, precise and sourced. Today is 24 December 2026.

This run informs two modules that don't exist yet: legacy-languages (reading and safely changing old code, one section per language) and legacy-modernization (how to test, replace or migrate an old system). VBA, Windows PowerShell 5.1, and expand-and-contract database changes are already covered, so leave them out.

## Rules

1. Primary sources first: official documentation, vendor lifecycle pages, specifications, standards bodies, and each project's own release notes. Use secondary sources (respected books, well-known engineering blogs) only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
7. Don't use document-sharing sites or unofficial copies of paid standards or books.
8. Vendor claims about AI migration tools are claims. Label them as the vendor's, and look for independent results.
9. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R17 · FORM: research-result v1
Save as: R17-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Tools: | Tool | Purpose | Current version | Released | Install or run command | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI coding assistants make, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Microsoft's "It Just Works" support statement covers the VB6 runtime on current Windows versions, but not the VB6 IDE.
- VBScript is being phased out of Windows: a feature on demand first, disabled by default around 2027, then removed. Classic ASP is still supported in IIS.
- .NET Framework 4.8.1 is the last version and is supported as part of Windows.
- Python 2 reached end of life in January 2020, PHP 7.4 in November 2022, and AngularJS in December 2021.
- Visual FoxPro reached end of support in 2015.
- COBOL's current standard is ISO/IEC 1989:2023, and GnuCOBOL 3.2 was the last stable release we knew of.
- Fortran 2023 (ISO/IEC 1539-1:2023) is the current standard.
- IBM i 7.6 was released in 2025, and free-form RPG IV is the modern style.
- Perl 5.42, Delphi 13 and Free Pascal 3.2.x were the last releases we knew of. Newer ones may be out.

## Questions

### Priority

1. Microsoft's older languages and platforms: VB6, VBScript, classic ASP, .NET Framework (WinForms, WebForms, WCF, Remoting), batch files, Access and Visual FoxPro. For each, give:
   - its support status, with dates
   - the modern target the vendor recommends, and what others recommend
   - the official or best migration tools, and what they don't convert
   - the main traps when reading or changing its code
   - how to test it before changing it
   Include what VBScript's removal breaks: classic ASP, logon scripts, scheduled tasks, installers, and VBA code that calls VBScript.RegExp or Scripting objects.
2. How to change old code safely, citing Michael Feathers, Martin Fowler and others, with current tools:
   - characterization (golden master) tests and approval testing, such as ApprovalTests and Verify
   - finding a place to test code that was never built for testing
   - the strangler fig pattern, branch by abstraction, and anti-corruption layers
   - running old and new side by side and comparing results, including how to handle expected differences
   - when to leave it alone, wrap it, rewrite it or buy a replacement
3. AI-assisted modernization:
   - what AWS Transform, GitHub Copilot app modernization, IBM watsonx Code Assistant for Z and similar tools do today
   - independent results and known failures
   - how to verify code an AI translated
   - mistakes AI assistants make with old code, such as COBOL decimal arithmetic, VB6 Variant and default-property behavior, 1-based arrays, On Error Resume Next, and implicit conversions

### Standard

4. The same five points as question 1, more briefly, for: Python 2, PHP 5 to 7, Java 8 and older, C89 and C++98, jQuery and AngularJS, and Perl 5.
5. The same, briefly, for: COBOL, RPG on IBM i, Fortran, Pascal and Delphi, and ColdFusion.
6. Reading unfamiliar old code: which tools parse these languages today (tree-sitter grammars, ctags, code search, dependency graphs), finding dead code, and recovering why the code does what it does.
7. Case studies from 2023 to 2026 of legacy migrations that succeeded or failed, with their lessons, from official reports or the organizations themselves where possible.
