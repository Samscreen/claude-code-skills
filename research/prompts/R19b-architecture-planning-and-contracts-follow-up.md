# RESEARCH RUN R19b: Architecture, planning and contracts, what R19 didn't reach

For the repository rmccann-hub/claude-code-skills · Prompt version 1 · Written 2 December 2026

Paste this whole file into a new chat with Research turned on. Nothing else is needed.

## Who this is for

A public repository that is the reference other code repositories are set up, audited and kept
current against. It holds Agent Skills for Claude Code (Markdown guidance plus small scripts), the
checks that test them, and research like this. Professional developers will judge it, so it must
be current, precise and sourced. Today is 2 December 2026.

This run informs these categories: architecture-and-design, api-patterns.

## What this run is for

A follow-up to R19 (filed 2 December 2026). R19 answered REST design, specifications and API
security from primary sources, and listed architecture, planning with AI agents, refactoring and
contracts between programs as not covered. This run covers those, and the few API questions R19
left open. Don't repeat what R19 settled: OpenAPI 3.2.1, AsyncAPI 3.1.0, RFC 9700, RFC 10017,
RFC 10008, the RateLimit and Idempotency-Key drafts, MADR 4.0.0 and Spec Kit 1.4.7.

## Rules

1. **Primary sources first:** official documentation, specifications and standards bodies, and
   each project's own release notes, changelogs and security advisories. Use secondary sources
   (respected books, well-known engineering blogs, surveys) only where no primary source covers
   the point, and label them "secondary".
2. **Cite every fact:** the URL, the exact sentence you relied on in quotation marks, and a date
   (the source's own date, otherwise the date you read it).
3. **Never guess.** Write "not found" when you can't source something. Write "contested" when good
   sources disagree, and give each side with its source.
4. **Versions:** for every product, give
   - the current stable version and its release date;
   - its end-of-support date;
   - any release due within 6 months, with the expected date and its source.

   Flag anything that reaches end of support within 12 months.
5. **"What we believe" is my current understanding and may be wrong or out of date.** Confirm or
   correct every item, each with a source. The corrections are the most valuable part of this run.
6. **Licences:** for each source, name its licence and say what an Apache-2.0 repository may do
   with it: quote briefly, paraphrase, or adapt its code examples, and with what attribution.
7. **Depth over breadth.** Finish the Priority questions fully. If you run out of room, list the
   rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

```text
RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R19b · FORM: research-result v1
Save as: R19b-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed. If you lack context, the owner will attach a file whose first line starts HANDOFF-FOR: rmccann-hub/claude-code-skills.
```

Then these sections, in this order:

1. **Summary:** at most 15 bullets a professional must know today.
2. **Corrections:** every "What we believe" item that was wrong or out of date, with the right
   fact and its source.
3. **Facts table:** `| # | Fact | Value | Source URL | Exact quote | Date |`
4. **Findings:** one section per question below, numbered to match.
5. **Tools:** `| Tool | Purpose | Current version | Released | Install or run command | Config file | Source |`
6. **Changing in the next 12 months:** deprecations, end-of-support dates, announced breaking
   changes.
7. **Common mistakes,** including those AI coding assistants make in this area, with sources.
8. **Sources and licences:** `| Source | Licence | Quote? | Paraphrase? | Adapt code? | Attribution |`
9. **Not found, contested, not covered.**

## What we believe (confirm or correct each)

- A modular monolith is the better default than microservices for a small team, and services
  are split out only when a module needs to scale or deploy on its own.
- The C4 model has four levels (context, containers, components, code), and arc42 is a
  12-section template; both are free to use.
- Fitness functions, from *Building Evolutionary Architectures*, are automated checks that keep
  an architecture's chosen qualities from eroding.
- AWS's Well-Architected Framework has six pillars, including sustainability; Azure's has five.
- Consumer-driven contract testing with Pact catches breaking API changes before deployment.
- Fowler's refactoring catalogue is free online, and a refactoring changes structure without
  changing behavior, under tests.

## Questions

### Priority

1. **Architecture choices for a small team:** Published evidence and the most-cited guidance,
   with dates, on a modular monolith against microservices; hexagonal and clean architecture;
   the parts of domain-driven design a small team uses (bounded contexts, a shared language);
   and when each is overkill. Measured outcomes where they exist.
2. **Describing an architecture:** The C4 model and arc42 from their own sites (current
   version, license, levels or sections), architecture decision records beyond MADR, and
   diagrams as code (Structurizr, Mermaid, PlantUML: current versions and licenses).
3. **Planning work with AI coding agents:** Primary sources and measured evidence, from 2024
   on, on planning before coding: spec-driven tools besides Spec Kit, plan-then-execute,
   slicing work into small verifiable steps, and whether a written plan improves an agent's
   results. Give each study's design and effect size.
4. **Contracts between programs:** Consumer-driven contracts (Pact: current version, how the
   broker works), the tolerant reader, expand-and-contract for changing a schema or an API in
   place, and property-based tests run against two implementations.

### Standard

5. **Refactoring:** Fowler's catalogue (refactoring.com), the safe workflow under tests, and
   automated refactoring support in the main IDEs and language servers.
6. **Quality attributes:** Fitness functions, and the AWS, Azure and Google Cloud architecture
   frameworks' current pillars, from each vendor's own pages.
7. **What R19 left open on APIs:** filtering conventions (Google AIP-160, Microsoft, Zalando),
   API keys against OAuth for service-to-service calls, CORS from the Fetch Standard and MDN,
   GraphQL depth and complexity limits from primary sources, and Google AIPs 122, 151, 154 and
   185 quoted directly.
