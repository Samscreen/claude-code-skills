# Verification: R31b (2026-12-01)

Checked by the receiving session on 2026-12-01. R31b changes no shipped file; it finishes the
research for the planned `model-choice` and `agent-harness`, whose facts are checked again when
they're built. Its primary claims were spot-checked now.

| Claim | Status | Checked against |
|---|---|---|
| Anthropic's Covered Models are Fable 5, 5.1, 5.2 and Mythos 5, 5.1, 5.2; content isn't retained by default otherwise; Claude Code isn't covered by HIPAA readiness | verified | [API and data retention](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention) |
| Bedrock's `aws_review` mode keeps content within AWS, and the model provider doesn't review it | verified | [Bedrock data retention](https://docs.aws.amazon.com/bedrock/latest/userguide/data-retention.html) |
| Gemini keeps abuse-monitoring data 55 days; new paid projects store requests by default | verified | [Usage policies](https://ai.google.dev/gemini-api/docs/usage-policies); [Changelog](https://ai.google.dev/gemini-api/docs/changelog) |
| OpenAI's API BAA needs Modified Retention | verified | [HIPAA eligible products](https://help.openai.com/en/articles/20001069-hipaa-eligible-products-and-functionality) |
| llama-server's default port is still 8080, so R31's move to 9931 was wrong | **contradicted:** llama.cpp's own README says `--port` "(default: 9931)" and the server "by default listens on `127.0.0.1:9931`"; its Docker examples pass `--port 8080` explicitly. R31b read an out-of-date mirror. R31 stands | [llama.cpp server README](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/tools/server/README.md) |
| LangGraph is at 1.2.24; an interrupt needs a checkpointer and a `thread_id` | verified | [PyPI](https://pypi.org/pypi/langgraph/json); [Checkpointers](https://docs.langchain.com/oss/python/langgraph/checkpointers) |
| Claude Code's `--worktree` gives each session its own worktree | verified | [Worktrees](https://code.claude.com/docs/en/worktrees) |
| Cross-agent pull requests conflicted in 41.7% of replayed pairs, against 19.8% within one agent | verified on the paper's page | [arXiv:2607.04697](https://arxiv.org/abs/2607.04697) |
| Questions 5 to 7 (local servers beyond llama.cpp, hardware, speed and price) | **not covered** by the report; R31's figures there stay secondary. They're checked at their primary sources when `model-choice` is built, rather than in another run | — |
| Everything else in the report | not yet checked | checked when the modules are built |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R31b · FORM: research-result v1
Save as: R31b-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed. If you lack context, the owner will attach a file whose first line starts HANDOFF-FOR: rmccann-hub/claude-code-skills.

# R31b: Models and agent harnesses, what R31 didn't reach

Bottom line: four of the seven "What we believe" items are wrong or out of date. Anthropic's own docs no longer describe a blanket 30-day API deletion.\[1\] Amazon Bedrock now retains Claude Fable prompts for up to 30 days inside AWS.\[2\] No source found supports the llama.cpp port move to 9931. And the Covered Models list has grown beyond Fable 5 and Mythos 5.\[1\] The measured evidence on agent loops is consistent: verification loops help only when the feedback comes from something external and reliable (tests, a stronger model, a person).\[3\]\[4\] One repair round per attempt is usually the sweet spot.\[4\] Parallel agents in separate worktrees still hit merge conflicts on roughly a fifth to two-fifths of overlapping pull requests.\[5\]

Scope note: this run's search budget ran out before it reached Questions 5–7 (local servers, hardware, speed and price) and several Priority sub-items. Everything not sourced here is marked "not found" or "not covered" rather than guessed. All dates below are the source's own date where shown, otherwise "read 30 Nov 2026".

## 1. Summary

- **Anthropic API retention: two Anthropic pages disagree.** The Claude Platform docs say conversation content "is not retained by default; the exception is Covered Models, which require 30-day retention".\[1\] Anthropic's Privacy Center article "How long do you store my organization's data?" (privacy.claude.com/en/articles/7996866, dated 1 July 2026) says "we automatically delete inputs and outputs on our backend within 30 days of receipt or generation". Both are primary Anthropic pages, so treat this as contested and record both.
- **Covered Models are now six models:** Claude Fable 5, 5.1, 5.2 and Claude Mythos 5, 5.1, 5.2. They require 30-day retention and Legacy ZDR is unavailable "unless expressly authorized by Anthropic". Eligible organisations can now use them under Enterprise Frontier Safeguards ZDR (beta).\[1\]
- **Amazon Bedrock:** the data-protection page still says Bedrock "doesn't store or log your prompts and completions".\[6\] The newer data-retention page adds an `aws_review` mode, required for Claude Fable 5, 5.1 and 5.2, under which inputs and outputs are retained for up to 30 days inside the AWS boundary. Content is not shared with Anthropic; `provider_data_share` is now legacy.\[2\]
- **Gemini API:** both beliefs are confirmed. The abuse-monitoring page says Google retains prompts and output "for fifty-five (55) days".\[7\] Since 26 October 2026, new paid-tier projects store Generate Content requests by default (`store=true`).\[8\]\[9\]
- **Vertex AI (now "Gemini Enterprise Agent Platform"):** by default it logs prompts, file inputs and responses "for up to 30 days" for abuse monitoring on frontier and Advanced AI models.\[10\] ZDR is possible only through a documented set of steps.\[11\]
- **HIPAA BAAs exist for all five providers, each with conditions:**
  - Anthropic: self-serve in the Console; Claude Code is not covered.\[1\]
  - OpenAI: requires "Modified Retention".\[12\]
  - Google: Cloud BAA covers Agent Platform; the Gemini Developer API is not listed.\[13\]
  - Microsoft: BAA comes through the Data Protection Addendum (DPA).\[14\]\[15\]
  - Amazon: Bedrock is on the HIPAA Eligible Services list.\[16\]\[17\]
- **llama.cpp port:** every copy of the server README seen documents `--port` "default: 8080". llama.cpp ships numbered builds (for example b11146), not a "0.7.0" release.\[18\]\[19\] The claimed move to 9931 is unsupported.
- **Framework versions (read 30 Nov 2026):**
  - LangGraph 1.2.24 (20 Nov 2026).\[20\]\[21\]
  - Claude Agent SDK for Python 0.2.187 (20 Nov 2026; PyPI shows a further release on 23 Nov).\[22\]\[23\]\[24\]
  - OpenAI Agents SDK 0.26.0 (PyPI; release date not captured).\[25\]
- **LangGraph human-in-the-loop requires a checkpointer and a `thread_id`.** The docs say that without `thread_id` "the checkpointer cannot save state or resume execution after an interrupt".\[26\]
- **Self-repair evidence (Olausson et al., ICLR 2024):** with test feedback, one repair candidate per program (`n_fr=1`) is best. Feedback from a stronger model beats self-feedback "in every case". Human feedback lifted GPT-4's repair success 1.58× (33.3% → 52.6%).\[4\]
- **Self-correction without external feedback does not work reliably** (Huang et al., ICLR 2024; Kamoi et al., TACL 2024). Self-correction "works well in tasks that can use reliable external feedback".\[3\]
- **Parallel agents conflict at merge.** AgenticFlict measured a 27.67% conflict rate across 107K+ simulated agent PR merges.\[27\] Xu et al. measured 41.7% textual conflicts for cross-agent PR pairs versus 19.8% within one agent.\[5\] No published build-break rate was found.
- **Claude Code documents `--worktree`/`-w`.** It creates `.claude/worktrees/<name>/` on a branch `worktree-<name>`.\[28\] Agent teams are not worktree-isolated, so give each teammate its own files.\[29\]
- **Questions 5–7 are largely not covered** (Open WebUI, LM Studio, LiteLLM routing, digests, hardware, quantization bits, TTFT and prices). Keep R31's secondary figures flagged "unverified".

## 2. Corrections

| Belief (R31, secondary) | Status | Correct fact and source |
|---|---|---|
| llama-server moved its default port from 8080 to 9931 in release 0.7.0, October 2026 | **Wrong (no source found; contrary evidence)** | Server README mirrors document `--port PORT` "port to listen (default: 8080)(env: LLAMA_ARG_PORT)" (fossies.org copy of tools/server/README.md, read 30 Nov 2026).\[18\] A November 2026 guide tables the default "in b11146" as 8080 (agenticwire.news, secondary).\[19\] llama.cpp versions are build tags (bNNNN), so "0.7.0" does not match its release scheme. No release note or PR for a port change was found. |
| Covered Models are Claude Fable 5 and Mythos 5; 30 days on every platform from 9 June 2026; not available under ZDR | **Out of date** | Anthropic now lists "Claude Fable 5.2, Claude Mythos 5.2, Claude Fable 5.1, Claude Mythos 5.1, Claude Fable 5, and Claude Mythos 5" as Covered Models that "require 30-day data retention and are not available under Legacy ZDR unless expressly authorized by Anthropic". It adds: "With Enterprise Frontier Safeguards, eligible organizations can use these models under Enterprise Frontier Safeguards ZDR."\[1\] The 9 June 2026 start date was not found in a primary source (secondary only). |
| The Anthropic API deletes inputs and outputs within 30 days | **Contested** | Claude Platform docs: "Conversation content (your prompts and Claude's outputs) is not retained by default; the exception is Covered Models, which require 30-day retention."\[1\] Anthropic Privacy Center, "How long do you store my organization's data?" (privacy.claude.com/en/articles/7996866; article dated 1 July 2026): "For Anthropic API users, we automatically delete inputs and outputs on our backend within 30 days of receipt or generation, except:". Both sides are primary Anthropic pages. |
| Paid Gemini API keeps abuse-monitoring data 55 days; new paid projects store by default since 26 Oct 2026 | **Confirmed** | Abuse-monitoring page: "Google retains the following data for fifty-five (55) days…".\[7\] Release notes, 26 Oct 2026: "New projects using the Generate Content API … on the paid tier now store requests by default (store=true)… Existing projects keep their current setting."\[8\] |
| Amazon Bedrock doesn't store or log prompts and completions | **Out of date (true only for some models and modes)** | Data-protection page: "Amazon Bedrock doesn't store or log your prompts and completions."\[6\] The data-retention page now defines `none`, `default`, `aws_review`, `provider_data_share` (legacy) and `inherit`. Under `aws_review`, "your inputs and outputs [may] be retained for automated or human review by AWS", up to 30 days for Fable models.\[2\] "There is no data retention change to Claude models released before Claude Fable 5."\[2\]\[30\] |
| `Q4_K_M` = 4.89 bpw, `Q8_0` = 8.50, per llama.cpp's own table | **Not found** | The run did not reach llama.cpp's quantization table. Keep as unverified. |
| LiteLLM proxy ≥ 1.84.0 fixes CVE-2026-42208 and CVE-2026-49468 | **Not found** | No LiteLLM advisory was reached. Keep as unverified. |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| 1 | Anthropic default API retention (docs) | Not retained by default, except Covered Models | https://platform.claude.com/docs/en/manage-claude/api-and-data-retention | "Conversation content (your prompts and Claude's outputs) is not retained by default; the exception is Covered Models, which require 30-day retention." | read 30 Nov 2026 |
| 2 | Covered Models list | Fable 5/5.1/5.2, Mythos 5/5.1/5.2 | same | "Claude Fable 5.2, Claude Mythos 5.2, Claude Fable 5.1, Claude Mythos 5.1, Claude Fable 5, and Claude Mythos 5 are designated Covered Models."\[1\] | read 30 Nov 2026 |
| 3 | Covered Models apply everywhere | All platforms; on Bedrock and Google Cloud Agent Platform, retained data stays in the cloud provider's environment | same | "The 30-day data retention requirement applies wherever Covered Models are offered… On Amazon Bedrock and Google Cloud's Agent Platform, retained data stays within your cloud provider's environment." | read 30 Nov 2026 |
| 4 | Anthropic HIPAA via Console | Self-serve BAA | same | "Eligible organizations can review and execute the BAA and enable HIPAA readiness directly from the Claude Console."\[1\] | read 30 Nov 2026 |
| 5 | Claude Code excluded from HIPAA readiness | Not covered | same | "Claude Code: Claude Code is not covered under HIPAA readiness."\[1\] | read 30 Nov 2026 |
| 6 | HIPAA readiness is permanent | Cannot be disabled | same | "After you enable HIPAA readiness for your organization, the configuration is permanent."\[1\] | read 30 Nov 2026 |
| 7 | Bedrock/Google-managed Claude: Anthropic not processor | Cloud provider is processor | same | "On Claude Models on Google Cloud (Google managed) and Amazon Bedrock, the cloud provider is the data processor"\[1\] | read 30 Nov 2026 |
| 8 | Gemini API abuse retention | 55 days | https://ai.google.dev/gemini-api/docs/usage-policies | "Google retains the following data for fifty-five (55) days for the purposes of detecting and preventing violations of the Prohibited Use Policy"\[7\] | read 30 Nov 2026 |
| 9 | Gemini store default | `store=true` for new paid projects | https://ai.google.dev/gemini-api/docs/changelog | "New projects using the Generate Content API … on the paid tier now store requests by default (store=true)"\[8\] | 26 Oct 2026 |
| 10 | Gemini log window | 55 days default; 7/14/28 options | https://ai.google.dev/gemini-api/docs/logs-policy | "Logs are retained for a default maximum period of 55 days."\[31\] | read 30 Nov 2026 |
| 11 | Gemini ZDR route | Use Vertex AI | https://ai.google.dev/gemini-api/docs/zdr | "If your workload requires guaranteed zero data retention or enterprise data processing agreements, use Vertex AI."\[32\] | read 30 Nov 2026 |
| 12 | Vertex AI abuse logging (frontier/Advanced AI) | Up to 30 days | https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/abuse-monitoring | "All prompts and responses will be logged and securely stored for up to 30 days for the sole purpose of monitoring for abuse."\[10\] | read 30 Nov 2026 |
| 13 | Vertex Fable/Mythos | 30 days, sharing with Anthropic required | same | "you must enable sharing this data with Anthropic for abuse monitoring."\[10\] | read 30 Nov 2026 |
| 14 | Vertex ZDR effect | Disables 30-day safety logging | https://docs.cloud.google.com/vertex-ai/generative-ai/docs/vertex-ai-zero-data-retention | "In an active ZDR project, 30-day prompt, file input, and response safety logging is disabled"\[11\] | read 30 Nov 2026 |
| 15 | Bedrock general statement | No store/log | https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html | "Amazon Bedrock doesn't store or log your prompts and completions." | read 30 Nov 2026 |
| 16 | Bedrock `aws_review` | Up to 30 days inside AWS (Fable) | https://docs.aws.amazon.com/bedrock/latest/userguide/data-retention.html | "Review is carried out by AWS within the AWS boundary — the model provider does not review your content"\[2\]\[33\] | read 30 Nov 2026 |
| 17 | Bedrock `provider_data_share` | Legacy, nothing shared | same | "This mode is legacy, and Amazon Bedrock does not share your content with model providers today."\[2\] | read 30 Nov 2026 |
| 18 | Bedrock HIPAA | Eligible | https://aws.amazon.com/compliance/hipaa-eligible-services-reference | Lists "Amazon Bedrock" and "Amazon Bedrock AgentCore"\[16\]\[17\] | read 30 Nov 2026 |
| 19 | OpenAI API HIPAA | BAA + Modified Retention | https://help.openai.com/en/articles/20001069-hipaa-eligible-products-and-functionality | "API HIPAA eligibility requires an executed OpenAI BAA. Your organization must also be provisioned with Modified Retention, unless OpenAI specifies otherwise."\[12\] | read 30 Nov 2026 |
| 20 | Google Cloud BAA | Offered | https://docs.cloud.google.com/docs/security/compliance/hipaa | "Google enters into Business Associate Agreements as necessary under HIPAA."\[34\] | read 30 Nov 2026 |
| 21 | Microsoft BAA | Via DPA (Microsoft Q&A, moderator answer) | https://learn.microsoft.com/en-us/answers/questions/2286850/is-azure-openai-hipaa-compliant-and-how-do-i-ensur | "Azure OpenAI is HIPAA-compliant and covered under the Microsoft Business Associate Agreement (BAA) for HIPAA."\[35\] | 27 Jun 2025 |
| 22 | llama-server default port | 8080 | https://fossies.org/linux/llama.cpp/tools/server/README.md (mirror) | "--port PORT \| port to listen (default: 8080)(env: LLAMA_ARG_PORT)"\[18\] | read 30 Nov 2026 |
| 23 | LangGraph current version | 1.2.24 | https://pypi.org/project/langgraph/ | Release files for "langgraph 1.2.24", "Nov 20, 2026"\[21\] | 20 Nov 2026 |
| 24 | Claude Agent SDK (Py) version | 0.2.187 | https://pypistats.org/packages/claude-agent-sdk | "Latest version: 0.2.187"\[24\] | read 30 Nov 2026 |
| 25 | OpenAI Agents SDK version | 0.26.0 | https://pypi.org/project/openai-agents/ | "openai-agents 0.26.0"\[25\] | read 30 Nov 2026 |
| 26 | LangGraph thread_id | Required to resume | https://docs.langchain.com/oss/python/langgraph/checkpointers | "Without it, the checkpointer cannot save state or resume execution after an interrupt"\[26\] | read 30 Nov 2026 |
| 27 | Self-repair repair width | `n_fr=1` best | https://arxiv.org/abs/2306.09896 | "n_fr=1 appears to be the best overall choice."\[4\] | v5, 2 Feb 2024 |
| 28 | Human feedback effect | 1.58× (33.3%→52.6%) | same | "by a factor of 1.58× (from 33.3% to 52.6%)"\[4\] | v5, 2 Feb 2024 |
| 29 | Agent PR merge-conflict rate | 27.67% | https://arxiv.org/abs/2604.03551 | "yielding a conflict rate of 27.67%"\[27\] | 2026 |
| 30 | Cross- vs intra-agent conflicts | 41.7% vs 19.8% | https://arxiv.org/abs/2607.04697 | "41.7% vs. 19.8%"\[5\] | 2026 |
| 31 | Claude Code worktree flag | `--worktree`/`-w` | https://code.claude.com/docs/en/worktrees | "Pass `--worktree` or `-w` with a name to create an isolated worktree and start Claude in it."\[28\] | read 30 Nov 2026 |

## 4. Findings

### 4.1 Loops that check an agent's work

**What the evidence says:** the external verifier carries the gain, not the critique loop itself. Budget for one repair round per attempt, then resample.

- **Olausson et al., "Is Self-Repair a Silver Bullet for Code Generation?" (ICLR 2024, arXiv:2306.09896, v5 2 Feb 2024).**
  - *Design:* generate `n_p` programs, run unit tests (the external verifier), have a feedback model explain the failure, then generate `n_fr` repairs. Compared with plain sampling at equal sample budget (pass@k). Models: CodeLlama-13b-instruct, GPT-3.5, GPT-4. Tasks: HumanEval, and 300 APPS tasks (interview, competition, introductory).\[4\]
  - *Rounds:* one repair round per program. Across `n_p` ∈ {1,2,5,10,25} × `n_fr` ∈ {1,3,5,10}, "n_fr=1 appears to be the best overall choice". Raising `n_fr` gave "marginal gains at higher budgets and oftentimes even decreasing performance at lower budgets".\[4\]
  - *Stopping rule:* stop as soon as any sample passes all tests ("If any sample p passes all of the tests … we stop").\[4\]
  - *Effect sizes:*
    - Up to +8% (GPT-4, APPS) over the same-budget baseline.\[4\]
    - Up to +34% (GPT-3.5, competition problems).\[4\]
    - Ten initial samples with one repair each gives 1.05× pass@20. Two samples with ten repairs each gives 0.97× of pass@22, i.e. worse than the baseline.\[4\]
    - A stronger second model writing the feedback "in every case … beats both the corresponding i.i.d. baseline and the corresponding self-repair configuration at all budgets".\[4\]
  - *Human review:* human-written feedback raised GPT-4's repair success "by a factor of 1.58× (from 33.3% to 52.6%)".\[4\] This is the best measured evidence that a person reviewing the failure before repair helps. When the person's input should come (earlier vs later in the loop) was not measured.
- **Huang et al., "Large Language Models Cannot Self-Correct Reasoning Yet" (ICLR 2024, arXiv:2310.01798).**
  - *Scope:* reasoning, not code (GSM8K, CommonSenseQA, HotpotQA).\[36\]
  - *Design:* at most two self-correction rounds.\[36\]
  - *Finding:* "LLMs struggle to self-correct their responses without external feedback, and at times, their performance even degrades after self-correction". Earlier gains came from "using oracle labels". Multi-agent debate was "no better than self-consistency" at an equal number of responses.\[36\]\[37\]
- **Kamoi et al., critical survey (TACL 2024, arXiv:2406.01297).** Self-correction "works well in tasks that can use reliable external feedback". It found "no prior work demonstrates successful self-correction with feedback from prompted LLMs" outside especially suitable tasks.\[3\]
- **Ridnik, Kredo & Friedman, AlphaCodium (arXiv:2401.08500v1, 16 Jan 2024).** A test-based iterative flow raised GPT-4 pass@5 on the CodeContests validation set: "On the validation set… GPT-4 accuracy (pass@5) increased from 19% with a single well-designed direct prompt to 44% with the AlphaCodium flow." Its iteration cap was not verified.
- **Reflexion (arXiv:2303.11366)** predates 2024. Its 91% HumanEval pass@1 relies on self-generated tests, and Huang et al. flag it as using oracle labels.\[36\]\[38\] Its trial cap was not verified.
- **Not found:** SWE-bench-specific studies of how many rounds help before results plateau.

**Recommendation for `agent-harness`:**
- Gate every loop on an external check (tests, linters, type checker).
- Cap repair at one or two rounds per candidate, then resample.
- Use a different, stronger model as the critic where you can afford it.
- Bring the person in at the first failed verification, not after many rounds of self-repair.

### 4.2 Several agents at once

- **What Claude Code documents** (https://code.claude.com/docs/en/worktrees, read 30 Nov 2026):
  - "Running each Claude Code session in its own worktree gives it a separate copy of the files to edit, so one session can build a feature while a second fixes a bug."\[28\]
  - `-w <name>` creates `.claude/worktrees/<name>/` on branch `worktree-<name>`.\[28\]
  - The agents page (search extract) warns: "Agent teams don't isolate teammates in worktrees, so partition the work so each teammate owns a different set of files." `/batch` splits a large change into "5 to 30 worktree-isolated subagents".\[29\]
  - Worktrees isolate edits. They do not prevent conflicts when branches merge.\[28\]\[39\]
- **Measured conflict rates** (2026 preprints, not yet peer reviewed unless noted):
  - **AgenticFlict** (AIware '26, arXiv:2604.03551): 142K+ agent PRs, 107K+ merge-simulated, 27.67% conflict rate. Per agent, from the Table 2 search snippet (Claude Code's figure has a wide confidence interval): Copilot 15.43%, Cursor 20.06%, Devin 23.04%, Claude Code 26.86%, Codex 32.31%.\[27\]
  - **Xu, Subramanian & Karthik** (arXiv:2607.04697):
    - 40.2% of repositories have co-active agent PR pairs.\[5\]
    - Replaying 747 pairs gave 41.7% textual conflicts for cross-agent pairs versus 19.8% for pairs from the same agent.\[5\]
    - 84.4% of conflicted files were source code; "nearly 42%" of conflicts were structural.\[5\]
    - The authors call these figures "conservative lower bounds".\[5\]
  - **ParallACT** (arXiv:2611.00314, 3 Nov 2026): on contradictory tasks, success fell "from 62% to 16% for Claude Code with Claude Opus 4.8". Communication between agents recovered "only a small part". In 58% of contradictory failures each half passed its own tests but no combination passed the joint tests, and 98% of those produced a git conflict.\[40\]\[41\]
  - **Contracts between agents** (search snippet only): pre-write "claims" raised integration from 15/45 to 43/45 (arXiv:2608.00947).\[42\]
- **Build-break rate:** not found. The closest proxies are joint-test failures after a clean textual merge (ParallACT; arXiv:2609.25396, not fetched).\[43\]
- **Containers per agent:** the OpenAI Agents SDK lists "Sandbox agents … preconfigured to work with a container" (PyPI README).\[25\] No measured comparison of worktrees versus containers was found.

**Recommendation:**
- Give each agent one worktree and a disjoint file set.
- Declare file ownership up front (a claims or contract file).
- Merge serially, running the full test suite after each merge.
- Expect conflicts on roughly 20–40% of overlapping agent pairs.

### 4.3 Agent frameworks, what R31 missed

- **LangGraph 1.2.24**, released 20 Nov 2026 (PyPI; pepy.tech confirms "released Nov 20, 2026", MIT licence).\[20\]\[21\] No 2.0 has been released.\[44\]
  - *State:* checkpointers save snapshots keyed by `thread_id`. "When invoking a graph with a checkpointer, you **must** specify a thread_id".\[26\] `InMemorySaver` is for testing; the docs recommend "a persistent checkpointer like AsyncPostgresSaver or MongoDBSaver" in production.\[45\]
  - *Approval:* `interrupt()` pauses the graph; `graph.invoke(Command(resume=answer), config)` "Supplies the interrupt's return value."\[26\]
  - *Durability modes:* "exit" persists only when execution exits.\[26\]
  - *`add_messages` reducer:* docs page not reached (not found in this run).
  - *Token or spending limit:* none found. R31's recursion limit applies.
- **Claude Agent SDK for Python 0.2.187** (PyPI Stats "Latest version: 0.2.187"; release dated 20 Nov 2026 by freedom.tech, secondary).\[22\]\[24\] PyPI's Anthropic org page shows "Last released Nov 23, 2026", so a newer patch may exist; check PyPI before pinning.\[23\] TypeScript: not captured.
  - *State:* sessions can be resumed (`resume`, `continue_conversation`), forked (`fork_session()`), listed (`list_sessions()`) and tagged.\[46\]
  - *Interrupts:* only `ClaudeSDKClient` supports them ("Interrupts | ❌ Not supported" for `query()`).\[46\]
  - *Approval:* hooks and `permission_mode` (e.g. `"acceptEdits"`) are documented.\[46\]
  - *Licensing caveat (secondary):* the package is labelled MIT on PyPI, but Anthropic states use "is governed by Anthropic's Commercial Terms of Service" (markaicode.com quoting the docs).\[47\]
  - *Spend limit:* R31's "unlimited default" was not re-checked.
- **OpenAI Agents SDK 0.26.0** (PyPI; date not captured; still pre-1.0).\[25\]
  - The README lists built-in "Human in the loop", "Sessions" and "Sandbox agents".\[25\]
  - A secondary guide (blaxel.ai) says the release policy lets minor versions carry breaking changes, citing 0.21.0's httpx change.\[48\] **Pin exact versions.**
  - Approval API details and token limits: docs pages not reached (not found).

### 4.4 What leaves the machine

- **Anthropic.** See Corrections. Covered Models need retention to be switched on; otherwise requests to Claude Fable 5 on the Claude API return `400 invalid_request_error`: "In order to access this model, your organization or workspace must have data retention enabled." Retention for flagged content, per Anthropic's Privacy Center article 7996866: "We retain inputs and outputs for up to 2 years and trust and safety classification scores for up to 7 years if your chat is flagged by our automated trust and safety systems as violating our Usage Policy."
- **Google Gemini API.**
  - 55-day abuse logs; this is separate from project logs.\[31\]
  - Project logs default to 55 days, with 7/14/28-day options.\[31\]
  - `store=true` by default for paid projects created on or after 26 Oct 2026. Opt out with `store=false` per request or in AI Studio settings.\[8\]\[9\]
  - Grounding with Google Search keeps data 30 days, per Google's Gemini Developer API ZDR page: "Google stores prompts, contextual information, and generated output for thirty (30) days for the purposes of creating grounded results and search suggestions… There is no way to disable the storage of this information if you use Grounding with Google Search." Grounding with Google Maps also keeps data 30 days.
- **Vertex AI / Gemini Enterprise Agent Platform.**
  - Google models: flagged prompts may be logged (secondary sources say up to 30 days, region-pinned).\[49\]\[50\]
  - Frontier and Advanced AI models: all prompts and responses are logged up to 30 days.\[10\]
  - Fable 5 and Mythos 5 on Google Cloud: retention up to 30 days, plus required sharing with Anthropic.\[10\]
  - ZDR disables the 30-day logging. ZDR "may not be possible when using some Advanced AI features".\[11\]
- **Amazon Bedrock.** See Corrections. The retention setting is per Region, at account or project level. A Region you have not configured "remains at `inherit`". Setting `none` blocks models that require retention.\[2\]\[51\]
- **HIPAA BAAs:**

| Provider | BAA for model API? | Conditions | Source |
|---|---|---|---|
| Anthropic | Yes | Self-serve in Console (standard BAA) or via sales (custom); per-organisation and permanent. Excludes Claude Code, Console use, beta features, Bedrock and Google-managed Claude. Not self-serve for orgs with ZDR.\[1\] | platform.claude.com API and data retention page |
| OpenAI | Yes | Executed BAA plus "Modified Retention" provisioning; only listed endpoints (e.g. `/v1/chat/completions`, `/v1/responses`, `/v1/embeddings`)\[12\] | help.openai.com article 20001069 |
| Google | Yes, via Google Cloud | Cloud BAA; covered products include Gemini Enterprise Agent Platform. Gemini Developer API / AI Studio not on the list (secondary: normgrid.com, bonamisoftware.com)\[13\]\[52\] | docs.cloud.google.com HIPAA page |
| Microsoft | Yes | BAA included through the Products and Services DPA for eligible licensing (EA/MCA/CSP); no separate signature.\[14\]\[53\] Source is Microsoft Q&A answers, not product terms; treat as secondary. | learn.microsoft.com Q&A |
| Amazon | Yes | Accept AWS BAA (AWS Artifact); Bedrock and AgentCore listed.\[16\]\[54\] **Contested:** aptible.com (secondary) says Fable and Mythos models are excluded; the AWS list extract seen showed no exclusion.\[17\]\[55\] Verify on the live list. | aws.amazon.com HIPAA eligible services reference |

### 4.5 Local servers (partly covered)

- llama.cpp port: see Corrections. The default host is `127.0.0.1` and there is no API key by default ("--api-key KEY | … (default: none)", README mirror).\[56\]
- Open WebUI, LM Studio, LiteLLM routing strategies, digest pinning: **not covered**.

### 4.6 Hardware: **not covered.**

### 4.7 Speed and price: **not covered.** R31's per-token prices remain secondary and unverified.

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | Config file | Source |
|---|---|---|---|---|---|---|
| LangGraph | Stateful agent graphs | 1.2.24 | 20 Nov 2026 | `pip install langgraph==1.2.24` | not found | pypi.org/project/langgraph |
| Claude Agent SDK (Python) | Claude Code agent loop as library | 0.2.187 (newer release possible, 23 Nov) | 20 Nov 2026 | `pip install claude-agent-sdk` (Python 3.10+)\[57\] | `ClaudeAgentOptions` in code | pypistats.org; platform.claude.com/docs/en/agent-sdk/python |
| OpenAI Agents SDK | Multi-agent workflows | 0.26.0 | not found | `pip install openai-agents` | not found | pypi.org/project/openai-agents |
| llama.cpp `llama-server` | Local OpenAI-compatible server | build-tagged (b11146 seen in secondary source) | not found | `llama-server -m model.gguf --port 8080` | `LLAMA_ARG_*` env vars | README mirror |
| Claude Code worktrees | Parallel isolated sessions | not found | not found | `claude -w <name>` | `.claude/worktrees/` | code.claude.com/docs/en/worktrees |

## 6. Changing in the next 12 months

- **Bedrock EFS ZDR exception (secondary, AWS blog search extract):** zero retention for current Fable models for internal use "through at least June 30, 2027".\[58\] **Contested:** icefelix.com (secondary) says "through 31 December 2026".\[59\] If the earlier date holds, it ends within 12 months; flag it.
- **Bedrock `provider_data_share`** is legacy; move configurations to `aws_review`.\[2\]\[59\]
- **Anthropic Enterprise Frontier Safeguards ZDR** is in beta.\[1\] Terms may change.
- **Gemini:** Vertex AI has been renamed "Gemini Enterprise Agent Platform".\[60\]\[61\] Update docs and BAA product names.
- **Claude Agent SDK:** old PyPI releases are being yanked and deleted ("This release will be deleted from PyPI on or after 2026-09-19 to free project storage").\[62\] Pins to old versions can break installs.
- **OpenAI Agents SDK:** pre-1.0, and minor versions may break (secondary).\[48\]
- End-of-support dates for LangGraph, the Claude Agent SDK and the OpenAI Agents SDK: **not found** (none published).

## 7. Common mistakes

- **Treating `store=false` as zero retention.** Bedrock: "Setting `store=false` does not guarantee zero data retention."\[2\]\[63\] Gemini: abuse logs persist regardless.\[64\]
- **Assuming "Bedrock never stores prompts"** while calling Fable models under `aws_review` (data-retention page).\[2\]
- **Assuming a BAA covers every surface.** Claude Code is excluded from Anthropic's HIPAA readiness.\[1\] AI Studio is not on Google's BAA list (secondary).\[13\] OpenAI requires Modified Retention.\[12\]
- **Running LangGraph interrupts without a persistent checkpointer or a stable `thread_id`** (checkpointer docs).\[26\]\[65\]
- **AI assistants citing stale versions.** A Towards AI piece (secondary) reports an assistant claiming "LangGraph 2.0" when PyPI showed 1.2.19: "The blog said 2.0. PyPI said 1.2.19. Trust the package index."\[44\]
- **Using many self-critique rounds without an external verifier.** This can degrade results (Huang et al.).\[37\]
- **Assuming worktrees prevent merge conflicts.** They don't; 20–42% conflict rates were measured.\[5\]

## 8. Sources and licences

| Source | Licence | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| Anthropic docs (platform.claude.com, code.claude.com) | Not stated on pages read; treat as all rights reserved | Brief quotes | Yes | No (not verified) | "Anthropic, <page title>, URL, date read" |
| Google AI for Developers / Google Cloud docs | Not verified in this run | Brief quotes | Yes | Not verified | Google, page title, URL, date |
| AWS documentation | Not verified in this run | Brief quotes | Yes | Not verified | AWS, page title, URL, date |
| OpenAI Help Center | Not stated; all rights reserved assumed | Brief quotes | Yes | No | OpenAI, article title, URL |
| Microsoft Q&A | Not verified | Brief quotes | Yes | No | Author, Microsoft Q&A, URL, date |
| LangChain docs / LangGraph code | Code MIT (pepy.tech/PyPI metadata); docs licence not verified | Brief quotes | Yes | Code: yes with MIT notice | Keep MIT copyright notice |
| claude-agent-sdk package | PyPI says MIT; use governed by Anthropic Commercial Terms (secondary) | Brief quotes | Yes | Contested; check repo LICENSE | Anthropic, MIT notice |
| openai-agents package | Not verified in this run | Brief quotes | Yes | Not verified | OpenAI |
| arXiv papers (2306.09896, 2310.01798, 2406.01297, 2401.08500, 2604.03551, 2607.04697, 2611.00314) | Per-paper licence not checked; default arXiv licence is non-exclusive distribution only | Brief quotes | Yes | No | Authors, title, arXiv ID, year |
| Secondary sites (fossies, developersdigest, humla.team, aptible, normgrid, agenticwire, blaxel, markaicode, freedom.tech, icefelix) | Not verified | Brief quotes, labelled secondary | Yes | No | Site, URL, date |

## 9. Not found, contested, not covered

- **Not found:**
  - a llama.cpp release note or PR moving the port to 9931;
  - llama.cpp's quantization table (Q4_K_M and Q8_0 bits per weight);
  - a KV-cache size formula;
  - LiteLLM's CVE fix versions;
  - LangGraph's `add_messages` docs;
  - OpenAI Agents SDK approval and limit docs;
  - a Claude Agent SDK budget option (not re-checked);
  - a build-break rate for parallel agents;
  - when human review should come in the loop (earlier vs later);
  - end-of-support dates for any framework;
  - the primary source for the 9 June 2026 Covered Models start date.
- **Contested:**
  - Anthropic 30-day deletion: Privacy Center (privacy.claude.com article 7996866, primary) vs Platform docs ("not retained by default").
  - Bedrock HIPAA exclusion of Fable and Mythos: aptible.com vs the AWS list extract.\[55\]
  - Bedrock EFS ZDR end date: 30 June 2027 (AWS blog extract) vs 31 Dec 2026 (icefelix.com).\[58\]\[59\]
  - Claude Agent SDK latest: 0.2.187 (20 Nov) vs a 23 Nov PyPI org release.
- **Not covered:** Open WebUI and LM Studio (version, bind address, login, advisories since 2025); LiteLLM version and routing strategies; digest pinning for Ollama, Open WebUI and LiteLLM; NVIDIA, AMD and Apple memory and bandwidth; CPU-offload slowdown; measured TTFT and throughput; OpenAI, Google and Anthropic per-token prices from their pricing pages.

## Sources

1. [API and data retention](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention)
2. [Data retention - Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/data-retention.html)
3. [When Can LLMs Actually Correct Their Own Mistakes? A Critical Survey of Self-Correction of LLMs](https://arxiv.org/abs/2406.01297)
4. [Is Self-Repair a Silver Bullet for Code Generation?](https://arxiv.org/html/2306.09896v5)
5. <https://arxiv.org/pdf/2607.04697>
6. [Data protection - Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html)
7. [Abuse monitoring | Gemini API | Google AI for Developers](https://ai.google.dev/gemini-api/docs/usage-policies)
8. [Release notes | Gemini API | Google AI for Developers](https://ai.google.dev/gemini-api/docs/changelog)
9. [Logs and datasets | Gemini API | Google AI for Developers](https://ai.google.dev/gemini-api/docs/logs-datasets)
10. [Abuse monitoring | Gemini Enterprise Agent Platform | Google Cloud Documentation](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/abuse-monitoring)
11. [Gemini Enterprise Agent Platform and zero data retention | Google Cloud Documentation](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/vertex-ai-zero-data-retention)
12. [HIPAA eligible products and functionality](https://help.openai.com/en/articles/20001069-hipaa-eligible-products-and-functionality)
13. [Is ChatGPT, Claude or Gemini HIPAA Compliant? (2026)](https://www.bonamisoftware.com/blog-is-chatgpt-claude-gemini-hipaa-compliant)
14. [Need to sign HIPAA BAA with personal Azure account - Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/5881099/need-to-sign-hipaa-baa-with-personal-azure-account)
15. [Is Azure OpenAI HIPAA Compliant? What the BAA Does and Doesn't Cover](https://quantsolvent.co/articles/azure-openai-hipaa-compliant)
16. [\- Security, Identity, and Compliance](https://aws.amazon.com/compliance/hipaa-eligible-services-reference)
17. [Running LLMs Under a HIPAA BAA: Bedrock and Anthropic](https://health.onix-systems.com/insights/llms-under-a-baa/)
18. [llama.cpp: tools/server/README.md](https://fossies.org/linux/llama.cpp/tools/server/README.md)
19. [llama-server: Flags, API, Web UI and Docker (Tested Guide)](https://www.agenticwire.news/article/llama-server)
20. [langgraph · 693.2M downloads on PyPI](https://pepy.tech/projects/langgraph)
21. [langgraph · PyPI](https://pypi.org/project/langgraph/)
22. [Claude Agent Sdk Python 0.2.187](https://freedom.tech/posts/2026-11-20-claude-agent-sdk-python-0-2-187/)
23. [Profile of Anthropic, PBC. · PyPI](https://pypi.org/org/Anthropic/)
24. [claude-agent-sdk](https://pypistats.org/packages/claude-agent-sdk)
25. [openai-agents](https://pypi.org/project/openai-agents/)
26. [Checkpointers - Docs by LangChain](https://docs.langchain.com/oss/python/langgraph/checkpointers)
27. [AgenticFlict: A Large-Scale Dataset of Merge Conflicts in AI Coding Agent Pull Requests on GitHub](https://arxiv.org/pdf/2604.03551)
28. <https://code.claude.com/docs/en/worktrees>
29. [Run agents in parallel - Claude Code Docs](https://code.claude.com/docs/en/agents)
30. [AWS Bedrock Mythos 30-Day Retention: The IT Playbook](https://stateofsurveillance.org/news/aws-bedrock-mythos-30-day-retention-enterprise-it-playbook-2026/)
31. [Data logging and sharing | Gemini API | Google AI for Developers](https://ai.google.dev/gemini-api/docs/logs-policy)
32. [Zero data retention in the Gemini Developer API | Gemini API | Google AI for Developers](https://ai.google.dev/gemini-api/docs/zdr)
33. [Fable 5 on AWS Bedrock: When Your Data Leaves the AWS Boundary](https://www.developersdigest.tech/blog/fable-5-aws-bedrock-data-boundary)
34. [HIPAA compliance on Google Cloud and Google Workspace | Security | Google Cloud Documentation](https://docs.cloud.google.com/docs/security/compliance/hipaa)
35. [Is Azure OpenAI HIPAA-compliant, and how do I ensure my deployment meets HIPAA requirements? - Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/2286850/is-azure-openai-hipaa-compliant-and-how-do-i-ensur)
36. [Large Language Models Cannot Self-Correct Reasoning Yet](https://arxiv.org/html/2310.01798v2)
37. [Large Language Models Cannot Self-Correct Reasoning Yet](https://arxiv.org/abs/2310.01798)
38. [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366)
39. [Git Worktree Claude Code: Parallel Sessions Guide](https://www.agent37.com/blog/git-worktree-claude-code)
40. [Decentralized Multi-Agent Coordination and Communication in Shared Codebases](https://arxiv.org/html/2611.00314)
41. [Decentralized Multi-Agent Coordination and Communication in Shared Codebases](https://arxiv.org/abs/2611.00314)
42. [Claim Plane: Reliability Gains and the Limits of Selective Concurrency for Parallel Coding Agents: A 30-Pair, Three-Seed Confirmatory Study of Deterministic Pre-Write Admission](https://arxiv.org/pdf/2608.00947)
43. [Passes Alone, Fails Together: Benchmarking Semantic Coordination in Parallel LLM-Agent Development](https://arxiv.org/pdf/2609.25396)
44. [LangGraph in November 2026: What Changed, What Competes With It, and What to Watch Out For](https://pub.towardsai.net/langgraph-in-november-2026-what-changed-what-competes-with-it-and-what-to-watch-out-for-250601568487?gi=e51c0f14ed15)
45. [Human-in-the-loop - Docs by LangChain](https://docs.langchain.com/oss/python/langchain/human-in-the-loop)
46. <https://platform.claude.com/docs/en/agent-sdk/python>
47. [Claude Agent SDK Guide (2026): Claude Code's Agent Loop as a Library, Setup in Python, and What a Run Costs](https://markaicode.com/tutorial/claude-agent-sdk-guide/)
48. [OpenAI Agents SDK guide to tools, handoffs, and sandboxes](https://blaxel.ai/blog/openai-agents-sdk-guide)
49. [Briefcase](https://kb-assets.briefcase.so/support-kb/3822064671/3-1758473033235-Abusemonitoring_GenerativeAIonVertexAI_GoogleCloud.pdf)
50. [Google Vertex AI — data residency & prompt retention](https://standardcompute.com/providers/google-vertex)
51. [Amazon Bedrock data retention: what AWS keeps and for how long](https://bucketdesk.com/blog/amazon-bedrock-data-retention-modes-for-business-documents)
52. [Is Google Cloud HIPAA Compliant? BAA, Covered Products](https://www.normgrid.com/hipaa/vendors/google-cloud/)
53. [BAA for Azure Foundry models - Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/5824024/baa-for-azure-foundry-models)
54. [AWS HIPAA Eligible Services: RDS, S3, Lambda, Bedrock 2026](https://hipaacomplianthosting.com/blog/aws-hipaa-eligible-services)
55. [AWS Bedrock HIPAA compliance: what the BAA covers](https://www.aptible.com/hipaa-compliant-ai-tools/aws-bedrock-baa)
56. [llama.cpp/tools/server/README.md · Sers1/aljamal-all-files at fe4b680](https://huggingface.co/Sers1/aljamal-all-files/blob/fe4b6800ed13c047aced4fa66d4485b6dc58be17/llama.cpp/tools/server/README.md)
57. [Claude Agent SDK (formerly Claude Code SDK): Python + TypeScript Install, Hooks, Subagents](https://www.morphllm.com/claude-agent-sdk)
58. [Introducing the Amazon Bedrock Trusted Access API, with Enterprise Frontier Safeguards and Enterprise Data Controls for Claude models](https://aws.amazon.com/blogs/machine-learning/introducing-the-amazon-bedrock-trusted-access-api-with-anthropics-enterprise-frontier-safeguards-and-enterprise-data-controls/)
59. [Does Amazon Bedrock store prompts or train on your data?](https://icefelix.com/insights/amazon-bedrock-data-privacy)
60. [Is Gemini HIPAA compliant?](https://www.aptible.com/hipaa-compliant-ai-tools/gemini-baa)
61. [Gemini Enterprise Agent Platform](https://en.wikipedia.org/wiki/Gemini_Enterprise_Agent_Platform)
62. [claude-agent-sdk · PyPI](https://pypi.org/project/claude-agent-sdk/)
63. [Fable 5.1 on Bedrock: data retention is now an architecture decision - DEV Community](https://dev.to/fernando_azevedo_6844e930/fable-51-on-bedrock-data-retention-is-now-an-architecture-decision-5cef)
64. [Gemini API logging is on by default now: opt out in Node.js - DEV Community](https://dev.to/extensionbooster/gemini-api-logging-is-on-by-default-now-opt-out-in-nodejs-1d0m)
65. [LangGraph Deep Agents Human-in-the-Loop: interrupt\_on](https://vadim.blog/langgraph-deep-agents-human-in-the-loop/)
