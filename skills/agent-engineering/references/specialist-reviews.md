# Specialist reviews

Read this for having several AI reviewers, each with one specialty, check work before it's released,
issued, sent or built: when that's worth it, when to offer it, which specialists to pick, what to
tell each one, and what to do with what they report.

It isn't about code alone: a procedure, a quote, a website, a report or a set of documents gets the
same treatment. An AI reviewing each pull request is `ai-code-review`, two sessions reviewing each
other over many rounds is `review-loops`, and what several agents cost is `ai-running-costs`.

## Rules

1. **Use them where a mistake costs more than the review.** Small jobs get none.
2. **Reviewers report. One session fixes.** Nobody but the lead edits the work.
3. **Give the reference material before you add reviewers.** The house rules, sources and figures
   for its field matter more than how many there are, and a job title alone does little (fact
   `sr-persona`).
4. **Every finding quotes the line, says how it was checked, and gives the replacement text.**
   Without all three it's an opinion.
5. **The lead checks each finding at its source before changing anything.** Reviewers are wrong too.
6. **"Nothing found" is a good answer.** Say so in the brief, or you'll get filler.
7. **After each fix, look for the same mistake elsewhere** (`bug-families`).
8. **A person approves what a person answers for:** safety, law, money, a controlled procedure. A
   reviewer's "ready" is never that approval.

### When to offer them

| The work | What to do |
|---|---|
| A typo, one function, a quick question | Don't use them, and don't ask |
| A release, a controlled procedure, anything on safety, money or law, or work going to customers | Offer once, in one line, naming the specialties and saying that it takes longer and uses more of the allowance |
| The person asked for them, or has said to do it for this kind of work | Go ahead |
| They said no | Don't offer again for that piece of work |

An offer that works: *"This goes to customers. Want three separate reviews first: the numbers, the
wording and the legal terms? It takes longer and uses more of your allowance."*

### Give them the data

A reviewer comes in fresh, and that's the point: it hasn't heard why the work must be right. Keep
the author's reasons and your suspicions out of the brief. But hand over the reference material for
its field, because house rules and reference figures can't be guessed.

| Give it | Leave out |
|---|---|
| The house rules, palette, glossary, templates and an approved example | Why it was written this way |
| Sources, regulations, tables and figures the work must agree with | "We've checked this, it should be fine" |
| Who reads or uses it, and on what | What you think is wrong |
| What's already been decided, where it looks like a mistake and isn't | The other reviewers' findings |

Sort what a reviewer needs before you send it: what you have, what you can fetch, and what only a
person or a purchase can supply. Name the last in the brief, so the report says it wasn't checked.

### Which specialists

`assets/reviewers/` in this skill's folder has a card for each of 26: what it catches, the pages it
reads first, what you have to hand it, what it looks for, and what it can't settle. Its `README.md`
picks them by the kind of job, and `brief.md` is the page every one of them gets.

1. **Start with one reviewer holding two or three cards** and the material each card asks for.
2. **Split into several** when the work is too long for one session, when the fields need different
   tools, such as a browser and a compiler, or when you're in a hurry.
3. **Pick by what could go wrong,** not by the list.
4. **Keep your own cards beside them,** with your palette, forms, glossary and machines, in a
   private repository.

With no shell or no second session, paste the card and its material into a new chat.

### Running them

1. Freeze the work: a commit, a tag or a dated copy, so all of them read the same thing.
2. Start them together, each in a session of its own that hasn't seen the others' work or the
   author's reasons. With one tool and one window, run them one after another in new chats.
3. Merge the reports into one list and drop repeats. Two reviewers finding the same fault is
   normal; it's one row.
4. For each row: open the source, then fix it, or write why not.
5. Run the ordinary checks again. Then report what was found, what was fixed, what wasn't and why,
   and what a person has to decide.
6. Turn a mistake a program could have caught into a check, so no reviewer has to find it twice.

One round is usually enough. Run a second only for a specialist whose must-fix list changed the
work a lot.

## Mistakes

- **Letting reviewers fix.** Two of them edit one file, and nobody checked either change.
- **"You're a senior expert" as the whole brief.** Name the sources and the checks instead.
- **A reviewer of house style with no house style.** It misses your rules and flags right things.
- **Telling a reviewer what you think is wrong.** It will agree. Give the work, not your theory.
- **Reading a program instead of running it.** In our next round, over ten repositories, the worst
  faults in programs came from using them on awkward input: a cut number, an old text encoding, a
  folder inside a folder.
- **Counting findings.** Ten matters of taste aren't worth one wrong rate. Rank by what it costs.
- **Applying the replacement text unread.** It can be wrong in a detail while right in the finding.
- **Reviewing a moving target.** Findings come back about lines that are gone.
- **Six reviewers for a small change.** The extra cost buys repeats.
- **Reading a clean report as proof.** It covers what that reviewer looked at, which is why each
  one lists what it didn't check.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Costly work | A release, controlled procedure or customer document that nobody but its author reviewed | `GAP` | Offer the specialists it needs |
| One fixer | Reviewers with leave to edit, or changes with no finding behind them | `GAP` | Read only; one lead applies |
| Evidence | Findings with no quote or no check | `DRIFT` | Send back, or check it yourself |
| Data | A reviewer sent without the rules, sources or figures its card asks for, and a report that doesn't say so | `GAP` | Supply them, or name them as not checked |
| Verified | Fixes made without the lead opening the source | `GAP` | Open it before the next release |
| A person | A safety, legal or money document resting on an AI's "ready" | `GAP` | The person who answers for it reads and approves |
| Learned | The same kind of fault found by hand in two reviews | `DRIFT` | Make it an automatic check |

## Why

### Where they earn their cost

- **The advice:** use several for work that's costly to get wrong, and none for small jobs.
- **The reason:** we ran six over one release after every automatic check had passed. They reported
  over 90 findings, and among those that held up at the source were a wrong tariff rate, a wrong
  rule for tying down a load, a missing safety test in a shutdown procedure, and a placeholder left
  in a permanent record. Each passed every program, because each was well formed and untrue. That's
  one release and one team, not a study, and it doesn't show that one long review would have missed
  them.
- **What others do, and why:** the studies are mixed. On review comments for code, a comparison
  found one agent did as well as several and sometimes better (fact `sr-single`), while another
  found that five trained on their own kind of issue beat the systems it compared (fact `sr-five`).
- **What it costs:** Anthropic measured systems of several agents at about 15 times the tokens of a
  chat, against 4 for one agent (fact `sr-tokens`).
- **When to choose differently:** when one test or program can settle it, write that instead.

### Report, then check, then fix

- **The advice:** reviewers read, and one session verifies and changes.
- **The reason:** of our reviewers' replacement texts, one named the wrong goods under a duty it had
  right, and several reported the same fault. One session with the whole list catches both. Outside
  evidence is also what makes a correction work: asked only to look again, models often don't
  improve, and can get worse (fact `sr-self`).
- **What it costs:** the lead's time, which is most of the work.
- **When to choose differently:** a change a test proves right, such as formatting, can be fixed by
  whoever finds it.

### Data before numbers

- **The advice:** hand each reviewer the reference material for its field, and start with one.
- **The reason:** on 2026-12-28 we planted 24 mistakes in a made-up two-page work instruction and
  had it reviewed 50 times: five for each case below, and five by one reviewer with
  everything. The author's own background made no difference, good or bad:

  | Reviewer | Fresh, no material | With its reference sheet | Sheet and the author's background |
  |---|---|---|---|
  | Language, 8 planted | 8 | 8 | 8 |
  | House format, 9 planted | 4 or 5, and 1 or 2 right things flagged | 9, none flagged | 9, none flagged |
  | Technical, 7 planted | 5 | 7 | 7 |

  One reviewer holding all three sheets found 23 or 24 of the 24, for about two thirds of what the
  three cost together. With the same mistakes in a document of 47,000 characters, it found all
  24 in four tries out of four, for about half their cost. So start with one. This is one made-up
  text and one model, and the house-rule mistakes can only be known from the house rules. What it
  shows is how much is missed without them, and that plain language needs only fresh eyes.
- **What others do, and why:** agent tools start a helper with none of the conversation, and let you
  name what it loads first (fact `sr-fresh`).
- **What it costs:** collecting the material once. It's the same material people need.
- **When to choose differently:** to learn what a stranger makes of it, give the reader nothing.

### A brief, not a title

- **The advice:** say what to open, run and compare.
- **The reason:** across 162 roles and 2,410 factual questions, giving a model a role didn't make it
  more accurate (fact `sr-persona`). A fresh session also hasn't been told why the work is right:
  models tend to score their own output higher than people do (fact `sr-own`).
- **What it costs:** a page of writing, once, reused after that.
- **When to choose differently:** a role still helps with tone, for a page meant for one audience.

## Facts

Each is named elsewhere in this module by its ID. Checked 2026-12-28.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `sr-single` | One agent against several on code review comments and fixes (preprint) | [arXiv:2611.23283](https://arxiv.org/abs/2611.23283) | "despite their simpler design" | 2026-12-28 | 2027-12-28 |
| `sr-five` | Five specialized commenters and a critic, each fine-tuned (preprint) | [arXiv:2511.00517](https://arxiv.org/abs/2511.00517) | "five category-specific commentator agents analyze code changes from distinct issue perspectives" | 2026-12-28 | 2027-12-28 |
| `sr-tokens` | Tokens against a chat: about 4 times for an agent, 15 for several | [Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system) | "multi-agent systems use about 15× more tokens than chats" | 2026-12-28 | 2027-12-28 |
| `sr-persona` | Roles in prompts didn't raise accuracy on factual questions | [arXiv:2311.10054](https://arxiv.org/abs/2311.10054) | "does not improve model performance across a range of questions" | 2026-12-28 | 2027-12-28 |
| `sr-self` | Models struggle to correct themselves without outside feedback | [arXiv:2310.01798](https://arxiv.org/abs/2310.01798) | "at times, their performance even degrades after self-correction" | 2026-12-28 | 2027-12-28 |
| `sr-fresh` | Claude Code's helpers start without the conversation, and can preload skills | [Subagents](https://code.claude.com/docs/en/sub-agents.md) | "Each subagent starts with a fresh, isolated context window" and "to preload into the subagent's context at startup" | 2026-12-28 | 2027-06-28 |
| `sr-own` | Models favor their own output | [arXiv:2404.13076](https://arxiv.org/abs/2404.13076) | "scores its own outputs higher than others" | 2026-12-28 | 2027-12-28 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| The arXiv papers above | Stated in our own words, with short quotes | Each paper's own |
| Anthropic's engineering post | Token figures, with a short quote | Copyright Anthropic |
| Our own review of one release and our planted-mistake test, both 2026-12-28 | The counts and examples in Why | This repository's |
