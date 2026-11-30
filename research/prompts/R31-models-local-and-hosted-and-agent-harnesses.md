# RESEARCH RUN R31: Models, local and hosted, and agent harnesses

For the repository rmccann-hub/claude-code-skills · Prompt version 1 · Written 30 November 2026

Paste this whole file into a new chat with Research turned on. Nothing else is needed.

## Who this is for

A public repository that is the reference other code repositories are set up, audited and kept
current against. It holds Agent Skills for Claude Code (Markdown guidance plus small scripts), the
checks that test them, and research like this. Professional developers will judge it, so it must
be current, precise and sourced. Today is 30 November 2026.

This run informs these categories: model-choice, agent-harness, and the local-server part of ai-agent-security.

## What this run is for

Two planned modules. `model-choice` says when to use a local model and when a hosted one, what
data may leave the machine, how to size hardware, how to run local models safely, and how to
route between the two. `agent-harness` says how to build an agent on a framework or SDK: the
tool loop, its limits, state, and the loops that check its work. The owner's own reference
document supplied most of "What we believe", unsourced; confirm or correct each item. Claude
Code's settings, MCP's newest revision and OWASP's agentic list are R01b's; privacy law in
general is R18's; installing packages safely is R24's. Leave voice, image and video pipelines
out. Don't repeat those runs' findings; where one has changed since, say so.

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
RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R31 · FORM: research-result v1
Save as: R31-RESULT.md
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

- GPU memory, not compute, limits local inference. When a model's weights spill from the GPU
  into system RAM, generation slows five to ten times, to about 2 to 5 tokens a second.
- At 4-bit (GGUF `Q4_K_M`) a model's weights take about 0.6 GB per billion parameters, about 75%
  less than 16-bit with little loss of quality, and the KV cache needs another 20% to 40%.
- A 70B model at 4-bit needs about 40 to 44 GB, so 48 GB of GPU memory or two 24 GB cards.
- System RAM should be at least twice the GPU memory, and Apple silicon's unified memory is a
  strong alternative for large models.
- A local model's time to first token can be under 100 ms; a hosted API adds 50 to 200 ms.
- Proprietary code and personal data favor a local model; a hosted model is acceptable under a
  zero-data-retention agreement or a business associate agreement.
- Local hardware pays for itself after its cost divided by the monthly API spend less the local
  running cost.
- The best routing is a cascade: try the local model, check its output with a deterministic
  check, and escalate to a hosted model when the check fails. FrugalGPT's cascade uses a
  learned scorer, not refusal phrases.
- Ollama, Open WebUI and a LiteLLM proxy together make a standard local hub, run from their
  `main` image tags.
- LangGraph's default step limit is 10,007; its state lasts between runs only with a
  checkpointer; message state uses the `add_messages` reducer.
- A generator-critic loop should stop after 3 to 5 rounds and hand over to a person.
- Parallel coding agents, each in its own git worktree against an OpenAPI contract, avoid
  overwriting each other's work.

## Questions

### Priority

1. **Local or hosted, for which work:** Find published guidance and measured comparisons, from
   2025 on, of open-weight models against hosted frontier models on coding and agentic tasks
   (SWE-bench Verified and similar), with each model's size and the benchmark's date. Give time
   to first token and throughput measured for local runtimes and hosted APIs, and per-token
   prices for the main hosted APIs today. Find a published break-even analysis of local
   hardware against API spend, or say none exists.
2. **What leaves the machine:** For the Anthropic API and Claude's business plans, the OpenAI
   API, the Gemini API and Vertex AI, Azure OpenAI and Amazon Bedrock, quote from each
   provider's own policy pages: how long prompts and outputs are kept by default, whether they
   train models, whether zero data retention is offered and to whom, HIPAA business associate
   agreements, and data residency. Date each page. Then give the licenses of the main
   open-weight families (Llama, Qwen, Mistral, Gemma, DeepSeek, gpt-oss) and what each allows a
   company to do commercially.
3. **Sizing hardware:** From llama.cpp's and the runtimes' own docs or measurements: memory per
   billion parameters at FP16, Q8_0 and Q4_K_M; how to compute the KV cache for a context
   length; and measured slowdown when layers are offloaded to the CPU. List the GPUs and
   Apple silicon machines sold today with their memory and memory bandwidth, from the makers'
   pages. Say whether "system RAM twice the GPU memory" has any source.
4. **Running local models safely:** For Ollama, llama.cpp's server, vLLM, LM Studio, Open WebUI
   and the LiteLLM proxy: current version and date, license, the address each listens on by
   default and whether it asks for authentication, and their security advisories since 2025.
   Say how each documents exposing it beyond the machine, and whether pinning an image tag or
   a model's digest is documented.
5. **Routing between models:** Measured results for static routing, an LLM router and cascades:
   FrugalGPT, RouteLLM and later work, each with its cost saved and quality kept, and what
   check decided the escalation. Say which routers LiteLLM and the others ship.

### Standard

6. **Agent frameworks today:** For LangGraph, the Claude Agent SDK, the OpenAI Agents SDK and
   one or two others in wide use: current version and date; the tool loop; the default step or
   turn limit and how to set it; spending or token limits; how state is persisted and resumed;
   and how a person approves a step (interrupts). Quote each from its own docs.
7. **Loops that check an agent's work:** Measured evidence, from 2024 on, on self-critique
   against an external verifier (tests, linters, a second model), how many rounds help before
   results stop improving, and what stopping rule was used.
8. **Several agents at once:** Published practice and measurements on parallel coding agents:
   worktrees or containers per agent, contracts between them, and how often their merges
   conflict or break the build.
9. **Common mistakes,** including those AI coding assistants make here: model names from their
   training data that no longer exist, a local model server open to the network, a `latest`
   tag that changes under you, and a hosted model sent data a policy forbids, with sources.
