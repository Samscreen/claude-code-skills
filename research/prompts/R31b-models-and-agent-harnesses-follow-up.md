# RESEARCH RUN R31b: Models and agent harnesses, what R31 didn't reach

For the repository rmccann-hub/claude-code-skills · Prompt version 1 · Written 1 December 2026

Paste this whole file into a new chat with Research turned on. Nothing else is needed.

## Who this is for

A public repository that is the reference other code repositories are set up, audited and kept
current against. It holds Agent Skills for Claude Code (Markdown guidance plus small scripts), the
checks that test them, and research like this. Professional developers will judge it, so it must
be current, precise and sourced. Today is 1 December 2026.

This run informs these categories: model-choice, agent-harness.

## What this run is for

A follow-up to R31 (filed 1 December 2026), for the planned `model-choice` and `agent-harness`
modules. R31 didn't cover two of its questions, and leaned on secondary sources for providers'
terms, local servers and hardware. This run covers those two questions, and finds the primary
source for each item below or says none exists. Don't repeat what R31 settled from primary
sources: LangGraph's 10,007-step default, Ollama's loopback default, vLLM's `--api-key` warning,
LiteLLM's March 2026 compromise, OpenAI's 30-day abuse logs, the Claude Agent SDK's unlimited
default and the OpenAI Agents SDK's 10 turns.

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
RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R31b · FORM: research-result v1
Save as: R31b-RESULT.md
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

R31 reported these from secondary sources only.

- llama.cpp's `llama-server` moved its default port from 8080 to 9931 in release 0.7.0, in
  October 2026.
- Anthropic's "Covered Models" (Claude Fable 5 and Claude Mythos 5) keep prompts and outputs 30
  days on every platform, from 9 June 2026, and aren't available under zero data retention.
- The Anthropic API deletes inputs and outputs within 30 days.
- The paid Gemini API keeps abuse-monitoring data 55 days, and since 26 October 2026 new paid
  projects store requests by default (`store=true`).
- Amazon Bedrock doesn't store or log prompts and completions. (R31's cited page doesn't say
  this.)
- A 4-bit `Q4_K_M` GGUF uses 4.89 bits per weight and `Q8_0` 8.50, per llama.cpp's own table.
- LiteLLM's proxy needs version 1.84.0 or later to fix CVE-2026-42208 and CVE-2026-49468.

## Questions

### Priority

1. **Loops that check an agent's work:** Measured evidence, from 2024 on, on self-critique
   against an external verifier (tests, linters, a second model): how many rounds help before
   results stop improving, what stopping rule each study used, and whether a person reviewing
   earlier helps. Give each study's design, tasks and effect size.
2. **Several agents at once:** Published practice and measurements on parallel coding agents:
   a git worktree or a container per agent, contracts between them, how often their merges
   conflict or break the build, and what the frameworks and Claude Code document for it.
3. **Agent frameworks, what R31 missed:** The current version and release date of LangGraph,
   the Claude Agent SDK and the OpenAI Agents SDK. From each one's own docs: how state is saved
   and resumed (LangGraph's checkpointers, the `add_messages` reducer), how a person approves or
   rejects a step (interrupts, hooks, approvals), and any limit on tokens or spending.
4. **What leaves the machine, from the providers' own pages:** For each belief above about
   Anthropic, Google and Amazon, find the provider's own policy, terms or documentation page and
   quote it, dated; for Vertex AI too. Then, for Anthropic, OpenAI, Google, Microsoft and
   Amazon: whether a HIPAA business associate agreement is offered for their model APIs, and on
   what conditions.

### Standard

5. **Local servers R31 didn't reach:** llama.cpp's release notes or pull request for the port
   change. Open WebUI and LM Studio: current version, the address each listens on by default,
   whether it asks for a login, and their security advisories since 2025. LiteLLM's current
   version and the routing strategies it ships. Whether Ollama, Open WebUI and LiteLLM document
   pinning an image or model by digest.
6. **Hardware, from the makers:** GPU memory and memory bandwidth for the NVIDIA, AMD and Apple
   machines sold today for local models, from the makers' own pages. llama.cpp's own
   quantization table and any documented way to compute the KV cache's size. Any measured
   slowdown when layers are offloaded to the CPU, with the hardware named.
7. **Speed and price:** Measured time to first token and throughput for the main hosted APIs and
   for local runtimes on named hardware, from a benchmark that publishes its method. OpenAI's
   and Google's current per-token prices from their own pricing pages, and Anthropic's, to
   check R31's secondary figures.
