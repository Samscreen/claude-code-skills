# RESEARCH RUN R01b: Agent security and AI code review

For the repository rmccann-hub/claude-code-skills · Prompt version 2 · Updated 24 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills for Claude Code: Markdown guidance plus small scripts. Professional developers will judge it, so it must be current, precise and sourced. Today is 24 December 2026.

This run informs four existing modules: ai-agent-security, review-loops, agent-context-files and skill-builder. It follows R01 (23 September 2026) and R26 (10 November 2026). Claude Code's own changelog and settings pages are being read separately, so leave them out.

## Rules

1. Primary sources first: official documentation, specifications, standards bodies, original papers, security advisories, and each project's own release notes. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. For every product, give the current version or status and its date. Flag anything that ends or changes within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. For every study, give the design, sample, effect size and limits, and say whether it's peer-reviewed. Label a vendor's own figures as the vendor's.
7. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
8. Describe attacks well enough to defend against them. Don't include working attack text.
9. Depth over breadth. Finish the Priority questions fully, and list the rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R01b · FORM: research-result v1
Save as: R01b-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match.
5. Studies: | Study | Question | Sample | Result | Peer-reviewed? | Source |
6. Changing in the next 12 months.
7. Common mistakes, including those AI coding assistants make, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- OWASP's Top 10 for Agentic Applications 2026 runs from ASI01 to ASI10, with Agent Goal Hijack as ASI01.
- No defense reliably prevents prompt injection, so the practical answer is to limit what an agent can read, reach and change.
- MCP's current specification is 2026-07-28. The official MCP Registry checks who owns a namespace, not what a server does.
- Of the AI reviewers on GitHub, only Copilot's approval can count toward a branch's required reviews. CodeRabbit, Graphite, Gemini Code Assist and Cursor Bugbot only comment. We suspect this is out of date.
- Repository context files (AGENTS.md, CLAUDE.md) give no general gain in task success and add over 20% to cost, by one study (Gloaguen et al.).
- A model rates its own output higher than others' (Panickssery et al., arXiv:2404.13076).

## Questions

### Priority

1. OWASP's agentic list, item by item, from OWASP's own document and its source repository: each ASI item's exact name and its listed mitigations, quoted. Settle ASI04's name. Give the document's version, date and license. Say what the "agent control standard" in OWASP's 1 September 2026 press release is, and its status.
2. Real attacks on coding agents, 2025 to today: published incidents and CVEs affecting tools such as Claude Code, Copilot, Cursor, Codex and Gemini CLI, and MCP servers, skills or plugins. For each: how it got in, what it reached, the fix, and the control that would have stopped it. Then the independent measurements of defenses (sandboxing, network allow-lists, human approval, classifiers, design patterns such as CaMeL), with how often each still failed.
3. Measured evidence on AI code review in real repositories: the share of comments acted on, the false-positive rate, defects found against human reviewers, whether several AI reviewers beat one, and whether a reviewer from another model family finds more than one from the same family.
4. Measured evidence on context files: what AGENTS.md, CLAUDE.md or skill content does to task success, cost and rule-following; the effect of length; and which kinds of instruction help. Include anything that confirms or contradicts Gloaguen et al. and McMillan (arXiv:2605.10039).

### Standard

5. Other AI reviewers, from their own documentation: Copilot code review, CodeRabbit, Graphite, Gemini Code Assist, Cursor Bugbot and OpenAI's Codex. For each: whether it can approve or request changes, and whether that counts toward branch protection; which instruction files it reads, and from the base or the head branch; whether it runs code; and what it does with a comment a person dismissed.
6. MCP in practice: any specification revision newer than 2026-07-28 or announced; what the official registry verifies when a server is published; and what clients do when a tool's description changes after approval.
7. Government guidance on AI agents: the current editions of NIST AI 100-2 and AI 600-1, and any CISA, NCSC or joint guidance from 2026. Quote only controls that would change a rule for an agent session, such as on credentials, logging or a person's approval.
8. Records of agent work: the status of OpenTelemetry's GenAI conventions for agents, and whether any published format records a review round (who wrote, which commit was judged, the verdict).
