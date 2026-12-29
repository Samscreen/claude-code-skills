# Agent harness

Read this for building an agent of your own on a framework or SDK, such as LangGraph, the Claude
Agent SDK or the OpenAI Agents SDK: the tool loop and its step and spending limits, saving and
resuming state, a person approving a step, a verifier that feeds failures back, and several
agents working at once.

Choosing the model, local or hosted, and routing between them is `model-choice`. Two sessions
reviewing each other across repositories is `review-loops`; a Claude Code subagent's tools and
worktree are `agent-context-files`; what an agent may reach, and prompt injection, are
`ai-agent-security`.

## Rules

1. **Set a step limit and a spending limit yourself.** The defaults differ by orders of
   magnitude, and one has none.
2. **Gate the loop on an external check:** tests, a linter, a type checker or a schema. A model
   judging its own work isn't one.
3. **Repair once or twice from the check's output, then start a fresh attempt** or ask a
   person.
4. **State that must survive a restart goes in a durable store,** keyed by a stable thread ID.
5. **A step with consequences waits for a person's approval,** through the framework's
   interrupt or hook, not a prompt asking the model to ask.
6. **Pin the framework's version,** and look it up rather than writing it from memory.

### Limits

| Framework | Default | Set it with | When it's reached |
|---|---|---|---|
| LangGraph | 10,007 super-steps from 1.1.4 (fact `lg-recursion`) | `recursion_limit` in the run's config, or `LANGGRAPH_DEFAULT_RECURSION_LIMIT` | An error |
| Claude Agent SDK | No turn or budget limit (fact `cas-limits`) | `max_turns`, `max_budget_usd` | A result with an error subtype |
| OpenAI Agents SDK | 10 turns (fact `oai-max-turns`) | `max_turns`; `None` turns it off | `MaxTurnsExceeded` (fact `oai-max-turns-error`) |

- **The same number buys different work.** A LangGraph super-step isn't a model call, and one
  tool round trip can take two. Set the limit from a measured run, with room to spare.
- **Spending needs its own cap.** Only the Claude Agent SDK has one built in; elsewhere, count
  tokens or cost in your loop and stop.

### Checking the work

- **Self-repair gains are often modest once its cost is counted,** and larger when a stronger
  model or a person writes the feedback (fact `self-repair`). Without outside feedback, models
  don't reliably correct themselves (facts `rl-self-correct`, `self-correct-survey`).
- **So feed back what the check found:** the failing test and its output, not "try again".
- **Stop after one or two repairs** of the same attempt. Further rounds cost more than a fresh
  attempt usually gains.
- **Bring a person in at the first failure the check can't explain,** not after many rounds.

### State and approval

- **LangGraph keeps state only with a checkpointer,** and resumes only with the same `thread_id`
  (fact `lg-thread`). The in-memory one is for tests; use a database-backed one in production.
- **Keep messages with the `add_messages` reducer,** which appends and updates by ID; plain
  `operator.add` can't edit a message in place (fact `lg-add-messages`).
- **Approve a step with `interrupt()`, and resume with `Command(resume=...)`** (fact
  `lg-interrupt`). The Claude Agent SDK approves through hooks and permission modes.

```python
from langgraph.types import interrupt


def delete_records(state: dict) -> dict:
    """Pause for a person's yes before anything is deleted."""
    approved = interrupt({"action": "delete", "count": len(state["ids"])})
    if approved is not True:
        return {"result": "declined"}
    return {"result": f"deleted {len(state['ids'])}"}
```

### Several agents at once

- **One worktree each** keeps their edits apart while they work (fact `acf-worktree`). Claude
  Code's agent teams don't do that for you (fact `cc-teams`).
- **Worktrees don't stop merge conflicts.** Pull requests from two different agents conflicted
  41.7% of the time, against 19.8% for two from one agent (fact `agent-conflicts`); across
  107,000 simulated agent merges, 27.67% (fact `agentic-flict`).
- **So give each agent its own files,** declared before they start, merge one at a time, and run
  the full tests after each merge.
- **Give each one a folder nobody else writes in, and a second copy of its work after every
  commit:** a push, or `git bundle create` to another folder. We once let several helpers share one.
  One of them cleaned up "everything but mine" and deleted work the others had committed and not
  pushed. The fixes had to be written again.
- **A cleanup names what it deletes.** Never "all but" a list, since the list goes out of date.

## Mistakes

- **Leaving the Claude Agent SDK without `max_turns` or `max_budget_usd`,** which runs until the
  model stops.
- **Quoting LangGraph's limit as 25,** from older docs and tutorials; it's 10,007.
- **A critic loop with no tests,** where the same model judges its own fix.
- **Many repair rounds on one attempt** instead of a fresh one.
- **`InMemorySaver` in production,** or a new `thread_id` on each call, so nothing resumes.
- **A prompt telling the model to "ask before deleting"** instead of an interrupt or hook.
- **Parallel agents editing the same files** in separate worktrees, expecting no conflicts.
- **Commits that live only in a scratch folder.** A commit isn't a backup until a second copy
  exists.
- **An unpinned framework.** The OpenAI Agents SDK is still at 0.x, where a minor release can
  break code.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| No step or budget limit | The run's config or options: `recursion_limit`, `max_turns`, `max_budget_usd` | `GAP`; `BLOCKER` where the agent spends money or acts on systems | Set both (rule 1) |
| The loop isn't gated on a check | What decides the loop is done | `GAP` | A test, linter or schema (rule 2) |
| State that must survive is in memory | The checkpointer, or how sessions resume | `GAP` | A durable store, a stable thread ID (rule 4) |
| A consequential step has no approval | Deletes, payments, pushes, messages sent | `BLOCKER` | An interrupt or hook (rule 5) |
| The framework is unpinned | The lockfile | `GAP` | Pin it (rule 6) |

## Why

### Explicit limits

- **The reason:** one SDK stops after 10 turns, one runs 10,007 steps, one never stops; a loop
  that retries a failing tool burns money until something else ends it. **Cost:** a run that
  needed more stops early, and says so.

### An external check, and few repairs

- **The reason:** the measured gains came from tests, stronger models and people, not from a
  model rereading its own work. **Cost:** writing the check, which the task needs anyway.

### Durable state and real approval

- **The reason:** an agent that loses its place on restart redoes work, and a prompt is a
  request the model can ignore, while an interrupt stops the code. **Cost:** a database and a
  person's time on the steps that matter.

### Disjoint files for parallel agents

- **The reason:** measured conflict rates of 20% to 40% mean merges fail often, and a clean
  merge can still break the build. **Cost:** planning who owns what before work starts.

## Facts

Versions, dates and defaults, each named elsewhere in this module by its ID. Checked 2026-12-01.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `lg-recursion` | LangGraph's default is 10,007 super-steps from 1.1.4 | [Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api) | "Starting in version 1.1.4, the default is 10,007 super-steps." | 2026-12-01 | 2027-03-01 |
| `lg-add-messages` | `add_messages` appends and updates by ID | [Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api) | "Use add_messages on a messages key." | 2026-12-01 | 2027-03-01 |
| `lg-thread` | A checkpointer needs a `thread_id` to resume | [Checkpointers](https://docs.langchain.com/oss/python/langgraph/checkpointers) | "cannot save state or resume execution after an interrupt" | 2026-12-01 | 2027-03-01 |
| `lg-interrupt` | `interrupt()` pauses; `Command(resume=...)` resumes | [Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) | "when you resume, Command(resume=...) returns that value here" | 2026-12-01 | 2027-03-01 |
| `cas-limits` | The Claude Agent SDK has no default limit | [Agent loop](https://platform.claude.com/docs/en/agent-sdk/agent-loop) | "Without limits, the loop runs until Claude finishes on its own" | 2026-12-01 | 2027-03-01 |
| `oai-max-turns` | The OpenAI Agents SDK defaults to 10 turns | [run_config.py](https://raw.githubusercontent.com/openai/openai-agents-python/main/src/agents/run_config.py) | `DEFAULT_MAX_TURNS = 10` | 2026-12-01 | 2027-03-01 |
| `oai-max-turns-error` | Exceeding it raises `MaxTurnsExceeded` | [Runner](https://openai.github.io/openai-agents-python/ref/run/) | "If the max_turns is exceeded, a MaxTurnsExceeded exception is raised" | 2026-12-01 | 2027-03-01 |
| `self-repair` | Self-repair gains are modest; stronger or human feedback helps more | [arXiv:2306.09896](https://arxiv.org/abs/2306.09896) | "performance gains are often modest" | 2026-12-01 | 2027-12-01 |
| `self-correct-survey` | Self-correction works with reliable external feedback | [arXiv:2406.01297](https://arxiv.org/abs/2406.01297) | "works well in tasks that can use reliable external feedback" | 2026-12-01 | 2027-12-01 |
| `agent-conflicts` | Cross-agent pull requests conflict 41.7%, same-agent 19.8% | [arXiv:2607.04697](https://arxiv.org/abs/2607.04697) | "41.7% vs. 19.8%" | 2026-12-01 | 2027-12-01 |
| `agentic-flict` | 27.67% of simulated agent merges conflicted | [arXiv:2604.03551](https://arxiv.org/abs/2604.03551) | "27.67%" | 2026-12-01 | 2027-12-01 |
| `cc-teams` | Claude Code's agent teams share one worktree | [Agents](https://code.claude.com/docs/en/agents) | "don't isolate teammates in worktrees" | 2026-12-01 | 2027-03-01 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| LangChain's LangGraph documentation | Limits, state, interrupts | Short quotes; the example is ours |
| Anthropic's Agent SDK and Claude Code documentation | Limits, agent teams | Short quotes |
| OpenAI Agents SDK source and reference | Limits | MIT source: a one-line quote |
| arXiv:2306.09896, 2406.01297, 2607.04697, 2604.03551 | Checking work; conflicts | arXiv's license: short quotes |
| Research R31 and R31b, and the compendium intake | Leads, each checked again | Our own |
