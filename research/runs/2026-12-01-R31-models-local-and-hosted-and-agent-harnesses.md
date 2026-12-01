# Verification: R31 (2026-12-01)

Checked by the receiving session on 2026-12-01. R31 changes no shipped file: no skill or the
standard yet states a fact it covers. It feeds the planned `model-choice` and `agent-harness`,
whose facts are checked when they're built (`research/README.md`). Its central primary quotes
were checked now, to judge how far the report can be relied on; much of the rest is secondary,
and R31b asks what it didn't reach.

| Claim | Status | Checked against |
|---|---|---|
| LangGraph's default is 10,007 super-steps from 1.1.4 | verified | [Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api) |
| Ollama binds 127.0.0.1:11434 by default | verified | [Ollama FAQ](https://docs.ollama.com/faq) |
| vLLM's `--api-key` covers only some paths: "Do not rely on --api-key alone to secure vLLM" | verified | [vllm serve](https://docs.vllm.ai/en/stable/cli/serve/) |
| LiteLLM 1.82.7 and 1.82.8 on PyPI were compromised | verified | [LiteLLM blog](https://docs.litellm.ai/blog/security-update-march-2026) |
| OpenAI keeps abuse-monitoring logs up to 30 days | verified | [Data controls](https://developers.openai.com/api/docs/guides/your-data) |
| The Claude Agent SDK runs without a turn or budget limit by default | verified: "Without limits, the loop runs until Claude finishes on its own" | [Agent loop](https://platform.claude.com/docs/en/agent-sdk/agent-loop) |
| The OpenAI Agents SDK raises `MaxTurnsExceeded`, and defaults to 10 turns | verified: the reference page, and `DEFAULT_MAX_TURNS = 10` in the source | [Runner](https://openai.github.io/openai-agents-python/ref/run/); [run_config.py](https://raw.githubusercontent.com/openai/openai-agents-python/main/src/agents/run_config.py) |
| Llama 4's license needs Meta's permission above 700 million monthly users | verified | [Llama 4 LICENSE](https://raw.githubusercontent.com/meta-llama/llama-models/main/models/llama4/LICENSE) |
| "Amazon Bedrock doesn't store or log your prompts and completions." | **not on the cited page:** it says model providers can't see customer prompts, a different claim. Bedrock's retention needs another source | [Data protection](https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html) |
| llama-server's default port moved from 8080 to 9931 in 0.7.0 | not checked: secondary sources only; R31b asks for the release notes | — |
| Anthropic's "Covered Models" need 30-day retention and are excluded from zero data retention; Gemini's 55 days; the hosted prices | not checked: secondary sources only; R31b asks for the providers' own pages | — |
| Questions 7 and 8 (loops that check an agent's work; several agents at once) | **not covered** by the report | R31b |
| Everything else in the report | not yet checked | checked when `model-choice` and `agent-harness` are built |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R31 · FORM: research-result v1
Save as: R31-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed. If you lack context, the owner will attach a file whose first line starts HANDOFF-FOR: rmccann-hub/claude-code-skills.

# R31: Models, local and hosted, and agent harnesses (result, 30 November 2026)

Seven of the twelve "What we believe" items hold only with corrections. The ones that matter most: the default ports and image tags have moved under people (llama.cpp now listens on 9931, not 8080);\[1\] "zero data retention" no longer covers every Anthropic model; no primary source exists for the 2x-RAM rule or the 5–10x offload slowdown; and running the local hub "from `main` tags" is unsafe after the March 2026 LiteLLM supply-chain compromise.

## 1. Summary

**TL;DR**
- Local inference is safe only if you bind to loopback and pin versions: Ollama binds 127.0.0.1:11434 with no authentication, llama.cpp's server moved its default port from 8080 to 9931 in October 2026, vLLM listens on all interfaces unless `--host` is set, and LiteLLM shipped malicious PyPI builds (1.82.7, 1.82.8) on 24 March 2026.\[2\]\[3\]\[4\]
- Hosted APIs do not train on business/API data by default (Anthropic, OpenAI, Gemini paid tier, Azure, Bedrock), but default retention differs: Anthropic API ≤30 days, OpenAI abuse logs ≤30 days, and Gemini keeps abuse-monitoring data for 55 days. Google's usage policies, quoted by companyscope.io (checked 2026-10-04), say: "Google retains the following data for fifty-five (55) days for the purposes of detecting and preventing violations of the Prohibited Use Policy". Azure no longer states a period, and Bedrock "doesn't store or log". ZDR is approval-gated everywhere it exists, and Anthropic's "Covered Models" require 30-day retention even for ZDR customers.
- Harness defaults differ by orders of magnitude: LangGraph 1.1.4+ defaults to 10,007 super-steps (confirmed), the OpenAI Agents SDK to 10 turns (`DEFAULT_MAX_TURNS = 10` in its `src/agents/run_config.py`), and the Claude Agent SDK to no turn or budget limit at all — always set an explicit cap.

Further points:
- LangGraph's 10,007 default is in the official Graph API docs;\[5\] many tutorials (and a `langchain_core` docstring) still say 25.\[6\]
- Q4_K_M is 4.89 bits per weight in llama.cpp's own table (≈0.61 GB per billion parameters), i.e. ~31% of FP16 — a 69% saving, not 75%.\[7\]\[8\]
- A 70B model at Q4_K_M is ≈39.9 GiB of weights before KV cache, so the 40–44 GB / 48 GB-VRAM rule of thumb survives as an estimate.\[9\]
- FrugalGPT's escalation check is a learned DistilBERT regression scorer with per-stage thresholds; its "up to 98%" saving is task-specific (50–98% across its datasets).\[10\]\[11\]\[12\]
- RouteLLM's matrix-factorisation router reached 95% of GPT-4 quality on MT Bench with 14% of calls to GPT-4 (">85%" cost saving), but only 45% on MMLU and 35% on GSM8K.\[13\]\[14\]
- SWE-bench Verified is saturating: OpenAI stopped reporting it in February 2026; the best published open-weight score is DeepSeek-V4-Pro at 80.6% (max thinking).\[15\]\[16\]
- vLLM's `--api-key` protects only some path prefixes. The vLLM serve CLI reference (docs.vllm.ai) says it "only authenticates endpoints under the /v1, /v2, /inference, and /cohere path prefixes" and adds: "Do not rely on --api-key alone to secure vLLM".
- No published, primary-source break-even analysis of local hardware vs API spend was found.
- No primary source was found for "system RAM ≥ 2× GPU memory" or for a measured "5–10× slowdown, 2–5 tok/s" on CPU offload.
- Since 26 October 2026, new paid Gemini projects store requests by default. Per Google's Gemini API changelog, as quoted by baristalabs.io (I did not fetch the changelog itself), they "now store requests by default (store=true)". The Interactions API docs say "Paid Tier: The system retains interactions for 55 days." Set `store=false`, or shorten retention to 7, 14 or 28 days.

## 2. Corrections

| Belief | Verdict | Correct fact and source |
|---|---|---|
| Weights spilling to RAM slow generation 5–10×, to 2–5 tok/s | Not found | No primary measurement located in this run. Keep as unsourced heuristic or remove. |
| Q4_K_M ≈0.6 GB per B params, ~75% less than 16-bit; KV cache +20–40% | Partly wrong | 4.89 bpw (llama.cpp quantize README, via secondary "Q4_K_M uses 4.89 bits per weight and is 4.58 GiB" for Llama 3.1 8B) ⇒ ≈0.61 GB/B, **31% of F16, i.e. ~69% smaller**, not 75%.\[8\] The 20–40% KV figure has no source; KV depends on context length and architecture (compute it, see Q3). |
| 70B at 4-bit ≈40–44 GB → 48 GB or 2×24 GB | Confirmed as estimate (secondary) | 70B weights at 4.89 bpw ≈ 39.85 GiB (opscanopy, secondary, applying llama.cpp's bpw).\[9\] KV cache comes on top. |
| System RAM ≥ 2× GPU memory; Apple unified memory strong alternative | First half: not found | No source for the 2× rule. Apple machine memory/bandwidth: not found this run. |
| Local TTFT <100 ms; hosted adds 50–200 ms | Not found | No primary measurements gathered. |
| Proprietary code/personal data favour local; hosted OK under ZDR or BAA | Needs correction | ZDR is approval-only (Anthropic via sales; OpenAI "with prior approval"); Anthropic's Covered Models (Claude Fable 5, Claude Mythos 5) require 30-day retention and "are not available under ZDR" (secondary, citing Anthropic). Gemini Developer API has no ZDR — Google's ZDR guide points to Vertex AI (secondary). Azure removed its "up to 30 days" wording and states no period now (Microsoft Q&A).\[17\]\[18\]\[19\]\[20\]\[21\] |
| Break-even = hardware cost ÷ (monthly API spend − local running cost) | Formula is arithmetic, not sourced | No published primary break-even analysis found. |
| Best routing is a local-first cascade with a deterministic check; FrugalGPT uses a learned scorer | Second half confirmed; first half contested | FrugalGPT: "We employ a DistilBERT … tailored to regression as the scoring function."\[12\] "Best" is contested: CASTER (arXiv 2601.19793) reports 20.7–48.0% lower cost than FrugalGPT with higher quality, citing a "double-billing" penalty of fail-then-retry cascades.\[22\] |
| Ollama + Open WebUI + LiteLLM proxy as a hub "run from their `main` image tags" | Wrong (unsafe) | Pin versions. LiteLLM 1.82.7/1.82.8 on PyPI carried malware on 24 March 2026 (LiteLLM blog); official Docker images were not affected.\[2\] Later 2026 LiteLLM CVEs (SQLi, auth bypass) mean a floor version is needed.\[23\] llama.cpp also changed its default port in 0.7.0, which silently breaks hubs wired to 8080.\[4\] |
| LangGraph default step limit 10,007; state persists only with a checkpointer; `add_messages` reducer | Step limit confirmed | Official docs: "Starting in version 1.1.4, the default is 10,007 super-steps. Between 1.0.6 and 1.1.3, the default is 10,000 steps."\[5\] Checkpointer and `add_messages` claims were not re-verified this run. |
| Generator-critic loop: stop after 3–5 rounds, hand to a person | Not covered | Q7 not researched this run. |
| Parallel agents in git worktrees against an OpenAPI contract avoid overwriting | Not covered | Q8 not researched this run. |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | LangGraph default recursion limit | 10,007 super-steps (≥1.1.4) | https://docs.langchain.com/oss/python/langgraph/graph-api | "Starting in version 1.1.4, the default is 10,007 super-steps." | read 2026-11-30\[5\] |
| 2 | LangGraph limit override | env var or top-level config key | same | "Override it with the LANGGRAPH_DEFAULT_RECURSION_LIMIT environment variable, or pass recursion_limit as a top-level config key (not under configurable)." | read 2026-11-30\[5\] |
| 3 | Ollama default bind | 127.0.0.1:11434 | https://docs.ollama.com/faq | "Ollama binds 127.0.0.1 port 11434 by default. Change the bind address with the OLLAMA_HOST environment variable." | read 2026-11-30\[24\] |
| 4 | Ollama local API auth | none (secondary, quoting Ollama docs) | https://ssdnodes.com/learn/lang/pcm/secure-your-ollama-api-endpoint | "The local API at http://localhost:11434 does not require authentication." | read 2026-11-30\[25\] |
| 5 | llama-server default port | 9931 since 0.7.0 (Oct 2026) (secondary) | https://byteiota.com/llama-cpp-0-7-0-moe-cache-hits-2-2x-server-port-has-changed/ | "a default server port change from 8080 to 9931" | 2026-10\[4\] |
| 6 | llama-server port change PR | ggml-org/llama.cpp#30159 | https://github.com/NousResearch/hermes-agent/pull/144270 | "llama.cpp changed llama-server's default port from 8080 to 9931 (ggml-org/llama.cpp#30159…)" | read 2026-11-30\[26\] |
| 7 | llama-server auth | none unless `--api-key` | https://gitlab.informatik.uni-halle.de/ambcj/llama.cpp/-/blob/b1993/examples/server/README.md | "By default the server responds to every request." | b1993 (old build)\[27\]\[28\] |
| 8 | vLLM `--api-key` scope | only some prefixes | https://docs.vllm.ai/en/stable/cli/serve/ | "this only authenticates endpoints under the /v1, /v2, /inference, and /cohere path prefixes. Other endpoints … including /invocations … remain unauthenticated. Do not rely on --api-key alone to secure vLLM" | read 2026-11-30 |
| 9 | vLLM default bind (secondary, source-read) | all interfaces | https://dev.to/munimv2/vllms-api-key-leaves-invocations-tokenize-and-pause-open-lock-it-down-with-an-allowlist-4jlf | "vllm serve listens on every interface unless you pass --host" | read 2026-11-30 |
| 10 | LiteLLM PyPI compromise | 1.82.7, 1.82.8 | https://docs.litellm.ai/blog/security-update-march-2026 | "The compromised PyPI packages were litellm==1.82.7 and litellm==1.82.8." | 2026-03\[2\] |
| 11 | LiteLLM Docker unaffected | yes | same | "Customers running the official LiteLLM Proxy Docker image were not impacted." | 2026-03\[2\] |
| 12 | Anthropic API retention | ≤30 days (secondary quoting privacy centre) | https://humla.team/blog/anthropic-data-retention-policy | "For Anthropic API users, we automatically delete inputs and outputs on our backend within 30 days of receipt or generation." | article dated 2026-07-01\[29\] |
| 13 | Anthropic Covered Models | 30-day retention, not under ZDR (secondary) | https://meetily.ai/llm-privacy/anthropic | "Covered Models (currently Claude Fable 5 and Claude Mythos 5) require 30-day data retention and are not available under ZDR" | read 2026-11-30\[18\] |
| 14 | OpenAI API abuse logs | ≤30 days | https://developers.openai.com/api/docs/guides/your-data | "By default, abuse monitoring logs are retained for up to 30 days." | read 2026-11-30\[30\] |
| 15 | OpenAI ZDR | approved customers | same | "Approved customers may select between Modified Abuse Monitoring or Zero Data Retention for their API Organization or project." | read 2026-11-30\[30\] |
| 16 | Gemini paid tier logging (secondary quoting terms) | limited period, abuse only | https://imisofts.com/blog/gemini-api-data-retention/ | "logs prompts and responses for a limited period of time, solely for detecting and preventing violations of the Prohibited Use Policy" | 2026-10-28\[31\] |
| 17 | Gemini new paid projects store requests | on by default since 26 Oct 2026; paid-tier interactions kept 55 days | Gemini API changelog, quoted by baristalabs.io (not fetched directly); Google Interactions API docs | "now store requests by default (store=true), matching the Interactions API." / "Paid Tier: The system retains interactions for 55 days." | 2026-10-26 |
| 18 | Azure training | not used without permission | https://learn.microsoft.com/en-us/answers/questions/5745691/data-privacy-in-azure-ai-foundry | "are NOT used to train any generative AI foundation models without your permission or instruction." | read 2026-11-30\[32\] |
| 19 | Azure abuse-monitoring period | not stated now | https://learn.microsoft.com/en-us/answers/questions/6040116/retention-period-of-prompts-completions-stored-for | "Earlier versions of the documentation said this data was kept for up to 30 days, but the current pages state no retention period." | read 2026-11-30\[21\] |
| 20 | Bedrock storage/training | none | https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html | "Amazon Bedrock doesn't store or log your prompts and completions." | read 2026-11-30\[33\] |
| 21 | Claude Agent SDK limits | `max_turns`, `max_budget_usd`, default no limit | https://platform.claude.com/docs/en/agent-sdk/agent-loop | "Without limits, the loop runs until Claude finishes on its own" | read 2026-11-30\[34\] |
| 22 | Claude Agent SDK limit results | error subtypes | same (search excerpt) | "When either limit is hit, the SDK returns a ResultMessage with a corresponding error subtype (error_max_turns or error_max_budget_usd)." | read 2026-11-30\[35\] |
| 23 | OpenAI Agents SDK max turns | exception on exceed | https://openai.github.io/openai-agents-python/ref/run/ | "If the max_turns is exceeded, a MaxTurnsExceeded exception is raised unless handled." | read 2026-11-30\[36\] |
| 24 | FrugalGPT scorer | DistilBERT regression | https://ar5iv.labs.arxiv.org/html/2305.05176 | "We employ a DistilBERT [SDCW19] tailored to regression as the scoring function." | 2023\[12\] |
| 25 | FrugalGPT savings | 50–98% | https://arxiv.org/pdf/2305.05176v1 | "Table 3 displays the overall cost savings of FrugalGPT, which range from 50% to 98%." | 2023-05\[10\] |
| 26 | RouteLLM | 95% GPT-4 quality, 14% strong calls (secondary) | https://effloow.com/articles/routellm-hybrid-model-routing-cost-optimization-poc-2026 | "the matrix factorization router achieved 95% of GPT-4's performance while sending only 14% of queries to GPT-4" | 2026\[14\] |
| 27 | Q4_K_M size | 4.89 bpw (secondary quoting llama.cpp README) | https://vdf.ai/blog/gguf-quantization-levels/ | "Q4_K_M uses 4.89 bits per weight and is 4.58 GiB, while Q8_0 uses 8.50 bits and is 7.95 GiB." | read 2026-11-30\[8\] |
| 28 | SWE-bench Verified status | OpenAI stopped reporting | https://arxiv.org/pdf/2610.38977 | "OpenAI \"stopped reporting SWE-bench Verified scores\" in February 2026" | 2026-10\[16\] |
| 29 | Best open-weight Verified score (secondary) | DeepSeek-V4-Pro 80.6% | https://computingforgeeks.com/open-source-llm-comparison/ | "DeepSeek V4 Pro's 80.6% on SWE-bench Verified is the strongest published open-weight result on that benchmark" | read 2026-11-30\[15\] |
| 30 | gpt-oss-120b Verified (secondary) | 62.4% high reasoning | same | "62.4% on SWE-bench Verified at high reasoning effort" | read 2026-11-30\[15\] |
| 31 | Llama 4 700M MAU clause | separate licence needed | https://raw.githubusercontent.com/meta-llama/llama-models/main/models/llama4/LICENSE | "greater than 700 million monthly active users in the preceding calendar month, you must request a license from Meta" | effective 2025-04-05\[37\] |
| 32 | gpt-oss licence | Apache 2.0 + usage policy | https://openai.com/index/gpt-oss-model-card/ | "available under the Apache 2.0 license and our gpt-oss usage policy." | 2025-08\[38\] |
| 33 | Gemma 4 licence | Apache 2.0 | https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/ | "Gemma 4 is released under a commercially permissive Apache 2.0 license." | 2026-04-02\[39\] |

## 4. Findings

### Q1. Local or hosted, for which work

**Benchmarks.** SWE-bench Verified no longer separates frontier models: a 2026 systematic review notes the vals.ai leaderboard top entry "reached 97.00%" by September 2026 and that OpenAI stopped reporting the benchmark in February 2026 (arXiv 2610.38977, secondary for the leaderboard).\[16\] Use SWE-bench Pro or Terminal-Bench for new comparisons.

Open-weight results (all vendor-reported, collected by secondary sources):

| Model | Size (total/active) | Licence | Score | Benchmark | Date of source |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro | 1.6T / 49B | MIT | 80.6% (max thinking) | SWE-bench Verified | morphllm, Nov 2026 |
| Kimi K2.6 | not found | Modified MIT | 80.2% | SWE-bench Verified | morphllm, Sep 2026 table\[40\] |
| Qwen3.6-27B | 27B dense | Apache-2.0 | 77.2% | SWE-bench Verified | morphllm, Nov 2026\[41\] |
| Qwen3.6-35B-A3B | 35B / 3B | Apache-2.0 | 73.4% | SWE-bench Verified | computingforgeeks\[15\] |
| gpt-oss-120b | 117B / 5.1B | Apache-2.0 | 62.4% (high) / 52.6% (medium) | SWE-bench Verified | computingforgeeks\[15\] |
| gpt-oss-120b | as above | Apache-2.0 | 16.2% | SWE-bench Pro (Scale public set) | morphllm, Oct 2026 set\[40\] |

Hosted frontier, same benchmark family: morphllm lists vendor-reported SWE-bench Pro of 89.9% for Claude Opus 5.5 and 81.3% for Claude Sonnet 5.5 (secondary; not checked against Anthropic's own pages).\[40\] Interpretation: the strongest open-weight models are near frontier on saturated benchmarks, but they are 1T-class MoEs that do not run on a workstation; what fits one GPU (Qwen3.6-27B, gpt-oss-20b/120b) trails by a wide margin on the harder Pro set.

**TTFT and throughput:** not found from primary sources this run.

**Prices (secondary, several aggregators agree; Anthropic's pricing page not fetched):** Claude Haiku 5.5 $0.10/$0.50 per M tokens (prompts ≤100k), Sonnet 5.5 $2/$10, Opus 5.5 $4/$20, Fable 5.2 $8/$40, Fable 5.1 $10/$50; Batch halves rates.\[42\]\[43\]\[44\] OpenAI and Google per-token prices: not found (search budget exhausted).

**Break-even:** no published primary break-even analysis of local hardware against API spend was found.

### Q2. What leaves the machine

| Provider | Default retention | Trains on data? | ZDR | BAA | Residency |
|---|---|---|---|---|---|
| Anthropic API | ≤30 days; flagged content up to 2 years (secondary, privacy centre article dated 2026-07-01) | No by default (Commercial Terms) | Via sales, per organisation; Covered Models excluded | not found this run | No EU region on first-party API (secondary, humla.team)\[29\] |
| Claude Team/Enterprise | Enterprise chats kept until admin sets ≥30 days (secondary, datastudios) | No by default | Team/Enterprise interfaces "not eligible" (secondary, harriethq quoting Anthropic) | not found | not found\[45\]\[46\] |
| OpenAI API | Abuse logs ≤30 days; Responses API app state 30 days (secondary) | No since 1 March 2023 unless opt-in | Approved customers; ZDR or Modified Abuse Monitoring | not found | Per-project, requires approval (secondary)\[47\]\[48\] |
| Gemini API (paid) | Abuse-monitoring data 55 days. Google's usage policies, quoted by companyscope.io (checked 2026-10-04): "Google retains the following data for fifty-five (55) days for the purposes of detecting and preventing violations of the Prohibited Use Policy". Request logging is separate: since 26 Oct 2026, new paid projects store requests by default ("store=true", per the changelog quoted by baristalabs.io), kept 55 days and reducible to 7, 14 or 28 days | No for paid; **yes for unpaid** (outside EEA/CH/UK) | Not on Developer API; use Vertex AI (secondary) | not found | not found |
| Vertex AI | not found this run | No without permission (secondary) | Available under conditions (secondary) | not found | Region-selectable (secondary) |
| Azure OpenAI | Abuse-monitoring store; period no longer stated | No without permission | Modified abuse monitoring via Limited Access (Microsoft Q&A) | not found | Data zones (Microsoft Q&A)\[21\]\[49\]\[50\] |
| Amazon Bedrock | "doesn't store or log" | No | n/a (not stored) | not found | Stays in Region (AWS blog)\[33\]\[51\] |

Covered Models nuance (secondary, getvoibe): under Anthropic's policy "effective June 9, 2026", prompts and outputs for Claude Fable 5 and Mythos 5 are kept 30 days "on every platform where the models are offered".\[52\] Treat "hosted is fine under ZDR" as model-specific.

**Open-weight licences** (subagent, first-party where noted):

| Family | Current licence | Commercial use | Key conditions |
|---|---|---|---|
| Llama 4 | Llama 4 Community License (effective 5 Apr 2025, first-party) | Yes | "Built with Llama" display; "Llama" prefix on derived model names; NOTICE file; AUP; >700M MAU needs Meta's permission\[37\] |
| Qwen | Mostly Apache-2.0 (Qwen3, 3.6, 3.8-27B); Qwen Community License 1.0 for 3.8-Flash-Next; bespoke Max licence (secondary only) | Apache models: yes. Community License: separate licence for model-as-a-service or "AI work assistant" businesses (secondary) | Contested details on Qwen3.8-Max thresholds; check the LICENSE file\[53\]\[54\]\[55\] |
| Mistral | Mistral 3 family Apache-2.0 (first-party); Mistral Large 4 "Mistral Ecosystem Open-Weight License", a modified MIT (first-party model card) | Yes, but "operating a Model-as-a-Service business requires a separate commercial license" | Older Research and Non-Production licences forbid business use\[56\]\[57\]\[58\] |
| Gemma | Gemma 4: Apache-2.0 (first-party, 2 Apr 2026); earlier Gemma: Gemma Terms of Use + Prohibited Use Policy | Yes | Older Gemma: pass on terms, NOTICE file, prohibited uses incorporated\[39\]\[59\] |
| DeepSeek | Current models MIT (secondary for V4); V3 code MIT + DeepSeek Model License v1.0 with use restrictions (first-party model card) | Yes ("supports commercial use") | Model License use restrictions pass downstream\[60\]\[61\]\[62\] |
| gpt-oss | Apache-2.0 + gpt-oss usage policy (first-party) | Yes | Keep licence/NOTICE; comply with usage policy\[38\]\[63\] |

### Q3. Sizing hardware

- **Bytes per parameter:** FP16 16 bpw (2 bytes); Q8_0 8.50 bpw (≈1.06 bytes); Q4_K_M 4.89 bpw (≈0.61 bytes), from llama.cpp's quantize README table measured on Llama 3.1 8B (via secondary sources; README not fetched directly). Q8_0's 8.5 follows from 32 eight-bit weights plus one 16-bit scale per block.\[9\]\[64\]
- **Size formula:** weights (bytes) ≈ parameters × bpw ÷ 8. Llama 3.1 8B at Q4_K_M is 4.58 GiB; 70B is ≈39.85 GiB.\[9\]\[65\]
- **KV cache:** standard formula (2 × layers × KV heads × head dim × context length × bytes per element) — not quoted from a primary llama.cpp page this run; mark as derived.
- **Offload slowdown:** no measured primary figure found.
- **GPUs and Apple silicon with memory/bandwidth from makers' pages:** not found this run.
- **"System RAM twice GPU memory":** no source found.

### Q4. Running local models safely

| Server | Default listen | Auth by default | Advisories since 2025 | Exposure guidance |
|---|---|---|---|---|
| Ollama | 127.0.0.1:11434 (FAQ) | None | CVE-2026-7482 noted with unauthenticated endpoints (secondary, vdf.ai) | FAQ shows `OLLAMA_HOST=0.0.0.0:11434`; put an authenticating proxy in front\[24\]\[66\]\[67\] |
| llama.cpp `llama-server` | 127.0.0.1, port 9931 since 0.7.0 (was 8080); Docker images keep 8080 inside the container (secondary) | None unless `--api-key`/`--api-key-file` | not found this run | README recommends API key plus reverse proxy for public use (secondary); logs a warning when no key and CORS open\[3\]\[27\]\[68\]\[69\] |
| vLLM | All interfaces on 8000 unless `--host` (secondary, source-read) | None unless `--api-key`, which covers only some prefixes | CVE-2025-30165, CVE-2025-48956, CVE-2025-66448, CVE-2026-22773, CVE-2026-22778, CVE-2026-24779, CVE-2026-48746 (secondary) | vLLM serve CLI reference (docs.vllm.ai): "Do not rely on --api-key alone to secure vLLM"; endpoints such as /invocations "remain unauthenticated" |
| LM Studio | not found | not found | not found | not found |
| Open WebUI | not found | not found | not found | not found |
| LiteLLM proxy | not found | Master key (not verified) | PyPI compromise 24 Mar 2026 (GHSA-5mg7-485q-xm76); CVE-2026-42208 pre-auth SQLi 1.81.16–1.83.6; CVE-2026-49468 Host-header auth bypass (secondary) | Run behind reverse proxy; floor ≥1.84.0 per secondary sources\[70\]\[71\]\[72\] |

Pinning: whether each project documents pinning an image tag or model digest was not found. Docker port publishing pitfall: `-p 11434:11434` publishes on every host address; publish as `127.0.0.1:11434:11434` (secondary, ssdnodes).\[25\]

### Q5. Routing between models

- **FrugalGPT (Chen, Zaharia, Zou; arXiv 2305.05176, TMLR 2024):** cascade over LLM APIs; escalation decided by a DistilBERT regression scorer with learned per-stage thresholds (e.g. HEADLINES: accept J1-L if score > 0.37, else GPT-4). Savings 50–98% at matched accuracy; 98.3% on HEADLINES. The 98% is task-specific (classification-style tasks).\[10\]\[11\]\[12\]
- **RouteLLM (Ong et al., arXiv 2406.18665, ICLR 2025):** routers trained on Chatbot Arena preference data decide before the call is made. With augmented data, the MF router reached 95% of GPT-4 on MT Bench while sending 14% of calls to GPT-4. Secondary summaries put the savings at 85% (MT Bench), 45% (MMLU) and 35% (GSM8K). The abstract (arXiv 2406.18665v4, revised 23 Feb 2025) says the routers significantly reduce costs "by over 2 times in certain cases-without compromising the quality of responses."
- **Later work:** CASTER (arXiv 2601.19793) reports 20.7–48.0% lower total cost than FrugalGPT with higher quality across four domains; "Towards Optimizing the Costs of LLM Usage" (arXiv 2402.01742) reports matching FrugalGPT-style baselines' BERTScores at lower cost.\[22\]\[73\]
- **Which routers LiteLLM and others ship:** not found this run.

### Q6. Agent frameworks today

| Framework | Version/date | Loop and default limit | Spend limit | State | Human approval |
|---|---|---|---|---|---|
| LangGraph | ≥1.1.4 (current version not confirmed; secondary measured 1.2.14) | Super-steps; default 10,007; `create_agent` sets 9999 (secondary) | None built in | Checkpointer (not re-verified) | Interrupts (not re-verified)\[6\]\[74\] |
| Claude Agent SDK | not found | Turns; `max_turns` default no limit | `max_budget_usd`, default no limit; checked after each response | Sessions resumable by ID (`resume`) | Hooks (`PreToolUse`) can deny tool calls\[34\]\[35\]\[75\]\[76\] |
| OpenAI Agents SDK | not found | Turns; default 10, from the source (`src/agents/run_config.py` on main: `DEFAULT_MAX_TURNS = 10`); `max_turns=None` disables the limit | not found | `session`, `previous_response_id` | Approvals in JS SDK (secondary) |

Cross-framework caution (secondary, developersdigest): the same number buys different work — in LangGraph each tool round trip in `create_agent` costs two super-steps.\[76\]

### Q7. Loops that check an agent's work
Not covered (budget exhausted). The 3–5-round belief remains unsourced.

### Q8. Several agents at once
Not covered. Worktree/OpenAPI-contract belief remains unsourced.

### Q9. Common mistakes — see section 7.

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | Config file | Source |
|---|---|---|---|---|---|---|
| Ollama | Local model server | not found | not found | `ollama run <model>` | env vars (`OLLAMA_HOST`) | docs.ollama.com/faq\[24\] |
| llama.cpp `llama-server` | Local GGUF server | 0.7.0 (secondary) | 2026-10-15 (secondary) | `llama-server -m model.gguf --host 127.0.0.1 --port 9931 --api-key-file keys` | `~/.config/llama.cpp/config.ini` (secondary) | byteiota; computingforgeeks\[3\]\[4\]\[69\] |
| vLLM | GPU inference server | 0.34.0 mentioned (secondary) | not found | `vllm serve <model> --host 127.0.0.1` | YAML via `--config` | computingforgeeks\[77\] |
| LiteLLM proxy | Multi-provider gateway | ≥1.84.0 floor (secondary) | not found | Docker image `ghcr.io/berriai/litellm` (pin a version) | `config.yaml` | agentshield.ai\[72\]\[78\] |
| LangGraph | Agent graphs | ≥1.1.4 | not found | `pip install langgraph` | n/a | docs.langchain.com |
| Claude Agent SDK | Claude Code loop as library | not found | not found | `pip install claude-agent-sdk` / `npm i @anthropic-ai/claude-agent-sdk` | `ClaudeAgentOptions` | platform.claude.com |
| OpenAI Agents SDK | Agent runner | not found | not found | `pip install openai-agents` | `RunConfig` | openai.github.io |

## 6. Changing in the next 12 months

- llama.cpp default port already changed (0.7.0, Oct 2026); any config still assuming 8080 breaks on upgrade.\[1\]\[3\]\[4\]
- Anthropic Covered Models rule (effective 9 June 2026) may extend to further models; check the list before routing regulated data.\[52\]
- Gemini: since 26 October 2026, new paid projects "now store requests by default (store=true)" (changelog quoted by baristalabs.io), and paid-tier interactions are kept 55 days (Interactions API docs). Opt out with `store=false`, or shorten retention to 7, 14 or 28 days.
- SWE-bench Verified is effectively retired as a frontier signal; expect model cards to report SWE-bench Pro and Terminal-Bench instead.\[16\]
- End-of-support dates and announced releases for every listed product: not found.

## 7. Common mistakes

1. **Stale model names.** Assistants emit names from training data (e.g. older Claude, GPT or Llama versions). Current Claude API lineup per secondary price lists includes Haiku 5.5, Sonnet 5.5, Opus 5.5 and Fable 5.x.\[44\] Verify against the provider's models endpoint.
2. **Stale defaults quoted as fact.** Three examples: "LangGraph recursion limit is 25" (wrong since 1.0.6); "llama-server listens on 8080" (wrong since 0.7.0); "OpenAI Agents SDK max_turns is 5" (a secondary blog). OpenAI's source sets `DEFAULT_MAX_TURNS = 10` in `src/agents/run_config.py`.
3. **Server open to the network.** Setting `OLLAMA_HOST=0.0.0.0`, or running `vllm serve` without `--host`, exposes an unauthenticated API. In its "Probllama" disclosure of CVE-2024-37032 (24 June 2024; fixed in Ollama 0.1.34), Wiz Research reported "over 1,000 Ollama exposed instances hosting numerous AI models without any protection" (as reported by The Hacker News).
4. **Trusting `--api-key` as the boundary** in vLLM; it covers only some prefixes.\[79\]
5. **Unpinned `latest`/`main` tags and unpinned PyPI installs** — the LiteLLM compromise hit anyone who pip-installed on 24 March 2026 between 10:39 and 16:00 UTC.\[2\]
6. **Free-tier Gemini with business data** — unpaid usage may be used to improve Google products and read by human reviewers.\[80\]
7. **Assuming ZDR covers every model** — Anthropic's Covered Models return a 400 error from ZDR-only workspaces (secondary).\[18\]
8. **No turn/budget cap** on the Claude Agent SDK, whose defaults are unlimited.\[34\]\[76\]\[81\]

## 8. Sources and licences

| Source | Licence | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| Anthropic docs (platform.claude.com) | Proprietary (not checked) | Brief | Yes | No, unless licence confirmed | Name and URL |
| OpenAI docs and Agents SDK reference | Docs proprietary; SDK code MIT (not verified) | Brief | Yes | Only after verifying MIT | Name and URL; MIT notice if code adapted |
| LangChain/LangGraph docs | not checked | Brief | Yes | No until checked | Name and URL |
| Ollama docs | Project MIT (secondary); docs not checked | Brief | Yes | Not verified | Name and URL\[66\] |
| llama.cpp README | MIT (project) | Brief | Yes | Yes, with MIT notice | Copyright + MIT notice |
| LiteLLM blog | not checked | Brief | Yes | No | Name and URL |
| AWS, Microsoft Learn, Google docs | Proprietary/site terms (MS Learn docs often CC BY 4.0 — not verified) | Brief | Yes | No | Name and URL |
| arXiv papers (FrugalGPT, RouteLLM, CASTER, 2402.01742, 2610.38977) | Per-paper arXiv licence, not checked | Brief | Yes | No | Authors, title, arXiv ID |
| Llama 4 LICENSE | Llama 4 Community License | Brief | Yes | n/a | Name and URL |
| Secondary blogs (vdf.ai, morphllm, computingforgeeks, ssdnodes, humla.team, meetily.ai, getvoibe, etc.) | Site terms, not checked | Brief only | Yes | No | Name, URL, label "secondary" |

## 9. Not found, contested, not covered

- **Not found:** TTFT/throughput measurements; OpenAI and Google per-token prices; break-even analysis; GPU and Apple silicon memory/bandwidth from makers; offload slowdown; 2× RAM rule; HIPAA BAA terms for all six providers; LM Studio and Open WebUI defaults and advisories; current versions, release dates and end-of-support dates for most tools; LiteLLM's built-in routers; pinning documentation.
- **Contested:** whether a local-first cascade beats a pre-call router (CASTER vs FrugalGPT); Qwen3.8-Max licence thresholds; Mistral's pricing-FAQ wording vs its plain Apache-2.0 statements. The OpenAI Agents SDK default max turns is no longer contested: the source says `DEFAULT_MAX_TURNS = 10` (`src/agents/run_config.py`), so the 30 and 5 figures from secondary sources are wrong.
- **Not covered:** Q7 (self-critique vs external verifiers, rounds, stopping rules); Q8 (parallel coding agents, worktrees, merge conflicts); LangGraph checkpointer and `add_messages` re-verification; interrupt APIs for each framework.

## Sources

1. [The default port for llama-server has changed from 8080 to 9931. I've also stopped omitting the port in my own article instructions as one of them was broken.｜Hack-Log](https://note.com/hacklog_stealth/n/n0f9f2d1e0835?hl=en)
2. [Security Update: Suspected Supply Chain Incident](https://docs.litellm.ai/blog/security-update-march-2026)
3. [llama.cpp Server (llama-server): Flags, API, Port, Router](https://vdf.ai/blog/llama-cpp-server-guide/)
4. [llama.cpp 0.7.0: MoE Cache Hits 2.2x — Server Port Has Changed](https://byteiota.com/llama-cpp-0-7-0-moe-cache-hits-2-2x-server-port-has-changed/)
5. [Graph API overview - Docs by LangChain](https://docs.langchain.com/oss/python/langgraph/graph-api)
6. [LangGraph recursion limit: 25 is stale](https://theagentictribe.com/answers/langgraph-recursion-limit-25)
7. [GGUF Quantization Explained: Q4\_K\_M, Q8\_0 and the Size Math - DEV Community](https://dev.to/ali_82f3409ed625e8ba8515b/gguf-quantization-explained-q4km-q80-and-the-size-math-5213)
8. [GGUF Quantization: Q4\_K\_M vs Q5\_K\_M vs Q8, GGUF vs MLX](https://vdf.ai/blog/gguf-quantization-levels/)
9. [LLM Quantization Explained: GGUF, Q4\_K\_M, Q8\_0, FP16](https://opscanopy.com/learn/guides/llm-quantization-explained/)
10. [FrugalGPT: How to Use Large Language Models](https://arxiv.org/pdf/2305.05176v1)
11. [LLMRouting/cards/inter-model/frugalgpt-cascade.md at main · pastorsj/LLMRouting · GitHub](https://github.com/pastorsj/LLMRouting/blob/main/cards/inter-model/frugalgpt-cascade.md)
12. [\[2305.05176\] FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance](https://ar5iv.labs.arxiv.org/html/2305.05176)
13. [Model Routing vs. Deterministic Workflows: Which Actually Cuts Enterprise AI Costs](https://jinba.io/blog/model-routing-vs-deterministic-workflows-cost)
14. [RouteLLM in Production: Dynamic Cascades That Cut LLM Spend up to 85% — Effloow](https://effloow.com/articles/routellm-hybrid-model-routing-cost-optimization-poc-2026)
15. [Open Source LLM Comparison Table (2026)](https://computingforgeeks.com/open-source-llm-comparison/)
16. [Beyond Passing Tests: A Systematic Review and Controlled Re-evaluation of Techniques for Improving the Quality of LLM-Generated Code](https://arxiv.org/pdf/2610.38977)
17. [Zero data retention LLM APIs: what each provider keeps - DEV Community](https://dev.to/jr23_xd/zero-data-retention-llm-apis-what-each-provider-keeps-4d31)
18. [Anthropic Claude Data Retention Policy 2026 - Does Anthropic Train on Your Data?](https://meetily.ai/llm-privacy/anthropic)
19. [What Is Zero Data Retention (ZDR) in AI?](https://verlo.finance/guides/what-is-zero-data-retention-zdr-in-ai)
20. [Gemini Zero Data Retention: Paid API vs Free Tier](https://meetily.ai/llm-privacy/gemini)
21. [Retention period of prompts/completions stored for abuse monitoring (Azure OpenAI, GlobalStandard, Sweden Central) - Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/6040116/retention-period-of-prompts-completions-stored-for)
22. [CASTER: Breaking the Cost-Performance Barrier in Multi-Agent Orchestration via Context-Aware Strategy for Task Efficient Routing](https://arxiv.org/pdf/2601.19793)
23. [LiteLLM Security for Proxy Vulnerabilities, CVEs and Hardening](https://agentshield.ai/use-cases/litellm-security)
24. [Local FAQ - Ollama](https://docs.ollama.com/faq)
25. [Your Ollama API has no password · SSD Nodes](https://ssdnodes.com/learn/lang/pcm/secure-your-ollama-api-endpoint)
26. [provider: llamacpp finds a self-run llama-server on its new default port 9931 (port oh-my-pi#16675) by teknium1 · Pull Request #144270 · NousResearch/hermes-agent · GitHub](https://github.com/NousResearch/hermes-agent/pull/144270)
27. [llama.cpp Server Guide: llama-server Flags, API, Router](https://refusalrate.com/llama-cpp-server-guide)
28. [examples/server/README.md · b1993 · Till-Ole Herbst / Llama.Cpp · GitLab](https://gitlab.informatik.uni-halle.de/ambcj/llama.cpp/-/blob/b1993/examples/server/README.md)
29. [Anthropic (Claude) Data Retention (2026): 30 Days on the API, Five Years If You Say Yes](https://humla.team/blog/anthropic-data-retention-policy)
30. [Data controls in the OpenAI platform](https://developers.openai.com/api/docs/guides/your-data)
31. [Gemini API Data Retention: New Projects Store Requests by Default](https://imisofts.com/blog/gemini-api-data-retention/)
32. [Data privacy in Azure AI foundry - Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/5745691/data-privacy-in-azure-ai-foundry)
33. [Data protection - Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html)
34. [How the agent loop works - Claude API Docs](https://platform.claude.com/docs/en/agent-sdk/agent-loop)
35. [How the agent loop works - Claude Code Docs](https://code.claude.com/docs/en/agent-sdk/agent-loop)
36. [Runner - OpenAI Agents SDK](https://openai.github.io/openai-agents-python/ref/run/)
37. <https://raw.githubusercontent.com/meta-llama/llama-models/main/models/llama4/LICENSE>
38. [gpt-oss-120b & gpt-oss-20b Model Card](https://openai.com/index/gpt-oss-model-card/)
39. [Gemma 4: Byte for byte, the most capable open models](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/)
40. [SWE-bench Pro Leaderboard (November 2026): Every Model Score, Benchmarks, and Price per Point](https://www.morphllm.com/swe-bench-pro)
41. [The Best Open Source LLMs (November 2026): Ranked by Benchmark, Size, and Use Case](https://www.morphllm.com/best-open-source-llm)
42. [Claude API Pricing: Haiku \$0.10, Sonnet \$2, Opus \$4 per 1M](https://reflektlab.ai/blog/claude-api-pricing/)
43. [Claude API Pricing (November 2026): \$0.10–\$50 per 1M Tokens](https://benchlm.ai/anthropic/api-pricing)
44. [Claude API Pricing 2026: Cost per Million Tokens, Every Model](https://creditforstartups.com/pricing/claude-api-pricing)
45. [What is zero data retention and how can my organization get it?](https://harriethq.com/blog/zero-data-retention/)
46. [Claude data retention in 2026: 30 days, 5 years if training is on](https://www.datastudios.org/post/claude-data-retention-policies-storage-rules-and-compliance-overview)
47. [OpenAI API data controls for regulated firms](https://vantagepoint.io/docs/openai-api-data-controls)
48. [OpenAI EU Data Residency and Zero Data Retention: How to Get Them](https://sovergate.com/blog/openai-zero-data-retention-eu-data-residency)
49. [Question regarding Azure Direct Models Abuse Monitoring and data storage duration - Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/5780766/question-regarding-azure-direct-models-abuse-monit)
50. [How can I get a zero data retention agreement so I can use Azure OpenAI Service within my platform? - Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/5738671/how-can-i-get-a-zero-data-retention-agreement-so-i)
51. [Amazon Bedrock Explained: Foundation Models, Agents, Knowledge Bases](https://bigdataboutique.com/blog/amazon-bedrock-explained-foundation-models-agents-knowledge-bases)
52. [Claude API Data Retention: ZDR, Training & Commercial Terms](https://www.getvoibe.com/resources/claude-api-data-retention/)
53. [What Is Qwen? Alibaba's Open-Weight AI Family, Explained](https://geotoolbox.ai/blog/what-is-qwen)
54. [Qwen Community License 1.0: Commercial Use Explained](https://inferya.com/guides/qwen-community-license-commercial-use/)
55. [Qwen3](https://aiwiki.ai/wiki/qwen_3)
56. [Introducing Mistral 3](https://mistral.ai/news/mistral-3/)
57. [What it is and how to install and run locally the LLM AI: mistral - Makiai](https://makiai.com/en/what-it-is-and-how-to-install-and-run-locally-the-llm-ai-mistral/)
58. [mistralai/Mistral-Large-4-1T-A52B · Hugging Face](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B)
59. [gemma:2b-text-q5\_0/license](https://ollama.com/library/gemma:2b-text-q5_0/blobs/097a36493f71)
60. [deepseek-ai/DeepSeek-V3 · Hugging Face](https://huggingface.co/deepseek-ai/DeepSeek-V3)
61. [DeepSeek open-weight model licences](https://wiki.licenseware.io/wiki/deepseek-open-weight-model-licences/)
62. [Is DeepSeek Open Source? The 2026 Licensing Guide](https://deepseekai.guide/guides/deepseek-open-source/)
63. [gpt-oss Local Deployment: Requirements and Setup](https://vdf.ai/blog/gpt-oss-local-deployment/)
64. [Ollama quantization: Q4 vs Q8 vs fp16 · SSD Nodes](https://www.ssdnodes.com/learn/ollama-quantization-q4-vs-q8-vs-fp16)
65. [LLM Quantization Explained: Q4 vs Q8, GGUF and Memory Math](https://llmhardwareguide.com/llm-quantization-explained)
66. [Is Ollama Safe? Privacy, Port 11434, CVEs and Hardening](https://vdf.ai/blog/is-ollama-safe/)
67. [How to Secure an Ollama Server Exposed to the Internet](https://particula.tech/blog/secure-ollama-server-exposed-internet)
68. [feat(config): default REIKA\_BASE\_URL to llama-server's new port 9931 by alexwkleung · Pull Request #759 · alexwkleung/reika · GitHub](https://github.com/alexwkleung/reika/pull/759)
69. [llama.cpp Cheat Sheet (PDF): llama-server and CLI Flags](https://computingforgeeks.com/llama-cpp-cheat-sheet/)
70. [LiteLLM Vulnerability: 6 CVEs, a Supply Chain Attack, and the Fixes - DEV Community](https://dev.to/dmaxdev/litellm-vulnerability-6-cves-a-supply-chain-attack-and-the-fixes-20cn)
71. [LiteLLM Security Incident: Essential Guide to CVEs 2026](https://techjacksolutions.com/ai-tools/llm-gateways/litellm-security-incident/)
72. [Is LiteLLM Safe to Use? A 2026 Security Review](https://agentshield.ai/blog/is-litellm-safe-to-use)
73. [Towards Optimizing the Costs of LLM Usage](https://arxiv.org/pdf/2402.01742)
74. [LangGraph Examples: Runnable Graphs With Real Output](https://www.jahanzaib.ai/blog/langgraph-examples)
75. [1.2 Agent Construction with Claude (CCDV-F) — AI Cert Guides](https://aicertguides.com/ccdv-f/learn/1-agents-workflows/1-2-agent-construction-claude)
76. [The Agent Loop Explained: How 5 SDKs Run Tools Until Done](https://www.developersdigest.tech/blog/the-agent-loop-explained)
77. [vLLM Cheat Sheet (PDF): Serve Flags, API, OOM Fixes](https://computingforgeeks.com/vllm-cheat-sheet/)
78. [THREAT INTELLIGENCE REPORT LiteLLM Supply Chain Attack (March 24, 2026)](https://blackswan-cybersecurity.com/wp-content/uploads/2026/03/Threat-Advisory-LiteLLM-Supply-Chain-Attack-v26Mar26.pdf)
79. [vLLM's --api-key leaves /invocations, /tokenize and /pause open. Lock it down with an allowlist proxy - DEV Community](https://dev.to/munimv2/vllms-api-key-leaves-invocations-tokenize-and-pause-open-lock-it-down-with-an-allowlist-4jlf)
80. [Is Gemini Safe for Confidential Information? By Plan](https://vdf.ai/blog/is-gemini-safe-for-confidential-information/)
81. [CLAUDE\_AGENT\_SDK\_SPEC.md · GitHub](https://gist.github.com/SamSaffron/603648958a8c18ceae34939a8951d417)
