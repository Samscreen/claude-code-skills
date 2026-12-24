# RESEARCH RUN R18: Internationalization, privacy and compliance

For the repository rmccann-hub/claude-code-skills · Prompt version 4 · Updated 24 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professional developers will judge it, so it must be current, precise and sourced. Today is 24 December 2026.

This run informs two modules that don't exist yet: internationalization, and privacy-and-compliance. Accessibility is already covered, so leave it out.

## Rules

1. Primary sources first: official documentation, specifications, standards bodies, regulators, courts, and each project's own release notes. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
7. Don't use document-sharing sites or unofficial copies of paid standards.
8. Law: say who a rule applies to and from what date, and separate what is in force from what is proposed or delayed. This is developer guidance, not legal advice.
9. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R18 · FORM: research-result v1
Save as: R18-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Tools: | Tool | Purpose | Current version | Released | Install or run command | Source |
6. Changing in the next 12 months.
7. Common mistakes, including those AI coding assistants make, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Unicode 17.0 was released in September 2025. CLDR 48 and ICU 78 followed. Newer versions may be out.
- ICU MessageFormat 2 was finalized in 2025.
- The EU Cyber Resilience Act's reporting obligations apply from 11 September 2026 and its main obligations from 11 December 2027, with a lighter regime for open-source stewards.
- SPDX 3.0 and the REUSE specification 3.3 are current.

## Questions

### Priority

1. Text: the current Unicode version, UTF-8 everywhere, normalization, grapheme clusters, case-insensitive comparison and locale-aware sorting. Show the right way in Python, TypeScript and C#.
2. Dates, numbers and languages:
   - the IANA time zone database, when storing UTC is right and when it isn't (future local events), and daylight-saving pitfalls
   - ECMAScript Intl and Temporal: which browsers and Node versions support them
   - formatting numbers, dates and currency; current CLDR and ICU versions
   - plurals and messages: ICU MessageFormat 2, gettext and Fluent
   - right-to-left layout with CSS logical properties
   - what a program used in only one language should still do from the start
3. Privacy for developers:
   - data minimization, personal data in logs, retention, deletion, pseudonymization and privacy by design
   - GDPR basics for developers
   - US state privacy laws: how many are in force, who they cover, and whether they reach employee and business-contact data
   - cookie consent
   - internal business tools that hold only employee and customer contact data: what applies
4. The EU Cyber Resilience Act: its dates; who counts as a manufacturer and who as an open-source steward; reporting through ENISA's platform; SBOM requirements; and what a small open-source project that publishes skills and tools must do, if anything.
5. The EU AI Act: the obligations and dates that matter to software teams, with any 2025-2026 changes or delays.

### Standard

6. Licensing compliance: SPDX license expressions, REUSE and its tool, compatibility of Apache-2.0 with GPL-2.0, GPL-3.0, MIT, BSD and MPL, third-party notices in practice, DCO versus CLA, and OpenChain (ISO/IEC 5230).
7. AI-generated code: the US Copyright Office's position and court rulings through today.
8. Security contact files: security.txt (RFC 9116), SECURITY.md, coordinated disclosure, and CVE numbering for small projects.
9. Crash reports: any regulator, court or EDPB text on whether an automatic crash upload is strictly necessary, and GDPR's legal bases for crash and usage data.
