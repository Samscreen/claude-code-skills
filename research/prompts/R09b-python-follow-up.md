# RESEARCH RUN R09b: Python, what R09 didn't reach

For the repository rmccann-hub/claude-code-skills · Prompt version 2 · Updated 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professional developers will judge it, so it must be current, precise and sourced. Today is 26 December 2026.

This run informs two existing modules: python-coding and python-security. It follows R09 (26 October 2026). They already cover supported versions, Python 3.15's UTF-8 default, project layout, dependency groups, time zones, subprocess, unpickling, archives and Ruff's default rules. Fetching a URL a user supplies, checking attestations, invented package names, pandas, DuckDB and Pydantic are covered elsewhere, so leave them out.

## Rules

1. Primary sources first: official documentation, PEPs, and each project's own release notes, changelogs, repositories and advisories. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. For every study, give the design, sample, results and limits, and say whether it's peer-reviewed. Label a vendor's own figures as the vendor's.
7. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
8. Don't use document-sharing sites or unofficial copies.
9. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R09b · FORM: research-result v1
Save as: R09b-RESULT.md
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

- OpenAI's acquisition of Astral has closed, and uv, Ruff and ty are still under MIT or Apache-2.0.
- ty is now marked Production/Stable on PyPI. We haven't checked whether it reached 1.0, or what Astral promises about compatibility.
- requests sets no default timeout; httpx defaults to five seconds.
- pip installs PEP 735 dependency groups with --group, since pip 25.1.
- setuptools, hatchling and uv's build backend all write PEP 639's License-Expression.

## Questions

### Priority

1. Python 3.15's language changes in everyday code: explicit lazy imports (PEP 810), frozendict (PEP 814), sentinels (PEP 661), closed TypedDicts (PEP 728) and TypeForm (PEP 747). Give each one's final form from What's New in 3.15, and the first release of Ruff, mypy, Pyrefly, pyright and ty that handles it.
2. Packaging and publishing a library: uv's build backend against hatchling, setuptools and flit-core, with versions and status; PEP 639 license expressions, which backends write them, and what PyPI requires; PEP 735 groups in pip; and uv publish with PyPI trusted publishing.
3. HTTP clients: for requests, httpx, urllib3 2.x and urllib.request, the default timeout, TLS verification and certificate store (including a company's own root certificate on Windows), retries, whether credentials follow a redirect to another host, how to cap a response's size, current versions, maintenance status, and CVEs from 2025 and 2026.
4. Astral's ownership and its tools: whether the acquisition announced on 19 March 2026 has closed; any license or governance change to uv, Ruff and ty, from both companies' own announcements and each repository's license file; and ty's current version, its stability promise, and how its results compare with mypy, pyright and Pyrefly on the typing conformance suite.

### Standard

5. What assistants get wrong in Python, measured: published studies of deprecated or removed APIs, and of code written for the wrong Python version, in generated Python, with method and rates.
6. Hidden and bidirectional characters in Python sources: Ruff's rules (PLE2502, RUF001 to RUF003), whether any is on by default, and what CPython itself does with them (Trojan Source, CVE-2021-42574).
7. Shipping a Python program to Windows desktops: the current versions and status of PyInstaller, Nuitka and Briefcase; code signing and antivirus false positives, from each project's docs; and free-threaded and JIT builds of 3.15 on Windows, supported or experimental.
