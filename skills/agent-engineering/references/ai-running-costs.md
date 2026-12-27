# AI running costs

Read this for what using AI costs and how to spend less without worse work: a plan or paying by use,
why a long session eats an allowance, prompt caching, a smaller model for easy steps, several agents
at once, batch jobs, the usage a tool reports, and limits that stop a runaway bill.

Which model, local or hosted, and what a provider keeps are `model-choice`. Step limits in an
agent's code are `agent-harness`, a context file's contents `agent-context-files`, and rounds
between two sessions `review-loops`. Prices here are few and dated: read today's on the provider's
page.

## Rules

1. **Measure an ordinary week before choosing or cutting anything.** The same task can cost twice as
   much on a second run (fact `arc-study`).
2. **A plan for a person who works with AI most days; paying by use for programs** and for people
   who use it now and then.
3. **Keep the start of every request the same, and put what changes last,** for the cache.
4. **One task, one session.** When it's done, start fresh from a short written note, not the old
   chat.
5. **Pick the model and effort when a session starts.** A change partway can throw the cache away.
6. **Give a smaller model the steps a test or a person checks,** and pass on what fails.
7. **Start with one agent.** Add more for parts that are separate and worth several times the price.
8. **Send work that can wait a day as a batch:** half price at Anthropic, OpenAI and
   Google (fact `arc-batch`).
9. **Put a hard limit on every key before its first use,** and turn automatic top-ups off.
10. **Compare the cost of a finished task,** retries and your time included, never a price per
    token.

### A plan or paying by use

1. Find what a normal week would cost at list prices. Claude Code's `/usage` estimates each session,
   even on a plan, where it isn't your bill (fact `arc-usage`). Elsewhere, use the calculator below.
2. Multiply by 4.3 and compare with the plan's price for a month.
3. Check that the plan's five-hour and weekly limits fit your busiest day. They're shares of an
   allowance, not a number of messages.

| | One person, a month | A small company, a seat each month |
|---|---|---|
| Claude | $20, $100 or $200 | $25, or $20 paid yearly; premium seats $125 or $100 |
| ChatGPT with Codex | $20, then $100, $200 or $500 | $25, or $20 paid yearly, from 2 people |

Prices are fact `arc-plans`. Anthropic's average for companies using Claude Code is $13 per person
per active day (fact `arc-usage`), which puts a $100 plan ahead from the eighth day in a month. Use
your own number. From $100 a month, both plans for one person also include API credits worth the
plan's price, once claimed (fact `arc-credits`).

### Where the money goes

An agent sends the whole conversation again at every step. In one study output was 1% to 5% of the
tokens and 26% or more of the dollars, and without the cache one model's runs would have cost 5.5
times as much (fact `arc-study`). Look first at the share read from the cache, then at the length of
the history. Each provider counts differently (fact `arc-fields`):

| Kind | Anthropic's API | OpenAI's API | Google's API |
|---|---|---|---|
| Fresh input | `input_tokens` | `input_tokens` less the two below | `total_input_tokens` less cached |
| Read from the cache | `cache_read_input_tokens` | `cached_tokens` | `total_cached_tokens` |
| Written to the cache | `cache_creation_input_tokens` | `cache_write_tokens` | None counted before 2027-01-12 |
| Output | `output_tokens` | `output_tokens` | `total_output_tokens` plus `total_thought_tokens` |

```python
"""What AI use cost, from the token counts a tool or an API reports."""

from typing import NamedTuple


class Four(NamedTuple):
    """Tokens, or dollars per million tokens, for the four kinds that are billed."""

    fresh: float
    read: float
    write: float
    out: float


def dollars(tokens: Four, price: Four) -> float:
    """The cost at prices per million tokens."""
    return sum(n * p for n, p in zip(tokens, price, strict=True)) / 1_000_000


price = Four(fresh=4, read=0.20, write=5, out=20)  # your model's, from its page today
session = Four(fresh=2_000, read=6_000_000, write=200_000, out=40_000)  # your tool's counts

print(f"cost ${dollars(session, price):.2f}")  # 3.01
no_cache = Four(session.fresh + session.read + session.write, 0, 0, session.out)
print(f"without a cache ${dollars(no_cache, price):.2f}")  # 25.61
for kind, n, p in zip(Four._fields, session, price, strict=True):
    share = n * p / 1_000_000 / dollars(session, price)
    print(f"{kind}: {n / sum(session):.0%} of tokens, {share:.0%} of cost")  # out: 1%, 27%
```

A long prompt can move a whole request to a higher price: over 272,000 tokens on OpenAI's flagships,
and over 100,000 on Anthropic's smallest model (fact `arc-long`). Price those requests apart.

### Caching

| | Anthropic | OpenAI, GPT-5.6 and later | Google, Gemini 4 |
|---|---|---|---|
| Read, against fresh input | 0.025 to 0.1 | 0.05 or 0.1 | 0.05 |
| Write | 1.25, or 2 for an hour | 1.25, or 2.5 for 12 hours | Free; 1.25 from 2027-01-12 |
| Kept for | 5 minutes from the last use, or 1 hour | At least 30 minutes, or 12 hours | No promise; then 5 minutes |
| Shortest prompt cached | 512 to 4,096 tokens by model | 1,024 tokens | 4,096 tokens |

Facts `arc-cache-claude`, `arc-cache-openai` and `arc-cache-google`.

- **One reuse pays for a short-lived write.** For one-off prompts, turn writes off where the
  provider lets you.
- **Order:** tools, fixed instructions, documents, the conversation, then the date and the question.
  A time or an ID at the top makes every request new.
- **A break costs money.** At the prices above, one question to 200,000 tokens of history costs
  $0.04 while the cache is warm and $1.00 once it has expired. Finish a task before a break.
- **Summarizing the history rebuilds the cache.** Do it between tasks.

### Smaller models, more agents

- **Small first, with a real check.** On one coding benchmark, starting small and passing on what
  failed or ran too long saved 16.4% of the computing cost at no loss (fact `arc-cascade`). A weak
  check passes wrong answers.
- **More agents:** in one study they raised scores by 1 to 5 points for up to 3.8 times the cost,
  and helped most on hard tasks (fact `arc-subagents`). Anthropic puts its own agent teams at about
  7 times the tokens when each member plans first (fact `arc-usage`).
- **Give each helper one narrow job,** the files it needs and a cheaper model, and ask for a short
  result.
- **Disconnect tools and servers the task doesn't need** before the session starts.

### Limits that stop

| Where | A real stop | Watch for |
|---|---|---|
| Anthropic's Console | A monthly limit for the organization or a workspace: requests fail with HTTP 400 | Until you set one, only your tier's cap |
| OpenAI's platform | "Enforce a hard limit" on the organization, a project or a key: HTTP 429 | An alert stops nothing; a hard limit can run over a little |
| Google AI Studio | A monthly cap for each project | About 10 minutes late; batches and agents can run past it |
| Prepaid credit | It ends when the balance does | OpenAI turns automatic top-up on at setup |
| One unattended run | A step limit and a time limit, set outside the model; in Claude Code, `--max-budget-usd` with `-p` | That one can be passed: leave room |

Facts `arc-stops` and `arc-run`. Give each program its own key and small limit, so a runaway stops
only itself.

### What differs by system, home and work

| | Windows 11 | Linux |
|---|---|---|
| A forgotten API key | User variables in *Edit environment variables for your account*, kept for every program | `~/.bashrc`, `~/.profile` or `~/.config/environment.d/` |
| Usage counted on the PC, as in Claude Code | That Windows account only | That system only: a dual boot or WSL has its own |
| Unattended jobs | Task Scheduler: set "Stop the task if it runs longer than" | `timeout 30m` before the command, in a systemd timer's service or cron |

Prices, plans and caches are the provider's, so the same on both. **At home,** a plan's worst case
is waiting, while paid extra use is off. **At work,** buy the business plan, not personal ones on
expenses: one bill, limits for each person, and terms for the company's data. Programs get keys the
company owns.

## Mistakes

- **"Cached input costs a tenth."** It runs from 0.025 to 0.5 of fresh input, by model.
- **A key left in the environment on a PC with a plan.** Claude Code always uses `ANTHROPIC_API_KEY`
  in unattended runs, so the job bills the API, not the plan (fact `arc-run`).
- **Comparing two models by price per token.** The same text is about 30% more tokens on Anthropic's
  newer models than on its older ones (fact `arc-tokenizer`).
- **A timer or a loop left in an open long session.** Each firing sends the whole history.
- **What AI assistants get wrong:** prices, plan names and limits from memory. Open the page.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| A key with no hard limit | Each provider's limits page, by project and key | `BLOCKER` for an unattended program; `GAP` otherwise | Rule 9 |
| Automatic top-up | The billing page | `GAP` | Off, or a monthly limit on it |
| An unattended run with no stop | Scheduled jobs and CI: no step, time or spending limit | `BLOCKER` | A limit outside the model |
| The cache isn't read | Read tokens over all input, for a week: under about half in long sessions | `GAP` | Find what changes near the top |

## Why

### Measure, then cut

- **The reason:** guesses miss the big items. In the study, one program around the same models used
  79% fewer tokens than another at similar accuracy (fact `arc-study`).
- **When to choose differently:** a bill of a few dollars a month. Set the limit and leave it.

### Fresh sessions

- **The reason:** each step pays for all the history, and quality falls as input grows, well before
  a window is full (fact `arc-rot`).
- **What it costs:** writing the note.
- **When to choose differently:** one task whose history the next step needs.

### A hard limit, though it can stop real work

- **The reason:** a stopped job is noticed and restarted. A loop left running is found on the bill.
- **When to choose differently:** customers wait on the answer. Then alerts, and someone on call.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `arc-cache-claude` | Claude: cache prices, lifetime and shortest prompt | [Pricing](https://platform.claude.com/docs/en/about-claude/pricing), [Caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) | "0.025x to 0.1x base input price" and "By default, the cache has a 5-minute lifetime" and "The API processes a prompt below the minimum without caching it" | 2026-12-27 | 2027-03-27 |
| `arc-cache-openai` | OpenAI: the same | [Caching](https://developers.openai.com/api/docs/guides/prompt-caching.md) | "cache writes cost 1.25× the standard, uncached input-token rate" | 2026-12-27 | 2027-03-27 |
| `arc-cache-google` | Gemini 4: reads at 0.05; writes cost 1.25 from 2027-01-12, unless turned off | [Caching](https://ai.google.dev/gemini-api/docs/caching.md.txt) | "Starting January 12, 2027, cache writes on all Gemini 4 models cost 1.25x" | 2026-12-27 | 2027-01-13 |
| `arc-batch` | Batch is half price; each aims at 24 hours, and unfinished work can expire | [Anthropic](https://platform.claude.com/docs/en/build-with-claude/batch-processing), [OpenAI](https://developers.openai.com/api/docs/guides/batch.md), [Google](https://ai.google.dev/gemini-api/docs/batch-api.md.txt) | "charged at 50 percent of the standard API prices" and "50% cost discount compared to synchronous APIs" and "The target turnaround time is 24 hours" | 2026-12-27 | 2027-06-27 |
| `arc-long` | Long prompts cost more on some models | [OpenAI](https://developers.openai.com/api/docs/pricing.md), [Anthropic](https://platform.claude.com/docs/en/about-claude/pricing) | "Above 272,000 input tokens, Long rates apply" and "a request whose prompt is over 100,000 tokens pays higher prices" | 2026-12-27 | 2027-03-27 |
| `arc-fields` | What each usage field counts | [Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-caching), [OpenAI](https://developers.openai.com/api/docs/guides/prompt-caching.md), [Google](https://ai.google.dev/gemini-api/docs/thinking.md.txt) | "not all the input tokens you sent" and "1,000 input tokens are ordinary input" and "response pricing is the sum of output" | 2026-12-27 | 2027-06-27 |
| `arc-tokenizer` | Claude 4.7 and later count more tokens | [Pricing](https://platform.claude.com/docs/en/about-claude/pricing) | "approximately 30% more tokens for the same text" | 2026-12-27 | 2027-06-27 |
| `arc-plans` | Plan prices | [Claude](https://claude.com/pricing), [Codex](https://learn.chatgpt.com/docs/pricing.md) | "$20 if billed monthly" and "$125 if billed monthly" and "Plans at $100, $200, or $500 USD per month" and "$25 per user per month when billed monthly" | 2026-12-27 | 2027-03-27 |
| `arc-stops` | What each limit does | [Anthropic](https://platform.claude.com/docs/en/api/rate-limits), [OpenAI](https://developers.openai.com/api/docs/guides/spend-limits.md), [its top-up](https://help.openai.com/en/articles/8264644-how-can-i-set-up-prepaid-billing), [Google](https://ai.google.dev/gemini-api/docs/billing.md.txt) | "requests return HTTP 400" and "Spend alerts do not enforce a cap" and "Enforcement is not instantaneous" and "It is turned on by default during setup" and "overages for around a 10 minute latency period" | 2026-12-27 | 2027-03-27 |
| `arc-run` | Claude Code unattended: spending can pass the cap, and a key is always used | [Agent loop](https://code.claude.com/docs/en/agent-sdk/agent-loop), [Sign-in](https://code.claude.com/docs/en/authentication) | "The response that reaches the cap still completes" and "the key is always used when present" | 2026-12-27 | 2027-06-27 |
| `arc-credits` | Plans that include API credits | [Claude](https://claude.com/pricing), [OpenAI](https://developers.openai.com/api/docs/guides/chatgpt-api-credits.md) | "$100 a month in API credits" and "Unused credits expire at the end of the billing cycle" | 2026-12-27 | 2027-03-27 |
| `arc-usage` | Claude Code: the average, `/usage`, agent teams | [Costs](https://code.claude.com/docs/en/costs) | "$13 per developer per active day" and "figure isn't your bill" and "approximately 7x more tokens" | 2026-12-27 | 2027-03-27 |
| `arc-study` | Where agents' tokens and dollars go (preprint) | [arXiv:2604.22750](https://arxiv.org/html/2604.22750) | "caching is the largest single lever" and "consumes 79% fewer tokens per task" and "twice as many tokens as the cheapest" | 2026-12-27 | 2027-12-27 |
| `arc-cascade` | A small model first (preprint) | [arXiv:2611.24324](https://arxiv.org/abs/2611.24324) | "16.4% on all tasks from SWE-bench Verified, without sacrificing accuracy" | 2026-12-27 | 2027-12-27 |
| `arc-subagents` | Several agents against one (preprint) | [arXiv:2611.33893](https://arxiv.org/abs/2611.33893) | "1 to 5 percentage points at up to 3.8x the cost of a single agent" | 2026-12-27 | 2027-12-27 |
| `arc-rot` | Quality falls with length in 18 models | [Chroma](https://www.trychroma.com/research/context-rot) | "increasingly unreliable as input length grows" | 2026-12-27 | 2027-12-27 |

## Sources

| Source | Used for | License |
|---|---|---|
| Anthropic's, OpenAI's and Google's pages | Prices, caching, limits, usage | All rights reserved, or CC BY 4.0 on Google's: short quotes |
| arXiv:2604.22750, 2611.24324, 2611.33893 | Measured cost | Preprints: short quotes |
| Chroma's *Context Rot* | Length and quality | A short quote |
| Research R61 | Leads, each checked at its source | Our own |
