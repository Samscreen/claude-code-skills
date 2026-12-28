# RESEARCH RUN R77: Building an MCP server so any AI tool can reach a company's own system safely

For the repository Samscreen/claude-code-skills · Prompt version 3 · Written 28 December 2026, updated 28 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills, an open format that Claude, Codex, GitHub Copilot, Cursor, Gemini CLI and others read: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 28 December 2026: if you run it later, use the day you run it as today.

It informs a new module, `mcp-servers`, on writing, testing, running and securing servers for the Model Context Protocol. The skills already hold treating an outside MCP server as code you run, prompt injection, where each AI tool keeps its MCP settings, REST and OAuth, SQL Server and a reporting copy of an ERP, taking in other people's files, building a small web app in Python, and hosting an internal tool on Windows. None says how to build a server.

The reader is one person who builds and looks after software for a small company, usually with an AI coding agent, who wants several AI tools to look things up in a database, an ERP or a folder of documents, read-only first. They work on two kinds of PC: their own at home, where they're the administrator, and a company's, where IT controls accounts, updates and what may run. Some run Windows 11 and some run Linux (Fedora or an immutable relative such as Bazzite, Ubuntu, Debian and Arch).

## Rules

1. Primary sources first: the Model Context Protocol specification and its changelog, its official SDKs' repositories and documentation (Python, TypeScript, C#), its registry and Inspector, the MCP pages of Claude, ChatGPT and Codex, Gemini, GitHub Copilot, Cursor and Visual Studio Code, the OAuth 2.1 draft and the RFCs the specification names, OWASP's MCP work, published advisories for MCP servers, and studies of how many tools a model can choose among. Use secondary sources only where no primary source covers the point, and label them "secondary".
2. Cite every fact: the URL, the exact sentence you relied on in quotation marks, and a date (the source's own, otherwise the date you read it).
3. Never guess. Write "not found" when you can't source something. Write "contested" when good sources disagree, and give each side with its source.
4. Versions: for every product, give the current stable version and its release date, its end-of-support date, and any release due within 6 months. Flag anything that reaches end of support within 12 months.
5. "What we believe" may be wrong or out of date. Confirm or correct every item with a source. The corrections are the most valuable part of this run.
6. **Both systems, both places.** For every tool, command, path and recommendation, say whether it holds on Windows 11, on Linux, or on both, and give the equal where it doesn't. Say where the answer changes between a person's own PC and a company's: Windows Home against Pro and Enterprise, administrator rights, policy and updates IT controls, licenses that are free only for personal use, and company data. Write "the same on both" where you checked and it is, and "not found" where you couldn't tell.
7. **Any AI tool.** Where an answer involves an AI assistant or coding agent, give what holds for all of them first, then the differences for Claude, ChatGPT and Codex, Gemini, GitHub Copilot, Cursor, and models run on one's own PC. Don't answer for one vendor alone, and don't present one product's feature as if every tool had it.
8. Studies: give what was measured, the sample, the effect size, the year, and whether anyone has repeated it. Link the paper or its abstract page, not an article about it.
9. For each source, name its license and say whether an Apache-2.0 repository may quote it briefly, paraphrase it or adapt its code, and with what attribution.
10. Open every page you cite and copy the quote from the page itself, never from a search result's summary. In our last eighteen runs, of 480 checked claims 71 were wrong in whole or part and 61 more couldn't be used, mostly versions, dates, rates, and "not found" for things that exist.
11. Give a price, a limit or a speed only with its date, its plan or hardware, and what it was measured against. Label a vendor's own figures "vendor".
12. Depth over breadth. There are only four questions, so one run can finish them: answer each one fully before starting the next, and list what you didn't reach under "Not covered". Keep the facts table to the 40 facts that matter most, and leave out a version number that changes no advice. A quote you didn't copy from the opened page doesn't count as a source: open the page, or put the claim under "Not found".
13. Prefer a source that opens for anyone, with no sign-in and no script needed to show its text: a session opens every link again. Where GitHub holds the page's source, give its `raw.githubusercontent.com` link. List each page that refused you, with what you hoped to find there, under "Not found".

## Output

Write one Markdown report. Its first three lines must be exactly:

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R77 · FORM: research-result v1
Save as: R77-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match. End each with a small table: | Point | Windows 11 | Linux | Home PC | Company PC |
5. Tools: | Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about which transport is current, which client supports what, OAuth in MCP, and returning whole tables, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- A command-line program that prints JSON serves a coding agent as well as an MCP server does, with less to look after.
- Standard input and output suits one person's PC, and streamable HTTP suits a shared server; the older HTTP with server-sent events is deprecated.
- A few tools named for the job beat one tool for each API call or a tool that runs any SQL.
- Tool descriptions fill the model's context on every request unless the client defers them.
- Most clients support tools, and few support resources, prompts, sampling or elicitation.
- A read-only database login is a stronger guard than a tool that checks its SQL text.
- A server that reads both private data and outside text can be made to leak the first by the second.
- Anything written to standard output that isn't the protocol breaks a local server.

## Questions

1. When and what: MCP against a command-line program, a skill with a script, or a plain API; what the specification's current version holds and what changed in the last two; and which parts each AI tool supports today, in one dated table.
2. Designing tools: how many, names, descriptions, inputs and errors a model can act on; paging, sizes and summaries; read-only and destructive hints and who honors them; asking the person before a write; and measured results on how tool count and wording change a model's choices.
3. Building and testing: a small, complete, tested read-only server in Python that looks up an order in SQLite, and what changes for SQL Server and for C#; the Inspector and automated tests; logging; versions; installing it on Windows and Linux with no administrator rights; and running it for several people on Windows Server.
4. Safety: signing people in to a shared server and passing on who asked; least rights at the database; secrets; injection through the data it returns; limits on rate, rows and cost; an audit trail; what a company should approve; real advisories and incidents with their causes; and what may be sent to a hosted model.
