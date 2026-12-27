# RESEARCH RUN R68: One set of skills and rules for every AI tool

For the repository Samscreen/claude-code-skills · Prompt version 1 · Written 27 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills, an open format that Claude, Codex, GitHub Copilot, Cursor, Gemini CLI and others read: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 27 December 2026: if you run it later, use the day you run it as today.

It informs `skills-across-tools` and `agent-context-files`, two modules on guidance that has to work whichever AI tool or model reads it. The skills already hold writing an Agent Skill, the folder each main tool reads skills from, what a line in AGENTS.md has to earn, prompt injection, locking down Claude Code, Cursor and Codex, and choosing a model, so give only what's newer or missing there.

The reader is one developer who keeps about 20 skills and an AGENTS.md in each of several repositories. They use Claude Code most, and want the same guidance to work in Codex, GitHub Copilot, Cursor, Gemini CLI and Antigravity, in opencode with a model on their own PC, and in the chat apps. They work on two kinds of PC: their own at home, where they're the administrator, and a company's, where IT controls accounts, updates and what may run. Some run Windows 11 and some run Linux (Fedora or an immutable relative such as Bazzite, Ubuntu, Debian and Arch).

## Rules

1. Primary sources first: the Agent Skills specification and repository, AGENTS.md's own site, the Model Context Protocol's specification, each vendor's documentation and changelog (Anthropic, OpenAI, GitHub, Cursor, Google, opencode, Mistral, JetBrains, Zed, Ollama, LM Studio), the tools' own source code where it's open, and peer-reviewed papers or preprints with code on instruction following and context files. Use secondary sources only where no primary source covers the point, and label them "secondary".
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

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R68 · FORM: research-result v1
Save as: R68-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match. End each with a small table: | Point | Windows 11 | Linux | Home PC | Company PC |
5. Tools: | Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about which tool reads which file, which frontmatter fields work where, and which tools support skills, hooks and MCP, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Agent Skills, AGENTS.md and MCP are the three open formats the main tools share. Hooks, permissions, subagents and slash commands are each vendor's own.
- AGENTS.md is read by nearly every coding agent but Claude Code, which needs a line importing it.
- Codex lists skill names without descriptions, so a good name matters more there than a good description.
- The chat apps of ChatGPT, Gemini and Claude each accept uploaded skills on some paid plans, with different limits.
- No tool reads a skill's references without being told to, so the main file must say which to open.
- Models from different makers follow the same instructions to different degrees, and a rule tuned on one can be ignored or overdone by another.
- Shouted rules (MUST, NEVER, capitals) help older and smaller models and make newer ones overreact.
- Long context files lower success on coding tasks as often as they raise it.
- A model of 4 to 9 billion parameters on an ordinary PC can't reliably choose well among 20 skills.
- Security differs most: some tools ask before running a skill's script and some don't.

## Questions

1. The matrix today: for each tool, on Windows 11 and on Linux, whether it reads Agent Skills, AGENTS.md, its own rule files and MCP servers, from which folders, in what order, with what size limits, and in its cloud, desktop, command-line, editor and phone versions. Include chat apps and what each plan allows.
2. The formats: the current Agent Skills specification and what changed in 2026, optional fields and who honors them, versioning and signing, registries and installers (`gh skill`, `gemini skills`, `npx skills` and others), and how each tool updates an installed skill.
3. How each tool chooses a skill and loads it: what its model is shown, how much, when it's cut, how to see what loaded, and how to make it choose the right one. Include measured results where someone has published them.
4. Writing for any model: what the vendors' own prompting guides agree on and where they differ, and studies on instruction wording, order, length, examples, emphasis and context files across models of different makers and sizes, down to models that run on a PC with 16 GB of memory.
5. What has no shared form: hooks, permission rules, sandboxes, subagents, commands, scheduled runs and memory. For each, the nearest equal in every tool, what to do where there's none, and tools that write one source out into each vendor's files, with their state and failures.
6. Testing the same guidance in several tools: free or cheap ways to run a set of requests through each tool without a person, what each allows by its terms, measuring whether the right skill loaded and was followed, how many runs a fair comparison needs, and keeping company data and secrets out of tools that aren't approved for them.
