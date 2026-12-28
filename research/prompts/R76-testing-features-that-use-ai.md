# RESEARCH RUN R76: Testing a program that uses an AI model: is it good enough, and did the last change make it worse

For the repository Samscreen/claude-code-skills · Prompt version 3 · Written 28 December 2026, updated 28 December 2026

## Who this is for

A public repository that other code repositories are set up, audited and kept current against. It holds Agent Skills, an open format that Claude, Codex, GitHub Copilot, Cursor, Gemini CLI and others read: Markdown guidance plus small scripts. Professionals in each field will judge it, so it must be current, precise and sourced. It was written on 28 December 2026: if you run it later, use the day you run it as today.

It informs a new module, `testing-ai-features`, on measuring the answers a program gets from a model. The skills already hold choosing a model, building an agent's loop with limits, turning documents and speech into model input, prompt injection, what AI use costs, testing ordinary code, agents that write tests, checking numbers a model read from a document (sums, known lists, a person), and intervals and before-and-after tests for small samples. None says how to tell whether a model's answers are right often enough, or how to catch a change that makes them worse.

The reader is one person who builds and looks after software for a small company, usually with an AI coding agent, adding one AI step to a tool people rely on: reading a supplier's document, sorting requests, drafting a reply, or answering questions from company files. They work on two kinds of PC: their own at home, where they're the administrator, and a company's, where IT controls accounts, updates and what may run. Some run Windows 11 and some run Linux (Fedora or an immutable relative such as Bazzite, Ubuntu, Debian and Arch).

## Rules

1. Primary sources first: OpenAI's, Anthropic's, Google's and Microsoft's own evaluation guides, the documentation and licenses of promptfoo, Inspect (UK AI Security Institute), DeepEval, Ragas, Langfuse, MLflow and OpenTelemetry's generative AI conventions, NIST's AI Risk Management Framework and its generative AI profile, and peer-reviewed or preprint studies of model judges, prompt sensitivity, repeatability and people overseeing automated answers. Use secondary sources only where no primary source covers the point, and label them "secondary".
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

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R76 · FORM: research-result v1
Save as: R76-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

Then these sections, in this order:

1. Summary: at most 15 bullets a professional must know today.
2. Corrections: every "What we believe" item that was wrong or out of date, with the right fact and its source.
3. Facts table: | # | Fact | Value | Source URL | Exact quote | Date |
4. Findings: one section per question below, numbered to match. End each with a small table: | Point | Windows 11 | Linux | Home PC | Company PC |
5. Tools: | Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
6. Changing in the next 12 months: deprecations, end-of-support dates, announced breaking changes.
7. Common mistakes, including those AI assistants make about model judges, sample sizes, temperature zero, public benchmarks and what evaluation tools cost, with sources.
8. Sources and licenses: | Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
9. Not found, contested, not covered.

## What we believe (confirm or correct each)

- Twenty to fifty real examples with known right answers find most of the large faults, and a public benchmark finds almost none of them.
- A check in code (a sum, a known list, a schema, an exact match) beats a model judging an answer wherever one can be written.
- A model judge favors longer answers, its own maker's style and the first of two choices.
- Temperature zero doesn't make a hosted model give the same answer every time.
- A hosted model can change under the same name, so pin a dated version where the maker offers one.
- A person approving hundreds of mostly right answers stops noticing the wrong ones.
- The examples must be kept apart from the ones used to write the prompt.
- The best of eight vision models got 96.5% of fields right on clean invoices and 87.5% on scanned receipts (a 2025 preprint), so about one field in 29 and in 8 is wrong.
- The free tiers of evaluation services keep what you send them.

## Questions

1. The example set: how many examples are needed to tell 90% right from 95%, worked out; choosing them from real work, hard cases and refusals included; writing down what "right" means so two people agree; keeping some hidden; personal and company data in them, with what each AI service's terms say about keeping and training on files sent to it, by plan; and growing the set from real mistakes.
2. Scoring: checks in code first, then exact and partial matches, people, and model judges, with the measured accuracy and biases of judges and how to test a judge against people; scoring each step as well as the whole; costs of each kind of mistake; and repeat runs, with how to report the spread in one plain sentence.
3. In use: running the set before a prompt, model or library change, in CI and on one's own PC, at what cost; pinned model versions and each maker's retirement notice; watching live answers without keeping private text; when to answer "I don't know" or pass to a person; and what studies say keeps a person's check from becoming a rubber stamp.
4. Tools: promptfoo, Inspect, DeepEval, Ragas, Langfuse, MLflow and the makers' own, compared by license, what leaves the PC, both systems, hosted and local models, and upkeep; when fifty lines of one's own are enough; and one small, complete example that reads a value from a document, scores it and fails a build when it gets worse.
