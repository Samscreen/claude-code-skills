# RESEARCH RUN R08b: Git, GitHub and CI/CD, what changed since R08

For the repository rmccann-hub/claude-code-skills · Prompt version 2 · Updated 26 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professional developers will judge it, so it must be current, precise and sourced. Today is 26 December 2026.

This run informs five existing modules: ci-workflows, actions-security, action-pinning, branches-and-merging and commits-and-pull-requests. It follows R08 (23 September 2026). They already cover pinning by SHA, lockfiles, persisted credentials, pull_request_target basics and Dependabot's cooldown. Package installs, provenance and AI code review are covered elsewhere, so leave them out.

## Rules

1. Primary sources first: official documentation, specifications, and each project's own release notes, changelogs and advisories. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
7. Don't use document-sharing sites or unofficial copies.
8. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R08b · FORM: research-result v1
Save as: R08b-RESULT.md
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

- Since 2 December 2026, a default rule blocks pull_request_target on public repositories that have no event policy.
- Workflow lockfiles (.github/workflows/actions.lock, made by gh actions-lock) have been generally available on every plan since 28 October 2026, and Dependabot regenerates their entries.
- Dependabot raises no security alert for an action pinned to a full commit SHA.
- Merge queues need a repository owned by an organization: public, or private on Enterprise Cloud.
- A workflow skipped by a path filter leaves its required check pending, so the pull request can't merge. A job skipped by its "if:" reports success.
- Runners default to Node 24, and Node 20 was removed on 23 September 2026.
- actions/checkout v7.0.1 is the newest release.
- Git 2.98.0 (21 December 2026) is current, and Git 3.0 has no release date.

## Questions

### Priority

1. GitHub Actions since 23 September 2026: list every GitHub changelog entry on Actions from that date to today. For each, give the date, a quote and what a workflow author must change. Cover the pull_request_target rule as enforced, the newest major of each actions/* action with its release tag, lockfiles since general availability, the runtime after Node 24, runner images (ubuntu-latest, Windows, macOS), and billing for hosted and self-hosted runners.
2. Rulesets and merge queues: new rule types and settings since September. Which plan push rulesets need, from the current docs. Which rules and branch protections a private repository gets on GitHub Free, Team and Enterprise Cloud, as a table. Whether personal accounts can now use merge queues.
3. Dependabot: changes since September to cooldown, grouping of security updates, ecosystems, lockfile support for actions and auto-triage rules, and whether it now raises alerts for SHA-pinned actions.
4. Code scanning and secret scanning: changes since September to CodeQL default setup, CodeQL's analysis of workflow files, Copilot Autofix, code scanning as merge protection, and push protection defaults. Give the date and the plan for each, public and private repositories apart.

### Standard

5. Signing commits: compare SSH, GPG and Sigstore's gitsign from Git's and GitHub's docs: what shows as "Verified", vigilant mode, and how the ruleset rule that requires signed commits treats merges made in the web interface, by bots and through the API. Give gitsign's current version and date.
6. Git itself: releases after 2.56.1 (26 October 2026), with dates, notable changes and security fixes from the release notes, and Git 3.0's status from the project's own pages.
7. Large files: Git LFS's current version, GitHub's LFS storage and bandwidth quotas and billing per plan, its file-size limits for pushes, and when its docs advise LFS over a release asset.
