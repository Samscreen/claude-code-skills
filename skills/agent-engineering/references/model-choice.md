# Model choice

Read this for choosing a local or a hosted model for a task, what data a hosted model keeps and
for how long, health data and business associate agreements, open-weight licenses, sizing a GPU
or memory for a local model, running a local model server safely, or routing between a local and
a hosted model.

Building the agent loop itself, its limits, state and verifiers, is `agent-harness`.
Speech, images and video are `multimodal-pipelines`. Prompt injection and permissions
are `ai-agent-security`; installing the packages safely is `security`'s `supply-chain-security`.

## Rules

1. **Decide what may leave the machine before choosing the model.** Data that can't leave picks
   local, whatever the quality gap.
2. **Read the provider's own retention page for the exact model and plan,** never a summary:
   retention differs by model, plan and setting, and changed several times in 2026.
3. **Size a local model from its file, then add the context's cache:** it must fit in GPU memory.
4. **A local model server listens on 127.0.0.1 only, behind authentication if anything else needs
   it,** and runs a pinned version.
5. **Route by an external check, not a model's opinion of itself,** and measure the saving on
   your own tasks.
6. **Look current model names and versions up;** never write one from memory.

### What leaves the machine

| Service | Default | Zero retention | Health data (BAA) |
|---|---|---|---|
| Anthropic API | Not kept, except Covered Models: Claude Fable 5 to 5.2, Mythos 5 to 5.2 and Opus 5.6 keep 30 days, everywhere they're offered (fact `anth-retention`) | Legacy zero retention excludes Covered Models unless Anthropic authorizes it; for Opus 5.6, check eligibility | Self-serve in the Console; Claude Code isn't covered (fact `anth-hipaa`) |
| OpenAI API | Abuse-monitoring logs up to 30 days (fact `openai-logs`) | Approved customers only | Needs Modified Retention (fact `openai-baa`) |
| Gemini API, paid | Abuse data 55 days (fact `gemini-55`); new paid projects store requests by default from 2026-10-26 (fact `gemini-store`) | Not offered: Google points to Vertex AI | Not on Google Cloud's BAA list |
| Gemini API, unpaid | Used to improve Google's products (fact `gemini-unpaid`) | No | No |
| Amazon Bedrock | Depends on the retention mode; `aws_review`, required for Fable models and Opus 5.6, keeps up to 30 days inside AWS (fact `bedrock-retention`) | Mode `none`, which blocks models that require retention | Bedrock is HIPAA eligible |

- **`store=false` or a short log setting isn't zero retention.** Abuse monitoring keeps its own
  copy.
- **A business associate agreement covers named services, not the company.** Check the exact
  endpoint and tool, such as Claude Code, against the provider's list.

### Open-weight licenses

| Family | License | Watch for |
|---|---|---|
| Llama 4 | Llama 4 Community License | Above 700 million monthly users, a separate license from Meta (fact `llama4-mau`); naming and notice duties |
| Gemma 4 | Apache 2.0 (fact `gemma4-license`) | Earlier Gemma had its own terms |
| Mistral 3 | Apache 2.0 (fact `mistral3-license`) | Mistral's larger models may carry other licenses |
| gpt-oss | Apache 2.0 plus OpenAI's usage policy (fact `gptoss-license`) | The usage policy binds you too |
| Qwen, DeepSeek | Mostly Apache 2.0 or MIT, model by model | Read each model's own license file |

A license is per model, not per family: read the `LICENSE` file in the model's repository.

### Sizing a local model

- **Weights:** the GGUF file's size is roughly the memory its weights need. At 4-bit that's about
  0.6 GB per billion parameters, so an 8B model needs about 5 GB and a 70B about 40 GB.
- **The KV cache comes on top,** and grows with the context: 2 × layers × KV heads × head size ×
  context length × bytes per value. Long contexts can need several GB more.
- **Fit everything in GPU memory.** Layers offloaded to system RAM run much slower; measure on
  your machine rather than trusting a quoted multiple.
- **On a 6 GB card,** 3B to 8B models at 4-bit run fully on the GPU with a modest context; 12B to
  14B need offloading; 24B and up are a hosted model's work.

### Running a local server safely

| Server | Listens on by default | Authentication |
|---|---|---|
| Ollama | 127.0.0.1:11434; `OLLAMA_HOST=0.0.0.0` opens it to the network (fact `ollama-bind`) | None |
| llama.cpp `llama-server` | 127.0.0.1:9931, not the older 8080 (fact `llamacpp-port`) | None unless `--api-key` |
| vLLM | Not stated in its docs: pass `--host 127.0.0.1` | `--api-key` covers some paths only (fact `vllm-apikey`) |

- **Publish a container's port on loopback:** `-p 127.0.0.1:11434:11434`, never `-p 11434:11434`,
  which listens on every address the host has.
- **Pin versions, not `latest` or `main`.** LiteLLM's PyPI releases 1.82.7 and 1.82.8 carried
  malware; its pinned Docker image didn't (fact `litellm-compromise`).
- **Anything reachable from another machine** goes behind a reverse proxy that authenticates.

### Routing between local and hosted

- **A cascade** tries the cheaper model and escalates when a check fails. FrugalGPT reported up
  to 98% lower cost at matched accuracy, using a trained scorer to decide (fact `frugalgpt`).
- **A router** picks the model before the call. RouteLLM's routers cut cost by over 2 times in
  some cases without losing quality (fact `routellm`).
- **Decide with an external check:** tests, a schema, a type checker, or a scorer trained on
  your tasks. A model rating its own answer isn't one.
- **Both figures are the papers' tasks.** Measure the saving and the quality on yours.

## Mistakes

- **A hosted model for data that may not leave,** chosen because it's better.
- **Trusting "zero retention" for a model that requires retention,** such as Anthropic's Covered
  Models, or `store=false` for no copy at all.
- **Business data on a free tier,** whose terms let the provider use it.
- **`OLLAMA_HOST=0.0.0.0`, `-p 11434:11434` or `vllm serve` without `--host`** on a machine on a
  network.
- **A `latest` or `main` tag on a model server or gateway.**
- **llama-server assumed on 8080,** which current builds no longer use.
- **A model name or price from memory.** Look it up on the provider's models and pricing pages.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Restricted data goes to a hosted model | What the code sends, against the data's classification and the provider's terms | `BLOCKER` | A local model, or a contract that permits it (rule 1) |
| A local server listens beyond loopback | `OLLAMA_HOST`, `--host`, container port mappings | `GAP`; `BLOCKER` with no authentication | Loopback, or a proxy that authenticates (rule 4) |
| An unpinned server or gateway | `:latest` or `:main` tags, unpinned `pip install litellm` | `GAP` | A pinned version (rule 4) |
| Retention isn't set or known | The provider's account settings, `store` flags, the Bedrock mode | `GAP` | Set and record it (rule 2) |

## Why

### Data first

- **The reason:** a model's quality can be recovered by another model or a person; data sent to
  the wrong place can't be recalled. **Cost:** a weaker model for some work.

### The provider's own page

- **The reason:** in 2026 Anthropic added retention to seven models, Google began storing paid
  requests by default, and Bedrock added retention modes; summaries lag all three. **Cost:**
  reading one page per provider and plan.

### Loopback and pinned versions

- **The reason:** local model servers ship without authentication, and a gateway holds every
  provider's key. **Cost:** a proxy for remote use, and updates made on purpose.

### An external check for routing

- **The reason:** the published savings came from checks other than the model itself, and they
  vary widely by task. **Cost:** building the check, which a harness needs anyway.

## Facts

Versions, dates and defaults, each named elsewhere in this module by its ID.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `anth-retention` | Not kept by default, except Covered Models, which include Claude Opus 5.6 | [API and data retention](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention) | "The exception is Covered Models, which require 30-day retention unless your organization qualifies" and "For Claude Opus 5.6, check whether your organization is eligible." | 2026-12-24 | 2027-03-24 |
| `anth-hipaa` | Claude Code isn't covered by HIPAA readiness | [API and data retention](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention) | "Claude Code is not covered under HIPAA readiness" | 2026-12-01 | 2027-03-01 |
| `openai-logs` | Abuse logs up to 30 days | [Data controls](https://developers.openai.com/api/docs/guides/your-data) | "By default, abuse monitoring logs are retained for up to 30 days." | 2026-12-01 | 2027-03-01 |
| `openai-baa` | BAA needs Modified Retention | [HIPAA eligible](https://help.openai.com/en/articles/20001069-hipaa-eligible-products-and-functionality) | "Your organization must also be provisioned with Modified Retention" | 2026-12-01 | 2027-03-01 |
| `gemini-55` | Abuse data kept 55 days | [Usage policies](https://ai.google.dev/gemini-api/docs/usage-policies) | "fifty-five (55) days" | 2026-12-01 | 2027-03-01 |
| `gemini-store` | Paid projects store requests by default | [Changelog](https://ai.google.dev/gemini-api/docs/changelog) | "store requests by default" | 2026-12-01 | 2027-03-01 |
| `gemini-unpaid` | Unpaid use improves Google's products | [Terms](https://ai.google.dev/gemini-api/terms) | "to provide, improve, and develop Google products and services" | 2026-12-01 | 2027-03-01 |
| `bedrock-retention` | `aws_review` keeps content in AWS up to 30 days; Fable models and Opus 5.6 require it | [Data retention](https://docs.aws.amazon.com/bedrock/latest/userguide/data-retention.html) | "The model provider doesn't review your content" and "Claude Fable 5.2, and Claude Opus 5.6 require human review" and "within the AWS boundary for up to 30 days" | 2026-12-24 | 2027-03-24 |
| `llama4-mau` | Llama 4 above 700M users needs Meta's license | [LICENSE](https://raw.githubusercontent.com/meta-llama/llama-models/main/models/llama4/LICENSE) | "greater than 700 million monthly active users in the preceding calendar month" | 2026-12-01 | 2027-06-01 |
| `gemma4-license` | Gemma 4 is Apache 2.0 | [Google blog](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/) | "under an Apache 2.0 license" | 2026-12-01 | 2027-06-01 |
| `mistral3-license` | Mistral 3 is Apache 2.0 | [Mistral 3](https://mistral.ai/news/mistral-3/) | "All models are released under the Apache 2.0 license." | 2026-12-01 | 2027-06-01 |
| `gptoss-license` | gpt-oss is Apache 2.0 with a usage policy | [Model card](https://openai.com/index/gpt-oss-model-card/) | "available under the Apache 2.0 license and our gpt-oss usage policy" | 2026-12-01 | 2027-06-01 |
| `ollama-bind` | Ollama binds loopback; `0.0.0.0` opens it | [Ollama FAQ](https://docs.ollama.com/faq) | "Ollama binds 127.0.0.1 port 11434 by default." | 2026-12-01 | 2027-06-01 |
| `llamacpp-port` | llama-server listens on 127.0.0.1:9931 | [Server README](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/tools/server/README.md) | "port to listen (default: 9931)" | 2026-12-01 | 2027-03-01 |
| `vllm-apikey` | vLLM's API key leaves some paths open | [vllm serve](https://docs.vllm.ai/en/stable/cli/serve/) | "Do not rely on --api-key alone to secure vLLM" | 2026-12-01 | 2027-03-01 |
| `litellm-compromise` | LiteLLM 1.82.7 and 1.82.8 on PyPI were compromised | [LiteLLM](https://docs.litellm.ai/blog/security-update-march-2026) | "The compromised PyPI packages were litellm==1.82.7 and litellm==1.82.8." | 2026-12-01 | 2027-06-01 |
| `frugalgpt` | Cascades cut cost up to 98% at matched accuracy | [arXiv:2305.05176](https://arxiv.org/abs/2305.05176) | "with up to 98% cost reduction" | 2026-12-01 | 2027-12-01 |
| `routellm` | Routers cut cost over 2 times in some cases | [arXiv:2406.18665](https://arxiv.org/abs/2406.18665) | "by over 2 times in certain cases" | 2026-12-01 | 2027-12-01 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| Anthropic, OpenAI, Google and AWS documentation | Retention, terms, BAAs | Short quotes, facts in our own words |
| Meta, Google, Mistral and OpenAI model licenses and pages | Licenses | Short quotes |
| Ollama, llama.cpp, vLLM and LiteLLM documentation | Servers' defaults, the compromise | Short quotes |
| [arXiv:2305.05176](https://arxiv.org/abs/2305.05176), [arXiv:2406.18665](https://arxiv.org/abs/2406.18665) | Routing | arXiv's license: short quotes |
| Research R31, R31b and R32 | Leads, each checked again at its source | Our own |
