# Verification: R61 what AI use costs, and how to cut it without losing quality (2026-12-27)

The owner ran the prompt on claude.ai and attached the report on 2026-12-27. The report below is unedited.

Checked 2026-12-27 for the module `ai-running-costs`. Of 28 claims, 21 were verified, 4 were
contradicted in whole or part, and 3 aren't used because they couldn't be verified or belong to
another module. 13 more rows are gaps in the report that a source filled. "Our arithmetic" was run
in Python. Google's documentation pages carry no text without JavaScript, so their `.md.txt` copies
on the same site were read.

| Claim | Result | Source opened |
|---|---|---|
| C1: about 8 active days a month pays for a $100 plan, at $13 a day | verified, as an average of companies' use; the report leaves out the API credits the plans include | code.claude.com costs; claude.com pricing; our arithmetic |
| C2: input dominates tokens, output takes a larger share of dollars | verified; output is 1% to 5% of tokens, and 26% or 40% to 53% of dollars by setting | arXiv:2604.22750, full text, now version 4, not 3 |
| C3: cache reads cost 0.025 to 0.1 at Anthropic, 0.05 or 0.1 at OpenAI | verified | Anthropic's pricing; OpenAI's caching guide |
| C3: Gemini reads cost 0.1 plus hourly storage | contradicted: that's Gemini 3. Gemini 4 models read at 0.05, with no storage fee | Google's caching guide and pricing |
| C4: a change near the start breaks what follows | verified, at all three | the three caching guides |
| C5: quality falls well before the limit | verified; the report tested models of July 2025 | Chroma, *Context Rot* |
| C6: batch halves the price at Anthropic and Google | verified | the two batch pages |
| C6: OpenAI's batch price, and every turnaround | filled: 50% off; a 24-hour window at OpenAI, up to 24 hours at Anthropic, a 24-hour target and expiry after 48 at Google | the three batch pages |
| C7: no measurement of small models first | contradicted: starting small and passing on failures or time-outs saved 16.4% of GPU-hour cost with no loss | arXiv:2611.24324, a preprint |
| C8: no measured multiplier for several agents | contradicted: up to 3.8 times the cost for 1 to 5 points; about 7 times the tokens for Claude Code's agent teams in plan mode; about 15 times a chat's | arXiv:2611.33893, a preprint; code.claude.com costs; Anthropic's engineering post on its research system |
| C9: Claude Code loads connected tools' definitions on demand, from secondary sources | filled: its own page says so | code.claude.com costs |
| C10: a local model against a hosted one, with electricity and upkeep | not used: `model-choice` owns it. The electricity price couldn't be opened (HTTP 403) | eia.gov |
| C11: about 30% more tokens on Claude 4.7 and later | verified | Anthropic's pricing |
| Prices of Sonnet 5.6, Opus 5.6 and Haiku 5.5, with Haiku's step at 100,000 tokens | verified; only the step is used | Anthropic's pricing |
| Cache writes: 1.25 and 2 at Anthropic, 1.25 and 2.5 at OpenAI; none on Codex credits | verified | Anthropic's pricing; OpenAI's caching guide and Codex pricing |
| A 5-minute cache pays after one read | verified | Anthropic's pricing |
| OpenAI's 1,024-token minimum, and overflow above 15 requests a minute | verified; the second isn't used | OpenAI's caching guide |
| Claude's shortest cached prompt, not found | filled: 512 to 4,096 tokens by model; a shorter one gives no error | Anthropic's caching guide |
| Gemini's shortest cached prompt and lifetime, not found | filled: 4,096 tokens; no promised lifetime before 2027-01-12, 5 minutes from then | Google's caching guide |
| Changes in the next 12 months | contradicted by omission: from 2027-01-12, cache writes on Gemini 4 cost 1.25 times fresh input unless turned off | Google's caching guide |
| Gemini's free tier uses content to improve products | verified; already fact `gemini-unpaid` | Google's pricing |
| Claude Max at $100, with five-hour and weekly limits | verified | claude.com pricing; support.claude.com |
| Claude Pro, Ultra and Team prices, not opened | filled: $20, $200, and $25 or $125 a seat billed monthly | claude.com pricing |
| ChatGPT plan prices, not found | filled: $20, $100, $200 and $500; Business $25 a seat monthly or $20 yearly, from 2 people | learn.chatgpt.com pricing |
| Whether plans include API credits | filled: Claude Max, Ultra and Team; ChatGPT Pro and Business, claimed once, expiring each month | claude.com pricing; OpenAI's API credits guide |
| Copilot's credits: $15, $70 and $200, from secondary sources | verified as the credits' value; the plans cost $10, $39 and $100. Not used | docs.github.com plans |
| ChatGPT's rate card: shared allowance, no cache-write charge, the Ultrafast change | verified; not used | help.openai.com |
| `/usage` isn't the bill on a subscription, and its example comes to $0.55 | verified; our arithmetic gives $0.553 | code.claude.com costs |
| OpenAI's hard limits answer 429 and can overrun; alerts stop nothing | verified | OpenAI's spend limits guide |
| Claude Console's limit answers 400, from secondary sources | filled: its own page says so | Anthropic's rate limits |
| `--max-budget-usd` may overrun, from secondary sources | filled: the answer that reaches the cap still completes | code.claude.com agent loop and CLI reference |
| Gemini's budgets, not opened | filled: a monthly cap for each project, about 10 minutes late | Google's billing page |
| Tool search cuts tool definitions from about 77,000 tokens to 8,700 | verified; not used | Anthropic's engineering post on tool use |
| The same task varies twofold; another harness used 79% fewer tokens | verified | arXiv:2604.22750 |
| Cursor's product is now Grok Build | verified; not used | cursor.com pricing |
| Devstral Small 2 at 68.0% on SWE-bench Verified | verified; not used | its model card |
| vLLM on Windows, GPU power and card prices | not verified and not used: vLLM's page answered HTTP 403, and `model-choice` owns the ground | none |
| How each provider's usage fields add up | filled: Anthropic's input leaves the cached tokens out, OpenAI's and Google's hold them, and Google counts thinking apart from output | the caching guides; Google's thinking guide |
| OpenAI's automatic top-up is on at setup | filled | help.openai.com prepaid billing |
| Claude Code's unattended runs always use an API key if one is set | filled | code.claude.com authentication |
| A large surprise bill, from a primary source | not found by the report or by us; not used | none |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R61 · FORM: research-result v1
Save as: R61-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed.

# R61 — What AI use costs, and how to cut it without losing quality (module: `ai-running-costs`)

## 1. Summary

Bottom line: for one person who uses a coding agent most working days, a flat plan is cheaper than metered API use. Most of an agent's tokens are context sent again on every step, so cache design is the main lever on cost. Three beliefs the module holds are now out of date: "cached input is a tenth of the price" (the ratio is now 0.025× to 0.1× depending on model), "only Anthropic charges to write the cache" (OpenAI now does too, on GPT-5.6 and later), and "quality drops near the context limit" (it drops well before the limit).

**TL;DR**
- **Plans against metered use:** Anthropic reports that Claude Code averages about $13 per developer per active day (vendor figure).\[1\] At that rate a $100 Max plan pays for itself at about 8 active days a month (calculation below). Light or occasional users, and scripts that run now and then, are cheaper on the metered API.
- **Cache reads:** these now cost 0.025× to 0.1× of fresh input at Anthropic and 0.05× to 0.1× at OpenAI (GPT-5.6 and later).\[2\]\[3\]\[4\]\[5\] Gemini charges 0.1× plus an hourly storage fee for explicit caches.\[6\] Writing to the cache costs more than reading it: 1.25× to 2.5× of fresh input, depending on vendor and cache lifetime.\[4\]\[5\]
- **Local models:** these pay off for a 1–50 person company only when work volume is very high or the data cannot leave the building. Hardware and electricity for a 16 GB card cost about $505 over three years (calculation, upkeep excluded), but on published coding benchmarks a local model scores far below hosted frontier models.

**Key points**
- On SWE-bench Verified, agent tokens are more than 99% input. In dollars, however, output and newly added context take a much larger share than they do of tokens.\[7\] Shorter answers and fewer cache writes still matter.
- Changing anything before a cache breakpoint invalidates the cache for everything after it, at both Anthropic and OpenAI. On OpenAI, changing `reasoning.effort`, tools or the output format can also break the cached prefix.\[4\]\[5\]
- Anthropic's newer tokenizer (Claude 4.7 and later) produces "approximately 30% more tokens for the same text".\[3\] A price per token can't be compared even between two models from the same vendor.
- Both Anthropic and Gemini halve the price of batch jobs. Anthropic's batch discount stacks with cache pricing.\[3\]\[4\]\[8\]
- OpenAI hard spend limits stop requests with HTTP 429 at the organization, project or API-key level. A spend alert is only a notification. OpenAI's hard limits are not instantaneous, and spend can slightly overrun.\[9\]\[10\]\[11\]
- The Claude apps gateway enforces per-developer daily, weekly or monthly caps (HTTP 429, `billing_error`).\[12\] In unattended runs, `claude -p` accepts `--max-turns` and `--max-budget-usd`.\[13\]
- ChatGPT and Codex now share one allowance on Pro and Business seats, and the change is rolling out to Plus. Plus has a 5-hour limit and a weekly limit; Pro has only a weekly limit.\[14\]
- Cursor's own pricing docs now describe the product as "Grok Build", sold inside "The X Subscription". Third-party models (Claude, GPT, Gemini) are billed at API list price from prepaid credit, not from the plan's pool.\[15\]
- GitHub Copilot now meters use in "GitHub AI Credits".\[16\] The premium-request figures in older guides describe the legacy model.
- Chroma's technical report (Hong, Troynikov and Huber, 14 July 2025) tested "18 LLMs, including the state-of-the-art GPT-4.1, Claude 4, Gemini 2.5, and Qwen3 models". It found that "model performance varies significantly as input length changes, even on simple tasks", and published code to replicate the results. Anthropic's own guidance supports starting a fresh session from a short written spec.
- Changes due within 12 months: OpenAI Ultrafast credit pricing rises from 3× to 6× on 1 March 2027, and several promotions end on 31 December 2026 (section 6).\[14\]
- vLLM does not run natively on Windows; it needs Linux or WSL.\[17\] Treat any local-inference recommendation as Linux-first.

## 2. Corrections

| # | What we believed | Verdict | Correct fact | Source |
|---|---|---|---|---|
| C1 | A plan costs far less than metered use for an all-day user; metered is cheaper for occasional programs | **Partly right; needs numbers** | It holds for Claude Code users above about 8 active days a month against the $100 Max plan, using Anthropic's average of about $13 per active day (vendor). Plans also cap use with 5-hour and weekly limits, so "all day" can hit a wall. Chat-only light users and occasional scripts cost a few dollars a month on the metered API (calculation, Q1). | code.claude.com/docs/en/costs; support.claude.com Max article\[1\]\[18\] |
| C2 | Most agent cost is input re-read each step, so caching matters more than shorter answers | **Right for tokens, partly wrong for dollars** | Input is more than 100:1 against output in tokens. The study's authors add that "in dollars, however, output and newly added context account for a far larger share of the cost than of the tokens". In Anthropic's own `/usage` example, cache writes are 34% and output 14% of the dollar cost (calculation, Q2). | arXiv 2604.22750; code.claude.com/docs/en/costs\[1\]\[7\] |
| C3 | Cached input costs about a tenth of fresh input; writing costs more than reading | **Out of date** | Anthropic cache reads cost 0.025× (Fable 5.x, Mythos 5.x), 0.05× (Opus/Sonnet 5.5–5.6) or 0.1× (all other models).\[3\] OpenAI GPT-5.6 and later: 0.1×, or 0.05× on GPT-6.1/6.2/6.3 models. Writes cost 1.25× (Anthropic 5-minute, OpenAI 30-minute), 2× (Anthropic 1-hour) or 2.5× (OpenAI 12-hour). Gemini explicit caches add an hourly storage fee.\[8\] Codex plan credits charge nothing for cache writes. | platform.claude.com pricing; developers.openai.com prompt caching; ai.google.dev pricing; help.openai.com rate card\[4\]\[5\]\[14\] |
| C4 | A change near the start of a prompt throws away the cache after it | **Confirmed, with additions** | Anthropic hashes the prefix cumulatively, and the order is tools → system → messages. OpenAI requires "the entire rendered prefix to match"; `tools`, `reasoning.effort`, `text.verbosity` and compaction can all break it. On GPT-6.2 and later, top-level `instructions` sit after the input, so changing them does not break the prefix, but they are billed uncached every time. | platform.claude.com prompt caching; developers.openai.com prompt caching\[4\]\[5\] |
| C5 | Long chats cost more per step and get worse near the limit; restart with a handoff | **Partly wrong: degradation starts well before the limit** | Per-step input grows with history, and cumulative input grows "roughly quadratically" with the number of calls. Chroma's July 2025 report tested 18 LLMs and found that "model performance varies significantly as input length changes, even on simple tasks", not only near the limit. A restart costs one cache rebuild; compaction "can prevent reuse from the first changed token onward" (OpenAI). | arXiv 2604.22750; trychroma.com; developers.openai.com |
| C6 | Batch halves the price for work that can wait a day | **Confirmed for Anthropic and Gemini; OpenAI not verified this run; turnaround window not verified** | Anthropic: "50 percent discount on both input and output tokens", stacking with cache multipliers; fast mode cannot be used with Batch. Gemini: "Batch API (50% cost reduction)".\[3\]\[8\] | platform.claude.com pricing; ai.google.dev pricing\[4\] |
| C7 | Smaller models for easy steps save only when a check catches mistakes | **Not confirmed by a measurement; not found** | No study measuring this saving against the quality loss was opened in this run. Anthropic's guidance says unverified work is the usual cause of "done but not quite".\[13\] | code.claude.com best practices |
| C8 | Several agents cost several times as much, mostly from reading the same files | **Not found (no measurement)** | OpenAI confirms that extra agents' tokens are billed: "A task that runs additional agents also includes their tokens." No measured multiplier was found. Claude Code's cache statistics cover the main conversation only, not subagents. | help.openai.com rate card; code.claude.com/docs/en/costs\[1\]\[14\] |
| C9 | Tool descriptions and connected servers use input on every request | **True by default; partly out of date** | Tool definitions sit at the front of the cached prefix at both Anthropic and OpenAI.\[19\]\[20\] Claude Code now reports token share per MCP server in `/usage`. That Claude Code defers MCP tool definitions by default comes from secondary sources only; no primary page was opened.\[21\]\[22\] | platform.claude.com prompt caching; code.claude.com/docs/en/costs\[1\]\[4\]\[5\] |
| C10 | A local model costs only electricity after purchase, and is weaker on long coding tasks | **Wrong on cost, right on quality** | Hardware wear, replacement and upkeep time dominate. Electricity is about $66–$123 over three years at 2 h/day of inference (calculation, Q6). Quality: Devstral Small 2 (24B) reports 68.0% on SWE-bench Verified (vendor, from a search snippet).\[23\] The arXiv study measured Claude Opus 5 at 95.2% under OpenHands. The harnesses differ, so the comparison is indicative only. | Subagent findings; arXiv 2604.22750\[7\] |
| C11 | The same text is a different number of tokens per vendor | **Confirmed, and it also varies within one vendor** | Claude 4.7 and later use a tokenizer that "produces approximately 30% more tokens for the same text" than Sonnet 4.6 and earlier.\[3\] | platform.claude.com pricing |

## 3. Facts table

All pages were read on 27 Dec 2026 unless the source shows its own date. "Vendor" means a vendor's own figure.

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | Claude Sonnet 5.6 API price (vendor) | $2 in / $10 out per MTok; cache hit $0.10\[3\] | https://platform.claude.com/docs/en/about-claude/pricing | "Claude Sonnet 5.6 … $2 / MTok … $10 / MTok … $0.10 / MTok" (table row) | read 2026-12-27\[4\] |
| 2 | Claude Opus 5.6 API price (vendor) | $4 / $20; cache hit $0.20\[3\] | same | "Claude Opus 5.6 … $4 / MTok … $20 / MTok" (table row) | read 2026-12-27\[4\] |
| 3 | Claude Haiku 5.5 price steps at 100k-token prompts | $0.10/$0.50, rising to $0.50/$2.50\[3\]\[24\] | same | "$0.10 / MTokfor prompts up to 100,000 tokens" | read 2026-12-27\[4\] |
| 4 | Anthropic cache-read multiplier range | 0.025× to 0.1× | same | "0.025x to 0.1x base input price" | read 2026-12-27\[4\] |
| 5 | Anthropic cache-write multipliers | 1.25× (5 min), 2× (1 h)\[3\] | same | "5-minute cache write … 1.25x base input price" | read 2026-12-27\[4\] |
| 6 | When caching pays back (Anthropic) | after 1 read (5 min), 2 reads (1 h)\[3\] | same | "The 5-minute cache saves money after one read" | read 2026-12-27 |
| 7 | Cache and batch discounts stack (Anthropic) | yes | same | "Cache multipliers stack with other pricing modifiers, including the Batch API discount" | read 2026-12-27\[4\] |
| 8 | Anthropic Batch discount | 50% | same | "a 50 percent discount on both input and output tokens" | read 2026-12-27 |
| 9 | Newer Claude tokenizer inflates token counts | about +30%\[3\] | same | "approximately 30% more tokens for the same text" | read 2026-12-27 |
| 10 | US-only inference surcharge (Claude 4.6+) | 1.1×\[3\] | same | "applies a 1.1x pricing multiplier" | read 2026-12-27 |
| 11 | Fast mode cannot be combined with batch (Anthropic) | no batch\[3\] | same | "Fast mode is not available with the Batch API" | read 2026-12-27 |
| 12 | Claude default cache lifetime and refresh | 5 min, refreshed on use\[25\] | https://platform.claude.com/docs/en/build-with-claude/prompt-caching | "By default, the cache has a 5-minute lifetime." | read 2026-12-27\[4\] |
| 13 | What the Claude cache covers, in order | tools → system → messages | same | "tools , system , and messages (in that order)" | read 2026-12-27\[4\] |
| 14 | A change before the breakpoint breaks the cache | yes | same | "changing any block at or before the breakpoint produces a different hash" | read 2026-12-27\[4\] |
| 15 | Claude cache lookback | 20 blocks | same | "The lookback window is 20 blocks." | read 2026-12-27\[4\] |
| 16 | OpenAI cache write price (GPT-5.6+) | 1.25× (30 min), 2.5× (12 h) | https://developers.openai.com/api/docs/guides/prompt-caching.md | "cache writes cost 1.25× the standard, uncached input-token rate" | read 2026-12-27\[5\] |
| 17 | OpenAI cache read price (GPT-5.6+) | 0.1×; 0.05× on GPT-6.1/6.2/6.3 models\[2\] | same | "Cache reads cost 0.1× the ordinary input rate on most of these models" | read 2026-12-27\[5\] |
| 18 | OpenAI minimum cacheable prefix | 1,024 tokens (GPT-5.6+) | same | "1,024 tokens for GPT-5.6 and later" | read 2026-12-27\[5\] |
| 19 | OpenAI prefix must match exactly | whole rendered prefix | same | "Cache reuse requires the entire rendered prefix to match." | read 2026-12-27\[5\] |
| 20 | OpenAI cache routing caveat | over 15 requests/min can overflow | same | "traffic above 15 requests per minute can lead to overflow routing" | read 2026-12-27\[5\] |
| 21 | Where to read OpenAI cache hits | `cached_tokens` field | same | "read `usage.input_tokens_details.cached_tokens`" | read 2026-12-27\[5\] |
| 22 | Gemini 3.5 Flash paid price (vendor) | $1.50 in / $9.00 out; cache $0.15 plus $1.00/MTok/hour storage\[8\] | https://ai.google.dev/gemini-api/docs/pricing | "$1.00 / 1,000,000 tokens per hour (storage price)" | read 2026-12-27 |
| 23 | Gemini 3.1 Pro Preview price and cache (vendor) | $2.00 in; cache $0.20; storage $4.50/MTok/hour\[8\] | same | "$4.50 / 1,000,000 tokens per hour (storage price)" | read 2026-12-27 |
| 24 | Gemini batch discount | 50% | same | "Batch API (50% cost reduction)" | read 2026-12-27 |
| 25 | Gemini free tier trains on your content; paid tier does not | yes / no\[8\] | same | "Content used to improve our products" (Free); "Content not used" (Paid) | read 2026-12-27 |
| 26 | Claude Max price and limits | $100/month; 5× Pro per 5 hours and per week | https://support.claude.com/en/articles/11049741-what-is-the-max-plan | "The Max plan is available for $100 per month." | page "updated over a week ago"; read 2026-12-27\[18\] |
| 27 | Claude Max limit structure | 5-hour, weekly, plus a separate weekly Fable limit | same | "a separate weekly limit for Fable" | same\[18\] |
| 28 | Claude Code average cost (vendor) | about $13 per active day; $150–250 per month | https://code.claude.com/docs/en/costs | "around $13 per developer per active day" | read 2026-12-27\[1\] |
| 29 | Claude Code `/usage` cost is an estimate on subscriptions | not the bill | same | "the `Estimated cost` figure isn't your bill" | read 2026-12-27\[1\] |
| 30 | Claude Code reports cache hit share | yes (v2.1.251+) | same | "the share of input tokens served from cache" | read 2026-12-27\[1\] |
| 31 | ChatGPT and Codex share one allowance | Pro and Business now; Plus rolling out | https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business | "Shared usage is rolling out to Plus." | "Updated: 23 hours ago" (about 2026-12-26)\[14\] |
| 32 | Plus limits; Pro limits | 5-hour and weekly; weekly only | same | "Plus … 5-hour and weekly" / "Pro … Weekly" (table rows) | same\[14\] |
| 33 | Codex credits for GPT-6.2 Sol | 50 in / 2.5 cached / 250 out per 1M tokens | same | "GPT-6.2 Sol … 50 … 2.5 … 250" (table row) | same\[14\] |
| 34 | Codex charges no cache writes | none | same | "Codex doesn’t charge for cache writes." | same\[14\] |
| 35 | Usage percentage is not a message count | true | same | "doesn’t tell you a fixed number of messages" | same\[14\] |
| 36 | Ultrafast credit multiplier change | 3× until 2027-02-28, then 6× | same | "3× the Standard rate through February 28, 2027, then 6×" | same\[14\] |
| 37 | OpenAI hard spend limits (org/project/key) | HTTP 429; can overrun slightly | https://developers.openai.com/api/docs/guides/spend-limits.md | "Enforcement is not instantaneous"\[9\] | read 2026-12-27\[9\]\[11\] |
| 38 | OpenAI spend alerts are not caps | alert only | same | "Spend alerts do not enforce a cap."\[9\] | read 2026-12-27\[10\] |
| 39 | Claude apps gateway per-developer caps | daily/weekly/monthly; HTTP 429 | https://code.claude.com/docs/en/claude-apps-gateway-spend-limits | "Cap each developer's spend through the Claude apps gateway"\[12\] | read 2026-12-27\[12\] |
| 40 | Unattended Claude Code spend controls | `--max-turns`, `--max-budget-usd` with `-p` | https://code.claude.com/docs/en/best-practices | "`--max-turns` or `--max-budget-usd` with `-p`"\[13\] | read 2026-12-27 |
| 41 | Cursor (now "Grok Build") plan model | weekly pool; third-party models at API list price | https://cursor.com/docs/account/pricing | "Third-party models aren't included" | read 2026-12-27\[15\] |
| 42 | Cursor pool refresh | weekly | same | "It refreshes weekly, so one heavy day doesn't use up your month." | read 2026-12-27\[15\] |
| 43 | Copilot billing unit | GitHub AI Credits | https://docs.github.com/en/copilot/concepts/billing-and-usage/individuals/billing | "monthly allowance of GitHub AI Credits" (page description) | read 2026-12-27\[16\] |
| 44 | Agent token share (study) | input more than 100:1 against output | https://arxiv.org/abs/2604.22750 | "input tokens … outnumber output tokens by more than 100 to 1" | preprint 2026 (v3)\[7\] |
| 45 | Same task, repeated run cost (study) | most expensive run about 2× the cheapest | same | "typically consumes twice as many tokens as the cheapest" | same\[7\] |
| 46 | Harness change saving (study) | −79% at similar accuracy | same | "changing the harness alone can cut consumption by 79%" | same\[7\] |
| 47 | Context degradation (Chroma) | 18 models, all degrade with length | https://www.trychroma.com/research/context-rot | "performance grows increasingly unreliable as input length grows"\[26\] | 2025-07-14 |
| 48 | vLLM on Windows | not native (Linux or WSL)\[17\] | https://docs.vllm.ai/en/stable/getting_started/installation/gpu/ (subagent; search snippet) | "vLLM does not support Windows natively." | undated; read 2026-12-27 |
| 49 | GPU board power (NVIDIA, vendor) | RTX 5060 145 W; 5060 Ti 180 W; 5090 575 W\[27\] | https://www.nvidia.com/en-us/geforce/graphics-cards/compare/ (subagent; search snippet) | "Total Graphics Power (W) \| 575 \| 360 \| 300 \| 250 \| 180 \| 145" | page 2026-09-04 |

## 4. Findings

### Q1. What is paid for: plans against metered use

**What holds for all tools.** Every vendor sells two things: (a) seat plans with a usage allowance measured in vendor-defined units and reset on a clock, and (b) metered API tokens with no ceiling unless you set one. Plans measure use as a share of an unpublished allowance, not as a message count. OpenAI says the percentage left "doesn’t tell you a fixed number of messages".\[14\] Anthropic states Max as "five times the Pro plan's usage".\[18\]

**Vendor differences (prices are vendor figures as read 2026-12-27):**
- **Claude:** Max costs $100/month and gives 5× Pro's usage per 5 hours and per week. It has a five-hour limit, a weekly all-model limit and a separate weekly Fable limit. Max, Ultra and Team include monthly Claude API credits;\[18\] whether those credits work in Claude Code was not verified on an opened page. Pro and Ultra prices: not opened (secondary sources give $20 and $200). At the limit, you buy usage credits or wait (`/usage-credits`, `/rate-limit-options` in Claude Code).\[1\]
- **ChatGPT / Codex:** Plus has 5-hour and weekly limits; Pro and Business Premium have weekly limits only. ChatGPT and Codex share one allowance, and "Text chats on Instant are unlimited". At the limit you use personal credits (Plus/Pro) or the workspace credit pool (Business, subject to spending limits), or you wait.\[14\] The dollar price per credit and the plan prices were not on the opened page (not found).
- **Gemini API:** the free tier's content is used to improve Google's products; the paid tier's is not. Context caching and batch are paid-tier only.\[8\]
- **GitHub Copilot:** a monthly allowance of GitHub AI Credits, with paid overage.\[16\] Per-plan credit amounts and prices: not opened (secondary sources give Pro $15, Pro+ $70 and Max $200 of credits).
- **Cursor:** its pricing page is now Grok Build on The X Subscription. A weekly pool covers Grok and Composer models. Premium and above can use third-party models at API list price from prepaid credit. Teams and Enterprise pay a "Grok Build Token Rate" on top. Older Pro, Pro+ and Ultra plans are "legacy plans".\[15\] Plan prices are on a separate page that was not opened (secondary sources give $8, $30, $100 and $200).
- **Company plans** (data kept out of training, SSO, usage reports): Claude Team and Enterprise get a spend report CSV per user and model, and Enterprise gets an Analytics API (code.claude.com/docs/en/costs).\[1\] OpenAI Business has workspace credit pools and per-seat spending limits.\[14\] SSO and data-training terms for each vendor's company plan: not verified this run (not found).
- **Mistral, DeepSeek, Microsoft Azure OpenAI:** not covered (search budget ran out).

**Calculation 1 — break-even for Claude Code (assumptions labelled).**
- Assumption A: metered cost is $13 per active day (Anthropic's enterprise average, vendor; real cost varies widely).\[1\]
- Max plan $100/month ÷ $13/day = **7.7 active days/month**. Above about 8 active days a month, Max is cheaper, provided its limits don't stop the work.
- Light user, 3 active days/month: 3 × $13 = $39 metered, against $100 Max → **metered cheaper**.
- Steady user, 10 active days/month: $130 metered against $100 → **Max cheaper by $30**.
- All-day user, 21 active days/month: $273 metered against $100 → **Max cheaper by $173**. This assumes the 5-hour and weekly limits suffice; if not, Ultra or credits add cost.

**Calculation 2 — chat-only light user on the metered API.** Assumption: 20 messages/day, each 3,000 input and 700 output tokens, on Sonnet 5.6 ($2 / $10 per MTok), 21 days a month, no caching.
- Per message: 3,000 × $2/1M + 700 × $10/1M = $0.006 + $0.007 = $0.013.
- Per month: 20 × 21 × $0.013 = **$5.46**. This is below any paid plan, but it ignores growing conversation history, which raises input per message as a chat continues.

**Calculation 3 — an occasional program.** Assumption: 1,000 calls/month on Haiku 5.5, 2,000 in / 300 out each: 1,000 × (2,000 × $0.10 + 300 × $0.50)/1M = **$0.35/month**. Metered is clearly right here.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Plans and API billing are web accounts | Same on both | Same on both | Personal card; consumer terms | Use Team/Business/Enterprise for central billing; consumer plans may break company data rules (company policy, not found) |
| Seeing plan usage | Claude Code `/usage`; ChatGPT Settings → Usage | Same on both | Same | Org admins see per-user spend (Console Group by User; Teams spend CSV)\[1\]\[14\] |
| Free Gemini tier | Same on both | Same on both | OK for non-sensitive data | Avoid with company data: free-tier content is used to improve Google's products\[8\] |

### Q2. Where the money goes

**All tools:** in an agent loop every request resends the history, so input tokens dominate. Bai et al. (arXiv 2604.22750, preprint, 2026) measured 12 models × 500 SWE-bench Verified tasks × 4 runs, over 34,000 trajectories, with code and data released. Their findings: an average agentic task used 2.00M tokens; input outnumbered output by more than 100:1; repeated runs of the same task varied about 2× (mean ratio 2.39×); and "in dollars, however, output and newly added context account for a far larger share of the cost than of the tokens".\[7\] Replication: a later preprint reportedly corroborates input dominance and variance, but it was seen only in a search snippet, not opened.

**Calculation 4 — dollar shares in Anthropic's own `/usage` example** (an illustration on the docs page, not a measurement).\[1\] Sonnet 4.6 rates: $3 in, $15 out, $0.30 cache read, $3.75 5-minute write.\[3\]
- Fresh input 1.2k × $3/1M = $0.0036 (0.7%)
- Output 5.3k × $15/1M = $0.0795 (14.4%)
- Cache read 940k × $0.30/1M = $0.282 (51.0%)
- Cache write 50k × $3.75/1M = $0.1875 (33.9%)
- Total $0.553, which matches the page's "$0.55". Cache reads are 94.8% of input tokens (940 ÷ 991.2) but only half the dollars.

**Hidden reasoning:** Gemini bills it inside output ("Output price (including thinking tokens)").\[8\] The OpenAI rate card notes "Higher reasoning can use more tokens."\[14\] No measured share of reasoning in agent cost was found (not found).

**How to see it yourself:**
- **Claude Code:** `/usage` shows per-model input, output, cache read and cache write, plus a "Prompt cache (main)" line and attribution per skill, subagent and MCP server.\[1\]
- **OpenAI API:** `usage.input_tokens_details.cached_tokens` and `cache_write_tokens`, plus the Prompt Caching Dashboard.\[5\]
- **Codex/ChatGPT:** Settings → Usage, which shows a percentage only.\[14\]
- **Cursor:** the editor settings and the Usage dashboard.\[15\]
- **Copilot:** usage reports in billing settings (not opened).
- **Gemini:** response usage metadata (not opened this run).

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Claude Code `/usage`, `/insights` | Same on both | Same on both | Local history only | Admin can impose contracted rates via the `modelPricing` managed setting (MDM or `managed-settings.json`)\[1\] |
| `/insights` report path | `~/.claude/usage-data/report.html` (the Windows equivalent of `~` was not found) | `~/.claude/usage-data/report.html` | Same | Same; reports are deleted after `cleanupPeriodDays` (30 days by default)\[1\] |
| Per-user telemetry | OpenTelemetry export, same on both | Same | Optional | The only near-real-time per-user stream (Anthropic)\[1\] |

### Q3. Caching

| Vendor | Automatic or marked | Lifetime | Minimum size | Write | Read |
|---|---|---|---|---|---|
| Anthropic | Both: top-level `cache_control` (automatic) or block breakpoints (up to 4) | 5 min default, refreshed free on use; 1 h option | Not found on the opened page (Haiku 5.5: 512 tokens, search snippet only) | 1.25× (5 min), 2× (1 h)\[3\] | 0.025×–0.1×\[4\] |
| OpenAI GPT-5.6+ | Implicit by default; explicit breakpoints optional | 30 min default; 12 h (Responses API) | 1,024 visible tokens | 1.25× (30 min), 2.5× (12 h) | 0.1×; 0.05× on GPT-6.1/6.2/6.3\[5\] |
| OpenAI earlier models | Implicit only | `in_memory` about 5–10 min idle, up to 1 h; `24h` option | Varies | Not stated on the opened page | Model-dependent\[5\] |
| Gemini | Implicit on newer models; explicit caches with storage fee | Explicit TTL (not verified this run) | Not found | Storage $1.00/MTok/h (3.5 Flash) or $4.50 (3.1 Pro)\[8\] | 0.1× (e.g., $0.15 against $1.50)\[8\] |
| Codex (plan credits) | Automatic | — | — | Not charged | 2.5 against 50 credits (0.05×) for GPT-6.2 Sol\[14\] |

**What breaks it:**
- Any change at or before the breakpoint (Anthropic), or anywhere in the rendered prefix (OpenAI).\[4\]\[5\]
- Changing tool definitions, model, `reasoning.effort`, verbosity or output schema (OpenAI).\[5\]
- Compaction.\[5\]
- Idle gaps longer than the lifetime. Anthropic measures the lifetime from the start of the request, so a 4-minute stream leaves about 1 minute.\[4\]
- On OpenAI, traffic above 15 requests per minute per prefix can route to machines without the cache.\[5\]

**Layout rule (both vendors):** stable content first (tools, system, reference documents, examples), then session history, then the current question. On OpenAI GPT-6.2+, per-request guidance can go in top-level `instructions` without breaking the prefix, but it is billed uncached every time.\[4\]\[5\]

**Reading the hit rate:**
- Anthropic: `cache_read_input_tokens` against total input, or Claude Code's "% of input tokens from cache" line, which names a likely miss cause in v2.1.260+.\[1\]
- OpenAI: `cached_tokens` ÷ `input_tokens`, plus the dashboard.\[5\]

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Cache behaviour | Server-side; same on both | Same on both | Same | Cache is per organization, not shared across organizations (OpenAI); Bedrock `bedrock-runtime` rejects automatic caching (Anthropic)\[4\]\[5\] |
| OpenAI 24h retention and Zero Data Retention | Same on both | Same | Default `24h` | Organizations with ZDR default to `in_memory`\[5\] |

### Q4. What cuts cost with quality held

| Lever | Saving measured | Loss measured | Evidence quality | How to test on your work |
|---|---|---|---|---|
| Start fresh with a short spec | Not measured as a dollar figure. Cost logic: input per step grows with history | Chroma: quality degrades with input length in all 18 models\[26\]\[28\] | Vendor guidance plus a vendor-run technical report with code | Run 10 tasks twice, continuing against fresh-with-`SPEC.md`; compare `/usage` cost and test pass rate |
| Summaries / compaction | Not found | A cache rebuild on each compaction (documented) | Docs only | Count "expected rebuild" lines in `/usage` against the tokens saved\[1\] |
| Fewer connected tools | Anthropic Engineering ("Introducing advanced tool use", 24 Nov 2025): loading every definition for 50+ MCP tools takes "~77K tokens before any work begins"; with Tool Search it is "~8.7K tokens", "an 85% reduction in token usage". Deferred loading "doesn't break prompt caching" | Same post: tool-selection accuracy rose ("Opus 4 improved from 49% to 74%, and Opus 4.5 improved from 79.5% to 88.1%"); it names "wrong tool selection and incorrect parameters" as the most common failures | Vendor (primary engineering post) | Compare `/usage` MCP attribution, or count tokens with and without tools |
| Guidance loaded only when needed (skills, short CLAUDE.md) | Not measured | Not measured | Vendor guidance: CLAUDE.md "takes a little of Claude's attention on every task"\[13\] | Trim CLAUDE.md and watch the `/usage` "tokens per request" recommendation row |
| Smaller model for easy steps | Price ratio only: Haiku 5.5 is $0.10 against Sonnet 5.6 at $2 input (20×)\[3\] | Not found | Prices only | Route one subtask type; check failures with tests\[4\] |
| Lower reasoning effort | Not measured | Not measured | — | `/effort` A/B on fixed tasks |
| Batch | 50% (Anthropic, Gemini)\[3\]\[8\] | Latency only (window not verified) | Vendor | Move overnight jobs; compare invoices |
| Output limits | Not measured. Output is 14% of dollars in Calculation 4 | Risk of truncated answers | Calculation | Set `max_tokens`; track truncation rate |
| Harness choice | −79% tokens at similar accuracy (Bai et al.) | Similar accuracy | Preprint with code | Run the same tasks in two agents\[7\] |
| Pre-run budget alerts | Avoided about 31% of execution cost (Bai et al.) | Prediction itself costs about 13% of a task's tokens | Preprint with code | —\[7\] |

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| `/effort`, `/compact`, `/clear`, `-p` flags | Same on both | Same on both | User choice | Admin can fix defaults via managed settings |
| Batch APIs | Server-side; same on both | Same | Same | Same |

### Q5. Stopping a runaway

| Control | Where | Hard stop or warning | Behaviour |
|---|---|---|---|
| OpenAI org, project or API-key hard limit | Platform settings, or Admin API `spend_limit` | **Hard** (429) | "Enforcement is not instantaneous"; resets monthly\[9\]\[11\] |
| OpenAI spend alert | Limits page | **Warn only** | "API traffic continues"\[9\] |
| Claude Console org and workspace spend limits | Console | Hard (behaviour per secondary sources: HTTP 400; not opened primary) | The "Claude Code" workspace is created automatically |
| Claude apps gateway caps | Self-hosted gateway admin API | **Hard** (429, `billing_error`, `x-should-retry: false`) | Per user, group or org; daily, weekly or monthly; resets 00:00 UTC\[12\] |
| Claude Code `--max-budget-usd` / `--max-turns` with `-p` | CLI | Hard stop on the client's own estimate (estimate-based; may overrun per secondary sources) | For unattended runs |
| ChatGPT Business seat spending limit | Workspace admin | Hard for the seat | "Your seat can have a spending limit even when the workspace has a balance."\[14\] |
| Cursor/Grok Build | Prepaid credit | Prepaid, so bounded by the balance | — |
| Gemini, Copilot budgets | Not opened this run | Not found | — |

**Surprise bills:** no primary-source report of a large surprise bill was opened in this run (not found). The arXiv study shows why bills surprise: the same task can cost about 2× more on a rerun.\[7\]

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| Unattended `claude -p` with a budget | Same on both (scheduler differs: Task Scheduler against cron/systemd; not verified) | Same | You set the limits | Use a separate project, workspace or key with a small hard cap; IT may control schedulers (not found) |
| Gateway caps | Gateway is a server component (OS not verified) | Same | Rarely needed | Main per-developer control on a shared credential |

### Q6. A local model against a hosted one

**Software:**
- **vLLM:** Linux only. "vLLM does not support Windows natively"; use WSL.\[17\]
- **Ollama:** a native Windows app. Ollama's own blog ("Ollama's new app", 30 July 2025) says the "new app is now available for macOS and Windows", with standalone CLI downloads on its GitHub releases page.
- **llama.cpp:** continuous builds (b13725, 27 Dec 2026, from a search snippet).\[29\]
- Verified licenses for all three: not found.

**Quality (vendor-reported, not reproduced):** Devstral Small 2 24B reports 68.0% on SWE-bench Verified (model card snippet) and is described as "light enough to run on a single RTX 4090".\[23\]\[30\] For reference, Bai et al. measured Claude Opus 5 at 95.2% on SWE-bench Verified under OpenHands.\[7\] The harnesses differ, so the gap is indicative only. Published scores for the 6 GB and 16 GB tiers were not found. No document-task benchmark was found.

**Calculation 5 — three-year cost of ownership.** Assumptions, all labelled:
- Electricity $0.18/kWh. This comes from secondary sources citing EIA at 18.17¢ in September 2026. EIA's Electric Power Monthly Table 5.6.A index page shows "Data for October 2026 Release Date: December 22, 2026", so newer data exists, but the price itself was not in the fetched text. The figure is unverified against EIA.
- 2 h/day of active inference × 250 days = 500 h/year.
- GPU at rated board power plus 100 W for the rest of the system.
- Existing PC; only the GPU is bought.
- Upkeep 1 h/month at $50/h. This is an assumption, and it dominates the total.
- No current 6 GB card was found, so an 8 GB RTX 5060 stands in.
- No current NVIDIA 24 GB card was found, so the AMD RX 7900 XTX (355 W, $999; secondary) stands in.\[31\]

| Setup | Hardware | Energy/yr: (W+100) × 500 h × $0.18 | 3-yr energy | 3-yr upkeep | 3-yr total | Total without upkeep |
|---|---|---|---|---|---|---|
| No GPU (CPU only, 150 W system) | $0 | 75 kWh → $13.50 | $40.50 | $1,800 | $1,841 | $41 |
| 8 GB RTX 5060, 145 W, $299 (price secondary)\[32\] | $299 | 122.5 kWh → $22.05 | $66.15 | $1,800 | $2,165 | $365 |
| 16 GB RTX 5060 Ti, 180 W, $429 (price secondary)\[32\] | $429 | 140 kWh → $25.20 | $75.60 | $1,800 | $2,305 | $505 |
| 24 GB RX 7900 XTX, 355 W, $999 (secondary)\[31\] | $999 | 227.5 kWh → $40.95 | $122.85 | $1,800 | $2,922 | $1,122 |

**Hosted comparison (calculation):**
- Claude Code at $150–250/month (vendor) = $5,400–$9,000 per developer over 3 years.\[1\]
- Max at $100 × 36 = $3,600.
- A local box is cheaper on paper, but buys roughly 68% against 95% on the one coding benchmark found.

**Calculation 6 — break-even volume against a cheap hosted model.** The 16 GB box costs $505 over 3 years excluding upkeep. Haiku 5.5 batch input costs $0.05/MTok.\[3\] $505 ÷ $0.05 = 10,100 MTok, or about 10.1B input tokens over 3 years, which is about 9.2M tokens per day (÷ 1,095 days). Below that volume, hosted small models are cheaper. A small company comes out ahead locally only with high, steady volume, or when data may not leave the premises.

| Point | Windows 11 | Linux | Home PC | Company PC |
|---|---|---|---|---|
| vLLM | Not native; WSL required\[17\] | Native | Admin rights for WSL/drivers (not verified) | IT may block WSL or driver installs (not found) |
| Ollama | Native app (Ollama blog, 30 Jul 2025) | Native | Same | Installing may need IT approval (not found) |
| llama.cpp | Builds published for both (details not verified) | Same | Same | Same |
| Immutable Fedora (Bazzite) | — | Layering or containers needed (not verified) | — | — |

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command, Windows 11 | Install or run command, Linux | License, and whether work use is free | Source |
|---|---|---|---|---|---|---|---|
| Claude Code | Coding agent; `/usage`, `-p --max-budget-usd` | Not found (docs reference v2.1.316 features) | Not found | Not verified this run | Not verified this run | Proprietary; needs a paid plan or API | code.claude.com/docs/en/costs |
| Codex (CLI/app) | Coding agent on ChatGPT plans | Not found | Not found | Not verified | Not verified | Proprietary; plan or credits | help.openai.com rate card |
| Ollama | Local model runner | Not found (latest release 24 Dec 2026, snippet) | 2026-12-24 | Native app (Ollama blog, 30 Jul 2025: "available for macOS and Windows") | Not verified | MIT per secondary source only | github.com/ollama/ollama/releases (snippet) |
| llama.cpp | Local inference | b13725 (continuous build; "stable" unclear)\[29\] | 2026-12-27 | Not verified | Not verified | MIT per secondary source only\[33\] | github.com/ggml-org/llama.cpp/releases (snippet) |
| vLLM | Local or server inference | v0.36.0\[34\]\[35\] | 2026-12-25 (secondary)\[34\]\[35\] | WSL only | Not verified | Not found | github.com/vllm-project/vllm/releases (snippet) |

## 6. Changing in the next 12 months

- **2026-12-31:** OpenAI promotional rates for Law configurations and Rosalind Research run "at least through December 31, 2026". Business Fast at the Standard rate ends that day (rate card).\[14\] **Flag: within 12 months.**
- **2027-02-28 → 2027-03-01:** Ultrafast credit price for GPT-6.2 Astra and Sol goes from 3× to 6× (rate card).\[14\] **Flag.**
- **Plus shared allowance:** "rolling out", with no date given (rate card).\[14\]
- **Seen only in search snippets of primary pages; verify before relying on them:** Gemini 3.6 Flash cache price rises from $0.075 to $0.15 on 1 Jan 2027 (ai.google.dev pricing snippet).\[8\] Claude Opus 4.5 retires on 22 Jan 2027 (secondary).\[36\] Copilot premium requests now apply only to legacy annual Pro/Pro+ plans (secondary).
- **Cursor:** older Pro, Pro+ and Ultra plans are now "legacy plans"; no end date was found.\[15\]

## 7. Common mistakes (including AI assistants')

1. Quoting "cached input = 10% of input" for every model. The real range is 0.025×–0.1× at Anthropic and 0.05×–0.1× at OpenAI (sources in C3).\[2\]\[3\]\[4\]\[5\]
2. Saying OpenAI cache writes are free. On GPT-5.6 and later they cost 1.25× or 2.5×. Codex plan credits, by contrast, don't charge cache writes.\[5\]\[14\]
3. Treating plan limits as message counts. Both OpenAI and Anthropic describe percentages or multiples, not counts.\[14\]\[18\]
4. Comparing price per token across models without retokenizing. Claude 4.7 and later produce about 30% more tokens for the same text.\[3\]
5. Assuming a spend alert stops traffic. OpenAI: "Spend alerts do not enforce a cap."\[9\]\[10\]
6. Assuming a hard limit stops at exactly the cap. OpenAI says spend "can slightly exceed".\[9\]\[11\]
7. Reading Claude Code's `Estimated cost` as the bill on a subscription. Anthropic says it "isn't your bill".\[1\]
8. Assuming long-context quality holds until the window is full. Chroma found degradation as input grows on simple tasks.\[26\]\[28\]
9. Describing Cursor pricing as "Pro $20 with $20 of usage". Its pricing page now describes X Subscription tiers, and Pro is legacy.\[15\]
10. Assuming batch and fast mode combine on Anthropic. They do not.\[3\]
11. Putting a timestamp or user ID at the top of a prompt. It breaks the cache for everything after it.\[4\]

## 8. Sources and licenses

| Source | License | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| platform.claude.com docs (pricing, prompt caching) | Not stated on page (treat as all rights reserved) | Brief quotes with attribution (fair-use judgement; not legal advice) | Yes | Not found; don't copy code without a license | "Anthropic, Claude Platform Docs, <page>, read 2026-12-27" |
| code.claude.com docs | Not stated | Brief | Yes | Not found | "Anthropic, Claude Code Docs" |
| support.claude.com | Not stated | Brief | Yes | n/a | "Anthropic Help Center" |
| developers.openai.com guides | Not stated | Brief | Yes | Not found | "OpenAI API docs" |
| help.openai.com | Not stated | Brief | Yes | n/a | "OpenAI Help Center" |
| ai.google.dev pricing | Not checked this run | Brief | Yes | Not found | "Google, Gemini API docs" |
| cursor.com / docs.grok.com | Not stated | Brief | Yes | n/a | "Cursor/Grok Build docs" |
| docs.github.com | Not checked this run | Brief | Yes | Not found | "GitHub Docs" |
| arXiv 2604.22750 (Bai et al.) | Not checked (arXiv licenses vary per paper) | Brief | Yes | Check the project's code license first | Authors, title, arXiv ID |
| Chroma Context Rot report | Not stated; code on GitHub (license not checked) | Brief | Yes | Check the repository license | Hong, Troynikov, Huber, Chroma, 2025\[26\] |
| Secondary sites (pricing blogs) | Various | Avoid | Only as "secondary" | No | Name the site |

## 9. Not found, contested, not covered

- **Header mismatch:** the brief names the repository Samscreen/claude-code-skills, but the required first line says rmccann-hub/claude-code-skills. It is kept verbatim as instructed; the owner should confirm which is correct.
- **Not found (primary):**
  - OpenAI per-model dollar prices (the pricing page opened but was cut off before the price table).
  - Claude Pro and Ultra prices.
  - Copilot plan prices and credit amounts.
  - Cursor plan prices.
  - The ChatGPT dollar price per credit.
  - EIA residential price quote. Secondary figures were used instead; the EIA Table 5.6.A index shows October 2026 data released 22 December 2026, but the price was not in the fetched text.
  - Anthropic Console spend-limit and tool-search primary pages.
  - Gemini caching TTL and minimum size.
  - Claude's minimum cacheable size for most models.
  - Batch turnaround windows.
  - SSO and data-training terms for each company plan.
  - Install commands and versions for Claude Code and Codex.
  - Licenses for Ollama, llama.cpp and vLLM.
  - 6 GB and 16 GB model-card scores.
  - Any primary report of a large surprise bill.
  - Measured savings for smaller-model routing, lower effort and multi-agent overhead.
- **Contested:**
  - Whether "caching matters more than shorter answers". Tokens say yes (more than 100:1 input); dollars say output and new context still matter (Bai et al.; Calculation 4).\[7\]
  - Whether llama.cpp numbered builds count as "stable" releases.
- **Not covered:** Mistral and DeepSeek pricing; Microsoft Azure / Foundry billing beyond the Claude CCU note; Windows Home against Pro/Enterprise policy specifics; immutable-Linux install paths; document-task benchmarks for local models.

## Sources

1. <https://code.claude.com/docs/en/costs>
2. [OpenAI API Pricing (November 2026): All Models per 1M Tokens, Cached Input, Batch, Flex and Fast](https://api.foo/docs/en/openai-api-pricing/)
3. [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
4. [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
5. <https://developers.openai.com/api/docs/guides/prompt-caching.md>
6. [Gemini API Pricing 2026: Every Model + Calculator](https://contextwaise.com/gemini-api-pricing)
7. [How Do AI Agents Spend Your Money? Analyzing and Predicting Token Consumption in Agentic Coding Tasks](https://arxiv.org/pdf/2604.22750)
8. <https://ai.google.dev/gemini-api/docs/pricing>
9. <https://developers.openai.com/api/docs/guides/spend-limits.md>
10. [Spend limits](https://developers.openai.com/api/docs/guides/spend-limits)
11. [Updates](https://developers.openai.com/api/docs/changelog)
12. <https://code.claude.com/docs/en/claude-apps-gateway-spend-limits>
13. <https://code.claude.com/docs/en/best-practices>
14. [ChatGPT rate card for Plus, Pro, and Business | OpenAI Help Center](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business)
15. [Models & pricing | SpaceXSI Docs](https://cursor.com/docs/account/pricing)
16. [Usage-based billing for individuals - GitHub Docs](https://docs.github.com/en/copilot/concepts/billing-and-usage/individuals/billing)
17. [GPU - vLLM](https://docs.vllm.ai/en/stable/getting_started/installation/gpu/)
18. [What is the Max plan? | Claude Help Center](https://support.claude.com/en/articles/11049741-what-is-the-max-plan)
19. [MCP](https://maki.sh/docs/mcp/)
20. [How Tool Search Defers Tools to Save Tokens](https://oldeucryptoboi.com/blog/tool-search-deep-dive/)
21. [MCP Tool Search and Code Mode Explained: Two Ways to Scale AI Tools](https://eseospace.com/blog/mcp-tool-search-and-code-mode/)
22. [The hidden cost of tool definitions in AI agents](https://www.growapps.ai/blog/hidden-cost-of-tool-definitions)
23. [Devstral Small 2 24B Instruct 2512](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512)
24. [Claude Haiku 5.5 - Claude Platform Docs](https://platform.claude.com/docs/en/models/haiku-5-5/overview)
25. [Prompt caching - Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/prompt-caching?trk=index%2F%27%22%60%3Enot%3Cbms%3E)
26. [Context Rot: How Increasing Input Tokens Impacts LLM Performance](https://www.trychroma.com/research/context-rot)
27. [Compare Current and Previous GeForce Series of Graphics Cards](https://www.nvidia.com/en-us/geforce/graphics-cards/compare/)
28. [Context Rot: Why Long Prompts Make LLMs Worse](https://contextwaise.com/guides/context-rot)
29. [Releases · ggml-org/llama.cpp · GitHub](https://github.com/ggml-org/llama.cpp/releases)
30. [--- library\_name: vllm inference: false base\_model:](https://huggingface.co/api/resolve-cache/models/mistralai/Devstral-Small-2-24B-Instruct-2512/8d27a0d2120f1563c11dc91d494e99f9678ecf79/README.md?download=true&etag=%229fc8a87f36b83be9d591541621c46cf3680f1864%22)
31. [RX 7900 XTX for AI: 24 GB VRAM and ROCm (2026)](https://www.aquanode.io/blog/rx-7900-xtx-for-ai)
32. [Nvidia RTX 50 Series Explained: Blackwell Specs, GDDR7 & DLSS 4](https://pcpowerup.co.uk/blogs/news/nvidia-geforce-rtx-50-series-blackwell-specs-gddr7-and-dlss-4-guide)
33. [Local LLM Updates 2026](https://arkbrain.io/guides/local-llm-updates-and-news-monthly)
34. [vLLM v0.36.0 Upgrade Audit: cp311-abi3 Wheels, Humming WNA16 Kernels, a 3x Sampler and the Startup Failures to Grep For - DEV Community](https://dev.to/wolfsea2357/vllm-v0360-upgrade-audit-cp311-abi3-wheels-humming-wna16-kernels-a-3x-sampler-and-the-startup-5e38)
35. [Latest vLLM Release: Version and Date (Dec 2026)](https://kitdev.ai/blog/vllm-latest-release)
36. [Anthropic API Pricing (December 2026): Rates, Cache, Batch](https://optscale.ai/blog/anthropic-api-pricing)
