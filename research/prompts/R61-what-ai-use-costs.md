# RESEARCH RUN R61: What AI use costs, and how to cut it without losing quality

For the repository Samscreen/claude-code-skills · Prompt version 1 · Written 27 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills, an open format that Claude, Codex, GitHub Copilot, Cursor, Gemini CLI and others read: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 27 December 2026: if you run it later, use the day you run it as today.

It informs a new module, `ai-running-costs`, on spending less on AI while keeping the results. The skills already hold choosing a local or a hosted model, open-weight licenses, sizing graphics memory for a local model, step and spending limits inside an agent you build, and prompt-injection safety, so leave those out except where cost changes the answer.

The reader is one developer and a small company of 1 to 50 users. They use AI in three ways: chat apps on a monthly plan, coding agents that run for hours, and small programs that call a model through an API. They work on two kinds of PC: their own at home, where they're the administrator, and a company's, where IT controls accounts, updates and what may run. Some run Windows 11 and some run Linux (Fedora or an immutable relative such as Bazzite, Ubuntu, Debian and Arch).

## Rules

1. Primary sources first: each vendor's pricing, limits, caching, batch and usage pages (Anthropic, OpenAI, Google, Microsoft and GitHub, Cursor, Mistral, DeepSeek), their admin and billing documentation, tokenizer documentation, model cards, Ollama's, llama.cpp's and vLLM's documentation, electricity price data from the US Energy Information Administration, and peer-reviewed papers or preprints with code. Use secondary sources only where no primary source covers the point, and label them "secondary".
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

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R61 · FORM: research-result v1
Save as: R61-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match. End each with a small table: | Point | Windows 11 | Linux | Home PC | Company PC |
5. Tools: | Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about AI prices, plan limits, token counts, caching and long context, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- A monthly plan costs far less than metered use for one person working all day, and metered use is cheaper for programs that run now and then.
- Most of a coding agent's cost is input read again on every step, so caching matters more than shorter answers.
- Cached input costs about a tenth of fresh input, and writing to a cache costs more than reading.
- Changing anything near the start of a prompt throws the cache away for everything after it.
- A long conversation costs more per step as it grows and gives worse answers near its limit, so starting fresh with a short handoff saves both.
- Batch processing halves the price for work that can wait a day.
- Sending easy steps to a smaller model saves money only when a check catches its mistakes.
- Several agents at once finish sooner and cost several times as much, mostly from each reading the same files.
- Tool descriptions and connected servers use input on every request, whether used or not.
- A model on your own PC costs only electricity once the hardware is bought, but its quality is lower on long coding tasks.
- The same text is a different number of tokens in each vendor's models, so a price per token can't be compared alone.

## Questions

1. What's paid for: plans against metered use for each vendor today, with prices, what each plan's limits are measured in, what happens at the limit, seats for a company, what a company plan adds (data kept out of training, single sign-on, usage reports), and the break-even point worked through for a light, a steady and an all-day user.
2. Where the money goes in a coding agent and in a chat: measured shares of cached input, fresh input, output and hidden reasoning, with the sources of the measurements, and how to see it for yourself in each tool.
3. Caching: how each vendor's works today (automatic or marked, how long it lasts, smallest size, price to write and read), what breaks it, how to lay out a prompt to keep it, and how to read the hit rate.
4. What cuts cost with quality held, with evidence: starting fresh, summaries, fewer connected tools, loading guidance only when needed, smaller models for easy steps, lower reasoning effort, batch processing, output limits. For each: the saving measured, the loss measured, and how to test it on your own work.
5. Stopping a runaway: spending caps, alerts, per-key and per-person limits, step limits and time limits, in each vendor's console and in unattended runs, which are hard stops and which only warn, and reported cases of large surprise bills.
6. A model on your own PC against a hosted one: total cost over three years with hardware, electricity and upkeep, for a 6 GB, a 16 GB and a 24 GB graphics card and for a PC with none, what quality it buys on published coding and document tasks, and when a small company comes out ahead.
